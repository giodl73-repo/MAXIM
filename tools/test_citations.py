"""Exercise MAXIM's citation setup through its MkDocs configuration."""
from pathlib import Path
import unittest

import markdown
from mkdocs.config import load_config


class CitationIntegrationTests(unittest.TestCase):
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
