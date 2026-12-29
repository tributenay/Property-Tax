import json,re,glob,os,collections,zipfile
_U=re.compile(r'https?://[^\s"\'<>\\`|\]]+')
def _clean(u):
    u=u.rstrip('.,;:')
    while u.endswith(')') and u.count('(')<u.count(')'): u=u[:-1].rstrip('.,;:')
    return u
class _W:
    def finditer(self,t):
        for m in _U.finditer(t):
            class M: pass
            x=M(); g=_clean(m.group(0)); x.group=lambda i=0,g=g: g; yield x
U=_W()
G=set(h[0] for h in json.load(open('guide_hits.json')))
def urls(t): return set(m.group(0) for m in U.finditer(t))
C={}
R='/home/user/Property-Tax/'
C['legacy index.html']=urls(open(R+'deliverables/index.html').read())
C['legacy data.json']=urls(open(R+'deliverables/data.json').read())
C['HANDOFF']=urls(open(R+'HANDOFF_2026-10-13.md').read())
for f in glob.glob(R+'deliverables/audit-integration/**/*',recursive=True)+glob.glob(R+'deliverables/redesign/*.md')+glob.glob(R+'deliverables/redesign/*.py'):
    if os.path.isfile(f): C.setdefault('audit/redesign',set()).update(urls(open(f,errors='ignore').read()))
z=zipfile.ZipFile(R+'deliverables/50_State_Property_Tax_Matrix_REVISED_FINAL.xlsx')
C['xlsx']=set().union(*[urls(z.read(n).decode('utf8','ignore')) for n in z.namelist() if n.endswith('.xml') or n.endswith('.rels')])
live=set();lab=set()
for f in glob.glob(R+'site/src/**/*',recursive=True)+glob.glob(R+'site/scripts/*')+glob.glob(R+'site/public/**/*',recursive=True):
    if not os.path.isfile(f) or f.endswith('guide.json') or f.endswith(('.mp4','.webm','.jpg','.png','.woff2','.ico')): continue
    t=open(f,errors='ignore').read(); (lab if '/lab' in f or 'labhome' in f else live).update(urls(t))
C['site src (live)']=live; C['site src (lab)']=lab
for k,v in C.items():
    print(k,len(v),'not in guide.json:',len(v-G))
json.dump({k:sorted(v) for k,v in C.items()},open('other_urls.json','w'))
