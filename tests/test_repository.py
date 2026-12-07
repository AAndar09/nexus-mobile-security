"""Unit tests for the offline repository checker, not deployed services."""

import tempfile
import unittest
from pathlib import Path

from scripts.check_repository import REQUIRED, check, local_links


class RepositoryTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        for name in REQUIRED:
            path = self.root / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text("{}\n" if path.suffix == ".json" else "# Fixture\n", encoding="utf-8")

    def test_valid_fixture(self):
        self.assertEqual(check(self.root), [])

    def test_missing_file(self):
        (self.root / "LICENSE").unlink()
        self.assertIn("Missing required file: LICENSE", check(self.root))

    def test_broken_link(self):
        (self.root / "README.md").write_text("[Missing](nope.md)\n", encoding="utf-8")
        self.assertTrue(any("broken or out-of-tree link" in x for x in check(self.root)))

    def test_valid_relative_link(self):
        (self.root / "README.md").write_text("[Doc](docs/architecture.md)\n", encoding="utf-8")
        self.assertEqual(check(self.root), [])

    def test_outside_root_link(self):
        (self.root / "README.md").write_text("[Outside](../)\n", encoding="utf-8")
        self.assertTrue(any("out-of-tree" in x for x in check(self.root)))

    def test_invalid_json(self):
        (self.root / "examples/inventory.example.json").write_text("{\n", encoding="utf-8")
        self.assertTrue(any("invalid JSON" in x for x in check(self.root)))

    def test_file_hygiene(self):
        (self.root / "README.md").write_text("# Trailing  ", encoding="utf-8")
        self.assertTrue(any("missing final newline" in x for x in check(self.root)))
        self.assertTrue(any("trailing whitespace" in x for x in check(self.root)))

    def test_skip_external_and_fenced_code(self):
        text = "[external](https://example.org)\n```md\n[x](missing.md)\n```\n[local](docs/a.md)\n"
        self.assertEqual(list(local_links(text)), ["docs/a.md"])


if __name__ == "__main__":
    unittest.main()
