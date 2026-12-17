from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from scripts.validate import validate_line_limit


class SkillLineLimitTests(unittest.TestCase):
    def setUp(self):
        workspace = TemporaryDirectory()
        self.addCleanup(workspace.cleanup)
        self.root = Path(workspace.name)
        self.skill = {"sourceId": "sufficit-genius", "author": "Sufficit"}

    def test_exact_limit_including_blank_lines_and_crlf(self):
        (self.root / "SKILL.md").write_bytes(b"line\r\n\r\n" * 200)
        validate_line_limit(self.root, self.skill)

    def test_unterminated_last_line_counts_in_nested_resources(self):
        subdir = self.root / "references" / "api"
        subdir.mkdir(parents=True)
        for name in ("schema.md", "example.py", "data.json", "LICENSE"):
            with self.subTest(name=name):
                path = subdir / name
                path.write_bytes(b"\n" * 400 + b"last line")
                with self.assertRaisesRegex(AssertionError, rf"{name}: 401 lines \(limit 400\)"):
                    validate_line_limit(self.root, self.skill)
                path.unlink()

    def test_coauthored_adaptations_and_verbatim_imports(self):
        (self.root / "guide.md").write_bytes(b"line\n" * 401)
        validate_line_limit(self.root, {"sourceId": "external", "author": "Upstream"})
        with self.assertRaisesRegex(AssertionError, "guide.md"):
            validate_line_limit(self.root, {"sourceId": "external", "author": "Upstream / Sufficit"})
