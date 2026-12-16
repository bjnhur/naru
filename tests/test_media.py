from __future__ import annotations

import io
import shutil
import subprocess
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

from naru.cli import main

PROJECT = Path(__file__).resolve().parents[1]
VIDEO = "https://youtu.be/abcdefghijk"


class MediaBuildTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        (self.root / "content/posts").mkdir(parents=True)
        (self.root / "naru.yml").write_text(
            "site_name: Media\nsite_origin: https://example.com\n",
            encoding="utf-8",
        )

    def post(self, body):
        (self.root / "content/posts/example.md").write_text(
            "---\ntitle: 영상\nnav_title: 영상\nslug: example\n"
            "description: 예제\npublished_date: 2020-01-01\n"
            "updated_date: 2020-01-01\ntags: []\n---\n" + body,
            encoding="utf-8",
        )

    def build(self):
        with redirect_stdout(io.StringIO()):
            main(["build", "--site-root", str(self.root), "--output", "_site",
                  "--base-url", "/team"])
        output = self.root / "_site"
        return output, (output / "posts/example/index.html").read_text(encoding="utf-8")

    def test_thumbnail_is_opt_in_and_click_to_play(self):
        self.post(f"[YouTube 썸네일: 영상 <>&]({VIDEO}?t=1m30s)")
        output, page = self.build()
        self.assertIn('data-youtube-src="https://www.youtube-nocookie.com/embed/'
                      'abcdefghijk?start=90"', page)
        self.assertIn('href="https://youtu.be/abcdefghijk?t=1m30s"', page)
        self.assertIn("hqdefault.jpg", page)
        self.assertNotIn("<iframe", page)
        self.assertIn('hidden=""', page)
        self.assertIn("/team/assets/naru-youtube.js?v=", page)
        self.assertTrue((output / "assets/naru-youtube.css").is_file())

    def test_existing_links_and_code_do_not_load_card_resources(self):
        self.post(f"[영상]({VIDEO})\n\n본문 [YouTube 썸네일: 영상]({VIDEO})\n\n"
                  f"```text\n[YouTube 썸네일: 영상]({VIDEO})\n```\n\n"
                  "[YouTube 썸네일: 잘못된 ID](https://youtu.be/short)")
        output, page = self.build()
        self.assertNotIn('class="youtube-card"', page)
        self.assertNotIn("naru-youtube.js", page)
        self.assertFalse((output / "assets/naru-youtube.js").exists())

    def test_legacy_embed_start_and_invalid_times(self):
        for query, expected in (("", ""), ("?t=90s", "?start=90"),
                                ("?start=12&t=90", "?start=12"),
                                ("?start=bad&t=1m30s", "?start=90"),
                                ("?t=-2", ""), ("?t=1.5", ""), ("?t=0", "")):
            with self.subTest(query=query):
                self.post(f"[YouTube 미리보기: 영상]({VIDEO}{query})")
                output, page = self.build()
                self.assertIn('src="https://www.youtube-nocookie.com/embed/'
                              f'abcdefghijk{expected}"', page)
                self.assertNotIn("naru-youtube.js", page)
                self.assertFalse((output / "assets/naru-youtube.js").exists())

    def test_old_custom_template_and_unused_assets_are_preserved(self):
        self.post(f"[YouTube 썸네일: 영상]({VIDEO})")
        templates = self.root / "templates"
        templates.mkdir()
        (templates / "template_post.html").write_text(
            "<main>{{ CONTENT_HTML }}</main>", encoding="utf-8",
        )
        _, page = self.build()
        self.assertIn("YouTube에서 열기", page)
        self.assertNotIn("<script", page)

    def test_collision_preserves_previous_output(self):
        self.post("기존 문서")
        output, before = self.build()
        assets = self.root / "assets"
        assets.mkdir()
        original = assets / "naru-youtube.js"
        original.write_text("user asset", encoding="utf-8")
        self.post(f"[YouTube 썸네일: 영상]({VIDEO})")
        with (redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()),
              self.assertRaises(SystemExit)):
            self.build()
        self.assertEqual(
            (output / "posts/example/index.html").read_text(encoding="utf-8"), before,
        )
        self.assertEqual(original.read_text(encoding="utf-8"), "user asset")

    def test_removed_card_cleans_only_owned_assets(self):
        self.post(f"[YouTube 썸네일: 영상]({VIDEO})")
        output, _ = self.build()
        self.assertTrue((output / "assets/naru-youtube.js").exists())
        assets = self.root / "assets"
        assets.mkdir()
        original = assets / "naru-youtube.js"
        original.write_text("new user file", encoding="utf-8")
        self.post("기존 문서")
        output, page = self.build()
        self.assertEqual(
            (output / "assets/naru-youtube.js").read_text(), "new user file",
        )
        self.assertFalse((output / "assets/naru-youtube.css").exists())
        self.assertNotIn("naru-youtube.js", page)

    def test_card_removed_without_source_assets(self):
        self.post(f"[YouTube 썸네일: 영상]({VIDEO})")
        self.build()
        self.post("기존 문서")
        output, _ = self.build()
        self.assertFalse((output / "assets/naru-youtube.js").exists())
        self.assertFalse((output / ".naru-youtube-assets.json").exists())

    def test_catalog_intro_loads_thumbnail_resources(self):
        self.post(f"[YouTube 썸네일: 소개 영상]({VIDEO})")
        source = self.root / "content/posts/example.md"
        source.write_text(source.read_text(encoding="utf-8").replace(
            "---\ntitle:", "---\nlayout: catalog\ntitle:", 1,
        ), encoding="utf-8")
        source.with_suffix(".sites.yml").write_text(
            "- id: example\n  name: Example\n  url: https://example.com/\n"
            "  description: 사이트 설명\n",
            encoding="utf-8",
        )
        with redirect_stdout(io.StringIO()):
            main(["build", "--site-root", str(self.root), "--output", "_site"])
        page = (self.root / "_site/example/index.html").read_text(encoding="utf-8")
        self.assertIn("youtube-card", page)
        self.assertIn("/assets/naru-youtube.js?v=", page)


@unittest.skipUnless(shutil.which("node"), "Node.js required for media script checks")
class MediaScriptTests(unittest.TestCase):
    def test_actual_copy_and_card_modules(self):
        result = subprocess.run([
            "node", str(PROJECT / "tests/media_scripts.mjs"),
            str(PROJECT / "examples/prompt-library/assets/copy-code.js"),
            str(PROJECT / "src/naru/defaults/youtube.js"),
        ], capture_output=True, text=True, encoding="utf-8")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
