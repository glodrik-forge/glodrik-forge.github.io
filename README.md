# :globe_with_meridians: Glodrik website

Source for [glodrik.com](https://glodrik.com), the website for the [Glodrik Ansible automation platform](https://github.com/glodrik-forge/glodrik).

## :computer: Preview locally

Use Python 3.11 or later. Run these commands from this repository's root.

```sh
python3 build.py
python3 -m http.server 8080 --bind 127.0.0.1 --directory dist
```

Open <http://127.0.0.1:8080/>. After editing, rerun `python3 build.py` in another terminal and refresh the browser.
The build uses Python's standard library and checks local links, anchors, and asset paths.

## :pencil2: Edit the site

| What | Where |
| --- | --- |
| Homepage, blog and license pages | [`content/`](content/) |
| Site header and footer | [`site/layout.html`](site/layout.html) |
| Styles and images | [`site/assets/`](site/assets/) |
| Blog post metadata and article bodies | [`site.toml`](site.toml) and [`content/blog/`](content/blog/) |

To add a blog post, add a `[[posts]]` entry in `site.toml` and an article body in `content/blog/<slug>.html`.
The build creates the post page and adds it to the blog index. If you replace a homepage screenshot in
`site/assets/screenshots/`, update its dimensions in `content/home.html` if they change. Use fictional demo data
in screenshots.

Links to the site show `site/assets/social-preview.png` (1280 × 640 px) with the page's title and description.

Submit changes to the source files. The [Website workflow](.github/workflows/pages.yml) builds them and checks
links on pull requests. Report site issues through the [issue chooser](https://github.com/glodrik-forge/glodrik-forge.github.io/issues/new/choose).

## :robot: AI attribution

[AIA Primarily AI, New content, Human-initiated, Reviewed, Claude Opus 5.5, GPT-6.2 Sol v1.0](https://aiattribution.github.io/)

This website is written with AI. Human authors decide what is built, and review and approve every change.

## :page_facing_up: License

Copyright © 2026 René Koch.

- Website copy, blog posts, the forge illustration, and screenshots are [CC BY 4.0](LICENSES/CC-BY-4.0.txt). Attribute reuses
  to René Koch and link to the original page.
- Website code and markup are under the [MIT License](LICENSES/MIT.txt).
- All rights reserved for the Glodrik logos, wordmark, and favicon derivatives, including where they appear in screenshots.
- The bundled Inter font is under the [SIL Open Font License 1.1](LICENSES/OFL-1.1.txt).
