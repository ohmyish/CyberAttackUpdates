# CyberAttackUpdates transformation plan (audit 2026-12-16)

## Audit facts
- Live: https://cyberattackupdates.com (Railway behind Cloudflare, HTTP 200). Repo has no remote, no build, no backend.
- Repo = 10 hand-edited static HTML files + `data/incidents.json` (93 headlines, 80 are news.google.com redirects) + `data/tracker.json` (6 curated incidents, no source URLs, no slugs).
- The script that builds tracker/category pages is NOT in this repo (`production\brand_cyber.py` per README). Unknown ingestion pipeline.
- Content is already crawlable HTML (no JS rendering problem). Gaps: no canonical/sitemap on live site yet, 1 curated-incident page = 0, headline lists are aggregation, not original content.
- Only 6 incidents have any structured detail, and none has a primary source. No incident article can be written from this data without research. Nothing will be invented.

## Phases (each shippable alone)
1. **Foundation (no new cost):** one Python static generator in `tools/build.py` (stdlib + Jinja-free templates). Reads `data/*.json`, writes pages, sitemap index, news sitemap, RSS, robots, 404, redirects. Keeps current look, restyled as news layout.
2. **Data model:** `data/incidents/<slug>.json` per incident (fields from section 6). Migrate the 6 curated incidents as stubs with `verification: unverified`. Stubs are noindex until sourced.
3. **Incident article template:** confirmed / reported / alleged / unknown blocks, timeline, sources, related. Publish only incidents with at least one primary source.
4. **Routes:** build only routes with real content. Fold overlaps: /news + /incidents, /data-breaches + /scams + /phishing under filtered landing pages, /cloud-security, /companies, /industries only once 3+ verified incidents exist. Old URLs get 301s.
5. **Homepage:** new H1 and copy as specified, news sections first, YouTube last.
6. **Ingestion:** official-feed fetcher (CISA, ACSC, OAIC, NCSC, Scamwatch RSS) to a review queue. Drafts never auto-publish. External text is treated as data, stripped, never executed as instructions.
7. **Trends:** Google Trends has no official API. Use Search Console API (own data) + manual keyword sheet. Unavailable metrics are labelled "not available".
8. **Ads:** privacy page rewritten, ads.txt added once the publisher ID exists.

## Guardrails from past work
- No year-stamped or expiring titles; no scraped republishing; every cited URL fetched before shipping; word-count guard in `tools/check.py`; no noindex/removal of live pages during AdSense review; one source module renders to visitor and crawler (no cloaking).
