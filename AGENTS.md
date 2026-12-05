# AGENTS.md: the website

Rules for anyone, human or agent, changing glodrik.com. Where things are is in [`README.md`](README.md).

- Edit the sources (`content/`, `site/`, `site.toml`), never `dist/`: `build.py` creates it.
- `build.py` uses Python's standard library only. Keep it that way: the workflow runs it without an install step.
- Texts are for people deciding whether to try Glodrik: plain, short, no claims the software doesn't back up.
- Screenshots show made-up demo data, never real host names, addresses or accounts. No purple, violet or lilac.
- Copy is CC BY 4.0, code MIT, the logos all rights reserved (`REUSE.toml`). New files get their license there or in
  their own lines; `reuse lint` checks it.
- Check: `python3 build.py` (it fails on broken links, anchors and assets) and look at the changed pages in a
  browser (`python3 -m http.server 8080 --bind 127.0.0.1 --directory dist`), on a narrow window too.
