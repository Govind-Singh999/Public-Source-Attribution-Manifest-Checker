import unittest
import json
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
from main import analyze


class UtilityTests(unittest.TestCase):
    def test_case_01(self):
        self.assertEqual(analyze({'sources': [{'id': 'a', 'repository': 'example/tool', 'revision': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'usage': 'reference', 'notice': None}, {'id': 'b', 'repository': 'example/other', 'revision': None, 'usage': 'copied', 'notice': None}]}), {'sources': 2, 'complete_metadata': 1, 'findings': [{'id': 'b', 'missing': ['pinned_revision', 'notice']}], 'redistribution_cleared': False})
    def test_case_02(self):
        self.assertEqual(analyze({'sources': []}), {'sources': 0, 'complete_metadata': 0, 'findings': [], 'redistribution_cleared': False})
    def test_case_03(self):
        self.assertEqual(analyze({'sources': [{'id': 'a', 'repository': 'example/tool', 'revision': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'usage': 'copied', 'notice': 'synthetic notice'}]}), {'sources': 1, 'complete_metadata': 1, 'findings': [], 'redistribution_cleared': False})
    def test_case_04(self):
        self.assertEqual(analyze({'sources': [{'id': 'a', 'repository': 'example/tool', 'revision': 'main', 'usage': 'reference', 'notice': None}]}), {'sources': 1, 'complete_metadata': 0, 'findings': [{'id': 'a', 'missing': ['pinned_revision']}], 'redistribution_cleared': False})
    def test_case_05(self):
        self.assertEqual(analyze({'sources': [{'id': 'a', 'repository': 'example/tool', 'revision': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'usage': 'dependency', 'notice': ' '}]}), {'sources': 1, 'complete_metadata': 0, 'findings': [{'id': 'a', 'missing': ['notice']}], 'redistribution_cleared': False})
    def test_case_06(self):
        with self.assertRaises(ValueError):
            analyze({'sources': [{'id': 'a', 'repository': 'example/..', 'revision': None, 'usage': 'reference', 'notice': None}]})
    def test_case_07(self):
        with self.assertRaises(ValueError):
            analyze({'sources': [{'id': 'a', 'repository': 'example/tool', 'revision': None, 'usage': 'other', 'notice': None}]})
    def test_case_08(self):
        with self.assertRaises(ValueError):
            analyze({})
    def test_cli_demo(self):
        root = Path(__file__).resolve().parents[1]
        p = subprocess.run([sys.executable, '-B', str(root/'main.py'), str(root/'examples/input.json')], capture_output=True, text=True, timeout=10)
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertEqual(json.loads(p.stdout), json.loads((root/'examples/output.json').read_text(encoding='utf-8')))

    def test_cli_bad_json(self):
        with TemporaryDirectory() as tmp:
            f = Path(tmp)/'bad.json'; f.write_text('{')
            p = subprocess.run([sys.executable, '-B', str(Path(__file__).resolve().parents[1]/'main.py'), str(f)], capture_output=True, text=True, timeout=10)
            self.assertEqual(p.returncode, 2)

if __name__ == '__main__':
    unittest.main()
