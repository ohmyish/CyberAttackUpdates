#!/usr/bin/env python3
"""Build incident pages: python3 -I tools/build_incident.py [DOMAIN]
Reads data/incidents/*.json (skips names starting with _), writes incidents/<slug>.html.
A page with no primary source, or no confirmed fact, is built as noindex (kept out of sitemaps)."""
import json,glob,html,sys,os
D='https://'+(sys.argv[1] if len(sys.argv)>1 else 'cyberattackupdates.com')
e=html.escape
GH='''<script>(function(w,d,s,l,i){w[l]=w[l]||[];w[l].push({\'gtm.start\':new Date().getTime(),event:\'gtm.js\'});var f=d.getElementsByTagName(s)[0],j=d.createElement(s),dl=l!=\'dataLayer\'?\'&l=\'+l:\'\';j.async=true;j.src=\'https://www.googletagmanager.com/gtm.js?id=\'+i+dl;f.parentNode.insertBefore(j,f);})(window,document,\'script\',\'dataLayer\',\'GTM-PS7FBQWL\');</script>'''
GN='''<noscript><iframe src="https://www.googletagmanager.com/ns.html?id=GTM-PS7FBQWL" height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>'''
def lst(items,fn): return ''.join(fn(i) for i in items)
def build(p):
    d=json.load(open(p)); s=d['slug']
    prim=any(x.get('primary') for x in d['sources'])
    ok=prim and d['confirmed']
    title=f"{d['organisation']} cyber incident update"[:60]
    desc=d['meta_description'][:155]
    url=f"{D}/incidents/{s}.html"
    ld=[{"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
      {"@type":"ListItem","position":1,"name":"Home","item":D+"/"},
      {"@type":"ListItem","position":2,"name":"Tracker","item":D+"/tracker.html"},
      {"@type":"ListItem","position":3,"name":d['organisation']}]},
      {"@context":"https://schema.org","@type":"NewsArticle","headline":d['question'][:110],
       "datePublished":d['published'],"dateModified":d['updated'],"mainEntityOfPage":url,
       "author":{"@type":"Organization","name":"CyberAttackUpdates"},
       "publisher":{"@type":"Organization","name":"CyberAttackUpdates","logo":{"@type":"ImageObject","url":D+"/images/logo-profile.png"}},
       "image":D+"/images/share.jpg"}]
    body=f'''<h1>{e(d['question'])}</h1><p class="lead">{e(d['summary'])}</p>
<p class="note">{e(d['organisation'])} &middot; {e(d['country'])} &middot; {e(d['industry'])} &middot; {e(d['type'])} &middot; Status: {e(d['status'])}<br>Published {e(d['published'])} &middot; Last updated {e(d['updated'])}</p>
<h2>What's confirmed</h2><ul>{lst(d['confirmed'],lambda c:f"<li>{e(c['text'])} <span class='note'>(Source: {e(c['source'])}, {e(c['date'])})</span></li>")}</ul>
{('<h2>Reported, not confirmed by the organisation</h2><ul>'+lst(d['reported'],lambda c:f"<li>Reportedly, {e(c['text'])} <span class='note'>(Reported by {e(c['source'])}, {e(c['date'])})</span></li>")+'</ul>') if d['reported'] else ''}
<h2>What's not confirmed or not known</h2><ul>{lst(d['unconfirmed'],lambda c:f"<li>{e(c)}</li>")}{lst(d['unknown'],lambda c:f"<li>Not yet known: {e(c)}</li>")}</ul>
{('<h2>Timeline</h2><ol class="steps">'+lst(d['timeline'],lambda t:f"<li><b>{e(t['date'])}.</b> {e(t['event'])} <span class='note'>({e(t['source'])})</span></li>")+'</ol>') if d['timeline'] else ''}
<h2>What to do now</h2><ol class="steps">{lst(d['actions'],lambda a:f"<li>{e(a)}</li>")}</ol>
{('<h2>Lessons for businesses</h2><ul>'+lst(d['business_lessons'],lambda a:f"<li>{e(a)}</li>")+'</ul>') if d['business_lessons'] else ''}
{('<h2>Questions</h2>'+lst(d['faq'],lambda q:f"<details><summary>{e(q['q'])}</summary><p>{e(q['a'])}</p></details>")) if d['faq'] else ''}
<h2>Sources</h2><ul>{lst(d['sources'],lambda x:f"<li><a href='{e(x['url'])}' rel='noopener'>{e(x['name'])}</a> ({e(x['date'])}){' &middot; official' if x.get('primary') else ''}</li>")}</ul>
{('<p><a href="https://www.youtube.com/watch?v='+e(d['youtube_id'])+'" rel="noopener">Watch the 30-second video</a></p>') if d['youtube_id'] else ''}
<p class="note">Last updated {e(d['updated'])}. We update this page as facts change.</p>'''
    head=f'''<!doctype html>
<html lang="en-AU"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>'''+GH+'''<meta name="description" content="{e(desc)}">
<meta name="robots" content="{'index, follow, max-image-preview:large' if ok else 'noindex, follow'}">
<link rel="canonical" href="{url}"><meta property="og:url" content="{url}"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:type" content="article"><meta property="og:site_name" content="CyberAttackUpdates"><meta property="og:image" content="{D}/images/share.jpg"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="../images/logo-profile.png"><link rel="stylesheet" href="../styles.css">
<script type="application/ld+json">{json.dumps(ld)}</script></head>
<body>'''+GN+'''<header><a class="brand" href="../index.html"><img src="../images/logo-profile.png" alt="" width="44" height="44">Cyber<b>Attack</b>Updates</a><nav><a href="../index.html">Home</a><a href="../tracker.html">Tracker</a><a href="../supermarkets.html">Supermarkets</a><a href="../banks.html">Banks</a><a href="../ai-claims.html">AI claims</a><a href="../faq.html">FAQ</a></nav></header>
<div class="page wide">'''
    foot='''</div><footer>&copy; CyberAttackUpdates &middot; <a href="../about.html">About</a> &middot; <a href="../privacy.html">Privacy</a> &middot; <a href="../terms.html">Terms</a> &middot; <a href="../disclaimer.html">Disclaimer</a><p class="note" style="max-width:900px;margin:12px auto 0;text-align:center">General information from public sources, not security, legal or financial advice. Not affiliated with any company mentioned. <a href="../disclaimer.html">Full disclaimer</a></p></footer></body></html>'''
    open(f'incidents/{s}.html','w').write(head+body+foot)
    print(('INDEX  ' if ok else 'NOINDEX'),s)
for p in sorted(glob.glob('data/incidents/*.json')):
    if not os.path.basename(p).startswith('_'): build(p)
