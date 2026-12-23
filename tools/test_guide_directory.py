"""Check the generated guide directory against MkDocs' file inventory."""
from pathlib import Path
import re
import sys
import unittest

from mkdocs.config import load_config
from mkdocs.structure.files import get_files

from guide_routes import guide_module


class GuideDirectoryTests(unittest.TestCase):
    def test_explicit_wave_topics_keep_titles_and_do_not_relabel_existing_guides(self):
        root = Path(__file__).resolve().parents[1]
        sys.path.insert(0, str(root / ".mkdocs"))
        try:
            from guide_directory import module_topics
        finally:
            sys.path.pop(0)
        new = "astronomy/FROM-THE-SUNS-RIM-TO-ITS-CENTER.md"
        old = "astronomy/01-EARTH-MOTIONS.md"
        topic = "A ship under the stars"
        title = "From the Sun’s rim to its center"
        groups = module_topics([old, new], {}, {new: topic}, {new: title}, [topic])
        self.assertEqual(groups[topic], [f"- [{title}](../{new})"])
        self.assertEqual(groups["Other articles"], [f"- [01 · Earth motions](../{old})"])
        with self.assertRaisesRegex(ValueError, "Unknown topic"):
            module_topics([new], {}, {new: topic}, {new: title})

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
        index = files.get_file_from_path("guides/modules.md")
        pages = re.findall(r"\]\(([^/()]+\.md)\)", index.content_string)
        self.assertGreater(len(pages), 200)
        self.assertEqual(len(pages), len(set(pages)))
        linked = []
        for page in pages:
            module = files.get_file_from_path(f"guides/{page}")
            module_links = re.findall(r"\]\(\.\./([^)]+\.md)\)", module.content_string)
            linked.extend(link for link in module_links if guide_module(link) is not None)
        self.assertEqual(len(linked), len(set(linked)))
        missing = expected - set(linked)
        unexpected = set(linked) - expected
        self.assertFalse(missing, f"{len(missing)} missing links, including {sorted(missing)[:5]}")
        self.assertFalse(unexpected, f"{len(unexpected)} unexpected links, including {sorted(unexpected)[:5]}")

    def test_areas_reach_every_module_through_a_primary_subject(self):
        root = Path(__file__).resolve().parents[1]
        config = load_config(config_file=str(root / ".mkdocs" / "mkdocs.yml"))
        files = config.plugins.on_files(get_files(config), config=config)
        index = files.get_file_from_path("guides/index.md").content_string
        self.assertIn("](modules.md)", index)
        areas = re.findall(r"\]\((areas/[^)]+\.md)\)", index)
        self.assertEqual(len(set(areas)), 13)
        subjects = []
        for area in areas:
            page = files.get_file_from_path(f"guides/{area}").content_string
            cards = re.findall(r"\]\(\.\./\.\./(cards/[^)]+\.md)\)", page)
            self.assertEqual(len(cards), 4)
            subjects.extend(cards)
        self.assertEqual(len(set(subjects)), 52)
        modules = []
        for subject in [*subjects, "cards/0.md"]:
            page = files.get_file_from_path(subject).content_string
            modules.extend(re.findall(r"\]\(\.\./(guides/[^/)]+\.md)\)", page))
        listing = files.get_file_from_path("guides/modules.md").content_string
        expected = {
            f"guides/{page}" for page in re.findall(r"\]\(([^/()]+\.md)\)", listing)
            if page != "index.md"
        }
        self.assertEqual(len(modules), len(set(modules)))
        self.assertEqual(set(modules), expected)
        religion = files.get_file_from_path("guides/religious-studies.md").content_string
        judaism = religion.split("## Judaism\n", 1)[1].split("\n## ", 1)[0]
        self.assertIn("THE-MISHNAH-AND-ITS-ORGANIZATION.md", judaism)


if __name__ == "__main__":
    unittest.main()
