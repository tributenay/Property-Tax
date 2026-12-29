"""Layout lab: checks that one built lab page carries every research string for its state. Usage: python3 scripts/labcheck.py dist/lab/fl-2/index.html FL"""
import json,html,re,sys
D=json.load(open('src/data/guide.json')); path,ab=sys.argv[1],sys.argv[2].upper()
h=open(path).read(); h=re.sub(r'<script.*?</script>','',h,flags=re.S); h=re.sub(r'<style.*?</style>','',h,flags=re.S)
T=html.unescape(re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',h)))
norm=lambda s:re.sub(r'\s+',' ',s).strip()
qn=lambda s:re.sub('["“”‘’\']',"'",s)
lab=re.compile(r'^([A-Z][^:]{2,40}|\d{4}(?:[–-]\d{2,4})?):\s*')
s=next(x for x in D['states'] if x['ab']==ab); items=[]
for k,r in s['f'].items():
    for fl in ['syn','t']:
        if r.get(fl): items+=[(k+'/'+fl,p) for p in r[fl].split('\n')]
for k in ['notes','workedSyn','loop','reforms','juris']:
    if s.get(k): items+=[(k,p) for p in s[k].split('\n')]
items+=[('worked',p) for p in s['worked'].split('\n')[1:]]
items+=[('tt',t['ti']) for t in s.get('tt',[])]+[('res',r['t']) for r in s.get('res',[])]
lost=[(k,p[:70]) for k,p in items if (q:=norm(lab.sub('',p)) if k in('loop','reforms','worked') else norm(p)) and q not in T and qn(q) not in qn(T)]
print(path,'strings',len(items),'not found',len(lost))
for l in lost: print(' ',l)
