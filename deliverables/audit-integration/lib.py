import json, re, copy
SRC='/tmp/claude-0/-home-user/d7305425-8ebd-53c8-839d-54107ac58500/scratchpad/integ/orig_data.json'
D=None; BY={}
ORIG=None
def load():
    global D, BY, ORIG
    D=json.load(open(SRC)); BY={s['ab']:s for s in D['states']}; ORIG=copy.deepcopy(D); return D
def _build(f):
    sm,mo=f['sum'],f['more']
    if sm.endswith('…') and mo.startswith('…'): return sm[:-1].rstrip()+' '+mo[1:]
    if not mo: return sm
    return sm+'\n'+mo if '\n' in mo else sm+' '+mo
def resync_t():
    for s,o in zip(D['states'],ORIG['states']):
        for k,f in s['f'].items():
            of=o['f'][k]
            if f.get('sum')!=of.get('sum') or f.get('more')!=of.get('more'): f['t']=_build(f)
def S(ab): return BY[ab]
FT=('t','sum','more','syn')
def _rep(obj,key,old,new,count=1):
    v=obj.get(key)
    if not isinstance(v,str) or old not in v: return 0
    n=v.count(old)
    obj[key]=v.replace(old,new) if count is None else v.replace(old,new,count)
    return 1
def fr(ab,k,old,new):
    """replace text in a field's t/sum/more/syn; must hit at least one"""
    f=S(ab)['f'][k]; hit=sum(_rep(f,x,old,new,None) for x in FT)
    assert hit, f'{ab}.{k}: not found: {old[:80]!r}'
def r(ab,key,old,new,all_=False):
    """replace in top-level string key (notes, loop, worked, reforms, jnote, loopSum, workedSyn, juris, vnote)"""
    s=S(ab); assert isinstance(s.get(key),str) and old in s[key], f'{ab}.{key}: not found: {old[:80]!r}'
    s[key]=s[key].replace(old,new) if all_ else s[key].replace(old,new,1)
def st(ab,k,new):
    S(ab)['f'][k]['s']=new
def auth(ab,k,old,new):
    f=S(ab)['f'][k]; assert old in f['a'], f'{ab}.{k}.a not found {old[:60]!r}'; f['a']=f['a'].replace(old,new)
def setf(ab,k,**kw):
    f=S(ab)['f'][k]
    for a,b in kw.items(): f[a]=b
    if 'sum' in kw or 'more' in kw:
        f['t']=(f['sum']+' '+f['more']).strip()
def res(ab,old_t=None,url=None,t=None,u=None,ty=None,h=None,drop=False):
    L=S(ab)['res']; m=[x for x in L if (old_t is None or x['t']==old_t) and (url is None or x['u']==url)]
    assert len(m)==1, f'{ab} res match {len(m)} {old_t!r} {url!r}'
    x=m[0]
    if drop: L.remove(x); return
    if t is not None: x['t']=t
    if u is not None:
        x['u']=u; x['h']=re.sub(r'^www\.','',re.sub(r'^https?://([^/]+).*$',r'\1',u))
    if ty is not None: x['ty']=ty
    if h is not None: x['h']=h
def addres(ab,ty,t,u,after=None):
    h=re.sub(r'^www\.','',re.sub(r'^https?://([^/]+).*$',r'\1',u))
    S(ab)['res'].append({'ty':ty,'t':t,'u':u,'h':h})
def tt(ab,match,**kw):
    m=[x for x in S(ab)['tt'] if match in x['ti'] or match==x['u']]
    assert len(m)==1, f'{ab} tt match {len(m)} {match!r}'
    for a,b in kw.items():
        if a.startswith('rep_'):
            key=a[4:]; old,new=b; assert old in m[0][key], f'{ab} tt {key} {old!r}'; m[0][key]=m[0][key].replace(old,new)
        else: m[0][a]=b
LIMITS=['spending','levy','assessment','rate']
def recount():
    resync_t()
    for s in D['states']:
        s['yes']=sum(s['f'][k]['s']=='Yes' for k in LIMITS)
        s['part']=sum(s['f'][k]['s']=='Partial' for k in LIMITS)
    for k in D['counts']:
        D['counts'][k]={stt:[s['ab'] for s in D['states'] if s['f'][k]['s']==stt] for stt in D['counts'][k]}
def dump(path): json.dump(D,open(path,'w'),ensure_ascii=False,separators=(',',':'))
def ballot(ab,match,**kw):
    m=[b for b in D['ballot'] if b['ab']==ab and match in b['title']]
    assert len(m)==1, f'{ab} ballot {match!r} {len(m)}'
    for a,b in kw.items():
        if a.startswith('rep_'):
            key=a[4:]; old,new=b; assert old in m[0][key], f'{ab} ballot {key} {old!r}'; m[0][key]=m[0][key].replace(old,new)
        else: m[0][a]=b
def rel(ab,old,new,key='related'):
    m=[x for x in D[key] if x['ab']==ab and old in x['text']]
    assert len(m)==1, f'{ab} {key} {old!r}'
    m[0]['text']=m[0]['text'].replace(old,new)
