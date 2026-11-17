"""Exercise real persistent recovery decisions, not prompt wording."""
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

sys.dont_write_bytecode = True
SCRIPT = Path(__file__).resolve().parents[1] / 'package/skills/fusion-product-agent/scripts/resume_guard.py'
spec = importlib.util.spec_from_file_location('resume_guard', SCRIPT)
guard = importlib.util.module_from_spec(spec)
spec.loader.exec_module(guard)


class ResumeGuardTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name) / 'project'
        self.root.mkdir()
        (self.root / 'page.html').write_text('<table><th>Order</th></table>')
        (self.root / 'requirements.md').write_text('Show the submitted time.')
        self.options = dict(key='list-field-audit', files=['page.html', 'requirements.md'],
                            method='Inspect the rendered field mapping in source, v1',
                            next_action='Add the missing time column in the allowed local page.')

    def prepare(self, **changes):
        return guard.operate(self.root, 'prepare', **(self.options | changes))

    def finish(self, outcome='observed', exit_code=0, **changes):
        options = dict(key=self.options['key'], outcome=outcome, exit_code=exit_code,
                       summary='Source inspection found no time column. Not browser-verified.',
                       next_action=self.options['next_action'])
        return guard.operate(self.root, 'finish', **(options | changes))

    def test_receipt_survives_fresh_process_and_prevents_seven_repeat_checks(self):
        before = (self.root / 'page.html').read_bytes()
        self.assertEqual(self.prepare()['action'], 'run_check')
        self.finish()
        for _ in range(7):
            result = subprocess.run([sys.executable, str(SCRIPT), '--root', str(self.root),
                                    'prepare', '--key', self.options['key'], '--files',
                                    *self.options['files'], '--method', self.options['method'],
                                    '--next-action', self.options['next_action']],
                                    capture_output=True, text=True, check=True)
            receipt = json.loads(result.stdout)
            self.assertEqual(receipt['action'], 'reuse')
            self.assertEqual(receipt['receipt']['next_action'], self.options['next_action'])
            self.assertIn('Not browser-verified', receipt['receipt']['summary'])
        self.assertEqual(before, (self.root / 'page.html').read_bytes())

    def test_source_change_rechecks_instead_of_reusing(self):
        self.prepare(); self.finish()
        (self.root / 'page.html').write_text('<table><th>Submitted time</th></table>')
        self.assertEqual(self.prepare()['action'], 'run_check')

    def test_requirement_or_method_change_invalidates_receipt(self):
        self.prepare(); self.finish()
        (self.root / 'requirements.md').write_text('Only paid orders show a time.')
        self.assertEqual(self.prepare()['action'], 'run_check')
        self.finish()
        self.assertEqual(self.prepare(method='Different source-check method, v2')['action'], 'run_check')

    def test_two_failed_attempts_stop_and_source_change_reopens(self):
        self.prepare(); self.finish(outcome='failed', exit_code=2)
        self.assertEqual(self.prepare()['attempt'], 2)
        self.finish(outcome='failed', exit_code=2)
        self.assertEqual(self.prepare()['action'], 'stop_no_progress')
        (self.root / 'page.html').write_text('Changed source')
        self.assertEqual(self.prepare()['attempt'], 1)

    def test_interrupted_before_receipt_does_not_retry_forever(self):
        self.prepare()
        self.assertEqual(self.prepare()['attempt'], 2)
        self.assertEqual(self.prepare()['action'], 'stop_no_progress')

    def test_pending_handle_waits_even_if_sources_change(self):
        self.prepare()
        guard.operate(self.root, 'pending', key=self.options['key'], handle='exec-cell-7')
        (self.root / 'page.html').write_text('Changed while running')
        result = self.prepare()
        self.assertEqual(result['action'], 'wait_existing')
        self.assertEqual(result['handle'], 'exec-cell-7')
        self.assertEqual(self.finish()['receipt']['state'], 'stale')
        self.assertEqual(self.prepare()['action'], 'run_check')

    def test_missing_pending_target_can_be_closed_without_false_reuse(self):
        self.prepare()
        guard.operate(self.root, 'pending', key=self.options['key'], handle='old-session-handle')
        (self.root / 'page.html').unlink()
        result = self.finish(outcome='unknown', exit_code=None)
        self.assertEqual(result['receipt']['state'], 'stale')
        with self.assertRaises(ValueError): self.prepare()

    def test_no_observed_receipt_without_terminal_code_and_no_unprepared_finish(self):
        with self.assertRaises(ValueError): self.finish()
        self.prepare()
        with self.assertRaises(ValueError): self.finish(exit_code=None)
        # grep/rg exit 1 can be a valid observed absence; it is not product approval.
        self.assertEqual(self.finish(exit_code=1)['receipt']['state'], 'observed')

    def test_root_escape_and_foreign_store_are_refused(self):
        outside = self.root.parent / 'outside.txt'; outside.write_text('outside')
        (self.root / 'link.txt').symlink_to(outside)
        for name in ['../outside.txt', str(outside), 'link.txt']:
            with self.assertRaises(ValueError): self.prepare(files=[name])
        self.prepare()
        path = self.root / '.product-runtime/resume-checks.json'
        original = path.read_text(); data = json.loads(original); data['root'] = str(self.root.parent)
        path.write_text(json.dumps(data))
        with self.assertRaises(ValueError): self.prepare()
        self.assertNotEqual(path.read_text(), original)

    def test_status_is_read_only_and_receipts_are_bounded(self):
        self.assertEqual(guard.operate(self.root, 'status')['checks'], {})
        self.assertFalse((self.root / '.product-runtime').exists())
        self.prepare()
        with self.assertRaises(ValueError): self.finish(summary='x' * 1601)
        self.finish()
        path = self.root / '.product-runtime/resume-checks.json'; before = path.read_bytes()
        result = guard.operate(self.root, 'status', key=self.options['key'])
        self.assertEqual(result['receipt']['state'], 'observed')
        self.assertEqual(path.read_bytes(), before)
        self.assertLess(len(before), 4096)


if __name__ == '__main__':
    unittest.main()
