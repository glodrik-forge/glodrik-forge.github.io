# SPDX-FileCopyrightText: 2026 René Koch
# SPDX-License-Identifier: MIT
"""Render the static site into dist/ and check its local links."""

import shutil
import tomllib
from html import escape
from html.parser import HTMLParser
from pathlib import Path
from string import Template
from urllib.parse import urljoin, urlsplit

ROOT = Path(__file__).resolve().parent
CONTENT = ROOT / "content"
OUTPUT = ROOT / "dist"


class PageLinks(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.ids = set()
        self.urls = []
        self.feed(path.read_text(encoding="utf-8"))

    def handle_starttag(self, tag, attrs):
        for name, value in attrs:
            if name == "id":
                self.ids.add(value)
            if name in {"href", "src"} and value:
                self.urls.append(value)


def check_links():
    pages = {path: PageLinks(path) for path in OUTPUT.rglob("*.html")}
    errors = []
    for path, page in pages.items():
        relative = path.relative_to(OUTPUT).as_posix()
        for url in page.urls:
            target = urlsplit(urljoin(f"/{relative}", url))
            if target.netloc or target.scheme:
                continue
            destination = OUTPUT / target.path.lstrip("/")
            if destination.is_dir():
                destination /= "index.html"
            if not destination.is_file() or (
                target.fragment and destination in pages and target.fragment not in pages[destination].ids
            ):
                errors.append(f"{relative}: {url}")
    if errors:
        raise SystemExit("Broken local links:\n" + "\n".join(errors))
    print(f"Built and checked {len(pages)} pages in {OUTPUT.relative_to(ROOT)}/")


def build():
    settings = tomllib.loads((ROOT / "site.toml").read_text(encoding="utf-8"))
    repository = escape(settings["repository"], quote=True)
    layout = Template((ROOT / "site/layout.html").read_text(encoding="utf-8"))

    def content(path, **values):
        return Template((CONTENT / path).read_text(encoding="utf-8")).substitute(repository=repository, **values)

    def page(url, title, description, body):
        suffix = "index.html" if url.endswith("/") else ""
        destination = OUTPUT / (url.lstrip("/") + suffix)
        destination.parent.mkdir(parents=True, exist_ok=True)
        address = escape(f"https://{settings['domain']}{url}", quote=True)
        canonical = "" if url == "/404.html" else (
            f'<link rel="canonical" href="{address}">\n  <meta property="og:url" content="{address}">'
        )
        destination.write_text(layout.substitute(
            title=escape(f"{title} · Glodrik" if url != "/" else title),
            description=escape(description, quote=True),
            canonical=canonical,
            domain=escape(settings["domain"], quote=True),
            share_title=escape(title, quote=True),
            page_type="article" if url.startswith("/blog/") and url != "/blog/" else "website",
            blog_current=(' aria-current="page"' if url == "/blog/" else
                          ' aria-current="location"' if url.startswith("/blog/") else ""),
            body=body,
            repository=repository,
        ), encoding="utf-8")

    if OUTPUT.exists():
        shutil.rmtree(OUTPUT)
    shutil.copytree(ROOT / "site/assets", OUTPUT / "assets")
    shutil.copytree(ROOT / "LICENSES", OUTPUT / "licenses")
    page("/", "Glodrik · Ansible automation for your team",
         "A self-hosted, open-source Ansible platform for projects, inventories, templates, and jobs.", content("home.html"))
    page("/license/", "Site licenses", "Licenses for the Glodrik website, artwork, and font.", content("license.html"))
    page("/404.html", "Page not found", "This page could not be found.", content("404.html"))

    cards = []
    for post in sorted(settings["posts"], key=lambda post: post["date"], reverse=True):
        slug = post["slug"]
        url = f"/blog/{slug}/"
        title, summary = escape(post["title"]), escape(post["summary"])
        date = post["date"]
        time = f'<time datetime="{date.isoformat()}">{date.day} {date:%B %Y}</time>'
        cards.append(f'''<article class="post-card">
          {time}
          <h2><a href="{url}">{title}</a></h2>
          <p>{summary}</p>
        </article>''')
        page(url, post["title"], post["summary"], f'''<article class="wrap page">
          <a class="back-link" href="/blog/">All posts</a>
          <header class="page-heading post-heading">
            <p class="post-date">{time}</p>
            <h1>{title}</h1>
            <p class="lead">{summary}</p>
          </header>
          <div class="prose">{content(f"blog/{slug}.html")}</div>
        </article>''')
    page("/blog/", "Blog", "Project updates and notes from Glodrik development.", content("blog.html", post_list="\n".join(cards)))
    check_links()


if __name__ == "__main__":
    build()
