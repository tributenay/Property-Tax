"""where.json: for every external address, the built pages that link it. Run after `npm run build` in site/."""
import os,re,json,html,collections
R='/home/user/Property-Tax/site/dist'; W=collections.defaultdict(set)
for d,_,fs in os.walk(R):
    for f in fs:
        if not f.endswith('.html'): continue
        p='/'+os.path.relpath(os.path.join(d,f),R).replace('index.html','')
        if p.startswith('/lab/'): continue  # preview-only pages; the list describes the live site
        for u in re.findall(r'href="(https?://[^"]+)"',open(os.path.join(d,f),encoding='utf8').read()):
            W[html.unescape(u)].add(p)
json.dump({u:sorted(v) for u,v in sorted(W.items())},open('where.json','w'))
print(len(W),'addresses')
