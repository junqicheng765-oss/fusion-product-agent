"""Package integrity, reproducible imports, retained tools and read invalidation.

These are program checks, not evidence of model speed or visual quality.
"""
import csv
import hashlib
import importlib.util
import contextlib
import io
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
from zipfile import ZipFile

import design_core_consolidation as core
from local_refinement_adapter import refine, extensions

ROOT = Path(__file__).resolve().parents[1]
PACKAGE = ROOT / 'package'
BASE = ROOT / 'downloads/fusion-product-agent-v0.3.7-rc.2.zip'
PREFIX = 'fusion-product-agent/'


def module(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    value = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(value)
    return value


class ConsolidationTests(unittest.TestCase):
    def test_rc2_to_current_patches_and_idempotence(self):
        with ZipFile(BASE) as archive:
            for relative, record in core.inventory()['files'].items():
                old = archive.read(PREFIX + relative)
                current = (PACKAGE / relative).read_bytes()
                self.assertEqual(core.digest(old), record['baseline_sha256'])
                self.assertEqual(core.consolidate(old, relative), current)
                self.assertEqual(core.consolidate(current, relative), current)
                self.assertEqual(refine(current, relative), current)
                with self.assertRaisesRegex(ValueError, 'Unknown consolidation input'):
                    core.consolidate(old + b'upstream changed', relative)

    def test_additions_digest_enforced(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / 'metadata.json').write_text(json.dumps({'additions': {'skills/test/data': {
                'file': 'data', 'sha256': core.digest(b'expected')}}}))
            (root / 'data').write_bytes(b'tampered')
            with patch.object(core, 'ROOT', root):
                with self.assertRaisesRegex(ValueError, 'addition digest differs'):
                    core.additions()

    def test_patches_digest_enforced(self):
        with ZipFile(BASE) as archive, tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            relative, record = next(iter(core.inventory()['files'].items()))
            (root / 'metadata.json').write_text(json.dumps({'files': {relative: record}}))
            path = root / record['patch'];path.parent.mkdir(parents=True)
            path.write_bytes(b'tampered')
            with patch.object(core, 'ROOT', root):
                with self.assertRaisesRegex(ValueError, 'patch digest differs'):
                    core.consolidate(archive.read(PREFIX + relative), relative)

    def test_figma_model_and_unmodified_core_resources_preserved(self):
        modified = set(core.inventory()['files'])
        external = {r['destination']: r for r in core.inventory()['external_resources']['files']}
        with ZipFile(BASE) as archive:
            old = {name.removeprefix(PREFIX): archive.read(name) for name in archive.namelist() if not name.endswith('/')}
        protected = [p for p in old if p.startswith(('skills/fusion-figma-workflow/',
                      'skills/fusion-product-agent/knowledge/', 'skills/fusion-design-core/')) and p not in modified]
        self.assertGreater(len(protected), 400)
        for relative in protected:
            if relative in external:
                self.assertFalse((PACKAGE / relative).exists())
                self.assertEqual(external[relative]['sha256'], core.digest(old[relative]))
            else:
                self.assertEqual((PACKAGE / relative).read_bytes(), old[relative], relative)
        # Output refinements can evolve while the upstream source identities
        # and bytes of untouched execution resources remain pinned.
        previous = json.loads(old['figma-source.json'])
        current = json.loads((PACKAGE / 'figma-source.json').read_bytes())
        self.assertEqual(current['source'], previous['source'])
        self.assertEqual(current['repository'], previous['repository'])
        for record in previous['files']:
            actual = next(item for item in current['files']
                          if item['destination'] == record['destination'])
            for key in ('source', 'source_sha256', 'integration_sha256'):
                self.assertEqual(actual.get(key), record.get(key), key)
            self.assertEqual(actual['sha256'], core.digest(
                (PACKAGE / record['destination']).read_bytes()))
        for name in core.inventory()['removed_skills']:
            self.assertFalse((PACKAGE / 'skills' / name).exists())

    def test_import_entry_prunes_retired_skills_and_registers_support(self):
        import import_design_core as importer
        raw = b'pinned upstream resource'
        source = 'plugins/tc-product-agent/skills/design-thinking-os/assets/native.dat'
        relocated = 'plugins/tc-product-agent/skills/design-thinking-os/color-presets/radix/scales.json'
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            for name in core.inventory()['removed_skills']:
                stale = root / 'package/skills' / name
                stale.mkdir(parents=True);(stale / 'SKILL.md').write_text('stale')
            def upstream(command, **kwargs):
                if 'ls-tree' in command:
                    self.assertEqual(command[-1], 'plugins/tc-product-agent/skills/design-thinking-os/')
                    return source + '\n' + relocated + '\n'
                self.assertEqual(command[-1], importer.COMMIT + ':' + source)
                return raw
            with patch.object(importer, 'ROOT', root), \
                 patch.object(importer, 'bundled_resources', return_value=[]), \
                 patch.object(importer, 'extensions', return_value=[]), \
                 patch.object(importer.subprocess, 'check_output', side_effect=upstream), \
                 patch.object(sys, 'argv', ['import', '--source-repo', str(root)]), \
                 contextlib.redirect_stdout(io.StringIO()):
                importer.main()
            self.assertEqual((root / 'package/skills/fusion-design-core/assets/native.dat').read_bytes(), raw)
            self.assertFalse((root / 'package/skills/fusion-design-core/color-presets/radix/scales.json').exists())
            record = json.loads((root / 'package/design-source.json').read_text())
            self.assertEqual(len(record['files']), 1 + len(core.additions()))
            self.assertEqual(record['files'][0]['source_sha256'], core.digest(raw))
            for name in core.inventory()['removed_skills']:
                self.assertFalse((root / 'package/skills' / name).exists())
            for relative, data, _ in core.additions():
                self.assertEqual((root / 'package' / relative).read_bytes(), data)

    def test_retained_chart_matches_original_and_is_relocatable(self):
        relative = 'skills/fusion-design-core/data/charts.csv'
        with ZipFile(BASE) as archive:
            original = archive.read(PREFIX + 'skills/fusion-design-ui-ux-pro-max/data/charts.csv')
        self.assertEqual(original, (PACKAGE / relative).read_bytes())
        with tempfile.TemporaryDirectory(prefix='relocated charts ') as folder:
            skill = Path(folder) / 'elsewhere/core'
            for name in ('data/charts.csv', 'scripts/chart_reference.py'):
                path = skill / name;path.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(PACKAGE / 'skills/fusion-design-core' / name, path)
            result = subprocess.run([sys.executable, str(skill / 'scripts/chart_reference.py'),
                                    'search', 'trend', '--limit', '2'], cwd=folder,
                                    capture_output=True, text=True, check=True)
            rows = json.loads(result.stdout)['matches']
            self.assertGreater(len(rows), 0)
            self.assertLessEqual(len(rows), 2)
            with (skill / 'data/charts.csv').open() as stream:
                originals = list(csv.DictReader(stream))
            self.assertEqual(len(originals), 25)
            for row in rows:self.assertIn(row, originals)
            chart = module(skill / 'scripts/chart_reference.py', 'chart')
            self.assertEqual(chart.search('xyz_not_a_known_chart'), [])
            for limit in (0, 11):
                with self.assertRaises(ValueError):chart.search('trend', limit)

    def test_entries_fit_default_reader_and_hash_change_requires_body(self):
        reader = module(PACKAGE / 'skills/fusion-product-agent/scripts/read_context.py', 'reader_core')
        for name in ('fusion-product-agent', 'fusion-design-core'):
            result = reader.read_context(PACKAGE, 'skills/' + name + '/SKILL.md')
            self.assertEqual(result['status'], 'ok', name)
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder);source = root / 'rule.md'
            source.write_text('# Rule\nEffective requirement\n')
            first = reader.read_context(root, 'rule.md')
            same = reader.read_context(root, 'rule.md', if_sha256=first['sha256'])
            self.assertEqual(same['status'], 'unchanged')
            self.assertNotIn('content', same)
            # Lost context must request the body, not pass an old receipt.
            restored = reader.read_context(root, 'rule.md')
            self.assertEqual(restored['content'], first['content'])
            source.write_text('# Rule\nUpdated requirement\n')
            changed = reader.read_context(root, 'rule.md', if_sha256=first['sha256'])
            self.assertEqual(changed['status'], 'ok')
            self.assertIn('Updated requirement', changed['content'])


if __name__ == '__main__':
    unittest.main()
