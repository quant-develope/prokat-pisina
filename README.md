# Pisina Prokat - Spartakos (fifth pools site)

> **2026-12-26: this site is merged into spartakos-pisina.com.** `worker.js` now answers every request with a
> permanent 301 to the closest page of the main site (map in `TARGET`). The owner chose one strong site
> instead of several similar ones. The old pages are kept in `site/` and `src/`; to bring the site back,
> restore the previous `worker.js` from git history.


Sales site for permanent prefab pools, Greek + English (35 + 35 pages), served by the Cloudflare worker `prokat-pisina` (Workers Builds: push to `main` = deploy).

- Build: `python3 src/build.py` rewrites `site/` (commit `src/` and `site/` together). Needs Pillow.
- Pages: `src/pages_el*.py` and `src/pages_en*.py` (same keys in both languages; the build stops if one is missing).
  Shortcodes in text: `{{k:KEY|text}}` link to a page, `{{ph:NAME}}` photo with caption, `{{cta}}` call-to-action band, `{{tip|text}}` technician's tip.
  Pages with `service=True` (pool types) get the trust bar, Google reviews and Service schema.
- Photos: `src/photos/*.jpg` (4:3) with Greek and English captions in `src/photos.py`. The build makes `img/NAME.jpg` (indexed by Google Images),
  WebP 600/1200 and a 1200×630 og image. Haogenplast photos are the manufacturer's and are captioned and credited as such.
- SEO: canonical + hreflang el/en/x-default, `sitemap.xml` (index) → `sitemap-pages.xml` + `sitemap-images.xml`,
  JSON-LD (business, Service, BreadcrumbList, Article, FAQPage, ImageObject with licence info).
- Site address: `vars.SITE_URL` in `wrangler.jsonc` (currently the workers.dev guess). When a domain is attached: change SITE_URL, rebuild, push, then set `REDIRECT` to `"on"`.
- Lead form: `worker.js` handles `POST /api/lead` and emails pisina.gr@gmail.com via Email Routing (binding LEAD). If sending fails, the form offers WhatsApp / Viber / email.
- Design: mint white #f4f8f7, pine #0f3d38, lemon #f2c230, aqua #2ab0c5; Commissioner + Fira Sans Condensed; round shield logo with pool ladder and wave;
  lemon pill buttons with a round arrow; photo-backed heroes; quote form card in the home hero; article + sticky side card on inner pages.
- Owner rules: prefab (prokat) pools only, no prices, light theme.

## Specialisation (owner decision 2026-11-03)

This site owns **small pools**: mini pools for yards, plunge pools, cocktail pools, spas and rooftop pools, small pool sizes and care.
Do not add infinity/villa/hotel, renovation, island or area pages: other Spartakos sites own those. Removed pages 301 in `worker.js` (MOVED).

Builds: push to `main` starts Cloudflare Workers Builds through the Cloudflare GitHub app. If a push gets no "Workers Builds" check on GitHub, the app link is broken (happened 2026-12-04, reconnected 2026-12-06): GitHub → Settings → Applications → Cloudflare Workers and Pages.
