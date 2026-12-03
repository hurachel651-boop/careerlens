import copy
import importlib.util
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]

def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

checker = load('checker', ROOT / 'skills/careerlens/scripts/check_report.py')

class CoreTests(unittest.TestCase):
    def setUp(self):
        self.report = json.loads((ROOT / 'examples/supply-chain/report.json').read_text())

    def test_example_semantics(self):
        self.assertEqual(checker.check(self.report), [])

    def test_missing_reference_rejected(self):
        self.report['sections'][0]['claims'][0]['source_ids'] = ['missing']
        self.assertIn('dangling source reference', checker.check(self.report))

    def test_duplicate_source_rejected(self):
        self.report['sources'].append(copy.deepcopy(self.report['sources'][0]))
        self.assertTrue(checker.check(self.report))

    def test_unattributed_fact_rejected(self):
        self.report['sections'][0]['claims'][0]['source_ids'] = []
        self.assertIn('factual claim requires a source', checker.check(self.report))

    def test_invalid_date_and_mode_rejected(self):
        self.report['mode'] = 'career-fit'
        self.report['sources'][0]['accessed_at'] = '2026-02-30'
        self.assertEqual(len(checker.check(self.report)), 2)

    def test_bad_shape_does_not_crash(self):
        for data in [None, [], {'sources': {}}, {'sources': [], 'sections': [None]}]:
            self.assertTrue(checker.check(data))

    def test_resource_links_resolve(self):
        paths = list((ROOT / 'skills/careerlens').rglob('*.md')) + list((ROOT / 'examples').rglob('*.md'))
        for path in paths:
            for link in re.findall(r'\]\(([^)]+)\)', path.read_text()):
                if '://' not in link and not link.startswith('#'):
                    self.assertTrue((path.parent / link.split('#')[0]).exists(), (path, link))

    def test_install_preview_apply_and_conflict(self):
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory) / 'skill'
            cmd = [sys.executable, str(ROOT / 'scripts/install.py'), '--target', str(target)]
            subprocess.run(cmd, check=True, capture_output=True)
            self.assertFalse(target.exists())
            subprocess.run(cmd + ['--apply'], check=True, capture_output=True)
            original = (target / 'SKILL.md').read_bytes()
            self.assertEqual(original, (ROOT / 'skills/careerlens/SKILL.md').read_bytes())
            result = subprocess.run(cmd + ['--apply'], capture_output=True)
            self.assertNotEqual(result.returncode, 0)
            self.assertEqual(original, (target / 'SKILL.md').read_bytes())

    def test_install_rejects_dangling_symlink(self):
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory) / 'skill'
            target.symlink_to(Path(directory) / 'missing')
            result = subprocess.run([sys.executable, str(ROOT / 'scripts/install.py'), '--target', str(target), '--apply'], capture_output=True)
            self.assertNotEqual(result.returncode, 0)
            self.assertTrue(target.is_symlink())

if __name__ == '__main__':
    unittest.main()
