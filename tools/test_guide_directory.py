"""Check the generated guide directory against MkDocs' file inventory."""
from pathlib import Path
import re
import unittest

from mkdocs.config import load_config
from mkdocs.structure.files import get_files

from guide_routes import guide_module


class GuideDirectoryTests(unittest.TestCase):
    def test_cards_navigation_resolves_to_published_guide_modules(self):
        root = Path(__file__).resolve().parents[1]
        config = load_config(config_file=str(root / ".mkdocs" / "mkdocs.yml"))
        files = config.plugins.on_files(get_files(config), config=config)
        cards = next(item["Cards"] for item in config.nav if "Cards" in item)
        self.assertEqual(len(cards), 53)
        for card in cards:
            path = next(iter(card.values()))
            with self.subTest(path=path):
                page = files.get_file_from_path(path)
                self.assertIsNotNone(page)
                links = re.findall(r"\]\(\.\./(guides/[^)]+\.md)\)", page.content_string)
                self.assertTrue(links)
                for link in links:
                    self.assertIsNotNone(files.get_file_from_path(link), link)
        taxonomist = files.get_file_from_path("cards/2C.md").content_string
        self.assertIn("../guides/periodic-table.md", taxonomist)
        self.assertNotIn("../guides/culinary-history.md", taxonomist)

    def test_every_published_guide_has_one_directory_link(self):
        root = Path(__file__).resolve().parents[1]
        config = load_config(config_file=str(root / ".mkdocs" / "mkdocs.yml"))
        files = get_files(config)
        expected = {
            file.src_uri
            for file in files
            if file.inclusion.is_included()
            and file.is_documentation_page()
            and guide_module(file.src_uri) is not None
        }
        self.assertGreater(len(expected), 2000)

        files = config.plugins.on_files(files, config=config)
        index = files.get_file_from_path("guides/index.md")
        pages = re.findall(r"\]\(([^/()]+\.md)\)", index.content_string)
        self.assertGreater(len(pages), 200)
        self.assertEqual(len(pages), len(set(pages)))
        linked = []
        for page in pages:
            module = files.get_file_from_path(f"guides/{page}")
            module_links = re.findall(r"\]\(\.\./([^)]+\.md)\)", module.content_string)
            prefixes = [Path(link).stem.split("-", 1)[0] for link in module_links]
            numbers = [int(prefix) for prefix in prefixes if prefix.isdecimal()]
            self.assertEqual(numbers, sorted(numbers), page)
            linked.extend(module_links)
        self.assertEqual(len(linked), len(set(linked)))
        missing = expected - set(linked)
        unexpected = set(linked) - expected
        self.assertFalse(missing, f"{len(missing)} missing links, including {sorted(missing)[:5]}")
        self.assertFalse(unexpected, f"{len(unexpected)} unexpected links, including {sorted(unexpected)[:5]}")


if __name__ == "__main__":
    unittest.main()
