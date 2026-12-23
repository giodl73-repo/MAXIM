"""Exercise MAXIM's citation setup through its MkDocs configuration."""
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import markdown
from mkdocs.config import load_config


class CitationIntegrationTests(unittest.TestCase):
    def test_one_bibliography_per_build_with_page_local_numbering(self):
        root = Path(__file__).resolve().parents[1]
        config = load_config(config_file=str(root / ".mkdocs" / "mkdocs.yml"))
        # Loading MAXIM's hook makes its vendored extension importable.
        import mdkit_citations

        def render(text):
            return markdown.markdown(
                text, extensions=config.markdown_extensions, extension_configs=config.mdx_configs
            )

        with patch.object(
            mdkit_citations, "load_bibliography", wraps=mdkit_citations.load_bibliography
        ) as load:
            config = config.plugins.on_config(config)
            first = render("One [@ongaro2014raft, §5] and two [@r70AndersonSigns, §3.8].")
            second = render("Only [@r70AndersonSigns, §3.8].")
            load.assert_called_once()
        self.assertIn("[2, §3.8]", first)
        self.assertIn("[1, §3.8]", second)
        self.assertNotIn("ongaro2014raft", second)
        self.assertNotIn("cite-call-2", second)
        self.assertIn("Catherine Anderson et al. <a", second)
        self.assertNotIn("et al..", second)

    def test_new_build_revalidates_the_bibliography(self):
        root = Path(__file__).resolve().parents[1]
        load_config(config_file=str(root / ".mkdocs" / "mkdocs.yml"))
        from mdkit_citations import CitationExtension

        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "references.json"
            record = {"id": "test", "title": "Original record"}
            source.write_text(json.dumps([record]), encoding="utf-8")
            extension = CitationExtension(bibliography=source, preload=True)
            source.write_text(json.dumps([record, record]), encoding="utf-8")
            self.assertIn("Original record", markdown.markdown("[@test]", extensions=[extension]))
            with self.assertRaisesRegex(ValueError, "duplicate bibliography ID"):
                CitationExtension(bibliography=source, preload=True)
            with self.assertRaisesRegex(ValueError, "duplicate bibliography ID"):
                markdown.markdown("[@test]", extensions=[CitationExtension(bibliography=source)])

    def test_authoring_guide_renders_bibliography_and_footnotes(self):
        root = Path(__file__).resolve().parents[1]
        config = load_config(config_file=str(root / ".mkdocs" / "mkdocs.yml"))
        config = config.plugins.on_config(config)
        guide = (root / "docs" / "citations.md").read_text(encoding="utf-8")
        html = markdown.markdown(
            guide,
            extensions=config.markdown_extensions,
            extension_configs=config.mdx_configs,
        )
        self.assertIn('href="#cite-ref-ongaro2014raft"', html)
        self.assertIn('id="cite-ref-ongaro2014raft"', html)
        self.assertIn('href="#cite-call-1"', html)
        self.assertIn('href="#fn:aside"', html)
        self.assertIn('href="#fnref:aside"', html)


if __name__ == "__main__":
    unittest.main()
