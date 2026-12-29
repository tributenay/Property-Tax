import json,re,collections,sys
U=re.compile(r'https?://[^\s"\'<>)\]\\,]+[^\s"\'<>)\]\\,.;:]')
D=json.load(open('/home/user/Property-Tax/site/src/data/guide.json'))
hits=[]
def walk(v,p,ctx):
    if isinstance(v,dict):
        # capture title-ish context for objects carrying a url
        c=dict(ctx)
        for k in ('o','ti','t','ty','d','h','lv'):
            if isinstance(v.get(k),str): c[k]=v[k]
        for k,x in v.items(): walk(x,p+[k],c)
    elif isinstance(v,list):
        for i,x in enumerate(v): walk(x,p+[i],ctx)
    elif isinstance(v,str):
        if re.fullmatch(r'https?://\S+',v.strip()): hits.append((v.strip(),p,ctx)); return
        for m in U.finditer(v): hits.append((m.group(0),p,ctx))
for s in D['states']:
    walk(s,['states',s['ab']],{})
for k,v in D.items():
    if k!='states': walk(v,[k],{})
json.dump([[u,[str(x) for x in p],c] for u,p,c in hits],open('guide_hits.json','w'))
urls=collections.Counter(h[0] for h in hits)
print('hits',len(hits),'unique',len(urls))
fields=collections.Counter(next((str(x) for x in h[1][2:] if not str(x).isdigit()),'?') if h[1][0]=='states' else h[1][0] for h in hits)
print(fields.most_common())
