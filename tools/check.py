#!/usr/bin/env python3
"""Pre-publish guard. Run from the site root: python3 -I tools/check.py
Fails (exit 1) on thin pages, bad titles/descriptions, missing h1/og/footer links, broken internal links."""
import glob,re,sys,os
MIN_WORDS=int(os.environ.get('MIN_WORDS',250)); WARN_WORDS=400
bad=[];warn=[]
pages=sorted(glob.glob('*.html'))
for f in pages:
    h=open(f).read()
    body=re.sub(r'<script.*?</script>','',h,flags=re.S)
    words=len(re.sub(r'<[^>]*>',' ',body).split())
    t=re.search(r'<title>(.*?)</title>',h,re.S)
    d=re.search(r'name="description" content="([^"]*)"',h)
    if words<MIN_WORDS: bad.append(f'{f}: {words} words (<{MIN_WORDS})')
    elif words<WARN_WORDS: warn.append(f'{f}: {words} words (<{WARN_WORDS})')
    if not t or len(t.group(1))>60: bad.append(f'{f}: title missing or >60 chars')
    if not d or not 70<=len(d.group(1))<=160: bad.append(f'{f}: description missing or outside 70-160 chars')
    if h.count('<h1')!=1: bad.append(f'{f}: needs exactly one h1')
    if 'og:title' not in h: bad.append(f'{f}: no og tags')
    if 'privacy.html' not in h or 'terms.html' not in h: bad.append(f'{f}: footer lacks privacy/terms links')
    for l in re.findall(r'href="([^"#:]+\.html)',h):
        if not os.path.exists(l): bad.append(f'{f}: broken internal link {l}')
    for m in re.findall(r'<img [^>]*>',h):
        if 'alt=' not in m: bad.append(f'{f}: img without alt')
for w in warn: print('WARN',w)
for b in bad: print('FAIL',b)
print(f'{len(pages)} pages, {len(bad)} failures, {len(warn)} warnings')
sys.exit(1 if bad else 0)
