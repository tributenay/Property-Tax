import json,re,collections,pickle,csv
D=json.load(open('/home/user/Property-Tax/site/src/data/guide.json'))
rows,LA=pickle.load(open('rows.pkl','rb'))
NAME={s['ab']:s['name'] for s in D['states']}
TXT=collections.defaultdict(list)
def walk(v,ab,p):
    if isinstance(v,dict):
        for k,x in v.items():
            if k in('u','sources','res','h','ser','taxu','gov','mix','tf','rec','a'): continue
            walk(x,ab,p+[k])
    elif isinstance(v,list):
        for x in v: walk(x,ab,p)
    elif isinstance(v,str) and not v.startswith('http'): TXT[ab].append(('.'.join(map(str,p)),v))
for s in D['states']: walk(s,s['ab'],[])
for k in ('ballot','related','missed','glossary','defs'): walk(D[k],k,[])
# linked text per state: res titles + tt titles + authorities
LINK=collections.defaultdict(str)
for e in rows:
    for ab in e['states']: LINK[ab]+=' '+e['title']+' '+e['pub']+' '+e['url']
for ab,k,a in LA: LINK[ab]+=' '+a
norm=lambda s: re.sub(r'[\s.§]+','',s).lower()
out=[]
# 1 court cases
CASE=re.compile(r"\b((?:[A-Z][\w.'’&-]*\s){0,4}[A-Z][\w.'’&-]*)\s+v\.\s+((?:(?:[A-Z][\w.'’&-]*|of|the)\s?){1,5})")
for ab,L in TXT.items():
    for f,t in L:
        for m in CASE.finditer(t):
            a=re.sub(r'^(In|Since|The)\s+','',m.group(1).strip()); b=m.group(2).strip().rstrip(',.')
            b=re.sub(r'\s+(of|the)$','',b)
            nm=f'{a} v. {b}'
            # A case counts as linked only when a linked document for the state names both parties
            RES=' '.join((r['t']+' '+r['u']) for r in next(x for x in D['states'] if x['ab']==ab)['res']).lower()
            out.append((ab,'court case',nm,f,a.split()[-1].lower() in RES and b.split()[0].lower() in RES))
# 2 bills, acts, statutes, measures
BILL=re.compile(r"\b((?:H\.?B\.?|S\.?B\.?|L\.?B\.?|S\.?F\.?|H\.?F\.?|A\.?B\.?|LD|SJR|HJR|SJRCA|HJRCA|H\.?J\.?R\.?|S\.?J\.?R\.?|SCR|HCR|SR|HR|SQ|LR)\s?\d{1,4}[A-Z]?(?:-[A-Z])?)\b|\b((?:Act|Public Act|P\.?A\.?|Chapter|Ch\.)\s\d{1,4}(?:[-–]\d{1,4})?(?: of (?:19|20)\d\d)?)\b|\b((?:Proposition|Prop\.?|Measure|Question|Amendment|Amend\.|Issue|Initiative|Referendum|Ballot Question)\s\d{1,4}[A-Z]?)\b|(§\s?\d[\w.:-]*\d)|\b((?:R\.?C\.?|MCL|MCA|NRS|ORS|RSA|KRS|RCW|G\.?S\.?|N\.?J\.?S\.?A\.?|C\.?R\.?S\.?|A\.?R\.?S\.?|NMSA|SDCL|NDCC|Iowa Code|Idaho Code|Minn\. Stat\.|Wis\. Stat\.|Fla\. Stat\.|Tex\. Tax Code|Utah Code|W\. Va\. Code|Va\. Code|Neb\. Rev\. Stat\.|Mo\. Rev\. Stat\.|Ga\. Code|O\.C\.G\.A\.|M\.G\.L\.|G\.L\. c\.)\s?§?\s?[\d][\w.:-]*\d)")
seen=set()
for ab,L in TXT.items():
    for f,t in L:
        for m in BILL.finditer(t):
            c=next(g for g in m.groups() if g).strip()
            kind='bill or resolution' if m.group(1) else 'session law' if m.group(2) else 'ballot measure' if m.group(3) else 'statute'
            key=(ab,norm(c))
            if key in seen: continue
            seen.add(key)
            num=re.sub(r'\D','',c)
            linked = norm(c) in norm(LINK[ab]) or (num and len(num)>=2 and re.search(r'(?<!\d)'+num+r'(?!\d)',LINK[ab]) is not None and kind!='statute')
            out.append((ab,kind,c,f,bool(linked)))
# 3 named sources without suffix
NS=['Ballotpedia','ALEC','American Legislative Exchange Council','Cato','AARP','Reason Foundation','Pew','NCSL','National Conference of State Legislatures','NASBO','Moody','S&P','Fitch','Urban Institute','ITEP','Institute on Taxation and Economic Policy','Center on Budget','Brookings','Heritage','Mercatus','Zillow','Redfin','Realtors','ATTOM','CoreLogic','Bloomberg','Associated Press','Reuters','New York Times','Wall Street Journal','Washington Post','Axios','Politico','Stateline','Lincoln Institute','Tax Foundation','Census','Federal Reserve','Joint Committee','Legislative Fiscal','Fiscal Note','fiscal note','LegiScan','MultiState','Gallup','poll','Policy Matters','Civic Federation','Citizens Research Council','Pioneer Institute','Taxpayers Association','Chamber of Commerce','Farm Bureau','Municipal League','League of Cities','School Boards Association','Association of Counties','Department of Revenue','Comptroller','Auditor','Legislative Analyst','Budget Office','Fiscal Office']
for ab,L in TXT.items():
    for f,t in L:
        for n in NS:
            for m in re.finditer(r'\b'+re.escape(n),t):
                s=t[max(0,m.start()-60):m.end()+60]
                out.append((ab,'named source',n,f,n.lower().split()[0] in LINK[ab].lower()))
                break
# dedupe named sources per state
ded=collections.OrderedDict()
for r in out:
    k=(r[0],r[1],r[2])
    if k not in ded: ded[k]=[r[0],r[1],r[2],{r[3]},r[4]]
    else: ded[k][3].add(r[3]); ded[k][4]=ded[k][4] or r[4]
R=[[a,b,c,' '.join(sorted(d)),'yes' if e else 'no'] for a,b,c,d,e in ded.values()]
with open('/home/user/Property-Tax/deliverables/citations/cited_in_text.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['state_or_section','kind','citation as written','text fields','matches a linked source or recorded authority for that state'])
    w.writerows(R)
c=collections.Counter((r[1],r[4]) for r in R); print(c)
pickle.dump(R,open('cited.pkl','wb'))
for r in R:
    if r[1]=='court case': print(r)
