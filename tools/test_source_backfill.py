"""Keep the numbered guide set and source identities stable in large modules."""
import importlib.util
from pathlib import Path
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / ".claude/skills/maxim-source-backfill/scripts/module_source_backfill.py"
spec = importlib.util.spec_from_file_location("module_source_backfill", SCRIPT)
backfill = importlib.util.module_from_spec(spec)
spec.loader.exec_module(backfill)


class NumberedGuides(unittest.TestCase):
    def test_only_numbered_files_directly_in_the_module(self):
        with tempfile.TemporaryDirectory() as tmp:
            module = Path(tmp)
            guides = ["01-A.md", "99-B.md", "100-C.md", "201-D.md"]
            for name in guides + ["AN-ARTICLE.md", "ON-EARTH.md", "1-E.md", "12a-F.md", "20-G.txt"]:
                (module / name).touch()
            nested = module / "15-directory.md"
            nested.mkdir()
            (nested / "17-nested.md").touch()
            self.assertEqual(backfill.numbered_guides(module), sorted(module / n for n in guides))

    def test_full_number_in_provenance_but_not_in_slug(self):
        with tempfile.TemporaryDirectory() as tmp:
            for num in ["01", "99", "100", "201"]:
                with self.subTest(num=num):
                    path = Path(tmp) / f"{num}-SHADOW-LENGTH.md"
                    path.write_text("# Shadow length\n\nBody.\n", encoding="utf-8")
                    current = backfill.ensure_frontmatter(path, "atlas", "Earth", False)
                    self.assertEqual(current["id"], "maxim:atlas:shadow-length")
                    source = f"atlas:{num}-shadow-length"
                    self.assertEqual(current["backsource_ids"], f"[proof-backfill:{source}]")
                    tracked = backfill.ensure_frontmatter(path, "atlas", "Earth", True)
                    self.assertEqual(tracked["id"], current["id"])
                    self.assertEqual(tracked["backsource_ids"],
                                     f"[proof-backfill:{source}, git-history:{source}]")
                    first = path.read_bytes()
                    backfill.ensure_frontmatter(path, "atlas", "Earth", True)
                    self.assertEqual(first, path.read_bytes())
                    self.assertTrue(first.endswith(b"\nBody.\n"))


if __name__ == "__main__":
    unittest.main()
