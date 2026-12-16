# CyberAttackUpdates website (ch5)

Static site: index.html, styles.css, privacy/terms/disclaimer, images/. Regenerate images with `production\brand_cyber.py`.
Separate from the Dad Explains Money site in `website\`.

No domain chosen yet, so there is no canonical URL, sitemap or absolute og:image. When the domain is bought:
1. Add `<link rel="canonical" href="https://DOMAIN/">`, `og:url`, and make `og:image` absolute (https://DOMAIN/images/share.jpg).
2. Add robots.txt (`User-agent: *` / `Allow: /` / `Sitemap: https://DOMAIN/sitemap.xml`) and a sitemap.xml listing index, privacy, terms, disclaimer.
3. Host it (any static host), then submit the sitemap in Google Search Console.
4. Privacy/terms/disclaimer are template wording: get them lawyer-reviewed. Update privacy.html before adding analytics, ads or forms.
