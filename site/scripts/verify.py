"""Checks the built site: the owner's own wording appears verbatim, and every piece of state research is reachable."""
import json,html,re,collections,sys
PRE=(sys.argv[1].strip('/')+'/') if len(sys.argv)>1 else ''
D=json.load(open('src/data/guide.json'))
def txt(p):
    h=open(p).read(); h=re.sub(r'<script.*?</script>','',h,flags=re.S); h=re.sub(r'<style.*?</style>','',h,flags=re.S)
    return html.unescape(re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',h)))
norm=lambda s:re.sub(r'\s+',' ',s).strip()
# Quotation marks are compared loosely: a quoted title inside quotation marks is set with single quotes
qn=lambda s:re.sub('["“”‘’\']',"'",s)
P=json.load(open('scripts/protected.json'))
home=txt(f'dist/{PRE}index.html'); miss=0
for where,sv in P:
    T=home if where=='home' else txt(f'dist/{PRE}state/{where.lower()}/index.html')
    for para in sv.split('\n'):
        if norm(para) and norm(para) not in T: miss+=1; print('PROTECTED MISSING',where,para[:80])
print('protected strings',len(P),'missing',miss)
tot=0;lost=[]
lab=re.compile(r'^([A-Z][^:]{2,40}|\d{4}(?:[–-]\d{2,4})?):\s*')
for s in D['states']:
    T=txt(f"dist/{PRE}state/{s['ab'].lower()}/index.html")
    items=[]
    for k,r in s['f'].items():
        for fl in ['syn','t']:
            if r.get(fl): items+=[(k+'/'+fl,p) for p in r[fl].split('\n')]
    for k in ['notes','workedSyn','loop','reforms','juris']:
        if s.get(k): items+=[(k,p) for p in s[k].split('\n')]
    items+=[('worked',p) for p in s['worked'].split('\n')[1:]]
    items+=[('tt',t['ti']) for t in s.get('tt',[])]+[('res',r['t']) for r in s.get('res',[])]
    items+=[('tt/pre',t['pre']) for t in s.get('tt',[])+s.get('ttx',[]) if t.get('pre')]+[('tt/post',t['post']) for t in s.get('tt',[])+s.get('ttx',[]) if t.get('post')]
    items+=[('ttx',t['ti']) for t in s.get('ttx',[])]+[('ttSilent',t['t']) for t in s.get('ttSilent',[])]
    items+=[('tntOut',t) for t in (s.get('tntOut') or [])[0::2]]+[(k,s[k]) for k in ('jnote','jsrc','vnote') if s.get(k)]
    if s.get('rec') and s['rec'].get('note'): items.append(('rec/note',s['rec']['note']))
    for k,p in items:
        p=norm(lab.sub('',p)) if k in('loop','reforms','worked') else norm(p)
        if not p: continue
        tot+=1
        if p not in T and qn(p) not in qn(T): lost.append((s['ab'],k,p[:70]))
print('state strings',tot,'not found',len(lost))
for l in lost[:12]: print(' ',l)
print(collections.Counter(k for _,k,_ in lost))
sys.exit(1 if miss else 0)
