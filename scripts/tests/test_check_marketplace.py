import json
import tempfile
import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from check_marketplace import check_marketplace


class MarketplaceMetadataTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.entry = {"name": "example", "source": "./plugins/example", "version": "1.0.0"}
        self.write_json(".claude-plugin/marketplace.json", {"name": "local-catalog", "plugins": [self.entry]})
        self.write_json("plugins/example/.claude-plugin/plugin.json", {"name": "example", "version": "1.0.0"})
        (self.root / "plugins/example/README.md").write_text("Synthetic documentation", encoding="utf-8")

    def write_json(self, path, value):
        target = self.root / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(json.dumps(value), encoding="utf-8")

    def errors(self):
        return check_marketplace(self.root)[1]

    def test_valid_local_catalog(self):
        self.assertEqual(check_marketplace(self.root), (1, []))

    def test_versions_and_names_must_match(self):
        self.write_json("plugins/example/.claude-plugin/plugin.json", {"name": "other", "version": "2.0.0"})
        self.assertTrue(any("manifest name" in error for error in self.errors()))
        self.assertTrue(any("manifest version" in error for error in self.errors()))

    def test_invalid_source_is_not_followed(self):
        self.entry["source"] = "../../outside"
        self.write_json(".claude-plugin/marketplace.json", {"name": "local-catalog", "plugins": [self.entry]})
        self.assertTrue(any("matching local" in error for error in self.errors()))

    def test_duplicate_and_orphan(self):
        self.write_json(".claude-plugin/marketplace.json", {"name": "local-catalog", "plugins": [self.entry, self.entry]})
        (self.root / "plugins/orphan").mkdir()
        self.assertTrue(any("duplicate" in error for error in self.errors()))
        self.assertTrue(any("not listed" in error for error in self.errors()))

    def test_missing_readme(self):
        (self.root / "plugins/example/README.md").unlink()
        self.assertTrue(any("README" in error for error in self.errors()))

    def test_malformed_manifest(self):
        (self.root / "plugins/example/.claude-plugin/plugin.json").write_text("{ invalid", encoding="utf-8")
        self.assertTrue(any("valid UTF-8 JSON" in error for error in self.errors()))

    def test_symlink_manifest_rejected(self):
        file = self.root / "plugins/example/.claude-plugin/plugin.json"
        file.unlink()
        (self.root / "outside.json").write_text('{"name":"example","version":"1.0.0"}',encoding="utf-8")
        try:
            file.symlink_to(self.root / "outside.json")
        except OSError:
            self.skipTest("symlink not available")
        self.assertTrue(any("missing regular file or symlink" in error for error in self.errors()))


if __name__ == "__main__":
    unittest.main()
