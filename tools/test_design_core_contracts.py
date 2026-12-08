"""Design core resource, chart utility, reader budget, and retirement contract tests."""
import csv
import importlib.util
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
PACKAGE = ROOT / 'package'
DESIGN_CORE = PACKAGE / 'skills/fusion-design-core'
PRODUCT_AGENT = PACKAGE / 'skills/fusion-product-agent'


def load_module(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    value = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(value)
    return value


class DesignCoreContractTests(unittest.TestCase):
    def test_retained_chart_is_valid_and_relocatable(self):
        with tempfile.TemporaryDirectory(prefix='relocated charts ') as folder:
            skill = Path(folder) / 'elsewhere/core'
            for name in ('data/charts.csv', 'scripts/chart_reference.py'):
                dest = skill / name
                dest.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(DESIGN_CORE / name, dest)
            result = subprocess.run(
                [sys.executable, str(skill / 'scripts/chart_reference.py'), 'search', 'trend', '--limit', '2'],
                cwd=folder,
                capture_output=True,
                text=True,
                check=True,
            )
            rows = json.loads(result.stdout)['matches']
            self.assertGreater(len(rows), 0)
            self.assertLessEqual(len(rows), 2)
            with (skill / 'data/charts.csv').open(encoding='utf-8') as stream:
                originals = list(csv.DictReader(stream))
            self.assertEqual(len(originals), 25)
            for row in rows:
                self.assertIn(row, originals)
            chart = load_module(skill / 'scripts/chart_reference.py', 'chart_reference')
            self.assertEqual(chart.search('xyz_not_a_known_chart'), [])
            for limit in (0, 11):
                with self.assertRaises(ValueError):
                    chart.search('trend', limit)

    def test_shared_asset_libraries_are_discoverable_across_stages(self):
        router = DESIGN_CORE / 'scripts/resource_router.py'
        shared = {'iconscout', 'real-image-library', 'svgrepo'}
        for stage in ('research', 'flow', 'interaction', 'ui', 'asset', 'motion', 'close'):
            with self.subTest(stage=stage):
                result = subprocess.run(
                    [sys.executable, str(router), 'list', '--stage', stage],
                    check=True,
                    capture_output=True,
                    text=True,
                )
                listed = {line.split()[1] for line in result.stdout.splitlines() if line.startswith('  [')}
                self.assertTrue(shared.issubset(listed))
                if stage == 'research':
                    self.assertNotIn('shadcn-ui', listed)
        registry = json.loads((DESIGN_CORE / 'resource-adapters/registry.json').read_text(encoding='utf-8'))
        for adapter in registry['adapters']:
            if adapter['id'] in shared:
                with self.subTest(adapter=adapter['id']):
                    for field in ('mode', 'search', 'returns', 'acquire', 'license', 'fallback'):
                        self.assertTrue(adapter.get(field), field)

    def test_entries_and_digest_fit_default_reader_and_hash_invalidation(self):
        reader = load_module(PRODUCT_AGENT / 'scripts/read_context.py', 'read_context_contract')
        targets = (
            'skills/fusion-product-agent/SKILL.md',
            'skills/fusion-design-core/SKILL.md',
            'skills/fusion-figma-workflow/SKILL.md',
            'skills/fusion-product-agent/references/capability-digest.md',
        )
        for rel in targets:
            with self.subTest(path=rel):
                result = reader.read_context(PACKAGE, rel)
                self.assertEqual(result['status'], 'ok', rel)
                same = reader.read_context(PACKAGE, rel, if_sha256=result['sha256'])
                self.assertEqual(same['status'], 'unchanged')
                self.assertNotIn('content', same)
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            source = root / 'rule.md'
            source.write_text('# Rule\nEffective requirement\n', encoding='utf-8')
            first = reader.read_context(root, 'rule.md')
            same = reader.read_context(root, 'rule.md', if_sha256=first['sha256'])
            self.assertEqual(same['status'], 'unchanged')
            self.assertNotIn('content', same)
            restored = reader.read_context(root, 'rule.md')
            self.assertEqual(restored['content'], first['content'])
            source.write_text('# Rule\nUpdated requirement\n', encoding='utf-8')
            changed = reader.read_context(root, 'rule.md', if_sha256=first['sha256'])
            self.assertEqual(changed['status'], 'ok')
            self.assertIn('Updated requirement', changed['content'])

    def test_retired_auxiliary_skills_absent_and_external_resources_declared(self):
        for retired in ('fusion-design-impeccable', 'fusion-design-ui-ux-pro-max'):
            self.assertFalse((PACKAGE / 'skills' / retired).exists(), retired)
        source = json.loads((PACKAGE / 'design-source.json').read_text(encoding='utf-8'))
        ext_files = source.get('external_resources', {}).get('files', [])
        self.assertEqual(len(ext_files), 295)


if __name__ == '__main__':
    unittest.main()
