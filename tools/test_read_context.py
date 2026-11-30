"""Exercise real read boundaries, selection and stale-context detection."""
import hashlib
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

sys.dont_write_bytecode = True
SCRIPT = Path(__file__).resolve().parents[1] / 'package/skills/fusion-product-agent/scripts/read_context.py'
spec = importlib.util.spec_from_file_location('fusion_read_context', SCRIPT)
reader = importlib.util.module_from_spec(spec)
spec.loader.exec_module(reader)


class ReadContextTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name) / 'project'
        self.root.mkdir()
        self.source = self.root / '方案.md'
        self.source.write_text('# 当前方案\n概要\n## 当前工作\n等待风格选择，未确认。\n'
                               '### 下一动作\n补齐规则。\n## 历史\n' + '旧材料\n' * 5000,
                               encoding='utf-8')

    def test_current_section_includes_children_and_omits_history(self):
        result = reader.read_context(self.root, self.source.name, section='当前工作')
        self.assertEqual(result['status'], 'ok')
        self.assertIn('等待风格选择，未确认。', result['content'])
        self.assertIn('### 下一动作', result['content'])
        self.assertNotIn('旧材料', result['content'])
        self.assertLess(result['selected_bytes'], result['file_bytes'])
        self.assertEqual(result['sha256'], hashlib.sha256(result['content'].encode()).hexdigest())

    def test_large_file_returns_outline_not_silent_truncation(self):
        result = reader.read_context(self.root, self.source.name, max_bytes=256)
        self.assertEqual(result['status'], 'too_large')
        self.assertNotIn('content', result)
        self.assertIn('当前工作', [h['title'] for h in result['headings']])
        result = reader.read_context(self.root, self.source.name, outline=True)
        self.assertNotIn('content', result)
        self.assertEqual(result['status'], 'outline')

    def test_fenced_fake_headings_do_not_change_selection(self):
        self.source.write_text('# 顶层\n## 正文\n```md\n## 假标题\n```\n'
                               '~~~text\n## 另一假标题\n~~~\n完成\n## 后续\n结束\n')
        result = reader.read_context(self.root, self.source.name, section='正文')
        self.assertIn('完成', result['content'])
        self.assertNotIn('结束', result['content'])
        self.assertEqual([h['title'] for h in reader.headings(self.source.read_text())],
                         ['顶层', '正文', '后续'])

    def test_duplicate_sections_require_explicit_occurrence(self):
        self.source.write_text('# 模块一\n## 规则\n一\n# 模块二\n## 规则\n二\n')
        with self.assertRaisesRegex(ValueError, 'ambiguous'):
            reader.read_context(self.root, self.source.name, section='规则')
        result = reader.read_context(self.root, self.source.name, section='规则', occurrence=2)
        self.assertEqual(result['content'], '## 规则\n二\n')
        with self.assertRaisesRegex(ValueError, 'out of range'):
            reader.read_context(self.root, self.source.name, section='规则', occurrence=3)

    def test_cache_is_selected_text_sensitive_and_reports_whole_source_change(self):
        first = reader.read_context(self.root, self.source.name, section='当前工作')
        self.source.write_text(self.source.read_text() + '历史变化\n')
        same = reader.read_context(self.root, self.source.name, section='当前工作', if_sha256=first['sha256'])
        self.assertEqual(same['status'], 'unchanged')
        self.assertNotEqual(first['file_sha256'], same['file_sha256'])
        self.assertNotIn('content', same)
        self.source.write_text(self.source.read_text().replace('等待风格选择，未确认。', '用户已选方向一。'))
        changed = reader.read_context(self.root, self.source.name, section='当前工作', if_sha256=first['sha256'])
        self.assertEqual(changed['status'], 'ok')
        self.assertIn('用户已选方向一。', changed['content'])

    def test_escape_absolute_and_symlink_escape_refused(self):
        outside = self.root.parent / 'outside.md'
        outside.write_text('outside private text')
        (self.root / 'link.md').symlink_to(outside)
        for name in ['../outside.md', str(outside), 'link.md']:
            with self.assertRaises(ValueError):
                reader.read_context(self.root, name)

    def test_utf8_budget_is_bytes_and_never_partial_content(self):
        self.source.write_text('# 内容\n' + '中文' * 60)
        result = reader.read_context(self.root, self.source.name, max_bytes=256)
        self.assertEqual(result['status'], 'too_large')
        self.assertNotIn('content', result)
        self.assertGreater(result['selected_bytes'], 256)

    def test_missing_section_invalid_occurrence_and_budget_refused(self):
        for options in [{'section': '不存在'}, {'occurrence': 1},
                        {'section': '当前工作', 'occurrence': 0}, {'max_bytes': 0}]:
            with self.assertRaises(ValueError):
                reader.read_context(self.root, self.source.name, **options)

    def test_cli_is_read_only_and_reports_budget_recovery(self):
        before = {str(p): p.read_bytes() for p in self.root.rglob('*') if p.is_file()}
        result = subprocess.run([sys.executable, str(SCRIPT), '--root', str(self.root),
                                 '--file', self.source.name], capture_output=True, text=True)
        self.assertEqual(result.returncode, 3)
        self.assertEqual(json.loads(result.stdout)['status'], 'too_large')
        result = subprocess.run([sys.executable, str(SCRIPT), '--root', str(self.root),
                                 '--file', self.source.name, '--section', '当前工作'],
                                capture_output=True, text=True)
        self.assertEqual(result.returncode, 0)
        self.assertEqual(json.loads(result.stdout)['status'], 'ok')
        self.assertEqual(before, {str(p): p.read_bytes() for p in self.root.rglob('*') if p.is_file()})


if __name__ == '__main__':
    unittest.main()
