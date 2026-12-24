"""Verify actual MkDocs routes without moving authored files or numbered URLs."""
import importlib.util
from pathlib import Path
import tempfile
import unittest

from mkdocs.config import load_config
from mkdocs.structure.files import File, Files, get_files

ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('maxim_portable_routes',ROOT/'.mkdocs/portable_routes.py');routes=importlib.util.module_from_spec(spec);spec.loader.exec_module(routes)


class NavigationTests(unittest.TestCase):
    start = (
        '<head><title>Book</title></head>\n'
        '  <nav class="md-nav md-nav--primary md-nav--lifted">\n'
        '  <ul class="md-nav__list" data-md-scrollfix>\n'
    )
    end = (
        '  </ul>\n</nav>\n<div class="md-content" data-md-component="content">\n'
        '  <article class="md-content__inner md-typeset">\n'
        '<pre><code>\n      <li>sample</li>\n</code></pre>\n'
        '  <a href="#cite-ref-s">Source</a></article>'
    )

    def test_only_navigation_indentation_changes(self):
        links = (
            '          <li class="md-nav__item">\n'
            '    <a href="../a/" class="md-nav__link">\n'
            '      <span class="md-ellipsis">\n'
            '        A &amp; B\n'
            '      </span>\n  </a>\n    </li>\n'
        )
        expected = (
            '<li class="md-nav__item">\n<a href="../a/" class="md-nav__link">\n'
            '<span class="md-ellipsis">\n        A &amp; B\n</span>\n</a>\n</li>\n'
        )
        original = self.start + links + self.end
        result = routes.on_post_page(original, None, None)
        self.assertEqual(result, self.start + expected + self.end)
        self.assertEqual(result, routes.on_post_page(result, None, None))

    def test_unrecognized_markup_preserves_entire_page(self):
        for tag in ['pre', 'code', 'textarea', 'script', 'style', 'template', 'svg', 'em']:
            with self.subTest(tag=tag):
                extra = f'    <li>Before</li>\n<{tag}>\n  <span>Still indented</span>\n</{tag}>\n'
                page = self.start + extra + self.end
                self.assertEqual(routes.on_post_page(page, None, None), page)

    def test_requires_theme_boundaries_before_article(self):
        nav = self.start + '   <li>Menu</li>\n'
        for page in [
            nav, nav + '<article class="body">', nav + self.end.replace('md-content"', 'other"'),
            '<article class="body">' + nav + self.end, nav.replace('md-nav--primary', 'toc') + self.end,
            nav.replace('data-md-scrollfix', 'data-different') + self.end,
        ]:
            with self.subTest(page=page):
                self.assertEqual(routes.on_post_page(page, None, None), page)


class RouteTests(unittest.TestCase):
    def test_auxiliary_documents_use_flat_urls(self):
        files=Files([File(name,str(ROOT),str(ROOT/'site-unused'),True) for name in ['PUZZLE-HUNT.md','puzzle-hunt/01-GUIDE.md','context/waves/2026-11-05-search-self-service/VALIDATION.md','context/waves/2026-11-05-search-self-service/validation/receipt.json']])
        # Prime cached properties, as real MkDocs file collection may do.
        for file in files:_=file.dest_uri,file.url,file.abs_dest_path
        routes.on_files(files,None)
        self.assertEqual(files.get_file_from_path('PUZZLE-HUNT.md').url,'PUZZLE-HUNT.html')
        self.assertEqual(files.get_file_from_path('context/waves/2026-11-05-search-self-service/VALIDATION.md').dest_uri,'context/waves/2026-11-05-search-self-service/VALIDATION.html')
        self.assertEqual(files.get_file_from_path('puzzle-hunt/01-GUIDE.md').url,'puzzle-hunt/01-GUIDE/')

    def test_numbered_guide_urls_are_unchanged(self):
        files=Files([File('languages/01-RUST.md',str(ROOT),str(ROOT/'site-unused'),True)])
        guide=files.get_file_from_path('languages/01-RUST.md');original=guide.dest_uri,guide.url
        routes.on_files(files,None);self.assertEqual((guide.dest_uri,guide.url),original)

    def test_unexpected_collisions_still_fail(self):
        files=Files([File(name,str(ROOT),str(ROOT/'site-unused'),True) for name in ['OTHER.md','other/01-GUIDE.md']])
        with self.assertRaisesRegex(ValueError,'Case-colliding'):routes.on_files(files,None)

    def test_complete_current_file_map_is_portable(self):
        with tempfile.TemporaryDirectory(prefix='maxim-routes-') as directory:
            root=Path(directory).resolve();self.assertIn(Path(tempfile.gettempdir()).resolve(),root.parents)
            config=load_config(config_file=str(ROOT/'.mkdocs/mkdocs.yml'),site_dir=str(root/'not-built'))
            files=get_files(config);routes.on_files(files,config)
            self.assertGreater(len(files),4000)


if __name__=='__main__':unittest.main()
