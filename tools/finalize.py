#!/usr/bin/env python3
"""Run once the domain is bought: python3 -I tools/finalize.py example.com
Adds canonical + og:url, absolute og:image, sitemap.xml, robots.txt Sitemap line. Safe to re-run."""
import glob,re,sys,datetime
if len(sys.argv)!=2: sys.exit('usage: finalize.py DOMAIN')
D='https://'+sys.argv[1].strip('/').replace('https://','')
today=datetime.date.today().isoformat()
urls=[]
for f in sorted(glob.glob('*.html')):
    h=open(f).read()
    path='' if f=='index.html' else f
    u=f'{D}/{path}'
    h=re.sub(r'<link rel="canonical"[^>]*>|<meta property="og:url"[^>]*>','',h)
    h=re.sub(r'<!-- Once the domain.*?-->','',h)
    h=h.replace('</title>',f'</title><link rel="canonical" href="{u}"><meta property="og:url" content="{u}">',1)
    h=h.replace('content="images/share.jpg"',f'content="{D}/images/share.jpg"')
    h=h.replace('"item":"index.html"',f'"item":"{D}/"').replace('"logo":"images/logo-profile.png"',f'"logo":"{D}/images/logo-profile.png"')
    open(f,'w').write(h); urls.append(u)
open('sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{u}</loc><lastmod>{today}</lastmod></url>\n' for u in urls)+'</urlset>\n')
open('robots.txt','w').write(f'User-agent: *\nAllow: /\nSitemap: {D}/sitemap.xml\n')
print('done',len(urls),'urls')
