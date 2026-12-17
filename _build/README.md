# Build toolchain (backup copy)

These are the scripts that generate the site. They live here so a sandbox reset
cannot lose them again (17 Dec 2026).

- `articles.json` — every article: slug, lang, cat, title, desc, dates, paragraphs, sources, rank.
- `build.py <slug...>` — writes the article pages for those slugs (or all if none given) and
  regenerates `ar/index.html`, `en/index.html`, both `feed.xml` and `sitemap.xml` in the repo root.
  Reads `site.css.txt` for the stylesheet and injects the GA4 tag (G-7WKQKNZ3VE).
- `parse.py` — rebuilds `articles.json` from the published HTML (disaster recovery).
- `indexnow.py <slug...>` — submits the given slugs to IndexNow (key = the `<key>.txt` file in the repo root).
- `dec17.py` — the 17 Dec batch, as an example of the per-day script format.

Deploy: `git push git@github.com:mufeedo-site/news.git main` with the `news-deploy-2026-12-17` deploy key.
No secrets are stored here: the IndexNow key is the public file already served from the repo root.
