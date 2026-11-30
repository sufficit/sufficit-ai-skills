"""The sufficit-wiki search script validates its arguments without network access."""
from pathlib import Path
import shutil
import subprocess
import unittest

ROOT = Path(__file__).resolve().parents[1]
PACKAGE = ROOT / 'skills/sufficit/sufficit-wiki'
SCRIPT = PACKAGE / 'scripts/search.mjs'


@unittest.skipUnless(shutil.which('node'), 'Node.js is not installed')
class SearchScriptTests(unittest.TestCase):
    def run_script(self, *args):
        return subprocess.run(['node', str(SCRIPT), *args], capture_output=True, text=True, timeout=30,
                              env={'PATH': shutil.os.environ['PATH'], 'SUFFICIT_WIKI_URL': 'http://127.0.0.1:9'})

    def test_missing_terms_print_usage(self):
        result = self.run_script()
        self.assertEqual(result.returncode, 2)
        self.assertIn('usage:', result.stderr)

    def test_invalid_limit_prints_usage(self):
        result = self.run_script('fila', '--limit', '0')
        self.assertEqual(result.returncode, 2)


class DocumentTests(unittest.TestCase):
    def test_skill_documents_the_bundled_script_and_fallbacks(self):
        text = (PACKAGE / 'SKILL.md').read_text(encoding='utf-8')
        self.assertIn('node scripts/search.mjs', text)
        self.assertIn('/pagefind/pagefind.js', text)
        self.assertIn('site:wiki.sufficit.com.br', text)


if __name__ == '__main__':
    unittest.main()
