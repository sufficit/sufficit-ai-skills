import json
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
with patch.object(sys, "path", [str(ROOT / "scripts"), *sys.path]):
    import import_catalog


class CatalogImportTests(unittest.TestCase):
    def test_reviewed_google_packages_keep_their_own_namespace(self):
        catalog = import_catalog.read_catalog(ROOT / "catalog/upstream-v2.json")
        sources = {item["id"]: item for item in catalog["sources"]}
        manifest = json.loads((ROOT / "catalog/import-manifest.json").read_text())
        records = {item["id"]: item for item in manifest["skills"]}
        self.assertEqual("googlechrome", records["modern-web-guidance"]["sourceId"])
        for skill in catalog["skills"]:
            if skill["sourceId"] in {"google", "googlechrome"}:
                with self.subTest(skill=skill["id"]):
                    dest = import_catalog.destination_path(skill, sources[skill["sourceId"]])
                    self.assertEqual(ROOT / records[skill["id"]]["path"], dest)

    def test_full_feed_limit_is_independent_of_the_legacy_feed(self):
        with TemporaryDirectory() as directory:
            path = Path(directory) / "catalog.json"
            catalog = {"schemaVersion": 2, "skills": [{"id": str(n)} for n in range(4096)]}
            path.write_text(json.dumps(catalog))
            self.assertEqual(catalog, import_catalog.read_catalog(path))
            catalog["skills"].append({"id": "extra"})
            path.write_text(json.dumps(catalog))
            with self.assertRaises(ValueError):
                import_catalog.read_catalog(path)
