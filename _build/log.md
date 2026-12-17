# Daily Pulse / تريند اليوم — operations log (rebuilt 17 Dec 2026)

Earlier entries (3–16 Dec) were lost with the workspace reset; the published site
(commit 6b8c7b2) is the authoritative record of what went live before 17 Dec.

## 17 Dec 2026 — recovery + batch ready, publishing blocked
- 07:08 Workspace reset destroyed ~/newssite (build.py, articles.json, day scripts, log, IndexNow/Bing keys) and ~/.ssh/news_deploy.
- Recovery: cloned github.com/mufeedo-site/news (public, HEAD 6b8c7b2 = last publish), wrote parse.py to rebuild articles.json from the published HTML (90 articles: 47 ar / 43 en, 294 source links) and a new build.py. Verified: rebuilding the whole site is byte-identical to the published repo except sitemap lastmod (build date). IndexNow key recovered from the repo file b57775ceaca8427d1fbc7e173c17b0b6.txt. Bing URL Submission key is gone and not re-requested; IndexNow already covers Bing.
- New deploy key generated (ed25519, comment news-deploy-2026-12-17); public key given to main for Ahmed to add as a Deploy key with write access. Private key backed up at /workspace/.keys/news_deploy.
- Batch written for today (8 paragraphs each, sources linked, GA tag present, 4 read-next links):
  - ar/gold-dollar-dec17 — gold -40 EGP on 21k to 5,820 sell / 5,780 buy; USD 54.15/54.25 (-4 piasters); spot 3,667.73 (+0.3%) after a two-week low; CBE decision today; import parity 5,587 vs market 5,820 (+233, 4.2%).
  - ar/chinakuri-mine-dec17 — India mine follow-up: 18 dead, up to 60 trapped, CO 40x limit, gas control 60% done.
  - en/zaporizhzhia-strikes-dec17 — 1 killed, 23 injured incl. 2 children; Zelensky says troops 23 km away.
- Local verification: 8 paragraphs + sources + 4 read-next + GA tag per page; sitemap 101 locs; feeds 20 items per language; XML valid; cards 49 ar / 44 en.
- 08:09 ssh test still "Permission denied (publickey)" → deploy key not added yet. Nothing pushed; batch staged in ~/news (uncommitted) and backed up at /workspace/news-20261217-unpushed.tar.gz + /workspace/newssite/.
