# Glodrik website

The public site for [Glodrik](https://github.com/glodrik-forge/glodrik), hosted on GitHub Pages at
[glodrik.com](https://glodrik.com).

## Local preview

Requires Python 3.11 or later. The build uses the standard library and checks local links, anchors, and HTML asset paths.

```sh
python3 build.py
python3 -m http.server 8080 --bind 127.0.0.1 --directory dist
```

Open <http://127.0.0.1:8080/>. Edit page copy in `content/`, the shared header and footer in `site/layout.html`, and styles
in `site/assets/site.css`. The output in `dist/` is generated.

To add a blog post, add a `[[posts]]` entry in `site.toml` and an article body in `content/blog/<slug>.html`.
The build creates the post page and adds it to the blog index in reverse date order. The documentation landing
page lives in `content/docs.html` until the full docs are ready.

The homepage’s WebP screenshots live in `site/assets/screenshots/`. They show the Glodrik dev UI using the
fictional Acme showcase organization. To refresh them, use dark mode and leave the sidebar open on Overview.
Capture the Demo Deployment survey on its own, without the app shell. Fold the sidebar for the Git project’s
Content tab, the successful job’s Output tab, and the inventory’s Hosts tab. Keep the existing filenames and
update the image dimensions in `content/home.html` if they change.

## Publishing

The [Website workflow](.github/workflows/pages.yml) builds and checks pull requests. After Pages setup, pushes to
`main` deploy the generated site through the `github-pages` environment. To redeploy, run the workflow on `main`.

For a public launch, make sure anonymous visitors can reach both the Pages site and the Glodrik application
repository. The website links to the latter for source code and installation instructions.

1. In the organization’s **Settings → Pages**, add and verify `glodrik.com` with the TXT record GitHub provides.
2. In this repository’s **Settings → Pages**, set the source to **GitHub Actions** and the custom domain to
   `glodrik.com`. This workflow uses the domain set in Pages settings. The domain in `site.toml` supplies the site’s
   canonical URLs.
3. At the DNS provider, point the apex to GitHub Pages. Use the four A records below or the provider’s
   ALIAS/ANAME equivalent pointing to `glodrik-forge.github.io`. Add the `www` record if you want GitHub Pages to
   redirect it to the apex.

   | Name | Type | Value |
   | --- | --- | --- |
   | `@` | A | `185.199.108.153` |
   | `@` | A | `185.199.109.153` |
   | `@` | A | `185.199.110.153` |
   | `@` | A | `185.199.111.153` |
   | `www` | CNAME | `glodrik-forge.github.io` |

4. Once Pages verifies DNS and provisions the certificate, enable **Enforce HTTPS**.

GitHub’s instructions cover
[custom domains](https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/managing-a-custom-domain-for-your-github-pages-site)
and [domain verification](https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/verifying-your-custom-domain-for-github-pages).

## License

Copyright © 2026 René Koch.

- Website copy, blog posts, the forge illustration, and screenshots are [CC BY 4.0](LICENSES/CC-BY-4.0.txt). Attribute reuses
  to René Koch and link to the original page.
- Website code and markup are under the [MIT License](LICENSES/MIT.txt).
- All rights reserved for the Glodrik logos, wordmark, and favicon derivatives, including where they appear in screenshots.
- The bundled Inter font is under the [SIL Open Font License 1.1](LICENSES/OFL-1.1.txt).
