import json,pickle,re,html,glob,collections,os,csv
R='/home/user/Property-Tax/'
D=json.load(open(R+'site/src/data/guide.json'))
NAME={s['ab']:s['name'] for s in D['states']}
rows,LA=pickle.load(open('rows.pkl','rb'))
LC={};CD=open('chkdate.txt').read().strip() if os.path.exists('chkdate.txt') else ''
if os.path.exists('linkcheck.tsv'):
    for l in open('linkcheck.tsv'):
        p=l.rstrip('\n').split('\t')
        if len(p)==2: LC[p[0]]=p[1].split(' ')[0]
def st(u):
    c=LC.get(u)
    if not c: return ''
    return {'200':'ok','206':'ok'}.get(c, {'000':'no response','403':'blocked to scripts (403)','404':'not found (404)','410':'gone (410)'}.get(c,'HTTP '+c))
md=[]; A=md.append
O=json.load(open('other_urls.json')); G={e['url'] for e in rows}
un=html.unescape
# removed URLs
pt={os.path.basename(f)[:2]:open(f).read() for f in glob.glob(R+'deliverables/audit-integration/patches/*.py')}
gone=sorted({un(u) for u in O['xlsx']+O['audit/redesign']}-G)
gone=[u for u in gone if not re.search(r'openxmlformats|purl.org|w3.org|§ion|\{u\}',u)]
def gstate(u):
    if 'S474' in u: return 'NC'
    for k,t in pt.items():
        if u in t or u.replace('&','&amp;') in t: return k
    for x in sorted(re.split(r'[/?=&-]',u),key=len,reverse=True):
        if len(x)<5 or re.fullmatch(r'(www\.)?[a-z.]+\.(gov|org|com|us)|https?:|section|Legislature|DocumentNumber|search_by_number\.php',x): continue
        hit=[k for k,t in pt.items() if x in t]
        if len(hit)==1: return hit[0]
    return ''
n=len(rows); nst=sum(len(e['states']) for e in rows)
A('# ATR Property Tax Guide: citation list')
A('')
A(f'Compiled {CD or "2026-12-29"} from the files that build the site. It lists every source the guide cites or draws on: the {n:,} documents linked from the state pages, the data series behind every figure, the legal authorities recorded for each rule, the organizations the text names as sources, the material you supplied, the sources used only in the layout lab, the design assets, and the sources that were consulted or removed and are not on the site.')
A('')
A('Each entry gives the author or publisher and where it applies on the site. Paths are site paths on https://propertytaxes.netlify.app (for example `/state/fl/`). The CSV files beside this one hold the same records in sortable form: `sources.csv` (one row per URL), `legal_authorities.csv` (one row per state and rule) and `named_in_text.csv`.')
A('')
A('## Contents')
for t in ['How the list was built and checked','1. Data series and methods','2. Material you supplied','3. Site-wide references and attributions','4. Sources by state','5. Legal authorities by state and rule','6. Organizations named in the text','7. Layout-lab sources','8. Design assets and services','9. Sources off the site: consulted or removed','10. Problems found while compiling']: A(f'- {t}')
A('')
A('## How the list was built and checked')
A('')
A(f'- **Extraction.** Every string in `site/src/data/guide.json` (the data the site is built from) was scanned for URLs, keeping the path where each was found. That gives {sum(1 for _ in rows):,} unique URLs cited {nst:,} times across the 50 states. Each URL\'s title, type and publication date come from the record that cites it (`res` for the Sources lists, `tt` for the taxpayer-group statements).')
A('- **Publisher.** For taxpayer-group statements the publisher is the group the data names. For every other URL it comes from the web domain, mapped by hand to the organization that runs it (498 domains). Where a copy is hosted by a third party (Justia, FindLaw, LegiScan, a law firm), the publisher named is the host and the title names the underlying document.')
A('- **Where it applies.** Every non-lab page of the built site (55 pages) was searched for each URL. A state\'s sources appear in the Sources chapter at the foot of its page, grouped by type; taxpayer-group statements appear in the chapter "What taxpayer groups say".')
A('- **Other corpora checked against it.** The legacy single-page site (`deliverables/index.html`, 1,432 URLs: all 1,427 plus fonts, atr.org and the site\'s own address), the legacy `data.json` (1,427, identical), your original matrix workbook (`50_State_Property_Tax_Matrix_REVISED_FINAL.xlsx`, 1,228 source URLs), the ChatGPT-audit integration files (`deliverables/audit-integration/`, 421 URLs), the redesign files, every source file of the Astro site (live and lab), and this session\'s transcript (Dec. 13 to Dec. 29, 2026: 3 web searches and 28 fetched addresses). Every URL found in those files appears in section 4 or section 9.')
if LC:
    from collections import Counter
    c=Counter(st(e['url']) for e in rows)
    A(f'- **Link check, {CD}.** Each of the {n:,} URLs was requested once from this session. Results: '+', '.join(f'{v:,} {k}' for k,v in c.most_common())+'. A 403 or no response usually comes from a site that refuses automated requests (many legislatures and news sites do), and such pages generally still open in a browser. The status of each URL is in its entry and in `sources.csv`.')
A('- **Dates.** Publication dates are given where the data records one (taxpayer-group statements). The research was frozen for the Dec. 13, 2026 build ("Research current as of December 13, 2026" on every page), and the audit integration ran a final link check that day. Retrieval dates for individual sources before Dec. 13 are not recorded in any file available to this session; the transcript from earlier sessions is not on this machine. Fetches made since Dec. 13 carry their date.')
A('')
A('## 1. Data series and methods')
A('')
A('| Series | Author or publisher | What the guide uses | Years | Where it applies |')
A('|---|---|---|---|---|')
DS=[
('Annual Survey of State and Local Government Finances, and Census of Governments finance files','U.S. Census Bureau','Property tax collected by the state and all local governments in each state (per person, and the U.S. total). Single-year figures other than Census years are sample estimates; states with a coefficient of variation of 10% or more are flagged (CA, IL, KS, NJ, PA, WA; Maine\'s series ends FY2023)','FY2002, FY2004 to FY2024 (no FY2003 state release)','Every state page: the record chart, "Has it worked?" verdict, per-person figures; `/research/` table (per person 2024, after inflation since 2002); `/compare/`; the home map; lab layouts H-1, H-2 and state layouts 2 to 5'),
('Population estimates (July 1)','U.S. Census Bureau','Residents, the denominator for per-person figures','2002 to 2024','Same pages as the per-person figures'),
('Consumer Price Index for All Urban Consumers (CPI-U), annual average','U.S. Bureau of Labor Statistics','Inflation adjustment for every "after inflation" figure and the inflation line on the record charts','2002 to 2024','Every state page; `/research/`; `/compare/`; home map; lab layouts'),
('State personal income','U.S. Bureau of Economic Analysis','Property tax as a share of personal income (`rec.ser.pi`)','2002 to 2024','Described on `/research/` (The record); stored in the data; not charted on the current live pages'),
('Price index for state and local government consumption expenditures and gross investment','U.S. Bureau of Economic Analysis','Cited for Nebraska\'s levy-limit inflation measure','as cited','`/state/ne/` text'),
('American Community Survey one-year estimates: median real estate taxes paid, owner-occupied homes (table B25103)','U.S. Census Bureau','The median homeowner bill and its change after inflation','2010 to 2024 (no standard 2020 release; 2005 to 2009 medians not comparable)','Described on `/research/`; cited in the CO, GA and KS text; charted in lab layouts H-3 and H-5 (U.S. median $3,211 in 2024)'),
('American Community Survey five-year estimates: aggregate real estate taxes paid (B25090) and aggregate value (B25082), owner-occupied homes','U.S. Census Bureau, computed by the guide with the Tax Foundation\'s method','Effective property tax rate on homes, each year (`tf.ser`)','five-year periods ending 2010 to 2024','Described on `/research/` (Effective rate, 2010 to 2024); lab layout H-5; not charted on the current live pages'),
('Property Taxes by State and County, 2026','Tax Foundation','Each state\'s effective rate on owner-occupied homes and its rank (1 = lowest)','2026 edition (2020 to 2024 ACS)','Every state page, key figures ("Effective rate on homes … Tax Foundation 2026"); the home map\'s state card; `/research/` definitions'),
('2026 State Tax Competitiveness Index (property tax component)','Tax Foundation','Ranks quoted in state text','2026','Text of `/state/` pages for CT, IA, IN, MA, MD, ME, MI, MN, MS, NC, ND, NE, NH, NJ, OH, OK, OR, PA, RI, SC, SD, TN, TX, UT'),
('State and Local Sales Tax Rates, Midyear 2026','Tax Foundation','Combined sales tax rates quoted in state text','midyear 2026','State text and Sources lists (AL, AR, AZ, CA, GA, IL, KS, LA, NC, NM, WA)'),
('2022 Census of Governments: organization tables (counts of local governments by type)','U.S. Census Bureau','Number of counties, municipalities, towns, school districts and special districts','2022','Every state page ("Local governments that tax"); `/research/` definitions; lab layout H-4'),
('2022 State and Local Government Finances (Table 1)','U.S. Census Bureau','Revenue mix: property tax share of local taxes, current charges share of local own-source revenue','FY2022','State text ("Loopholes, workarounds & has it worked?"); `/research/` definitions'),
('Significant Features of the Property Tax: summary tables on levy, rate, assessment, revenue-and-expenditure and truth-in-taxation limits','Lincoln Institute of Land Policy (with the George Washington Institute of Public Policy)','Cross-check of each state\'s limits','2022 tables; 2024 truth-in-taxation tables','Sources lists of most state pages (Research & associations)'),
('50-State Property Tax Comparison Study, 2024','Lincoln Institute of Land Policy and Minnesota Center for Fiscal Excellence','Large-city effective rates, as quoted by other sources','2024','`/state/mi/` (via the Mackinac Center) and `/state/ca/` (via the Tax Foundation)'),
('Save Our Homes assessment cap, yearly percentages','Florida Department of Revenue','The capped growth of a homestead\'s assessed value each year','1995 to 2026','Lab layout FL-1 (calculator) only'),
]
for r in DS: A('| '+' | '.join(r)+' |')
A('')
A('Verdict rule (the guide\'s own method, stated on `/research/`): Worked = property tax per person up 5% or less after inflation, FY2002 to FY2024; Partly = more than 5% but less than the U.S. (+25.9%); Failed = as much as the U.S. or more.')
A('')
A('## 2. Material you supplied')
A('')
A('| Material | Author | Where it applies |')
A('|---|---|---|')
A('| `50_State_Property_Tax_Matrix_REVISED_FINAL.xlsx`, the 50-state matrix (rules, definitions, sources, analyses) | You and ATR | The basis of every state page and the definitions on `/research/`; 1,201 of its 1,228 source URLs are on the site, and the 27 that are not are listed in section 9 |')
A('| ChatGPT 50-state audit | Produced with ChatGPT at your request and supplied to this project | Integrated Dec. 13, 2026 (Property-Tax commit d8d53a3). Each proposal applied or declined is recorded in `deliverables/audit-integration/decisions.md` and the per-state patch files. Its corrections run through the text of all 50 state pages |')
A('| Wording you wrote or edited (state text from the site editor, the guide title, the home map heading and caption, protected strings for KS, MO, NH, OR and WY) | You | Pages named in `site/scripts/protected.json`; the home page map heading ("Interactive 50-State Map") and caption |')
A('| Torch hero video and still (`hero-flame.mp4`, `.webm`, `.jpg`) | Supplied with your repository (committed Oct. 19, 2026); the original maker is not recorded in the repository | Home page; every lab home layout |')
A('| ATR logo (`atr-logo-white.svg`) and house-and-flame mark | Americans for Tax Reform | Site header on every page |')
A('')
A('## 3. Site-wide references and attributions')
A('')
A('- **Further reading on `/research/`:** Tax Foundation, "Property Tax Limitation Regimes: A Primer" (https://taxfoundation.org/research/all/state/property-tax-limitation-regimes-primer/); U.S. Census Bureau, 2022 Census of Governments (https://www.census.gov/data/tables/2022/econ/gus/2022-governments.html); U.S. Census Bureau, 2022 State and Local Government Finances, Table 1 (https://www2.census.gov/programs-surveys/gov-finances/tables/2022/22slsstab1.xlsx).')
A('- **`/research/` definitions** name the Census Bureau (Census of Governments; Annual Survey of State and Local Government Finances; July 1 population estimates; American Community Survey tables B25090 and B25082), the BLS (CPI-U), BEA (personal income) and the Tax Foundation (2026 rates and ranks). The free-market analyses definition names State Policy Network affiliates, state taxpayer associations, Americans for Prosperity chapters, Republican legislative caucuses, the Tax Foundation, ALEC, Americans for Tax Reform, Reason, Cato and Common Sense Institute as the groups searched.')
A('- **About ATR** (footer of `/research/`): "Americans for Tax Reform is a taxpayer advocacy group founded by Grover Norquist in 1985, at the request of President Ronald Reagan." Source: ATR\'s own description.')
A('- **2026 ballot page (`/ballot/`):** the measures table, the related measures and the measures that missed the ballot come from the state records in section 4 (each state\'s Ballot information, State government and News sources).')
A('')
A('## 4. Sources by state')
A('')
A('Format: **Publisher**, *title* (type; published date where recorded). Link status from the check above. "Also cited by" lists other states whose pages link the same document.')
A('')
by=collections.defaultdict(list)
for e in rows:
    for ab in e['states']: by[ab].append(e)
for ab in sorted(by,key=lambda a:NAME[a]):
    es=by[ab]; A(f'### {NAME[ab]} (`/state/{ab.lower()}/`): {len(es)} sources'); A('')
    g=collections.defaultdict(list)
    for e in es: g[e['type'] or 'Other'].append(e)
    for ty in sorted(g):
        A(f'**{ty}**'); A('')
        for e in sorted(g[ty],key=lambda e:(e['pub'].lower(),e['title'].lower())):
            sec=[]
            if 'tt' in e['fields']: sec.append('What taxpayer groups say')
            if 'res' in e['fields']: sec.append('Sources')
            if not sec: sec.append('in data only, not displayed')
            oth=sorted(e['states']-{ab})
            t=e['title'].replace('|','/') or '(untitled)'
            bits=[ty]+([e['pdate']] if e['pdate'] else [])
            line=f"- **{e['pub']}**, *{t}* ({'; '.join(bits)}). {', '.join(sec)}."
            if oth: line+=' Also cited by '+', '.join(oth)+'.'
            if st(e['url']): line+=f" Link: {st(e['url'])}."
            line+=f" <{e['url']}>"
            A(line)
        A('')
A('## 5. Legal authorities by state and rule')
A('')
A('The guide records the constitutional provisions, statutes and session laws behind each rule in a field the live state pages do not display (the rule rows show the status and explanation only). They appear on screen only in lab layout 3 (`/lab/fl-3/`, `/lab/hi-3/`, `/lab/ne-3/`). Most are also linked from the state\'s Sources list under Constitution & statutes.')
A('')
LAB={'spending':'Spending limit','levy':'Levy limit','assessment':'Assessment cap','rate':'Rate cap','tnt':'Truth in taxation','rollback':'Rollback','supermajority':'Supermajority','november':'November ballot','use_restrictions':'Use restrictions','schools':'Schools covered','homestead':'Homestead exemption','credits':'Credits and circuit breakers','subsidies':'State subsidies','statewide':'Statewide property tax'}
cur=None
for ab,k,a in sorted(LA,key=lambda x:(NAME[x[0]],x[1])):
    if ab!=cur: cur=ab; A(f'\n**{NAME[ab]}**\n')
    A(f'- {LAB.get(k,k)}: {a}')
A('')
A('## 6. Organizations named in the text')
A('')
A('Organizations, publications and official bodies the state text names, usually as the source of a figure, finding or ruling. Found by scanning every text field for names ending in words such as Institute, Foundation, Center, Association, Bureau, Commission, Office, Court, Survey or Index. A name in this list is mentioned in the text; most also have a linked source in section 4. Funds, councils and boards that appear only as actors are left out. Full list with counts: `named_in_text.csv`.')
A('')
PO=json.load(open('prose_orgs.json'))
BAD=re.compile(r'\b(Fund|Funds|City Council|County Council|Metro Council|Since|BREC)\b|^(State Board|Tax Commission|Tax Commissioner|Legislative Council|City Council|Commissioner)$')
keep={k:v for k,v in PO.items() if not BAD.search(k) and not k.lower().startswith('the ')}
with open(R+'deliverables/citations/named_in_text.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['name','mentions','where (state pages or site sections)'])
    for k,v in sorted(keep.items(),key=lambda x:-x[1][0]): w.writerow([k,v[0],' '.join(v[1])])
for k,v in sorted(keep.items(),key=lambda x:(-x[1][0],x[0])):
    if v[0]>=2: A(f"- {k} ({v[0]}): "+', '.join(('/state/'+x.lower()+'/') if x in NAME else ('/research/ definitions' if x=='defs' else '/'+x+'/') for x in v[1]))
A(f'\n{sum(1 for v in keep.values() if v[0]<2)} further names mentioned once are in `named_in_text.csv`.')
A('')
A('## 7. Layout-lab sources')
A('')
A('The lab pages (`/lab/…`, on the preview branch only) draw on the same data as the live site plus:')
A('')
A('- **Florida Department of Revenue**, *Save Our Homes* (yearly assessment-cap percentages). Fetched 2026-12-28. Used in `/lab/fl-1/` (calculator). https://floridarevenue.com/property/Documents/SaveOurHomes.pdf')
A('- **Florida Statutes §193.1555** (10% cap on non-homestead residential assessments from 2009), as recorded in the Florida rule text; used in `/lab/fl-1/`.')
A('- **The guide\'s own Florida rule text and authorities** (sections 4 and 5), used in `/lab/fl-2/` to `/lab/fl-5/`, and the same for HI, NE, ME, AZ and IL.')
A('- Home layouts `/lab/home-1/` to `/lab/home-5/` use the series in section 1 (Census finances, CPI-U, ACS medians, ACS five-year effective rates, 2022 Census of Governments counts). Layout H-4\'s note on Alaska, Hawaii, Maryland and North Carolina schools comes from those states\' "Schools covered" rule text.')
A('')
A('## 8. Design assets and services')
A('')
A('| Asset | Author or publisher | Where |')
A('|---|---|---|')
A('| Zilla Slab 700 | Typotheque for Mozilla (SIL Open Font License), from Google Fonts; fetched 2026-12-25 and self-hosted | Display headings, every page |')
A('| Spectral 400, 400 italic, 500 | Production Type (SIL Open Font License), from Google Fonts; fetched 2026-12-25 and self-hosted | Body text, every page |')
A('| Libre Franklin | Impallari Type (SIL Open Font License), from Google Fonts; fetched 2026-12-25 and self-hosted | Labels, tables and figures, every page |')
A('| 50-state tile map (one square per state, positions in the site code) | Drawn by the site; no outside source | Home page map; lab home layouts |\n| State outlines (`geo`, pre-projected SVG paths) | Carried over from the legacy single-page site; the source is not recorded in the repository. Not drawn by the current site | Legacy site only |')
A('| atr.org styles and type (studied for the ATR edition) | Americans for Tax Reform; fetched 2026-12-24 for reference, nothing copied into the site | Header and colour choices |')
A('| Astro, React, Playwright, axe-core | Open-source projects (Astro Technology Company; Meta; Microsoft; Deque) | Build, interaction and testing; not cited on the site |')
A('| Hosting | Netlify | https://propertytaxes.netlify.app |')
A('')
A('## 9. Sources off the site: consulted or removed')
A('')
A('**Fetched or searched in this session and not cited.**')
A('')
A('- 2026-12-13: web searches "Wyoming Initiative 1 property tax results November 2026 votes against" and "Wyoming 4% property tax cap lawsuit Board of Equalization ruling Hibben". The results led to Cowboy State Daily and WyoFile articles that are cited on `/state/wy/`.')
A('- 2026-12-13: Wyoming Legislature enrolled acts 2024 HB 45, 2025 SF 69 and 2026 HB 45 (https://wyoleg.gov/2024/Enroll/HB0045.pdf and the like), read to check the Wyoming text.')
A('- 2026-12-13: Georgia State University Center for State and Local Finance, HB 581 opt-out analysis (https://cslf.gsu.edu/files/2025/07/cslf2501v2.pdf), proposed by the audit and dropped because the address returned 404 at the final link check.')
A('- 2026-12-13: Talbot County, Maryland, FY27 budget press release (https://www.talbotcountymd.gov/press-releases/council-highlights-fy27-budget-introduction), dropped for the same reason.')
A('- 2026-12-28: web search "Florida Department of Revenue Save Our Homes cap history percentage by year table"; Sarasota County Property Appraiser, Save Our Homes history chart (https://files.scpafl.org/files/Public/HISTORICALVALUES/SOHHistoryChart.pdf), read as a cross-check of the DOR table and not used.')
A('')
A('**In your original matrix or the audit files, removed from the site.** The audit integration (Dec. 13, 2026) replaced or dropped addresses that no longer worked and one miscited statute (Ohio R.C. 1313.36, a receivership section). The patch file named after each entry records the change; entries marked "original matrix only" were left out when the site data was built from the matrix, and no file records why.')
A('')
for u in gone:
    s=gstate(u); A(f'- {u}' + (f' ({NAME.get(s,s)}; see `deliverables/audit-integration/patches/{s}.py`)' if s else ' (original matrix only; not carried into the site data)'))
A('')
A('## 10. Problems found while compiling')
A('')
SL=[e for e in rows if re.fullmatch(r'[a-z0-9]+(-[a-z0-9]+)+',e['title'] or '')]
A(f'- {len(SL)} Sources titles are web-address slugs (for example "should-we-make-property-tax-hikes-easier-part-two"). The methods note says titles come from the address when a page blocks automated reading, but the hyphenated form reads as a fault on the page. Fixed in the code review (Part 4): they now display as plain titles.')
od=[e for e in rows if 'in data only' in e['where']]
A(f'- {len(od)} URLs are in the data but on no page: '+'; '.join(f"{e['pub']} ({'/'.join(sorted(e['states']))})" for e in od)+'. They sit in the "checked, no report since 2021" and cited-elsewhere lists, which the live state page does not render.')
if LC:
    bad=[e for e in rows if LC.get(e['url']) in ('404','410')]
    A(f'- {len(bad)} URLs returned 404 or 410 on {CD}. They are listed in `sources.csv` (column link_status); the code review (Part 4) replaces those with a known successor.')
open(R+'deliverables/citations/CITATIONS.md','w').write('\n'.join(md)+'\n')
# add link status to sources.csv
rs=list(csv.reader(open(R+'deliverables/citations/sources.csv')))
if LC and 'link_status' not in rs[0]:
    rs[0]+=['link_status','link_checked']
    for r in rs[1:]: r+=[LC.get(r[0],''),CD]
    csv.writer(open(R+'deliverables/citations/sources.csv','w',newline='')).writerows(rs)
print(len(md),'lines', os.path.getsize(R+'deliverables/citations/CITATIONS.md'),'bytes', 'slugs',len(SL),'gone',len(gone))
