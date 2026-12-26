# Saffron — World Recipe Atlas

A static, Google-SEO-ready world recipe website featuring 40 photographed dishes across 14 cuisines.

## Structure
- `index.html` — Interactive recipe gallery with search, filters, serving scaler, timers, Cook Mode, grocery list & custom dish uploads
- `recipes/index.html` — Crawlable HTML directory of all recipes grouped by cuisine
- `recipes/<slug>.html` — 40 standalone SEO pages with Schema.org `Recipe` JSON-LD for Google Rich Results
- `sitemap.xml` & `robots.txt` — Search engine discovery files
- `images/` — Dish photography
- `update_domain.py` — Updates canonical URLs, Open Graph tags, JSON-LD, `sitemap.xml`, and `robots.txt` to your live URL

## Publishing & Getting Indexed on Google
1. Host this folder on GitHub Pages, Netlify, Vercel, or Cloudflare Pages.
2. Run: `python3 update_domain.py https://your-live-site-url` and redeploy/push.
3. Open [Google Search Console](https://search.google.com/search-console), add your live URL, verify ownership, submit `sitemap.xml`, and request indexing.
