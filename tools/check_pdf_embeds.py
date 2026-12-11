"""Check local PDF.js iframe references in a built MkDocs site."""

from html.parser import HTMLParser
from pathlib import Path
import sys
from urllib.parse import parse_qs, unquote, urlsplit


class EmbeddedViewers(HTMLParser):
    def __init__(self):
        super().__init__()
        self.sources = []

    def handle_starttag(self, tag, attrs):
        if tag == "iframe":
            src = dict(attrs).get("src")
            if src:
                url = urlsplit(src)
                if not url.scheme and not url.netloc and Path(url.path).name == "viewer.html":
                    self.sources.append(url)


def local_file(site, parent, url_path):
    path = unquote(url_path)
    target = (site / path.lstrip("/") if path.startswith("/") else parent / path).resolve()
    if not target.is_relative_to(site) or not target.is_file():
        raise ValueError(f"找不到文件 {path}")
    return target


def check_site(site):
    if not (site / "index.html").is_file():
        sys.exit(f"找不到构建后的站点首页：{site}")

    count = 0
    errors = []
    for page in sorted(site.rglob("*.html")):
        parser = EmbeddedViewers()
        parser.feed(page.read_text(encoding="utf-8"))
        for source in parser.sources:
            count += 1
            try:
                viewer = local_file(site, page.parent, source.path)
                files = parse_qs(source.query).get("file", [])
                if len(files) != 1:
                    raise ValueError("PDF.js 查看器需要一个 file 参数")
                pdf = urlsplit(files[0])
                if pdf.scheme or pdf.netloc or not pdf.path.lower().endswith(".pdf"):
                    raise ValueError(f"file 参数须指向站内 PDF：{files[0]}")
                local_file(site, viewer.parent, pdf.path)
            except ValueError as error:
                errors.append(f"{page.relative_to(site)}: {error}")
    if errors:
        sys.exit("\n".join(errors))
    print(f"Checked {count} PDF.js embeds.")


if __name__ == "__main__":
    check_site(Path(sys.argv[1]).resolve())
