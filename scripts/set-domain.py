#!/usr/bin/env python3
"""Run once, right before launch, with your FINAL https domain.
    python3 scripts/set-domain.py https://your-real-domain.com
Adds: canonical link, og:url, absolute og:image + twitter:image, JSON-LD url,
sitemap.xml, and the Sitemap line in robots.txt. Safe to re-run."""
import re,sys,json,pathlib
if len(sys.argv)!=2 or not re.fullmatch(r'https://[A-Za-z0-9.-]+\.[A-Za-z]{2,}',sys.argv[1].rstrip('/')):
    sys.exit('Give the final https domain, e.g. https://example.com (no path).')
d=sys.argv[1].rstrip('/');root=pathlib.Path(__file__).resolve().parent.parent
h=root/'index.html';s=h.read_text(encoding='utf-8')
for pat in (r'<link rel="canonical"[^>]*>\n?',r'<meta property="og:url"[^>]*>\n?',r'<meta property="og:image"[^>]*>\n?',r'<meta name="twitter:image"[^>]*>\n?'):
    s=re.sub(pat,'',s)
add='\n<link rel="canonical" href="%s/">\n<meta property="og:url" content="%s/">\n<meta property="og:image" content="%s/og.png">\n<meta name="twitter:image" content="%s/og.png">'%(d,d,d,d)
s=s.replace('</title>','</title>'+add,1)
m=re.search(r'(<script type="application/ld\+json">)(.*?)(</script>)',s,re.S)
if m:
    ld=json.loads(m.group(2));ld['url']=d+'/';s=s[:m.start(2)]+json.dumps(ld,ensure_ascii=False)+s[m.end(2):]
h.write_text(s,encoding='utf-8')
(root/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>%s/</loc></url></urlset>\n'%d)
r=root/'robots.txt';lines=[l for l in r.read_text().splitlines() if not l.startswith('Sitemap:')];r.write_text('\n'.join(lines)+'\nSitemap: %s/sitemap.xml\n'%d)
print('Done. Domain set to',d)
