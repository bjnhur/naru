"""Optional static search without changes to the Markdown metadata contract."""

import hashlib
import unicodedata
from html.parser import HTMLParser
from importlib.resources import files

from markupsafe import Markup

from . import config as engine_config
from .routes import archive_path, claim_output, content_path
from .templates import render_template


class SearchText(HTMLParser):
    """Keep inline text together and separate block elements and line breaks."""

    blocks = {
        "p", "div", "section", "article", "li", "ul", "ol", "pre", "blockquote",
        "h1", "h2", "h3", "h4", "h5", "h6", "br", "tr", "td", "th",
    }

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.parts = []
        self.hidden_depth = 0

    def handle_starttag(self, tag, attrs):
        if tag in {"script", "style"}:
            self.hidden_depth += 1
        if tag in self.blocks:
            self.parts.append("\n")

    def handle_endtag(self, tag):
        if tag in {"script", "style"}:
            self.hidden_depth = max(0, self.hidden_depth - 1)
        if tag in self.blocks:
            self.parts.append("\n")

    def handle_data(self, data):
        if not self.hidden_depth:
            self.parts.append(data)


def search_entries(items):
    entries = []
    for item in items:
        parser = SearchText()
        parser.feed(item["html_content"])
        entries.append({
            "title": unicodedata.normalize("NFC", item["title"]),
            "text": unicodedata.normalize("NFC", "".join(parser.parts).strip()),
            "url": content_path(item),
        })
    return entries


def build_search(items, head_html, nav_html, footer_html):
    output = engine_config.OUT_DIR / "search" / "index.html"
    claim_output(output, "search page")
    resources = {}
    for name in ("search.js", "search.css"):
        data = files("naru").joinpath("defaults", name).read_bytes()
        destination = engine_config.OUT_DIR / "assets" / f"naru-{name}"
        claim_output(destination, f"search resource {name}")
        destination.write_bytes(data)
        version = hashlib.sha256(data).hexdigest()[:12]
        resources[name] = f"{engine_config.BASE_URL}/assets/naru-{name}?v={version}"
    rendered = render_template(
        "template_search.html",
        HEAD_HTML=Markup(head_html),
        NAV_HTML=Markup(nav_html),
        FOOTER_HTML=Markup(footer_html),
        entries=search_entries(items),
        search_script=resources["search.js"],
        search_style=resources["search.css"],
    )
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(rendered, encoding="utf-8")
    return archive_path("search")
