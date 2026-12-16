#!/usr/bin/env python3
"""Builds guide pages from content/guides/*.html.
Each source file: line 1 = JSON {"file","title","desc","h1","lead","blurb"}; the rest = body HTML.
Run: python3 -I tools/build_guides.py && python3 -I tools/finalize.py cyberattackupdates.com"""
import glob, json, html
G = "GTM-PS7FBQWL"
GH = ("<script>(function(w,d,s,l,i){w[l]=w[l]||[];w[l].push({'gtm.start':new Date().getTime(),event:'gtm.js'});"
      "var f=d.getElementsByTagName(s)[0],j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;"
      "j.src='https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);})"
      "(window,document,'script','dataLayer','%s');</script>" % G)
GN = ('<noscript><iframe src="https://www.googletagmanager.com/ns.html?id=%s" height="0" width="0" '
      'style="display:none;visibility:hidden"></iframe></noscript>' % G)
NAV = ('<nav><a href="index.html">Home</a><a href="tracker.html">Tracker</a><a href="supermarkets.html">Supermarkets</a>'
       '<a href="banks.html">Banks</a><a href="ai-claims.html">AI claims</a><a href="guides.html">Guides</a>'
       '<a href="faq.html">FAQ</a></nav>')
FOOT = ('<footer><a href="https://www.youtube.com/channel/UCJqJydnJnwxP_deDbu685YA" rel="noopener">YouTube</a> &middot; '
        '<a href="https://www.tiktok.com/@CyberAttackUpdates" rel="noopener">TikTok</a> &middot; '
        '<a href="https://www.instagram.com/CyberAttackUpdates/" rel="noopener">Instagram</a><br>'
        '&copy; CyberAttackUpdates &middot; <a href="about.html">About</a> &middot; <a href="privacy.html">Privacy</a> &middot; '
        '<a href="terms.html">Terms</a> &middot; <a href="disclaimer.html">Disclaimer</a>'
        '<p class="note" style="max-width:900px;margin:12px auto 0;text-align:center">General information from public sources, '
        'not security, legal or financial advice. Not affiliated with any company mentioned. '
        '<a href="disclaimer.html">Full disclaimer</a></p></footer>')
LINKS = {
    "{RC}": '<a href="https://www.cyber.gov.au/report-and-recover/report" rel="noopener">ReportCyber</a>',
    "{SW}": '<a href="https://www.scamwatch.gov.au" rel="noopener">Scamwatch</a>',
    "{ID}": '<a href="https://www.idcare.org" rel="noopener">IDCARE</a>',
}
NOTE = ('<p class="note">Based on official Australian guidance (cyber.gov.au, Scamwatch, IDCARE). General information, not advice '
        'for your situation. See the <a href="editorial-policy.html">editorial policy</a>.</p>')


def page(m, body):
    crumbs = [{"@type": "ListItem", "position": 1, "name": "Home", "item": "index.html"}]
    if m["file"] == "guides.html":
        crumbs.append({"@type": "ListItem", "position": 2, "name": "Guides"})
    else:
        crumbs.append({"@type": "ListItem", "position": 2, "name": "Guides", "item": "guides.html"})
        crumbs.append({"@type": "ListItem", "position": 3, "name": m["h1"]})
    ld = json.dumps({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": crumbs})
    t, d = html.escape(m["title"]), html.escape(m["desc"])
    og = ('<meta property="og:title" content="%s"><meta property="og:description" content="%s">'
          '<meta property="og:type" content="website"><meta property="og:site_name" content="CyberAttackUpdates">'
          '<meta property="og:image" content="images/share.jpg"><meta name="twitter:card" content="summary_large_image">'
          % (html.escape(m["title"].split(" | ")[0]), d))
    out = ('<!doctype html>\n<html lang="en-AU"><head><meta charset="utf-8">'
           '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
           '<title>%s</title>%s<meta name="description" content="%s">'
           '<meta name="robots" content="index, follow, max-image-preview:large">%s'
           '<link rel="icon" href="images/logo-profile.png"><link rel="stylesheet" href="styles.css">'
           '<script type="application/ld+json">%s</script></head>\n<body>%s'
           '<header><a class="brand" href="index.html"><img src="images/logo-profile.png" alt="" width="44" height="44">'
           'Cyber<b>Attack</b>Updates</a>%s</header>\n<div class="page wide"><h1>%s</h1><p class="lead">%s</p>%s%s</div>%s</body></html>'
           % (t, GH, d, og, ld, GN, NAV, html.escape(m["h1"]), html.escape(m["lead"]), body, NOTE, FOOT))
    open(m["file"], "w").write(out)


cards, n = "", 0
for p in sorted(glob.glob("content/guides/*.html")):
    first, body = open(p).read().split("\n", 1)
    m = json.loads(first)
    for k, v in LINKS.items():
        body = body.replace(k, v)
    page(m, body)
    cards += ('<a class="card" style="--c:#19D3C5" href="%s"><h3>%s</h3><p>%s</p><span>Guide</span></a>'
              % (m["file"], html.escape(m["h1"]), html.escape(m["blurb"])))
    n += 1
page({"file": "guides.html", "title": "Cyber safety guides | CyberAttackUpdates",
      "desc": "Practical, plain-English guides on data breaches, phishing, scams, passwords, reporting cybercrime in Australia, and cyber jargon.",
      "h1": "Cyber safety guides", "lead": "Practical guides for everyday people. They stay useful when the news changes."},
     '<div class="cards">%s</div><h2>Why these guides</h2><p>Our news pages explain what happened. These guides explain what to do about it, '
     'in an order you can follow. They draw on official Australian guidance and are reviewed when that guidance changes.</p>'
     '<h2>Where to start</h2><p>If a company has just told you your data was exposed, begin with <a href="data-breach-checklist.html">what to do after a data breach</a>. '
     'If a message or call feels wrong, read <a href="phishing-guide.html">how to spot phishing</a> and <a href="scam-warning-signs.html">common scams</a>. '
     'To protect your accounts before anything goes wrong, use the <a href="strong-passwords-mfa.html">passwords and MFA guide</a>. '
     'If you have already lost money or data, see <a href="report-cybercrime-australia.html">how to report cybercrime in Australia</a>.</p>'
     '<h2>How we write them</h2><p>Each guide is general information in plain English, with no scare tactics and no invented statistics. We point to official services such as ReportCyber, Scamwatch and IDCARE rather than to products. '
     'Unfamiliar words are explained in our <a href="cyber-glossary.html">glossary</a>, and our <a href="editorial-policy.html">editorial policy</a> sets out how we source and correct our work. '
     'For news about specific incidents, see the <a href="tracker.html">incident tracker</a>.</p>' % cards)
print("built", n + 1)
