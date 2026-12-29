import json,re,csv,html,collections,zipfile,glob,os
from urllib.parse import urlparse
R='/home/user/Property-Tax/'
D=json.load(open(R+'site/src/data/guide.json'))
H=json.load(open('guide_hits.json'))
O=json.load(open('other_urls.json'))
W=json.load(open('where.json'))
P=dict(l.split('|',1) for l in open('pub.txt').read().strip().split('\n'))
EV=json.load(open('transcript_ev.json'))
NAME={s['ab']:s['name'] for s in D['states']}
host=lambda u: urlparse(u).netloc.lower().removeprefix('www.')
FIELD={'res':'Sources','sources':'Sources','tt':'What taxpayer groups say','ttx':'cited-elsewhere analyses (data)','ttSilent':'groups checked, no report (data)','tntOut':'truth-in-taxation outcome (data)','refs':'Further reading'}
E={}
for u,p,c in H:
    e=E.setdefault(u,{'url':u,'title':'','pub':'','type':'','states':set(),'fields':set(),'pdate':'','level':''})
    fld=p[2] if p[0]=='states' else p[0]
    e['fields'].add(fld)
    if p[0]=='states': e['states'].add(p[1])
    if fld=='res':
        e['title']=e['title'] or c.get('t',''); e['type']=e['type'] or c.get('ty','')
    if fld in('tt','ttx','ttSilent'):
        if c.get('o'): e['pub']=c['o']
        if c.get('ti') and not e['title']: e['title']=c['ti']
        if c.get('d'): e['pdate']=c['d']
        if c.get('lv'): e['level']=c['lv']
        if not e['type']: e['type']='Free-market analysis'
    if fld=='refs': e['title']=e['title'] or c.get('t',''); e['type']=e['type'] or 'Site-wide reference'
AG=[('/opm/','Office of Policy and Management'),('financeandadmin','Finance and Administration Cabinet'),('governor','Office of the Governor'),('whitmer','Office of the Governor'),('dlgf','Department of Local Government Finance'),('dca/dlgs','Department of Community Affairs, Division of Local Government Services'),('pfrs','Division of Pensions and Benefits (Police and Firemen\'s Retirement System)'),('pensions','Division of Pensions and Benefits'),('treasury/taxation','Division of Taxation'),('treasury/omb','Office of Management and Budget'),('treasury','Department of the Treasury'),('state/elections','Division of Elections'),('elections','State Election Board'),('sos','Department of State'),('taxes','Department of Treasury (tax administration)'),('revenue','Department of Revenue'),('/dor/','Department of Revenue'),('education','Department of Education'),('/doe/','Department of Education'),('dbedt','Department of Business, Economic Development and Tourism'),('/biz/','Business Oregon'),('technical-information-release','Department of Revenue'),('info-details','Division of Local Services, Department of Revenue')]
STATEOF={'in.gov':'Indiana','nj.gov':'New Jersey','pa.gov':'Pennsylvania','michigan.gov':'Michigan','mass.gov':'Massachusetts','maine.gov':'Maine','oregon.gov':'Oregon','oklahoma.gov':'Oklahoma','kentucky.gov':'Kentucky','portal.ct.gov':'Connecticut','files.hawaii.gov':'Hawaii'}
def agency(u):
    h=host(u); 
    if h not in STATEOF: return ''
    pth=u.lower().split(h,1)[-1]
    for k,n in AG:
        if k in pth: return f'{STATEOF[h]} {n}'
    return ''
for e in E.values():
    if not e['pub']: e['pub']=agency(e['url']) or P.get(host(e['url']),host(e['url']))
    e['pub']=e['pub'].strip()
# legacy coverage
un=lambda s: html.unescape(s)
LEG=set(map(un,O['legacy index.html'])); XL=set(map(un,O['xlsx'])); AU=set(map(un,O['audit/redesign']))
for e in E.values():
    u=e['url']; e['legacy']=u in LEG; e['xlsx']=u in XL; e['audit']=u in AU
    pages=W.get(u,[])
    e['pages']=pages
    w=[]
    for ab in sorted(e['states']):
        secs=[]
        if 'res' in e['fields'] or 'sources' in e['fields']: secs.append('Sources')
        if e['fields'] & {'tt','ttx','ttSilent'}: secs.append('What taxpayer groups say')
        if 'tntOut' in e['fields']: secs.append('Protections when taxes go up')
        pg=f'/state/{ab.lower()}/'
        if pg in pages: w.append(f"{pg} ({', '.join(secs) or 'text'})")
        else: w.append(f"{pg} (in data only: {', '.join(sorted(FIELD.get(f,f) for f in e['fields']))})")
    if 'refs' in e['fields']: w.append('/research/ (Further reading)')
    e['where']='; '.join(w)
    e['tdate']=''
TD={}
for t,n,u,_ in EV:
    if n=='Bash' and u in E and u not in TD: TD[u]=t[:10]
for u,d in TD.items(): E[u]['tdate']=d
rows=sorted(E.values(),key=lambda e:(sorted(e['states'])[0] if e['states'] else 'ZZ',e['type'],e['title'].lower()))
# ---------- CSV
os.makedirs(R+'deliverables/citations',exist_ok=True)
with open(R+'deliverables/citations/sources.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['url','title','author_or_publisher','type','level','published','states_citing','data_fields','where_on_site','live_pages','in_legacy_site','in_original_matrix_xlsx','in_audit_files','fetch_date_recorded'])
    for e in rows: w.writerow([e['url'],e['title'],e['pub'],e['type'],e['level'],e['pdate'],' '.join(sorted(e['states'])),' '.join(sorted(e['fields'])),e['where'],' '.join(e['pages']),e['legacy'],e['xlsx'],e['audit'],e['tdate']])
# legal authorities
LA=[]
for s in D['states']:
    for k,v in s['f'].items():
        if v.get('a'): LA.append((s['ab'],k,v['a']))
with open(R+'deliverables/citations/legal_authorities.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['state','rule','authority (as recorded in the guide data)','where'])
    for ab,k,a in LA: w.writerow([ab,k,a,f'/state/{ab.lower()}/ data field f.{k}.a; not displayed on the live page'+('; shown in lab layout 3 at /lab/'+ab.lower()+'-3/' if ab in ('FL','HI','NE') else '')])
json.dump({'n':len(E),'la':len(LA)},open('counts.json','w'))
import pickle; pickle.dump((rows,LA),open('rows.pkl','wb'))
print(len(E),'sources',len(LA),'authorities')
print(collections.Counter(e['pub'] for e in rows).most_common(12))
print('only data', sum(1 for e in rows if 'in data only' in e['where']))
