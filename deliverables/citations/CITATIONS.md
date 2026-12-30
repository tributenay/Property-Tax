# ATR Property Tax Guide: citation list

Compiled 2026-12-29 from the files that build the site. It lists every source the guide cites or draws on: the 1,426 documents linked from the state pages, the data series behind every figure, the legal authorities recorded for each rule, the organizations the text names as sources, the material you supplied, the sources used only in the layout lab, the design assets, and the sources that were consulted or removed and are not on the site.

Each entry gives the author or publisher and where it applies on the site. Paths are site paths on https://propertytaxes.netlify.app (for example `/state/fl/`). The CSV files beside this one hold the same records in sortable form: `sources.csv` (one row per URL), `legal_authorities.csv` (one row per state and rule), `named_in_text.csv` (organizations) and `cited_in_text.csv` (court cases, bills, session laws, statutes and ballot measures the text cites).

## Contents
- How the list was built and checked
- 1. Data series and methods
- 2. Material you supplied
- 3. Site-wide references and attributions
- 4. Sources by state
- 5. Legal authorities by state and rule
- 6. Organizations named in the text
- 6a. Citations in the text without a linked document
- 7. Layout-lab sources
- 8. Design assets and services
- 9. Sources off the site: consulted or removed
- 10. Problems found while compiling

## How the list was built and checked

- **Extraction.** Every string in `site/src/data/guide.json` (the data the site is built from) was scanned for URLs, keeping the path where each was found. That gives 1,426 unique URLs cited 1,544 times across the 50 states. Each URL's title, type and publication date come from the record that cites it (`res` for the Sources lists, `tt` for the taxpayer-group statements).
- **Publisher.** For taxpayer-group statements the publisher is the group the data names. For every other URL it comes from the web domain, mapped by hand to the organization that runs it (501 domains; for state portals such as in.gov and nj.gov, the agency is taken from the first part of the path). Where a copy is hosted by a third party (Justia, FindLaw, LegiScan, a law firm), the publisher named is the host and the title names the underlying document.
- **Where it applies.** Every non-lab page of the built site (55 pages) was searched for each URL. A state's sources appear in the Sources chapter at the foot of its page, grouped by type; taxpayer-group statements, with the items cited elsewhere in the research and the groups checked with nothing since 2021, appear in the chapter "What taxpayer groups say"; truth-in-taxation outcomes appear under "Protections when taxes go up".
- **Other corpora checked against it.** The legacy single-page site (`deliverables/index.html`, 1,432 URLs: the 1,427 source addresses the site carried before the code review, plus fonts, atr.org and the site's own address), the legacy `data.json` (the same 1,427; the code review then replaced five addresses and merged one duplicate, leaving 1,426 on the site, as section 10 lists), your original matrix workbook (`50_State_Property_Tax_Matrix_REVISED_FINAL.xlsx`, 1,228 source URLs), the ChatGPT-audit integration files (`deliverables/audit-integration/`, 421 URLs), the redesign files, every source file of the Astro site (live and lab), and this session's full transcript (Dec. 13 to Dec. 29, 2026), scanned line by line for every web address in messages, tool calls and tool results: 12 web searches returning 190 results not cited, plus pages read with the fetch and shell tools. Every source URL found in those files appears in section 4 or section 9. Transcripts of sessions before Dec. 13 are not on this machine, so sources consulted then and never cited cannot be listed.
- **Link check, 2026-12-29.** Each of the 1,426 URLs was requested once from this session. Results: 1,310 ok, 73 blocked to scripts (403), 27 no response, 4 not found (404), 4 HTTP 429, 2 HTTP 530, 2 HTTP 500, 1 HTTP 202, 1 HTTP 511, 1 HTTP 301, 1 HTTP 503. A 403 or no response usually comes from a site that refuses automated requests (many legislatures and news sites do), and such pages generally still open in a browser. The status of each URL is in its entry and in `sources.csv`.
- **Dates.** Publication dates are given where the data records one (taxpayer-group statements). The research was frozen for the Dec. 13, 2026 build ("Research current as of December 13, 2026" on every page), and the audit integration ran a final link check that day. Retrieval dates for individual sources before Dec. 13 are not recorded in any file available to this session; the transcript from earlier sessions is not on this machine. Fetches made since Dec. 13 carry their date.

## 1. Data series and methods

| Series | Author or publisher | What the guide uses | Years | Where it applies |
|---|---|---|---|---|
| Annual Survey of State and Local Government Finances, and Census of Governments finance files | U.S. Census Bureau | Property tax collected by the state and all local governments in each state (per person, and the U.S. total). Single-year figures other than Census years are sample estimates; states with a coefficient of variation of 10% or more are flagged (CA, IL, KS, NJ, PA, WA; Maine's series ends FY2023) | FY2002, FY2004 to FY2024 (no FY2003 state release) | Every state page: the record chart, "Has it worked?" verdict, per-person figures; `/research/` table (per person 2024, after inflation since 2002); `/compare/`; the home map; lab layouts H-1, H-2 and state layouts 2 to 5 |
| Population estimates (July 1) | U.S. Census Bureau | Residents, the denominator for per-person figures | 2002 to 2024 | Same pages as the per-person figures |
| Consumer Price Index for All Urban Consumers (CPI-U), annual average | U.S. Bureau of Labor Statistics | Inflation adjustment for every "after inflation" figure and the inflation line on the record charts | 2002 to 2024 | Every state page; `/research/`; `/compare/`; home map; lab layouts |
| State personal income | U.S. Bureau of Economic Analysis | Property tax as a share of personal income (`rec.ser.pi`) | 2002 to 2024 | Described on `/research/` (The record); stored in the data; not charted on the current live pages |
| Price index for state and local government consumption expenditures and gross investment | U.S. Bureau of Economic Analysis | Cited for Nebraska's levy-limit inflation measure | as cited | `/state/ne/` text |
| American Community Survey one-year estimates: median real estate taxes paid by owner-occupied homes (the site names the survey; the table number is not recorded in its files) | U.S. Census Bureau | The median homeowner bill and its change after inflation | 2010 to 2024 (no standard 2020 release; 2005 to 2009 medians not comparable) | Described on `/research/`; cited in the CO, GA and KS text; charted in lab layouts H-3 and H-5 (U.S. median $3,211 in 2024) |
| American Community Survey five-year estimates: aggregate real estate taxes paid (B25090) and aggregate value (B25082), owner-occupied homes | U.S. Census Bureau, computed by the guide with the Tax Foundation's method | Effective property tax rate on homes, each year (`tf.ser`) | five-year periods ending 2010 to 2024 | Described on `/research/` (Effective rate, 2010 to 2024); lab layout H-5; not charted on the current live pages |
| Property Taxes by State and County, 2026 | Tax Foundation | Each state's effective rate on owner-occupied homes and its rank (1 = lowest) | 2026 edition (2020 to 2024 ACS) | Every state page, key figures ("Effective rate on homes … Tax Foundation 2026"); the home map's state card; `/research/` definitions |
| 2026 State Tax Competitiveness Index (property tax component) | Tax Foundation | Ranks quoted in state text | 2026 | Text of `/state/` pages for CT, IA, IN, MA, MD, ME, MI, MN, MS, NC, ND, NE, NH, NJ, OH, OK, OR, PA, RI, SC, SD, TN, TX, UT |
| State and Local Sales Tax Rates, Midyear 2026 | Tax Foundation | Combined sales tax rates quoted in state text | midyear 2026 | State text and Sources lists (AL, AR, AZ, CA, GA, IL, KS, LA, NC, NM, WA) |
| 2022 Census of Governments: organization tables (counts of local governments by type) | U.S. Census Bureau | Number of counties, municipalities, towns, school districts and special districts | 2022 | Every state page ("Local governments that tax"); `/research/` definitions; lab layout H-4 |
| 2022 State and Local Government Finances (Table 1) | U.S. Census Bureau | Revenue mix: property tax share of local taxes, current charges share of local own-source revenue | FY2022 | State text ("Loopholes, workarounds & has it worked?"); `/research/` definitions |
| Significant Features of the Property Tax: summary tables on levy, rate, assessment, revenue-and-expenditure and truth-in-taxation limits | Lincoln Institute of Land Policy | Cross-check of each state's limits | 2022 tables; 2024 truth-in-taxation tables | Sources lists of most state pages (Research & associations) |
| The Lincoln Institute's 2024 comparison of large-city effective rates, as the text names it (full title and any co-author not recorded in the site's files) | Lincoln Institute of Land Policy | Large-city effective rates, as quoted by other sources | 2024 | `/state/mi/` (via the Mackinac Center) and `/state/ca/` (via the Tax Foundation) |
| Save Our Homes assessment cap, yearly percentages | Florida Department of Revenue | The capped growth of a homestead's assessed value each year | 1995 to 2026 | Lab layout FL-1 (calculator) only |

Verdict rule (the guide's own method, stated on `/research/`): Worked = property tax per person up 5% or less after inflation, FY2002 to FY2024; Partly = more than 5% but less than the U.S. (+25.9%); Failed = as much as the U.S. or more.

## 2. Material you supplied

| Material | Author | Where it applies |
|---|---|---|
| `50_State_Property_Tax_Matrix_REVISED_FINAL.xlsx`, the 50-state matrix (rules, definitions, sources, analyses) | Supplied by you (the file's author field is blank; created 2026-06-01) | The basis of every state page and the definitions on `/research/`; 1,201 of its 1,228 source URLs are on the site, and the rest are listed in section 9 |
| ChatGPT 50-state audit | Produced with ChatGPT at your request and supplied to this project | Integrated Dec. 13, 2026 (Property-Tax commit d8d53a3). Each proposal applied or declined is recorded in `deliverables/audit-integration/decisions.md` and the per-state patch files. Its corrections run through the text of all 50 state pages |
| Wording you wrote or edited (state text from the site editor, the guide title, the home map heading and caption, protected strings for KS, MO, NH, OR and WY) | You | Pages named in `site/scripts/protected.json`; the home page map heading ("Interactive 50-State Map") and caption |
| Torch hero video and still (`hero-flame.mp4`, `.webm`, `.jpg`) | Supplied with your repository (committed Oct. 19, 2026); the original maker is not recorded in the repository | Home page; every lab home layout |
| ATR logo (`atr-logo-white.svg`) and house-and-flame mark | Americans for Tax Reform | Site header on every page |

## 3. Site-wide references and attributions

- **Further reading on `/research/`:** Tax Foundation, "Property Tax Limitation Regimes: A Primer" (https://taxfoundation.org/research/all/state/property-tax-limitation-regimes-primer/); U.S. Census Bureau, 2022 Census of Governments (https://www.census.gov/data/tables/2022/econ/gus/2022-governments.html); U.S. Census Bureau, 2022 State and Local Government Finances, Table 1 (https://www2.census.gov/programs-surveys/gov-finances/tables/2022/22slsstab1.xlsx).
- **`/research/` definitions** name the Census Bureau (Census of Governments; Annual Survey of State and Local Government Finances; July 1 population estimates; American Community Survey tables B25090 and B25082), the BLS (CPI-U), BEA (personal income) and the Tax Foundation (2026 rates and ranks). The free-market analyses definition names State Policy Network affiliates, state taxpayer associations, Americans for Prosperity chapters, Republican legislative caucuses, the Tax Foundation, ALEC, Americans for Tax Reform, Reason, Cato and Common Sense Institute as the groups searched.
- **About ATR** (footer of `/research/`): "Americans for Tax Reform is a taxpayer advocacy group founded by Grover Norquist in 1985, at the request of President Ronald Reagan." Source: ATR's own description.
- **2026 ballot page (`/ballot/`):** the measures table, the related measures and the measures that missed the ballot come from the state records in section 4 (each state's Ballot information, State government and News sources).

## 4. Sources by state

Format: **Publisher**, *title* (type; published date where recorded). Link status from the check above. "Also cited by" lists other states whose pages link the same document.

### Alabama (`/state/al/`): 22 sources

**Bills & legislative documents**

- **Alabama Legislature (ALISON bill system)**, *HB 155, Act 2026-598 (enrolled)* (Bills & legislative documents). Sources. Link: ok. <https://alison.legislature.state.al.us/files/pdf/SearchableInstruments/2026RS/HB155-enr.pdf>
- **Alabama Legislature (ALISON bill system)**, *HB 167 (2026), as introduced* (Bills & legislative documents). Sources. Link: ok. <https://alison.legislature.state.al.us/files/pdf/SearchableInstruments/2026RS/HB167-int.pdf>
- **Alabama Legislature (ALISON bill system)**, *HB 310 (2026), Limestone County senior freeze, enrolled* (Bills & legislative documents). Sources. Link: ok. <https://alison.legislature.state.al.us/files/pdf/SearchableInstruments/2026RS/HB310-enr.pdf>
- **LegiScan**, *HB 167 (2026), final bill history* (Bills & legislative documents). Sources. Link: blocked to scripts (403). <https://legiscan.com/AL/bill/HB167/2026>

**Courts & legal codes**

- **Alabama Legislature (ALISON bill system)**, *Ala. Const. §269, special county school tax* (Courts & legal codes). Sources. Link: ok. <https://alison.legislature.state.al.us/constitution?section=269>
- **Justia (copies of state codes)**, *Ala. Const. §217 (Amendment 373, Lid Bill), Justia* (Courts & legal codes). Sources. Link: blocked to scripts (403). <https://law.justia.com/constitution/alabama/CA-888542.html>

**Federal government & data**

- **U.S. Census Bureau**, *Census Bureau, State and Local Government Finances, FY2022 (Table 1)* (Federal government & data). Sources. Also cited by AR, IA, KS, KY, LA, MA, MD, ME, MI, MN, MO, MS, MT, NC, ND, NE, NH, NJ, NM, NV, NY, OH, OK, OR, PA, RI, SC, SD, TN, TX, UT, VA, VT, WA, WI, WV, WY. Link: ok. <https://www2.census.gov/programs-surveys/gov-finances/tables/2022/22slsstab1.xlsx>

**Free-market analysis**

- **1819 News (launched by the Alabama Policy Institute)**, *Ainsworth on new property tax cap: ‘We don’t want anybody to get gouged’* (Free-market analysis; Aug. 14, 2024). What taxpayer groups say. Link: ok. <https://1819news.com/news/item/ainsworth-on-new-property-tax-cap-we-dont-want-anybody-to-get-gouged>
- **1819 News (launched by the Alabama Policy Institute)**, *Alabama's 7% property tax reappraisal cap expires in 2027 — Will lawmakers extend it?* (Free-market analysis; Aug. 22, 2026). What taxpayer groups say, Sources. Link: ok. <https://1819news.com/news/item/alabamas-7-property-tax-reappraisal-cap-expires-in-2027-will-lawmakers-extend-it>
- **Alabama Policy Institute**, *Alabama Policy Institute Launches Landmark Alabama Tax Relief Report: A Multi-Phase Roadmap for Economic Growth and Fiscal Discipline* (Free-market analysis; July 15, 2026). What taxpayer groups say. Link: ok. <https://alabamapolicy.org/2026/07/15/alabama-policy-institute-launches-landmark-alabama-tax-relief-report-a-multi-phase-roadmap-for-economic-growth-and-fiscal-discipline/>
- **Alabama Policy Institute**, *API: Top 10 Things the AL Legislature Should Accomplish in 2024* (Free-market analysis; Feb. 5, 2024). What taxpayer groups say, Sources. Link: ok. <https://alabamapolicy.org/2024/02/05/api-top-10-things-the-al-legislature-should-accomplish-in-2024/>
- **Tax Foundation**, *Alabama's 2025 Legislative Session Advances Pro-Growth Tax Reforms* (Free-market analysis; July 9, 2025). What taxpayer groups say. Link: ok. <https://taxfoundation.org/blog/alabama-tax-reform-relief-2025/>

**Free-market groups & GOP caucuses**

- **Tax Foundation**, *Tax Foundation, State and Local Sales Tax Rates, Midyear 2026* (Free-market groups & GOP caucuses). Sources. Also cited by AR, AZ, CA, GA, IL, KS, LA, NC, NM, WA. Link: ok. <https://taxfoundation.org/data/all/state/2026-sales-tax-rates-midyear/>

**Local government**

- **Tuscaloosa County, Alabama**, *Tuscaloosa County, 2026 valuation notice FAQ* (Local government). Sources. Link: ok. <https://www.tuscco.com/wp-content/uploads/2026/05/Insert-for-2026-Valuation-Notices-CAP-Doc-3-1.pdf>

**News**

- **Alabama Political Reporter**, *Tuscaloosa residents reject property tax increase for schools* (News). Sources. Link: ok. <https://www.alreporter.com/2024/09/25/tuscaloosa-residents-reject-property-tax-increase-for-schools/>
- **FOX10 News (Mobile)**, *Decision 2026: Alabama sample ballots now available for Nov. 3 election* (News). Sources. Link: ok. <https://www.fox10tv.com/2026/09/14/decision-2026-alabama-sample-ballots-now-available-nov-3-election/>

**Research & associations**

- **Alabama State Bar**, *Alabama State Bar, 2026 tax legislation tracker (March 20)* (Research & associations). Sources. Link: ok. <https://www.alabar.org/assets/2026/03/Tax-3.20.26.pdf>
- **Lincoln Institute of Land Policy**, *Alabama Legislature, Ad Valorem Tax Guide (2021; Lincoln Institute copy)* (Research & associations). Sources. Link: ok. <https://www.lincolninst.edu/app/uploads/legacy-files/gwipp/upload/sources/Alabama/2021/al_ad_valorem_tax_guide.pdf>
- **Lincoln Institute of Land Policy**, *Lincoln Institute, property tax rate limits summary tables (2022)* (Research & associations). Sources. Also cited by FL, IA, ID, KS, KY, LA, MA, MI, MO. Link: ok. <https://apps.lincolninst.edu/uploads/summary-tables/rate-limits-summary-tables/rate-limits-2022-4.xlsx>

**State government**

- **Alabama Department of Revenue**, *7% Cap Information - HB73 (Act 2024-344)* (State government). Sources. Link: ok. <https://www.revenue.alabama.gov/property-tax/7-cap-information-hb73-act-2024-344/>
- **Alabama Department of Revenue**, *HB 73, Act 2024-344 (enrolled)* (State government). Sources. Link: ok. <https://www.revenue.alabama.gov/wp-content/uploads/2025/03/HB73.pdf>
- **Alabama Department of Revenue**, *Homestead Exemptions* (State government). Sources. Link: ok. <https://www.revenue.alabama.gov/property-tax/homestead-exemptions/>

### Alaska (`/state/ak/`): 27 sources

**Ballot information**

- **The Ballot Brief**, *Alaska Ballot Measures 2026: All 3 Statewide Measures Explained* (Ballot information). Sources. Link: blocked to scripts (403). <https://theballotbrief.com/measures/alaska>

**Bills & legislative documents**

- **Alaska State Legislature**, *HB 13, ch. 25 SLA 2026 (enrolled)* (Bills & legislative documents). Sources. Link: ok. <https://www.akleg.gov/PDF/34/Bills/HB0013Z.PDF>
- **Alaska State Legislature**, *HB 169 (34th Legislature), bill history* (Bills & legislative documents). Sources. Link: ok. <https://www.akleg.gov/basis/Bill/Detail/34?Root=HB%20169>
- **Alaska State Legislature**, *HB 169, as introduced* (Bills & legislative documents). Sources. Link: ok. <https://www.akleg.gov/pdf/34/Bills/HB0169A.pdf>
- **Alaska State Legislature**, *SB 200 (enrolled)* (Bills & legislative documents). Sources. Link: ok. <https://www.akleg.gov/PDF/34/Bills/SB0200Z.PDF>
- **Alaska State Legislature**, *SB 259 (34th Legislature), bill history* (Bills & legislative documents). Sources. Link: ok. <https://www.akleg.gov/basis/Bill/Detail/34?Root=SB%20259>

**Constitution & statutes**

- **Alaska State Legislature**, *AS 29.45.090, municipal tax limits* (Constitution & statutes). Sources. Link: ok. <https://www.akleg.gov/basis/statutes.asp#29.45.090>
- **Alaska State Legislature**, *AS 43.56.010, oil and gas property tax* (Constitution & statutes). Sources. Link: ok. <https://www.akleg.gov/basis/statutes.asp#43.56>

**Courts & legal codes**

- **Justia (copies of state codes)**, *AS 29.45.090 (Justia)* (Courts & legal codes). Sources. Link: blocked to scripts (403). <https://law.justia.com/codes/alaska/title-29/chapter-45/article-1/section-29-45-090/>

**Free-market analysis**

- **Alaska Policy Forum**, *Alaska Property Taxes, Ranked* (Free-market analysis; Aug. 3, 2022). What taxpayer groups say. Link: ok. <https://alaskapolicyforum.org/2022/08/alaska-property-taxes-ranked/>
- **Alaska Policy Forum**, *Testimony: Oppose New Property Taxes* (Free-market analysis; June 8, 2023; testimony dated April 18, 2023). What taxpayer groups say, Sources. Link: ok. <https://alaskapolicyforum.org/2023/06/testimony-tax-blighted-property/>
- **Alaska Policy Forum and Tax Foundation**, *Economic Implications of an Alaska Income Tax or Its Alternatives* (Free-market analysis; Oct. 4, 2022). What taxpayer groups say. Link: ok. <https://alaskapolicyforum.org/2022/10/economic-implications-of-an-alaska-income-tax-or-its-alternatives/>

**Local government**

- **Matanuska-Susitna Borough (Alaska)**, *Whistle Stop Mat-Su: The New Tax Cap?* (Local government). Sources. Link: ok. <https://matsugov.us/news/whistle-stop-mat-su-on-the-new-tax-cap>
- **Municipality of Anchorage**, *2026 Property Taxes Fact Sheet* (Local government). Sources. Link: not found (404). <https://www.muni.org/Departments/Assembly/SiteAssets/Pages/FOCUS-Budget-and-Taxes/2026%20Property%20Taxes%20Fact%20Sheet.pdf>
- **Municipality of Anchorage**, *Anchorage AIM 8-2025, sales tax proposal crosswalk (AO 2024-105)* (Local government). Sources. Link: not found (404). <https://muni.org/Departments/Assembly/Documents/AIM%208-2025.pdf>
- **Municipality of Anchorage**, *Draft Anchorage resolution on property tax escalation limits (Sulte, Feb. 25, 2025)* (Local government). Sources. Link: not found (404). <https://muni.org/Departments/Assembly/Documents/DRAFT%20AR%20re%20Property%20Tax%20Excalation%20Limitations.pdf>

**News**

- **Alaska Public Media**, *Anchorage election night, April 2016 (Alaska Public Media)* (News). Sources. Link: ok. <https://alaskapublic.org/news/2016-04-06/anchorage-election-night-ends-with-two-races-still-undecided>
- **Alaska's News Source (KTUU)**, *Anchorage sales tax proposal postponed indefinitely by Assembly Tuesday night* (News). Sources. Link: ok. <https://www.alaskasnewssource.com/2025/03/19/anchorage-sales-tax-proposal-go-before-voters-tuesday-night>
- **Alaska's News Source (KTUU)**, *City of Fairbanks establishes tax rate for the current year* (News). Sources. Link: ok. <https://www.alaskasnewssource.com/2026/06/13/city-fairbanks-establishes-tax-rate-current-year/>
- **Alaska's News Source (KTUU)**, *Fairbanks borough assembly passes FY27 budget with no increase to the mill rate* (News). Sources. Link: ok. <https://www.alaskasnewssource.com/2026/05/31/fairbanks-borough-assembly-passes-fy27-budget-with-no-increase-mill-rate/>
- **Alaska's News Source (KTUU)**, *We do the math: sales tax vs property taxes* (News). Sources. Link: ok. <https://www.alaskasnewssource.com/2026/01/10/we-do-math-sales-tax-vs-property-taxes-which-saves-you-more-money/>
- **Anchorage Daily News**, *3rd special session on Alaska LNG ends after lawmakers decline to take up Dunleavy’s bill* (News). Sources. Link: ok. <https://www.adn.com/politics/alaska-legislature/2026/08/25/3rd-special-session-on-alaska-lng-ending-after-lawmakers-decline-to-take-up-dunleavys-bill/>
- **Anchorage Daily News**, *LaFrance says Anchorage sales tax conversations will continue despite tabling* (News). Sources. Link: ok. <https://www.adn.com/alaska-news/anchorage/2026/01/14/lafrance-says-anchorage-sales-tax-conversations-will-continue-despite-tabling/>
- **Anchorage Daily News**, *Tax concerns and distrust of school district shaped Anchorage’s municipal election results* (News). Sources. Link: ok. <https://www.adn.com/alaska-news/anchorage/2026/05/12/tax-concerns-and-school-district-distrust-shaped-anchorages-mixed-municipal-election-results/>
- **The Alaska Current**, *Alaska Senate contemplates major property tax cut for over-65 homeowners* (News). Sources. Link: ok. <https://thealaskacurrent.com/2024/05/13/property-tax-cut/>

**Research & associations**

- **Lincoln Institute of Land Policy**, *Lincoln Institute, levy limits summary tables (2022)* (Research & associations). Sources. Also cited by AR, DE, IL, MI. Link: ok. <https://www.lincolninst.edu/app/uploads/2025/01/levy_limits_2022.xlsx>

**State government**

- **Alaska Department of Commerce, Community and Economic Development**, *Alaska Taxable 2025 (Office of the State Assessor)* (State government). Sources. Link: blocked to scripts (403). <https://www.commerce.alaska.gov/dcra/admin/Taxable/ViewFile/2de31798-e2aa-42c9-8a50-43e1c7c6ddb8>

### Arizona (`/state/az/`): 36 sources

**Ballot information**

- **Ballotpedia (Lucy Burns Institute)**, *Arizona Proposition 312, Property Tax Refund for Non-Enforcement of Public Nuisance Laws Measure (2024)* (Ballot information). Sources. Link: ok. <https://ballotpedia.org/Arizona_Property_Tax_Refund_for_Non-Enforcement_of_Public_Nuisance_Laws_Measure_(2024)>
- **Enhanced Voting (results host for Arizona counties)**, *Arizona 2026 general election results, ballot measures* (Ballot information). Sources. Link: ok. <https://app.enhancedvoting.com/results/public/Arizona/elections/110326GeneralElection?cg=Ballot+Measures>

**Bills & legislative documents**

- **Arizona Joint Legislative Budget Committee**, *FY 2026 Appropriations Report* (Bills & legislative documents). Sources. Link: ok. <https://www.azjlbc.gov/26AR/ade.pdf>
- **Arizona Joint Legislative Budget Committee**, *JLBC, truth-in-taxation qualifying tax rates letter (Aug. 1, 2022)* (Bills & legislative documents). Sources. Link: ok. <https://www.azjlbc.gov/units/tntletter080122.pdf>
- **Arizona State Legislature**, *15-972 - State limitation on homeowner property taxes; additional state aid to school districts; definitions* (Bills & legislative documents). Sources. Link: ok. <https://www.azleg.gov/ars/15/00972.htm>
- **Arizona State Legislature**, *16-204 - Declaration of statewide concern; consolidated election dates; definition* (Bills & legislative documents). Sources. Link: ok. <https://www.azleg.gov/ars/16/00204.htm>
- **Arizona State Legislature**, *41-1276 - Truth in taxation levy for equalization assistance to school districts* (Bills & legislative documents). Sources. Link: ok. <https://www.azleg.gov/ars/41/01276.htm>
- **Arizona State Legislature**, *42-13302 - Determining limited value in cases of modifications, omissions and changes* (Bills & legislative documents). Sources. Link: ok. <https://www.azleg.gov/ars/42/13302.htm>
- **Arizona State Legislature**, *42-17107 - Truth in taxation notice and hearing; roll call vote on tax increase; definition* (Bills & legislative documents). Sources. Link: ok. <https://www.azleg.gov/ars/42/17107.htm>
- **Arizona State Legislature**, *48-807 - County fire district assistance tax; annual budget; override; monthly financial reports* (Bills & legislative documents). Sources. Link: ok. <https://www.azleg.gov/ars/48/00807.htm>
- **Arizona State Legislature**, *Article 9 Section 18N - Residential ad valorem tax limits; limit on increase in values; definitions* (Bills & legislative documents). Sources. Link: ok. <https://www.azleg.gov/const/9/18.htm>
- **Arizona State Legislature**, *Article 9 Section 19 - Limitation on annual increases in local ad valorem tax levies; exceptions* (Bills & legislative documents). Sources. Link: ok. <https://www.azleg.gov/const/9/19.htm>
- **Arizona State Legislature**, *Article 9 Section 20 - Expenditure limitation; adjustments; reporting* (Bills & legislative documents). Sources. Link: ok. <https://www.azleg.gov/const/9/20.htm>
- **Arizona State Legislature**, *Article 9 Section 21 - Expenditure limitations for school districts and community college districts* (Bills & legislative documents). Sources. Link: ok. <https://www.azleg.gov/const/9/21.htm>
- **Arizona State Legislature**, *HCR 2039 (FY2022 school expenditure limit), House summary* (Bills & legislative documents). Sources. Link: ok. <https://azleg.gov/legtext/55leg/2R/summary/H.HCR2039_021522_TRANSMITTED.DOCX.htm>
- **Arizona State Legislature**, *Laws 2026, ch. 2 (disabled veterans' exemption)* (Bills & legislative documents). Sources. Link: ok. <https://www.azleg.gov/legtext/57Leg/2R/laws/0002.pdf>
- **Arizona State Legislature**, *SCR 1041 (FY2026 school expenditure limit), House summary* (Bills & legislative documents). Sources. Link: ok. <https://www.azleg.gov/legtext/57leg/1R/summary/H.SCR1041_063025_TRANSMITTED.DOCX.htm>
- **Arizona State Legislature**, *SCR 1042 (FY2027 school expenditure limit), House summary* (Bills & legislative documents). Sources. Link: ok. <https://www.azleg.gov/legtext/57leg/1R/summary/H.SCR1042_062625_TRANSMITTED.DOCX.htm>

**Free-market analysis**

- **Arizona Free Enterprise Club**, *Addressing Affordability in the 2026 Legislative Session* (Free-market analysis; Jan. 7, 2026). What taxpayer groups say. Link: ok. <https://azfree.org/blog/2026/01/07/addressing-affordability-in-the-2026-legislative-session/>
- **Arizona Free Enterprise Club**, *The Arizona Free Enterprise Club recommends that Maricopa County voters vote NO on Proposition 409* (Free-market analysis; Oct. 28, 2025). What taxpayer groups say. Link: ok. <https://azfree.org/blog/2025/10/28/the-arizona-free-enterprise-club-recommends-that-maricopa-county-voters-vote-no-on-proposition-409/>
- **Arizona Tax Research Association**, *City Budgets Maintain Strong Reserves—TNT Noncompliance Remains a Problem* (Free-market analysis; Sept.-Oct. 2026 newsletter). What taxpayer groups say, Sources. Link: ok. <https://www.arizonatax.org/sites/default/files/publications/newsletters/file/ATRA%20Sept%20Oct%202026%20Newsletter.pdf>
- **Common Sense Institute Arizona**, *Arizona Prop. 312 The Fiscal & Economic Consequences of Unmitigated Public Nuisances* (Free-market analysis; Sept. 25, 2024). What taxpayer groups say. Link: ok. <https://commonsenseinstituteus.org/arizona/research/ballot-issues/arizona-prop-312/>
- **Common Sense Institute Arizona**, *HB 2822 & The Taxation of Business Personal Property* (Free-market analysis; April 19, 2022). What taxpayer groups say. Link: ok. <https://commonsenseinstituteus.org/arizona/research/taxes-and-fees/hb-2822-the-taxation-of-business-personal-property/>
- **Goldwater Institute**, *Goldwater Sues to Stop Phoenix's $7 Million Property Tax Shell Game* (Free-market analysis; May 6, 2022). What taxpayer groups say. Link: ok. <https://www.goldwaterinstitute.org/?p=36407>
- **Goldwater Institute**, *Yuma County Refunding Illegal Property Tax after Goldwater Legal Challenge* (Free-market analysis; Aug. 22, 2025). What taxpayer groups say, Sources. Link: ok. <https://www.goldwaterinstitute.org/yuma-county-hospital-district-treasurer-refunding-illegal-property-tax-after-goldwater-legal-challenge/>

**Free-market groups & GOP caucuses**

- **Arizona Free Enterprise Club**, *Another Month, Another Onslaught of Municipal Tax and Fee Increases* (Free-market groups & GOP caucuses; July 7, 2026). What taxpayer groups say, Sources. Link: ok. <https://azfree.org/blog/2026/07/07/another-month-another-onslaught-of-municipal-tax-and-fee-increases/>
- **Arizona Free Enterprise Club**, *ARIZONA’S LOCAL TAX TRAP: How Cities are Destroying Affordability* (Free-market groups & GOP caucuses; Dec. 4, 2025). What taxpayer groups say, Sources. Link: ok. <https://azfree.org/blog/2025/12/04/arizonas-local-tax-trap-how-cities-are-destroying-affordability/>
- **Tax Foundation**, *State Tax Ballot Measures to Watch in 2026* (Free-market groups & GOP caucuses; Oct. 7, 2026). What taxpayer groups say, Sources. Also cited by CA, CO, FL, LA, OH. Link: ok. <https://taxfoundation.org/research/state-tax/2026-state-tax-ballot-measures/>
- **Tax Foundation**, *Tax Foundation, State and Local Sales Tax Rates, Midyear 2026* (Free-market groups & GOP caucuses). Sources. Also cited by AL, AR, CA, GA, IL, KS, LA, NC, NM, WA. Link: ok. <https://taxfoundation.org/data/all/state/2026-sales-tax-rates-midyear/>

**Local government**

- **Mohave County, Arizona**, *Exemptions – Mohave County* (Local government). Sources. Link: ok. <https://mohave.gov/departments/assessor/program-enrollment/exemptions>

**News**

- **KJZZ (Phoenix public radio)**, *Bills Gov. Hobbs vetoed in 2026 (KJZZ)* (News). Sources. Link: ok. <https://www.kjzz.org/text/politics/2026-02-26/arizona-gov-katie-hobbs-vetoed-these-bills-in-2026>
- **KJZZ (Phoenix public radio)**, *Hobbs signs bill to expand property tax exemptions for disabled Arizona veterans* (News). Sources. Link: ok. <https://www.kjzz.org/politics/2026-02-13/bill-to-expand-property-tax-exemptions-for-disabled-veterans-passes-arizona-legislature>

**Research & associations**

- **Arizona Medical Association**, *Eight Statewide Ballot Measures Set for Arizona’s November Election* (Research & associations). Sources. Link: ok. <https://www.azmed.org/eight-statewide-ballot-measures-set-for-arizonas-november-election>
- **The Cavanagh Law Firm (Phoenix)**, *Summary of 2025 Arizona Tax Legislation* (Research & associations). Sources. Link: ok. <https://www.cavanaghlaw.com/post/arizona-salt-newsletter-vol-15-summary-of-2025-arizona-tax-legislation>

**State government**

- **Arizona Auditor General**, *FAQs—Cities and Towns* (State government). Sources. Link: ok. <https://www.azauditor.gov/resources/cities-and-towns/faqs>
- **Arizona Secretary of State**, *Proposition 117 (2012), voter pamphlet* (State government). Sources. Link: blocked to scripts (403). <https://apps.azsos.gov/election/2012/info/PubPamphlet/english/prop117.htm>

### Arkansas (`/state/ar/`): 26 sources

**Ballot information**

- **SpectrumVote (Arkansas election results host)**, *Issue 3 (2026), all-precinct results* (Ballot information). Sources. Link: ok. <https://spectrumvote.com/ar/issue-no-3-economic-development-and-economic-development-districts>

**Bills & legislative documents**

- **Arkansas General Assembly**, *Act 410 of 2025 (disaster repairs)* (Bills & legislative documents). Sources. Link: ok. <https://arkleg.state.ar.us/Home/FTPDocument?path=%2FACTS%2F2025R%2FPublic%2FACT410.pdf>
- **Arkansas General Assembly**, *HB 1103 (Act 174 of 2026), bill history* (Bills & legislative documents). Sources. Link: ok. <https://arkleg.state.ar.us/Bills/Detail?id=HB1103&ddBienniumSession=2025%2F2026F>
- **Arkansas General Assembly**, *SJR 16 (2025), bill history* (Bills & legislative documents). Sources. Link: ok. <https://arkleg.state.ar.us/Bills/Detail?ddBienniumSession=2025%2F2025R&measureno=SJR16>

**Courts & legal codes**

- **Ezel (copy of an Arkansas Attorney General opinion)**, *AR AG 2026-006: School Board Election Dates and Notice* (Courts & legal codes). Sources. Link: blocked to scripts (403). <https://ezel.ai/ag-opinions/ar/2026-006-question-1-under-current-arkansas-law-when-can-the-annual-sc>
- **Justia (copies of state codes)**, *Ark. Code Ann. §26-26-1123 (assessment after sale)* (Courts & legal codes). Sources. Link: blocked to scripts (403). <https://law.justia.com/codes/arkansas/title-26/subtitle-3/chapter-26/subchapter-11/section-26-26-1123/>

**Federal government & data**

- **U.S. Census Bureau**, *Census Bureau, State and Local Government Finances, FY2022 (Table 1)* (Federal government & data). Sources. Also cited by AL, IA, KS, KY, LA, MA, MD, ME, MI, MN, MO, MS, MT, NC, ND, NE, NH, NJ, NM, NV, NY, OH, OK, OR, PA, RI, SC, SD, TN, TX, UT, VA, VT, WA, WI, WV, WY. Link: ok. <https://www2.census.gov/programs-surveys/gov-finances/tables/2022/22slsstab1.xlsx>

**Free-market analysis**

- **Arkansas House of Representatives (Republican majority)**, *2026 Fiscal Session Week 3* (Free-market analysis; April 24, 2026). What taxpayer groups say, Sources. Link: ok. <https://www.arkansashouse.org/?p=33676>
- **Arkansas Policy Foundation**, *ARKANSAS INCOME TAX RATE CUT TO 3.9%* (Free-market analysis; June 10, 2024). What taxpayer groups say. Link: ok. <https://arkansaspolicyfoundation.org/arkansas-income-tax-rate-cut-to-3-9/>
- **Arkansas Senate (Republican majority)**, *Lawmakers Discuss Issue 3* (Free-market analysis; Aug. 21, 2026). What taxpayer groups say. Link: ok. <https://senate.arkansas.gov/senate-news/posts/2026/08/lawmakers-discuss-issue-3/>
- **Arkansas Senate (Republican majority)**, *Senate Passes Additional $100 a Year Property Tax Credit* (Free-market analysis; March 12, 2025). What taxpayer groups say. Link: ok. <https://senate.arkansas.gov/senate-news/posts/2025/03/9926-2/>
- **Tax Foundation (national)**, *Property Tax Limitation Regimes: A Primer* (Free-market analysis; updated April 2, 2025). What taxpayer groups say, Sources. Also cited by CA, MS. Link: ok. <https://taxfoundation.org/research/all/state/property-tax-limitation-regimes-primer/>

**Free-market groups & GOP caucuses**

- **Tax Foundation**, *Tax Foundation, State and Local Sales Tax Rates, Midyear 2026* (Free-market groups & GOP caucuses). Sources. Also cited by AL, AZ, CA, GA, IL, KS, LA, NC, NM, WA. Link: ok. <https://taxfoundation.org/data/all/state/2026-sales-tax-rates-midyear/>

**Local government**

- **City of Fayetteville, Arkansas**, *City of Fayetteville, 2026 bond program* (Local government). Sources. Link: ok. <https://www.fayetteville-ar.gov/4509/2026-Bond-Information>

**News**

- **MyArkLaMiss (KARD/KTVE)**, *Legislation increasing homestead property tax credit passed by legislature, heads to Arkansas Gov. Sarah Huckabee Sanders’ desk* (News). Sources. Link: ok. <https://www.myarklamiss.com/www-myarklamiss-com-news-south-arkansas/legislation-increasing-homestead-property-tax-credit-passed-by-legislature-heads-to-arkansas-gov-sarah-huckabee-sanders-desk/amp/>
- **RegFollower (regulatory news service)**, *US: Arkansas increases property tax credit, raises* (News). Sources. Link: ok. <https://regfollower.com/us-arkansas-increases-property-tax-credit-raises-homestead-property-tax-credit-by-usd-100/>

**Research & associations**

- **Association of Arkansas Counties**, *Homestead tax credit has always been priority* (Research & associations). Sources. Link: ok. <https://arcounties.org/media/articles/homestead-tax-credit-has-always-been-priority>
- **CALS Encyclopedia of Arkansas**, *Amendment 59 - Encyclopedia of Arkansas* (Research & associations). Sources. Link: ok. <https://encyclopediaofarkansas.net/entries/amendment-59-9041/>
- **Lincoln Institute of Land Policy**, *AMENDMENT 79 AN ASSESSOR’S GUIDE* (Research & associations). Sources. Link: ok. <https://www.lincolninst.edu/sites/default/files/gwipp/upload/sources/Arkansas/2006/amendment79_assessors-guide.pdf>
- **Lincoln Institute of Land Policy**, *Lincoln Institute, levy limits summary tables (2022)* (Research & associations). Sources. Also cited by AK, DE, IL, MI. Link: ok. <https://www.lincolninst.edu/app/uploads/2025/01/levy_limits_2022.xlsx>
- **University of Arkansas Cooperative Extension Service**, *Administration of Arkansas’ Property Tax* (Research & associations). Sources. Link: ok. <https://www.uaex.uada.edu/publications/PDF/fsppc114.pdf>
- **University of Arkansas Cooperative Extension Service**, *Arkansas Voters Have Local Ballot Issues to Decide in March Election* (Research & associations). Sources. Link: ok. <https://www.uaex.uada.edu/business-communities/ced-blog/posts/2026/january/arkansas-voters-have-local-ballot-issues-to-decide-march-2026-election.aspx>
- **University of Arkansas Cooperative Extension Service**, *Extension releases 2026 Arkansas Ballot Issues Voter Guide* (Research & associations). Sources. Link: ok. <https://www.uaex.uada.edu/media-resources/news/2026/october/10-07-2026-ark-ballot-guide-26.aspx>
- **University of Arkansas Cooperative Extension Service**, *Facts about Arkansas Ballot Issue 3* (Research & associations). Sources. Link: ok. <https://uaex.uada.edu/business-communities/voter-education/issue3.aspx>

**State government**

- **Arkansas Department of Finance and Administration**, *Arkansas Assessment Coordination Division, 2025 annual report* (State government). Sources. Link: ok. <https://www.dfa.arkansas.gov/wp-content/uploads/AACD_AnnualReport_2025.pdf>
- **Arkansas Department of Finance and Administration**, *Property Tax Relief – Arkansas Department of Finance and Administration* (State government). Sources. Link: ok. <https://www.dfa.arkansas.gov/office/arkansas-assessment-coordination-division/real-property/property-tax-relief>

### California (`/state/ca/`): 32 sources

**Bills & legislative documents**

- **California Legislative Analyst's Office**, *Proposition 43 [Ballot]* (Bills & legislative documents). Sources. Link: ok. <https://lao.ca.gov/BallotAnalysis/Proposition?number=43&year=2026>
- **California Legislative Analyst's Office**, *Proposition Analysis* (Bills & legislative documents). Sources. Link: ok. <https://lao.ca.gov/BallotAnalysis/Propositions>
- **California Legislative Analyst's Office**, *Understanding California's Property Taxes* (Bills & legislative documents). Sources. Link: ok. <https://lao.ca.gov/reports/2012/tax/property-tax-primer-112912.pdf>
- **LegiScan**, *AB 109 (2026-27 budget), item 9100-101-0001* (Bills & legislative documents). Sources. Link: blocked to scripts (403). <https://legiscan.com/CA/text/AB109/id/3449689>

**Constitution & statutes**

- **California Legislature (California Legislative Information)**, *Cal. Const. art. XIII A (Prop 13)* (Constitution & statutes). Sources. Link: blocked to scripts (403). <https://leginfo.legislature.ca.gov/faces/codes_displayText.xhtml?lawCode=CONS&article=XIII%20A>
- **California Legislature (California Legislative Information)**, *Cal. Const. art. XIII B (Gann Limit)* (Constitution & statutes). Sources. Link: blocked to scripts (403). <https://leginfo.legislature.ca.gov/faces/codes_displayText.xhtml?lawCode=CONS&article=XIII%20B>
- **California Legislature (California Legislative Information)**, *Cal. Const. art. XIII C (Prop 218)* (Constitution & statutes). Sources. Link: blocked to scripts (403). <https://leginfo.legislature.ca.gov/faces/codes_displayText.xhtml?lawCode=CONS&article=XIII%20C>

**Free-market analysis**

- **California Policy Center**, *California’s Unstoppable Taxation Machine* (Free-market analysis; Oct. 24, 2024). What taxpayer groups say. Link: ok. <https://californiapolicycenter.org/californias-unstoppable-taxation-machine/>
- **California Policy Center**, *CPC’s 2026 Voter Information Guide* (Free-market analysis; Sept. 25, 2026). What taxpayer groups say, Sources. Link: ok. <https://californiapolicycenter.org/cpcs-2026-voter-information-guide/>
- **California Taxpayers Association (CalTax)**, *California Voters Will See 273 Tax Increases on Local Ballots in November* (Free-market analysis; Sept. 3, 2026). What taxpayer groups say. Link: ok. <https://caltax.org/news-release/california-voters-will-see-273-tax-increases-on-local-ballots-in-november/>
- **California Taxpayers Association (CalTax)**, *Proposition 13 Protects Property Owners From 7 Percent Tax Hike in 2023* (Free-market analysis; Jan. 6, 2023). What taxpayer groups say. Link: ok. <https://caltax.org/2023/01/06/proposition-13-protects-property-owners-from-7-percent-tax-hike-in-2023/>
- **Howard Jarvis Taxpayers Association**, *UNDER THE DOME: THE INSIDE STORY ON THE DEAL TO SAVE PROP. 13* (Free-market analysis; Sept. 21, 2026). What taxpayer groups say, Sources. Link: ok. <https://www.hjta.org/news-events/taxing-times/taxing-times-online-fall-2026-vol-52-issue-3/under-the-dome-the-inside-story-on-the-deal-to-save-prop-13/>
- **Independent Institute**, *Abolish Property Taxes in California* (Free-market analysis; March 13, 2026). What taxpayer groups say. Link: ok. <https://www.independent.org/article/2026/03/13/abolish-property-taxes-in-california/>
- **Pacific Legal Foundation**, *Pacific Legal Foundation applauds California’s move to end home equity theft loophole* (Free-market analysis; Oct. 3, 2025). What taxpayer groups say. Link: ok. <https://pacificlegal.org/press-release/pacific-legal-foundation-applauds-californias-move-to-end-home-equity-theft-loophole/>
- **Pacific Research Institute**, *Another Tax That Backfired* (Free-market analysis; March 10, 2026). What taxpayer groups say. Link: ok. <https://www.pacificresearch.org/another-tax-that-backfired/>
- **Pacific Research Institute**, *Spending Watch: Californians Will Pay a High Price for Tom Steyer’s “Split-Role” Proposal* (Free-market analysis; March 2, 2026). What taxpayer groups say. Link: ok. <https://www.pacificresearch.org/spending-watch-californians-will-pay-a-high-price-for-tom-steyers-split-role-proposal/>
- **Reason Foundation**, *California Proposition 5 would lower supermajority requirement to 55% for local bond measures to fund housing and public infrastructure amendment* (Free-market analysis; Sept. 24, 2024). What taxpayer groups say. Link: ok. <https://reason.org/voters-guide/california-proposition-5-lower-supermajority-requirement-to-55-for-local-bond-measures-to-fund-housing-and-public-infrastructure-amendment/>
- **Tax Foundation (national)**, *Property Tax Limitation Regimes: A Primer* (Free-market analysis; updated April 2, 2025). What taxpayer groups say, Sources. Also cited by AR, MS. Link: ok. <https://taxfoundation.org/research/all/state/property-tax-limitation-regimes-primer/>

**Free-market groups & GOP caucuses**

- **California Taxpayers Association (CalTax)**, *California Property Tax Revenue Increased $8.9 Billion in 2024, BOE Reports* (Free-market groups & GOP caucuses; April 25, 2025). What taxpayer groups say, Sources. Link: ok. <https://caltax.org/2025/04/25/california-property-tax-revenue-increased-8-9-billion-in-2024-boe-reports/>
- **Howard Jarvis Taxpayers Association**, *New initiative to Save Proposition 13* (Free-market groups & GOP caucuses). What taxpayer groups say, Sources. Link: ok. <https://www.hjta.org/press-releases/new-initiative-to-save-proposition-13/>
- **Pacific Research Institute**, *California cities turn to tax hikes to deal with overspending* (Free-market groups & GOP caucuses; July 21, 2026). What taxpayer groups say, Sources. Link: ok. <https://www.pacificresearch.org/california-cities-turn-to-tax-hikes-to-deal-with-overspending/>
- **Tax Foundation**, *State Tax Ballot Measures to Watch in 2026* (Free-market groups & GOP caucuses; Oct. 7, 2026). What taxpayer groups say, Sources. Also cited by AZ, CO, FL, LA, OH. Link: ok. <https://taxfoundation.org/research/state-tax/2026-state-tax-ballot-measures/>
- **Tax Foundation**, *Tax Foundation, State and Local Sales Tax Rates, Midyear 2026* (Free-market groups & GOP caucuses). Sources. Also cited by AL, AR, AZ, GA, IL, KS, LA, NC, NM, WA. Link: ok. <https://taxfoundation.org/data/all/state/2026-sales-tax-rates-midyear/>

**Local government**

- **City of Los Angeles Office of Finance**, *City of Los Angeles, Measure ULA FAQ (thresholds)* (Local government). Sources. Link: ok. <https://finance.lacity.gov/faq/measure-ula>

**News**

- **CalMatters**, *California proposition results, Nov. 2026 (CalMatters)* (News). Sources. Link: ok. <https://calmatters.org/politics/elections/2026/11/california-election-result-propositions/>
- **CalMatters**, *Prop. 43 would make special taxes harder to pass. Here’s what to know about it* (News). Sources. Link: ok. <https://calmatters.org/politics/2026/10/california-prop-43-election-2026/>
- **Commercial Observer**, *L.A.’s ‘Mansion Tax’ Reaches $1B in Revenue in Under Three Years* (News). Sources. Link: ok. <https://commercialobserver.com/2026/01/measure-ula-revenue-billion/>

**Research & associations**

- **Lincoln Institute of Land Policy**, *Lincoln Institute, assessment limits summary tables (2022)* (Research & associations). Sources. Also cited by CT, FL, LA, MD, MI, NY, SC. Link: ok. <https://www.lincolninst.edu/app/uploads/2024/12/assessment_limits_2022-3.xlsx>

**State government**

- **California Department of Finance (eBudget)**, *Homeowners' property tax relief, program 7500 description (2016-17 budget)* (State government). Sources. Link: ok. <https://ebudget.ca.gov/2016-17/Enacted/StateAgencyBudgets/8000/9100/program_description_7500.html>
- **California State Board of Equalization**, *Disabled Veterans' Exemption* (State government). Sources. Link: ok. <https://www.boe.ca.gov/proptaxes/dv_exemption.htm>
- **California State Board of Equalization**, *LTA 2025/014, Disabled Veterans' Exemption Increases for 2026* (State government). Sources. Link: ok. <https://www.boe.ca.gov/proptaxes/pdf/lta25014.pdf>
- **Office of the Governor of California**, *Governor's signing of SB 296 and other veterans bills (Sept. 28, 2026)* (State government). Sources. Link: ok. <https://www.gov.ca.gov/2026/09/28/governor-newsom-signs-legislation-supporting-veterans-servicemembers/>

### Colorado (`/state/co/`): 22 sources

**Bills & legislative documents**

- **Colorado General Assembly**, *HB 24B-1001 October 1, 2024* (Bills & legislative documents). Sources. Link: ok. <https://leg.colorado.gov/sites/default/files/documents/2024B/bills/fn/2024b_hb24b-1001_f1.pdf>
- **Colorado General Assembly**, *HB24B-1001, rerevised bill text* (Bills & legislative documents). Sources. Link: ok. <https://leg.colorado.gov/sites/default/files/documents/2024B/bills/2024b_1001_rer.pdf>
- **Colorado General Assembly**, *HB26-1209, bill history* (Bills & legislative documents). Sources. Link: ok. <https://leg.colorado.gov/bills/HB26-1209>
- **Colorado General Assembly**, *HCR 25-1001: SENIOR PROPERTY TAX EXEMPTION PORTABILITY* (Bills & legislative documents). Sources. Link: ok. <https://leg.colorado.gov/sites/default/files/documents/2025A/bills/fn/2025a_hcr1001_00.pdf>
- **Colorado General Assembly**, *HCR25-1001, bill history* (Bills & legislative documents). Sources. Link: ok. <https://leg.colorado.gov/bills/HCR25-1001>
- **Colorado General Assembly**, *Legislative Council, September 2026 economic and revenue forecast* (Bills & legislative documents). Sources. Link: ok. <https://content.leg.colorado.gov/sites/default/files/2026-09/sept2026-forecast-with-cover-for-remediation-and-posting-accessible.pdf>
- **Colorado General Assembly**, *Report on 2026 Property Tax Balancing Percentage* (Bills & legislative documents). Sources. Link: ok. <https://content.leg.colorado.gov/publications/report-2026-property-tax-balancing-percentage>
- **Colorado General Assembly**, *SB24-233, bill history* (Bills & legislative documents). Sources. Link: ok. <https://www.leg.colorado.gov/bills/sb24-233>
- **Colorado General Assembly**, *SB24-233, revised bill text* (Bills & legislative documents). Sources. Link: ok. <https://leg.colorado.gov/sites/default/files/documents/2024A/bills/2024a_233_rev.pdf>

**Free-market analysis**

- **Advance Colorado (taxpayer group, with Colorado Concern)**, *Colorado property tax ballot initiatives withdrawn as part of deal with governor, lawmakers* (Free-market analysis; Sept. 4, 2024). What taxpayer groups say, Sources. Link: ok. <https://www.denvergazette.com/2024/09/04/colorado-property-tax-ballot-initiatives-withdrawn-as-part-of-deal-with-governor-lawmakers/>
- **Common Sense Institute**, *Does SB24-233 Provide Taxpayer Relief and Predictability?* (Free-market analysis; May 8, 2024). What taxpayer groups say. Link: ok. <https://commonsenseinstituteus.org/colorado/research/taxes-and-fees/does-sb24-233-provide-taxpayer-relief-and-predictability/>
- **Common Sense Institute**, *Iowa Leads the Nation in Property Tax Relief: Ranking State Reforms of the Past Decade* (Free-market analysis; August 6, 2026). What taxpayer groups say, Sources. Also cited by GA, IA, IN, NE, NJ, OH, SD, TX, WY. Link: ok. <https://commonsenseinstituteus.org/iowa/research/iowa-leads-the-nation-in-property-tax-relief-ranking-state-reforms-of-the-past-decade/>
- **Common Sense Institute**, *Reining in Property Taxes: The Voters’ Choice at the 2024 November Ballot* (Free-market analysis; Aug. 13, 2024). What taxpayer groups say. Link: ok. <https://commonsenseinstituteus.org/colorado/research/taxes-and-fees/reining-in-property-taxes-the-voters-choice-at-the-2024-november-ballot/>
- **Independence Institute**, *Leviathan by Loophole: the Growth of Colorado's State Government After TABOR* (Free-market analysis; Jan. 20, 2026). What taxpayer groups say. Link: ok. <https://i2i.org/leviathan-by-loophole-the-growth-of-colorados-state-government-after-tabor/>
- **Independence Institute**, *Review of Colorado's Property Taxes and Model Policy* (Free-market analysis; Sept. 4, 2024). What taxpayer groups say. Link: ok. <https://i2i.org/wp-content/uploads/IP_3_2024_b.pdf>
- **Steamboat Institute**, *(untitled)* (Free-market analysis). What taxpayer groups say. Link: ok. <https://steamboatinstitute.org/update/steamboat-institute-joins-coalition-to-protect-colorados-tabor>

**Free-market groups & GOP caucuses**

- **Tax Foundation**, *State Tax Ballot Measures to Watch in 2026* (Free-market groups & GOP caucuses; Oct. 7, 2026). What taxpayer groups say, Sources. Also cited by AZ, CA, FL, LA, OH. Link: ok. <https://taxfoundation.org/research/state-tax/2026-state-tax-ballot-measures/>

**News**

- **Colorado Politics**, *Arapahoe, Jefferson county officials cheer de-Brucing wins* (News). Sources. Link: ok. <https://www.coloradopolitics.com/2024/11/06/arapahoe-jefferson-county-officials-cheer-de-brucing-wins>
- **Kiowa County Press**, *14 measures will appear on Colorado’s statewide ballot in 2026* (News). Sources. Link: ok. <https://kiowacountypress.net/content/14-measures-will-appear-colorados-statewide-ballot-2026>
- **The Gazette (Colorado Springs)**, *Colorado Springs considering asking residents to forgo $7M TABOR refund to fix up parks* (News). Sources. Link: ok. <https://gazette.com/?p=1097373>
- **Yellow Scene Magazine**, *Colorado Homeowners Are Fed Up with Metro Districts but Reforms Are Hard to Come By* (News). Sources. Link: ok. <https://yellowscene.com/2023/05/18/colorado-homeowners-are-fed-up-with-metro-districts-but-reforms-are-hard-to-come-by/>

**Research & associations**

- **Lincoln Institute of Land Policy**, *Lincoln Institute, revenue and expenditure limits summary tables (2022)* (Research & associations). Sources. Link: ok. <https://www.lincolninst.edu/app/uploads/2024/10/revenue_and_expenditure_limits_2022.xlsx>

### Connecticut (`/state/ct/`): 25 sources

**Bills & legislative documents**

- **Connecticut General Assembly**, *Issue Brief: Motor Vehicle Mill Rate Cap* (Bills & legislative documents). Sources. Link: ok. <https://prdext3.cga.ct.gov/2022/rpt/pdf/2022-R-0217.pdf>
- **Connecticut General Assembly**, *OLR, 2026 acts affecting municipalities* (Bills & legislative documents). Sources. Link: ok. <https://www.cga.ct.gov/2026/rpt/pdf/2026-R-0084.pdf>
- **Connecticut General Assembly**, *PA 25-3 (SB 1553), public act summary* (Bills & legislative documents). Sources. Link: ok. <https://prdext3.cga.ct.gov/2025/sum/pdf/2025SUM00003-R01SB-01553-SUM.pdf>
- **Connecticut General Assembly**, *PA 26-68 (SB 1), public act summary* (Bills & legislative documents). Sources. Link: ok. <https://www.cga.ct.gov/2026/SUM/PDF/2026SUM00068-R02SB-00001-SUM.PDF>
- **Connecticut General Assembly**, *SB 1 (2026), fiscal note (May 1)* (Bills & legislative documents). Sources. Link: ok. <https://prdext3.cga.ct.gov/2026/FN/PDF/2026SB-00001-R01-FN.PDF>
- **Connecticut General Assembly**, *SB 1553 (2025), fiscal note* (Bills & legislative documents). Sources. Link: ok. <https://prdext3.cga.ct.gov/2025/FN/PDF/2025SB-01553-R00-FN.PDF>

**Constitution & statutes**

- **Connecticut General Assembly**, *Conn. Gen. Stat. ch. 203, property tax assessment* (Constitution & statutes). Sources. Link: ok. <https://www.cga.ct.gov/current/pub/chap_203.htm>

**Free-market analysis**

- **Connecticut Senate Republicans (reported by the Connecticut Business and Industry Association)**, *Senate GOP Releases $1.5B Tax, Energy Relief Plan* (Free-market analysis; Feb. 12, 2026). What taxpayer groups say, Sources. Link: blocked to scripts (403). <https://www.cbia.com/?p=174685>
- **Reason Foundation**, *Connecticut’s fiscal guardrails are a solution, not the problem* (Free-market analysis; Dec. 10, 2024). What taxpayer groups say. Link: ok. <https://reason.org/commentary/connecticuts-fiscal-guardrails-are-a-solution-not-the-problem/>
- **Yankee Institute**, *A Task Force, Numerous Bills and a Car Tax That Refuses to Die* (Free-market analysis; July 24, 2026). What taxpayer groups say. Link: ok. <https://www.yankeeinstitute.org/2026/07/24/a-task-force-numerous-bills-and-a-car-tax-that-refuses-to-die/>
- **Yankee Institute**, *Connecticut Does it Again: Still Top Three in Property Taxes* (Free-market analysis; March 19, 2026). What taxpayer groups say. Link: ok. <https://www.yankeeinstitute.org/2026/03/19/connecticut-does-it-again-still-top-three-in-property-taxes/>
- **Yankee Institute**, *Connecticut’s “Relief” for Towns Needs Safeguards — Or It Risks Becoming the Next Tax Increase* (Free-market analysis; April 29, 2026). What taxpayer groups say. Link: ok. <https://www.yankeeinstitute.org/2026/04/29/connecticuts-relief-for-towns-needs-safeguards-or-it-risks-becoming-the-next-tax-increase/>
- **Yankee Institute**, *Progressives Push Trio of ‘Tax-the-Rich’ Bills — Including New State Property Tax* (Free-market analysis; Feb. 26, 2026). What taxpayer groups say. Link: ok. <https://www.yankeeinstitute.org/2026/02/26/progressives-push-trio-of-tax-the-richm-bills-including-new-state-property-tax/>
- **Yankee Institute**, *When Connecticut Mandates, Towns Pay* (Free-market analysis; Aug. 21, 2026). What taxpayer groups say. Link: ok. <https://www.yankeeinstitute.org/2026/08/21/when-connecticut-mandates-towns-pay/>

**Local government**

- **City of Bridgeport, Connecticut**, *City of Bridgeport, adopted FY2027 operating budget* (Local government). Sources. Link: ok. <https://www.bridgeportct.gov/sites/default/files/2026-08/OPM_2026_07_01_Adopted_Annual_Operating_Budget_2027d_0.pdf>
- **City of Bridgeport, Connecticut**, *Mayor Ganim Announces Lowest Mill Rate in Decades; City Council Approves Historic 40% Mill Rate Reduction* (Local government). Sources. Link: ok. <https://www.bridgeportct.gov/news/mayor-ganim-announces-lowest-mill-rate-decades-city-council-approves-historic-40-mill-rate-reduction>
- **City of Hartford, Connecticut**, *Hartford City Council minutes, Sept. 14, 2026 (item 5.10)* (Local government). Sources. Link: ok. <https://hartford.civicweb.net/document/165660/Hybrid%20City%20Council%20-%20Sep%2014%202026.docx?handle=4D1D151AE63F46AE9A07EF5AE483B054>

**News**

- **WSHU (Fairfield public radio)**, *CT budget deal includes one-time $270 million state aid increase for cities and towns* (News). Sources. Link: ok. <https://www.wshu.org/connecticut-news/2026-04-29/ct-budget-aid-increase-cities-towns>
- **WTNH News 8 (New Haven)**, *Lamont signs FY 2027 state budget adjustment bill into law* (News). Sources. Link: ok. <https://www.wtnh.com/news/connecticut/lamont-signs-fy-2027-state-budget-adjustment-bill-into-law/amp/>

**Research & associations**

- **AARP Foundation**, *Connecticut Property Tax Relief Programs* (Research & associations). Sources. Link: ok. <https://my.aarpfoundation.org/property-taxes/taxpayer-states/connecticut/>
- **Lincoln Institute of Land Policy**, *Lincoln Institute, assessment limits summary tables (2022)* (Research & associations). Sources. Also cited by CA, FL, LA, MD, MI, NY, SC. Link: ok. <https://www.lincolninst.edu/app/uploads/2024/12/assessment_limits_2022-3.xlsx>
- **Pullman & Comley (law firm)**, *Connecticut’s 2026 Legislative Session Yields Property Tax Changes* (Research & associations). Sources. Link: ok. <https://www.pullcom.com/for-what-it-may-be-worth/connecticuts-2026-legislative-session-yields-property-tax-changes>
- **Pullman & Comley (law firm)**, *Homestead Property Tax Exemption Bill Advances in Connecticut* (Research & associations). Sources. Link: ok. <https://www.pullcom.com/for-what-it-may-be-worth/homestead-property-tax-exemption-bill-advances-in-connecticut>

**State government**

- **Connecticut Office of Policy and Management**, *OPM municipal spending cap letter, FY2024* (State government). Sources. Link: ok. <https://portal.ct.gov/-/media/opm/igpp/munfinsr/ucoa/ceo-cfo-spending-cap-letter-fy24.pdf>
- **Connecticut Office of the Governor**, *Governor Lamont Announces Town-By-Town Increase in State Funding Included in the FY 2027 State Budget* (State government). Sources. Link: ok. <https://portal.ct.gov/governor/news/press-releases/2026/05-2026/governor-lamont-announces-town-by-town-increase-in-state-funding>

### Delaware (`/state/de/`): 20 sources

**Bills & legislative documents**

- **Delaware House Democratic Caucus**, *House Passes Package of Bills to Address Issues in Statewide Property Reassessment Process* (Bills & legislative documents). Sources. Link: ok. <https://housedems.delaware.gov/2026/06/19/house-addresses-issues-in-statewide-property-reassessment-process/>

**Constitution & statutes**

- **Delaware Code (Delaware Legislative Council)**, *14 Del. C. ch. 19, school taxes* (Constitution & statutes). Sources. Link: ok. <https://delcode.delaware.gov/title14/c019/index.html>

**Free-market analysis**

- **Caesar Rodney Institute**, *Delaware Policy Choices Caused the Property Tax Problem* (Free-market analysis; Sept. 24, 2025). What taxpayer groups say. Link: ok. <https://www.caesarrodney.org/post/delaware-policy-choices-caused-the-property-tax-problem>
- **Caesar Rodney Institute**, *SB 322: Delaware Should Not Put School Property Taxes on Autopilot* (Free-market analysis; June 12, 2026). What taxpayer groups say. Link: ok. <https://www.caesarrodney.org/post/sb-322-delaware-should-not-put-school-property-taxes-on-autopilot>
- **Delaware House and Senate Republican caucuses**, *House & Senate Republicans Propose Bills, Urge Special Session to Deal with Reassessment Aftermath* (Free-market analysis; July 25, 2025). What taxpayer groups say. Link: ok. <https://housegop.delaware.gov/2025/07/25/house-senate-republicans-propose-bills-urge-special-session-to-deal-with-reassessment-aftermath/>
- **Delaware House Republicans**, *Contentious Two-Tier Tax Bill Becomes Law Without the Governor's Signature* (Free-market analysis; Aug. 7, 2026). What taxpayer groups say, Sources. Link: ok. <https://housegop.delaware.gov/2026/08/07/delaware-two-tier-school-tax-bill/>
- **Delaware House Republicans**, *Legislative Democrats to Continue Self-Serving Work to Clean Up NCCo's Reassessment Snafu* (Free-market analysis; Aug. 29, 2025). What taxpayer groups say. Link: ok. <https://housegop.delaware.gov/2025/08/29/ncco-reassessment-political-fix/>
- **Delaware House Republicans**, *Legislative Probe into Property Reassessment Process Begins* (Free-market analysis; Oct. 4, 2025). What taxpayer groups say. Link: ok. <https://housegop.delaware.gov/2025/10/04/legislative-property-reassessment-investigation/>
- **Delaware House Republicans**, *The Road to Equity: Delaware's Property Reassessment Crisis* (Free-market analysis; Feb. 27, 2026). What taxpayer groups say, Sources. Link: ok. <https://housegop.delaware.gov/2026/02/27/delaware-property-reassessment-equity/>

**Free-market groups & GOP caucuses**

- **NFIB**, *Delaware 2025 special session: what you need to know (NFIB)* (Free-market groups & GOP caucuses). What taxpayer groups say, Sources. Link: blocked to scripts (403). <https://www.nfib.com/news/news/delaware-2025-special-session-what-you-need-to-know/>

**Local government**

- **New Castle County, Delaware**, *New Castle County Executive, FY2027 budget address* (Local government). Sources. Link: blocked to scripts (403). <https://www.newcastlede.gov/DocumentCenter/View/63280/FY2027-NCC-Budget-Address>
- **New Castle County, Delaware**, *New Castle County tax bills and forms* (Local government). Sources. Link: blocked to scripts (403). <https://www.newcastlede.gov/232/Tax-Information-Forms>
- **Wilmington City Council (Delaware)**, *Wilmington City Council Resolution 0224 (April 16, 2026)* (Local government). Sources. Link: ok. <https://www.wilmingtoncitycouncil.com/wp-content/uploads/2026/04/0224-A-Resolution-Urging-the-New-Castle-County-Council-to-Oppose-the-Proposed-17.2-Tax-Increase-for-FY2027-cj.pdf>

**News**

- **Delaware LIVE**, *Delaware Lawmakers Advance New Castle County Property Tax Reassessment Reforms as Debate Shifts to Long-Term Tax Policy* (News). Sources. Link: ok. <https://delawarelive.com/delaware-lawmakers-advance-new-castle-county-property-tax-reassessment-reforms-as-debate-shifts-to-long-term-tax-policy/>
- **Delaware Public Media**, *Final day of Delaware's 153rd legislative session* (News). Sources. Link: ok. <https://www.delawarepublic.org/politics-government/2026-06-30/final-day-of-delawares-153rd-legislative-session>
- **Delaware Public Media**, *What changes are on the table for tax relief following reassessment turmoil* (News). Protections when taxes go up, Sources. Link: ok. <https://www.delawarepublic.org/politics-government/2025-08-08/what-changes-are-on-the-table-for-tax-relief-following-reassessment-turmoil>
- **Newark Post**, *Bill bans school property tax increases from reassessments* (News). Sources. Link: HTTP 429. <https://www.newarkpostonline.com/news/bill-bans-school-property-tax-increases-from-reassessments/article_d90d5490-8380-5fb8-b6fd-71fbb67a9008.html>

**Research & associations**

- **Lincoln Institute of Land Policy**, *Lincoln Institute, levy limits summary tables (2022)* (Research & associations). Sources. Also cited by AK, AR, IL, MI. Link: ok. <https://www.lincolninst.edu/app/uploads/2025/01/levy_limits_2022.xlsx>
- **Lincoln Institute of Land Policy**, *Lincoln Institute, truth in taxation summary tables (2024)* (Research & associations). Sources. Also cited by GA, IA, IL, KY, MD, MI, MN, MO, NC, ND, NE, NM, NV, NY, OH, OK, OR, PA, RI, TN, TX, UT, VA, VT, WV. Link: ok. <https://www.lincolninst.edu/app/uploads/2024/10/truth_in_taxation_2024.xlsx>

**State government**

- **Delaware Office of Auditor of Accounts**, *State Auditor, Appoquinimink School District inquiry (Sept. 3, 2025)* (State government). Sources. Link: ok. <https://auditor.delaware.gov/2025/09/03/appoquinimink-school-district/>

### Florida (`/state/fl/`): 34 sources

**Constitution & statutes**

- **Florida Department of State**, *2026 constitutional amendments voter booklet (Florida Dept. of State)* (Constitution & statutes). Sources. Link: ok. <https://files.floridados.gov/media/711355/eng-2026-booklet-constitutional-amendpub-updated-20260821.pdf>
- **Florida Legislature (Online Sunshine)**, *Fla. Stat. §1011.71, district school tax* (Constitution & statutes). Sources. Link: ok. <http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&URL=1000-1099/1011/Sections/1011.71.html>
- **Florida Senate**, *Chapter 1011 Section 73 - 2025 Florida Statutes* (Constitution & statutes). Sources. Link: ok. <https://www.flsenate.gov/Laws/Statutes/2025/1011.73>
- **Florida Senate**, *Chapter 193 Section 155 - 2025 Florida Statutes* (Constitution & statutes). Sources. Link: ok. <https://www.flsenate.gov/Laws/Statutes/2025/193.155>
- **Florida Senate**, *Chapter 200 Section 091 - 2025 Florida Statutes* (Constitution & statutes). Sources. Link: ok. <https://www.flsenate.gov/Laws/Statutes/2025/200.091>
- **Florida Senate**, *Chapter 212 Section 055 - 2025 Florida Statutes* (Constitution & statutes). Sources. Link: ok. <https://www.flsenate.gov/Laws/Statutes/2025/212.055>
- **Florida Senate**, *Chapter 97 Section 021 - 2025 Florida Statutes* (Constitution & statutes). Sources. Link: ok. <https://www.flsenate.gov/Laws/Statutes/2025/97.021>
- **Florida Senate**, *Fla. Stat. §190.021, community development district taxes and assessments* (Constitution & statutes). Sources. Link: ok. <https://www.flsenate.gov/Laws/Statutes/2026/190.021>
- **Florida Senate**, *Fla. Stat. §200.065 (2025 version, before SB 4-F)* (Constitution & statutes). Sources. Link: ok. <https://www.flsenate.gov/Laws/Statutes/2025/200.065>
- **Florida Senate**, *Fla. Stat. §200.065, method of fixing millage* (Constitution & statutes). Sources. Link: ok. <https://www.flsenate.gov/Laws/Statutes/2026/200.065>

**Free-market analysis**

- **Florida Policy Project (Jeff Brandes, president)**, *‘We have a slogan, but we don’t have a policy’: Former Florida lawmaker criticizes property tax relief plan* (Free-market analysis; Feb. 10, 2026). What taxpayer groups say, Sources. Link: ok. <https://www.wflx.com/2026/02/10/we-have-slogan-we-dont-have-policy-former-florida-lawmaker-criticizes-property-tax-relief-plan/>
- **Florida TaxWatch**, *Florida TaxWatch Unveils ‘Property Tax Resource Center’ to Provide Floridians Independent, Data-Driven Research on Amendment 3* (Free-market analysis; Aug. 21, 2026). What taxpayer groups say. Link: ok. <https://floridataxwatch.org/?p=9214>
- **Florida TaxWatch**, *Save Our Taxpayers – Property Tax Relief Must be Accomplished Equitably* (Free-market analysis; Jan. 15, 2026). What taxpayer groups say, Sources. Link: ok. <https://floridataxwatch.org/?p=7093>
- **Foundation for Government Accountability**, *Out-of-Control Spending by Local Governments Leads to Soaring Property Taxes* (Free-market analysis; Oct. 16, 2024). What taxpayer groups say. Link: ok. <https://thefga.org/research/out-of-control-spending-leads-to-soaring-property-taxes/>
- **James Madison Institute**, *2026 Florida Amendment Guide* (Free-market analysis; Sept. 21, 2026). What taxpayer groups say, Sources. Link: ok. <https://jamesmadison.org/the-james-madison-institute-releases-2026-florida-amendment-guide/>
- **James Madison Institute**, *Levy Caps for Property Tax Reform in Florida* (Free-market analysis; March 10, 2026). What taxpayer groups say. Link: ok. <https://jamesmadison.org/levy-caps-for-property-tax-reform-in-florida/>
- **James Madison Institute**, *Property Tax Relief in Florida: Challenges, Options, and the Path to True Homeownership* (Free-market analysis; Oct. 15, 2025). What taxpayer groups say. Link: ok. <https://jamesmadison.org/property-tax-relief-in-florida-challenges-options-and-the-path-to-true-homeownership/>
- **Tax Foundation**, *The Real November Ballot Question: What Price Are Floridians Willing to Pay to “Save Their Homes?”* (Free-market analysis; June 3, 2026). What taxpayer groups say. Link: ok. <https://taxfoundation.org/blog/florida-property-tax-proposal/>

**Free-market groups & GOP caucuses**

- **Florida TaxWatch**, *Truth in Property Taxation Can be Hard to Come By* (Free-market groups & GOP caucuses). What taxpayer groups say, Sources. Link: ok. <https://floridataxwatch.org/truth-in-property-taxation-can-be-hard-to-come-by/>
- **Tax Foundation**, *State Tax Ballot Measures to Watch in 2026* (Free-market groups & GOP caucuses; Oct. 7, 2026). What taxpayer groups say, Sources. Also cited by AZ, CA, CO, LA, OH. Link: ok. <https://taxfoundation.org/research/state-tax/2026-state-tax-ballot-measures/>

**Local government**

- **Broward County, Florida**, *Broward County Convention Center expansion and hotel* (Local government). Sources. Link: ok. <https://www.broward.org/CCExpansion>
- **Broward County, Florida**, *Broward County, FY2027 budget announcement* (Local government). Sources. Link: blocked to scripts (403). <https://webapps.broward.org/NewsRelease/View.aspx?intMessageID=16269>

**News**

- **Caribbean National Weekly**, *Broward commissioners approve $9.2 billion budget with modest millage reduction (Caribbean National Weekly)* (News). Sources. Link: ok. <https://www.caribbeannationalweekly.com/posts/broward-commissioners-approve-92-billion-budget-with-modest-millage-reduction>
- **WKMG News 6 (Orlando)**, *Here’s what you need to know about Florida’s new property tax law* (News). Sources. Link: ok. <https://www.clickorlando.com/news/local/2026/07/08/heres-what-to-know-about-floridas-new-property-tax-law/>
- **WUSF (Tampa)**, *DeSantis signs bills to tamp down local taxes. Here's what to know* (News). Sources. Link: ok. <https://www.wusf.org/2026-06-24/desantis-signs-bills-tamp-down-local-taxes-what-to-know>

**Research & associations**

- **Florida League of Cities**, *Florida League of Cities, property tax legislative bill summaries (June 4, 2026)* (Research & associations). Sources. Link: ok. <https://www.flcities.com/wp-content/uploads/2026/06/Property-Tax-Legislative-Bill-Summaries-6.4.26.pdf>
- **Florida Policy Institute**, *Amendment 3: Property Tax Ballot Language Summary and Local Fiscal Impacts* (Research & associations). Sources. Link: ok. <https://www.floridapolicy.org/posts/florida-property-tax-amendment-ballot-language-summary>
- **Lincoln Institute of Land Policy**, *Lincoln Institute, assessment limits summary tables (2022)* (Research & associations). Sources. Also cited by CA, CT, LA, MD, MI, NY, SC. Link: ok. <https://www.lincolninst.edu/app/uploads/2024/12/assessment_limits_2022-3.xlsx>
- **Lincoln Institute of Land Policy**, *Lincoln Institute, property tax rate limits summary tables (2022)* (Research & associations). Sources. Also cited by AL, IA, ID, KS, KY, LA, MA, MI, MO. Link: ok. <https://apps.lincolninst.edu/uploads/summary-tables/rate-limits-summary-tables/rate-limits-2022-4.xlsx>

**State government**

- **Florida Department of Revenue**, *2025 Taxes Levied Comparison Report* (State government). Protections when taxes go up, Sources. Link: ok. <https://floridarevenue.com/property/Documents/comp25.pdf>
- **Florida Department of Revenue**, *Florida Dept. of Revenue, Bulletin PTO 26-21 (Amendment 3 implementation)* (State government). Sources. Link: ok. <https://floridarevenue.com/property/Documents/PTO_BUL_26-21.pdf>
- **Florida Department of Revenue**, *Florida Dept. of Revenue, indexed homestead exemption amounts* (State government). Sources. Link: ok. <https://floridarevenue.com/property/Documents/cpi_homestead_exemption.pdf>
- **Florida Division of Elections**, *Florida Division of Elections, official results for constitutional amendments (Nov. 3, 2026)* (State government). Sources. Link: ok. <https://floridaelectionwatch.gov/Amendments>
- **Florida Senate**, *Florida Senate, SB 4-F bill summary (2026 Special Session F)* (State government). Sources. Link: ok. <https://www.flsenate.gov/Committees/BillSummaries/2026F/html/4>

### Georgia (`/state/ga/`): 28 sources

**Bills & legislative documents**

- **Georgia General Assembly**, *HB 581 Property Tax Reform* (Bills & legislative documents). Sources. Link: ok. <https://www.legis.ga.gov/api/document/docs/default-source/house-budget-and-research-office-document-library/newsandhighlights/2024/2024_policy_brief_hb_581_property_tax_reform.pdf>
- **Office of the Governor of Georgia**, *SB 33 (2026), as signed* (Bills & legislative documents). Sources. Link: ok. <https://gov.georgia.gov/document/2026-signed-legislation/sb-33/download>

**Courts & legal codes**

- **Justia (copies of state codes)**, *O.C.G.A. §48-5-44.2 (floating homestead exemption, 2025 text)* (Courts & legal codes). Sources. Link: blocked to scripts (403). <https://law.justia.com/codes/georgia/title-48/chapter-5/article-2/part-1/section-48-5-44-2/>

**Free-market analysis**

- **Americans for Prosperity-Georgia**, *AFP-GA Applauds Senate Passage of HB 1116* (Free-market analysis; March 31, 2026). What taxpayer groups say. Link: ok. <https://americansforprosperity.org/press-release/afp-ga-applauds-senate-passage-of-hb-1116/>
- **Common Sense Institute**, *Iowa Leads the Nation in Property Tax Relief: Ranking State Reforms of the Past Decade* (Free-market analysis; August 6, 2026). What taxpayer groups say, Sources. Also cited by CO, IA, IN, NE, NJ, OH, SD, TX, WY. Link: ok. <https://commonsenseinstituteus.org/iowa/research/iowa-leads-the-nation-in-property-tax-relief-ranking-state-reforms-of-the-past-decade/>
- **Georgia Public Policy Foundation**, *Guide to the Issues 2026: Thirty years after the first edition* (Free-market analysis; Oct. 1, 2026). What taxpayer groups say, Sources. Link: ok. <https://www.georgiapolicy.org/news/guide-to-the-issues-2026-thirty-years-after-the-first-edition/>
- **Georgia Public Policy Foundation**, *How Can We Cap Property Taxes in Georgia?* (Free-market analysis; Jan. 1, 2026). What taxpayer groups say. Link: ok. <https://www.georgiapolicy.org/news/how-can-we-cap-property-taxes-in-georgia/>
- **Georgia Public Policy Foundation**, *What the 2025 legislative session means for Georgia taxpayers* (Free-market analysis; April 3, 2025). What taxpayer groups say, Sources. Link: ok. <https://www.georgiapolicy.org/news/what-the-2025-legislative-session-means-for-georgia-taxpayers/>
- **Tax Foundation**, *Georgia Tax Reform 2026: Property Tax Relief & Income Tax Relief* (Free-market analysis; April 1, 2026). What taxpayer groups say. Link: ok. <https://taxfoundation.org/blog/georgia-tax-reform-income-taxes-property-taxes/>
- **Tax Foundation**, *Localities Opt Out of Georgia's New Homestead Tax Exemption* (Free-market analysis; April 17, 2025). What taxpayer groups say, Protections when taxes go up, Sources. Link: ok. <https://taxfoundation.org/blog/georgia-property-tax-reform/>

**Free-market groups & GOP caucuses**

- **Tax Foundation**, *Tax Foundation, State and Local Sales Tax Rates, Midyear 2026* (Free-market groups & GOP caucuses). Sources. Also cited by AL, AR, AZ, CA, IL, KS, LA, NC, NM, WA. Link: ok. <https://taxfoundation.org/data/all/state/2026-sales-tax-rates-midyear/>

**Local government**

- **Open Georgia (Atlanta City Council meeting records)**, *Atlanta City Council, June 15, 2026 meeting* (Local government). Sources. Link: ok. <https://atlanta.opengeorgia.org/meetings/2026-06-15-atlanta-city-council-regular-meeting-june-15-2026-d97f4ad2-ea17-4459-a063-f4be6eb2f550>

**News**

- **Atlanta Journal-Constitution**, *Fulton commissioners opt out of Atlanta mayor’s tax extension plan* (News). Sources. Link: HTTP 202. <https://www.ajc.com/news/2026/07/fulton-commissioners-opt-out-of-atlanta-mayors-tax-extension-plan/>
- **Capitol Beat News Service (Georgia)**, *Georgia Republicans push through last-minute income and property tax cuts (Capitol Beat)* (News). Sources. Link: ok. <https://capitol-beat.org/2026/04/georgia-republicans-push-through-last-minute-income-and-property-tax-cuts/>
- **Capitol Beat News Service (Georgia)**, *Kemp signs legislation to cut income taxes and reduce homeowner property tax increases (Capitol Beat)* (News). Sources. Link: ok. <https://capitol-beat.org/2026/05/kemp-signs-legislation-to-cut-income-taxes-and-reduce-homeowner-property-tax-increases/>
- **Georgia Recorder**, *Kemp approves property tax relief for Georgia homeowners amid concerns over local revenues, process (Georgia Recorder)* (News). Sources. Link: ok. <https://georgiarecorder.com/2026/05/11/kemp-approves-property-tax-relief-for-georgia-homeowners-amid-concerns-over-local-revenues-process/>
- **News4JAX (Jacksonville)**, *2026 Voter’s Guide: Georgia Constitutional Amendments* (News). Sources. Link: ok. <https://www.news4jax.com/voters-guide/2026/10/08/2026-voters-guide-georgia-constitutional-amendments/>

**Research & associations**

- **Appeal Ally (property tax appeal firm)**, *Georgia SB 33 (HOME Act) Explained* (Research & associations). Sources. Link: ok. <https://appealally.com/blog/article/georgia-property-tax-cap-sb-33>
- **Civic Atlanta**, *Atlanta weighs 30-year extension of tax districts to fund reinvestment plan* (Research & associations). Sources. Link: ok. <https://civicatlanta.org/blog/2025-10-19-atlanta-weighs-tad-extension>
- **Georgia Municipal Association**, *General Assembly Concludes Special Session* (Research & associations). Sources. Link: ok. <https://www.gacities.com/articles/general-assembly-concludes-special-session>
- **Georgia Municipal Association**, *Property Taxes: Homeownership Opportunity and Market Equalization Act of 2026* (Research & associations). Sources. Link: ok. <https://billtracker.gacities.com/legislation/69550>
- **Georgia Municipal Association**, *SB 33: The Homeownership Opportunity and Market Equalization Act of 2026* (Research & associations). Sources. Link: ok. <https://www.gacities.com/articles/sb-33-the-homeownership-opportunity-and-market-equalization-act-of-2026>
- **Georgia Municipal Association**, *The 2026 Session in Review: What Passed, What Didn't, and What It Means* (Research & associations). Sources. Link: ok. <https://www.gacities.com/articles/the-2026-session-in-review-what-passed-what-didnt-and-what-it-means>
- **Lincoln Institute of Land Policy**, *Lincoln Institute, truth in taxation summary tables (2024)* (Research & associations). Sources. Also cited by DE, IA, IL, KY, MD, MI, MN, MO, NC, ND, NE, NM, NV, NY, OH, OK, OR, PA, RI, TN, TX, UT, VA, VT, WV. Link: ok. <https://www.lincolninst.edu/app/uploads/2024/10/truth_in_taxation_2024.xlsx>

**State government**

- **Georgia Department of Audits and Accounts**, *Georgia Dept. of Audits, school district fund balances (Feb. 2026)* (State government). Sources. Link: ok. <https://www.audits.ga.gov/ReportSearch/download/33685>
- **Georgia Department of Revenue**, *Georgia DOR, 2026 Property Tax Relief Grant* (State government). Sources. Link: ok. <https://dor.georgia.gov/2026-property-tax-relief-grant>
- **Georgia Department of Revenue**, *Georgia DOR, informational bulletin on the HB 581 floating homestead exemption* (State government). Sources. Link: ok. <https://dor.georgia.gov/media/35186/download>
- **Georgia Secretary of State**, *Georgia Secretary of State, 2026 constitutional amendment summaries* (State government). Sources. Link: blocked to scripts (403). <https://sos.ga.gov/sites/default/files/2026-09/2026%20Constitutional%20Summaries%20booklet%20FINAL.pdf>

### Hawaii (`/state/hi/`): 21 sources

**Ballot information**

- **The Ballot Brief**, *Hawaii Ballot Measures 2026: All 2 Statewide Measures Explained* (Ballot information). Sources. Link: blocked to scripts (403). <https://theballotbrief.com/measures/hawaii>

**Bills & legislative documents**

- **Hawaii State Legislature**, *SB 3218, HD1 (2026), RISE implementing act (Act 31)* (Bills & legislative documents). Sources. Link: ok. <https://data.capitol.hawaii.gov/sessions/session2026/bills/SB3218_HD1_.PDF>
- **Hawaii State Legislature**, *SB 3219, HD2 (2026), RISE bonds amendment* (Bills & legislative documents). Sources. Link: ok. <https://data.capitol.hawaii.gov/sessions/session2026/bills/SB3219_HD2_.pdf>

**Courts & legal codes**

- **American Legal Publishing (Honolulu ordinances)**, *Honolulu Ordinance 25-042 (senior home exemption)* (Courts & legal codes). Sources. Link: ok. <https://files.amlegal.com/pdffiles/Honolulu/ORD25-042.pdf>

**Free-market analysis**

- **Grassroot Institute of Hawaii**, *Comparing county property taxes across Hawaii: Who pays the most?* (Free-market analysis; Sept. 23, 2026). What taxpayer groups say, Sources. Link: ok. <https://www.grassrootinstitute.org/2026/09/comparing-county-property-taxes-across-hawaii-who-pays-the-most/>
- **Grassroot Institute of Hawaii**, *Empty homes tax proposal is vague, legally risky and could raise prices* (Free-market analysis; July 9, 2026). What taxpayer groups say. Link: ok. <https://www.grassrootinstitute.org/2026/07/empty-homes-tax-proposal-is-vague-legally-risky-and-could-raise-prices/>
- **Grassroot Institute of Hawaii**, *How Hawaii's county lawmakers can provide tax relief to offset higher property assessments* (Free-market analysis; April 20, 2023). What taxpayer groups say. Link: ok. <https://www.grassrootinstitute.org/2023/04/new-brief-outlines-how-counties-can-provide-property-tax-relief/>
- **Grassroot Institute of Hawaii**, *No, we don't have low property taxes* (Free-market analysis; May 28, 2025). What taxpayer groups say. Link: ok. <https://www.grassrootinstitute.org/2025/05/no-we-dont-have-low-property-taxes/>
- **Tax Foundation of Hawaii**, *Honolulu Special Funds* (Free-market analysis; Aug. 10, 2026). What taxpayer groups say. Link: ok. <https://www.tfhawaii.org/wordpress/blog/honolulu-special-funds/>

**Local government**

- **City and County of Honolulu Real Property Assessment Division**, *Honolulu RPAD, FY2026 tax rates for all four counties* (Local government). Sources. Link: ok. <https://realproperty.honolulu.gov/media/htpdybum/state-report-fy26-final-tax-rates.pdf>
- **City and County of Honolulu Real Property Assessment Division**, *Honolulu RPAD, FY2027 tax rates for all four counties* (Local government). Sources. Link: ok. <https://realproperty.honolulu.gov/media/b3pcwo2o/state-report-fy27-final_tax-rates.pdf>
- **City and County of Honolulu Real Property Assessment Division**, *Honolulu RPAD, Residential A information (June 2025)* (Local government). Sources. Link: HTTP 530. <https://www.realpropertyhonolulu.com/media/ugxijaid/residential-a-information-rev-june-2025.pdf>
- **City and County of Honolulu Real Property Assessment Division**, *Honolulu RPAD, statewide reports (2025)* (Local government). Sources. Link: HTTP 530. <https://www.realpropertyhonolulu.com/state-reports/2025>
- **Hawaii County Real Property Tax Office**, *Hawaii County, Homeowner Program (3% assessment cap)* (Local government). Sources. Link: blocked to scripts (403). <https://hawaiipropertytax.com/wp-content/uploads/sites/114/2025/05/Homeowner-Program.pdf>

**News**

- **Hawaii Public Radio**, *Ballot question could help Hawaiʻi's housing shortage, supporters say* (News). Sources. Link: ok. <https://www.hawaiipublicradio.org/local-news/2026-10-09/ballot-question-could-help-hawaiis-housing-shortage-supporters-say>
- **KHON2 (Honolulu)**, *'One piece of solution': Maui's Bill 9 signed into law (KHON2)* (News). Sources. Link: ok. <https://www.khon2.com/maui-county-news/bill-9-officially-passes-maui-county-council-phasing-out-thousands-of-short-term-rentals/amp/>

**Research & associations**

- **AARP Foundation**, *Hawaii Property Tax Relief Programs* (Research & associations). Sources. Link: ok. <https://my.aarpfoundation.org/property-taxes/taxpayer-states/hawaii/>
- **Maui real estate brokerage (mauirealestate.com)**, *Maui County 2026/2027 Property Tax Rates* (Research & associations). Sources. Link: ok. <https://mauirealestate.com/maui-county-2026-2027-property-tax-rates/>

**State government**

- **Hawaii Department of Business, Economic Development and Tourism**, *Table 21.15-- HOME EXEMPTIONS CLAIMED: 2019 TO 2025 [Fiscal year ending June 30]* (State government). Sources. Link: ok. <https://files.hawaii.gov/dbedt/economic/databook/2024-individual/21/211524.pdf>
- **Hawaii Department of Taxation**, *Hawaii Dept. of Taxation, county surcharge on general excise tax* (State government). Sources. Link: ok. <https://tax.hawaii.gov/geninfo/countysurcharge/>
- **Hawaii Office of Elections**, *Hawaii Office of Elections, certified statewide results (Nov. 3, 2026)* (State government). Sources. Link: ok. <https://elections.hawaii.gov/wp-content/results/2026%20General/histatewide.pdf>

### Idaho (`/state/id/`): 26 sources

**Bills & legislative documents**

- **Idaho Legislature**, *H 1 (2006 extraordinary session), Property Tax Relief Act* (Bills & legislative documents). Sources. Link: ok. <https://legislature.idaho.gov/sessioninfo/2006extra1/legislation/H0001>
- **Idaho Legislature**, *HB 304 (2025)* (Bills & legislative documents). Sources. Link: ok. <https://legislature.idaho.gov/sessioninfo/2025/legislation/H0304/>
- **Idaho Legislature**, *HB 304 (2025), statement of purpose and fiscal note* (Bills & legislative documents). Sources. Link: ok. <https://legislature.idaho.gov/wp-content/uploads/sessioninfo/2025/legislation/H0304SOP.pdf>
- **Idaho Legislature**, *HB 329 (2025)* (Bills & legislative documents). Sources. Link: ok. <https://legislature.idaho.gov/sessioninfo/2025/legislation/H0329/>
- **Idaho Legislature**, *HB 369 (2025)* (Bills & legislative documents). Sources. Link: ok. <https://legislature.idaho.gov/sessioninfo/2025/legislation/H0369/>
- **Idaho Legislature**, *HB 670 (2026)* (Bills & legislative documents). Sources. Link: ok. <https://legislature.idaho.gov/sessioninfo/2026/legislation/H0670/>
- **Idaho Legislature**, *HB 842 (2026)* (Bills & legislative documents). Sources. Link: ok. <https://legislature.idaho.gov/sessioninfo/2026/legislation/H0842/>
- **Idaho Legislature**, *HB 843 (2026)* (Bills & legislative documents). Sources. Link: ok. <https://legislature.idaho.gov/sessioninfo/2026/legislation/H0843/>
- **Idaho Legislature**, *HB 959 (2026)* (Bills & legislative documents). Sources. Link: ok. <https://legislature.idaho.gov/sessioninfo/2026/legislation/H0959/>

**Constitution & statutes**

- **Idaho Legislature**, *Idaho Code §63-802, budget limitation* (Constitution & statutes). Sources. Link: ok. <https://legislature.idaho.gov/statutesrules/idstat/Title63/T63CH8/SECT63-802/>
- **Idaho Legislature**, *Proposed Amendment to the Idaho Constitution* (Constitution & statutes). Sources. Link: ok. <https://legislature.idaho.gov/proposed-amendment-to-the-idaho-constitution/>

**Free-market analysis**

- **Idaho Freedom Foundation**, *House Bill 959 — Initiative, budget limits* (Free-market analysis; bill rating, March 30, 2026). What taxpayer groups say. Link: ok. <https://idahofreedom.org/house-bill-959-initiative-budget-limits/>
- **Idaho Freedom Foundation**, *Property Tax Relief Options Explained* (Free-market analysis; June 4, 2026). What taxpayer groups say. Link: ok. <https://idahofreedom.org/property-tax-relief-options-explained/>
- **Idaho Freedom Foundation**, *The Property Tax: Expensive and Outdated* (Free-market analysis; May 19, 2026). What taxpayer groups say. Link: ok. <https://idahofreedom.org/the-property-tax-expensive-and-outdated/>
- **Idaho Freedom Foundation**, *The Ratchet Only Goes One Way: Boise's Ever Increasing Property Taxes* (Free-market analysis; July 14, 2026). What taxpayer groups say. Link: ok. <https://idahofreedom.org/the-ratchet-only-goes-one-way-boises-ever-increasing-property-taxes/>
- **Mountain States Policy Center**, *New Study: What it would take to eliminate Idaho's local property taxes* (Free-market analysis; Sept. 30, 2026). What taxpayer groups say, Sources. Link: ok. <https://www.mountainstatespolicy.org/post/new-study-what-it-would-take-to-eliminate-idaho-s-local-property-taxes>
- **Mountain States Policy Center**, *Truth in Taxation proposed in Idaho to increase property tax transparency* (Free-market analysis; March 5, 2025). What taxpayer groups say, Sources. Link: ok. <https://www.mountainstatespolicy.org/post/truth-in-taxation-proposed-in-idaho-to-increase-property-tax-transparency>

**Local government**

- **Ada County Highway District (Idaho)**, *Ada County Highway District, FY2027 budget adoption* (Local government). Sources. Link: blocked to scripts (403). <https://www.achdidaho.org/Home/Components/News/News/893/15>

**News**

- **Coeur d'Alene Press**, *Idaho homeowners to receive $192M in property tax reductions (Coeur d'Alene Press)* (News). Sources. Link: blocked to scripts (403). <https://cdapress.com/news/2023/nov/22/idaho-homeowners-to-receive-192m-in-property-tax-reductions/>
- **Idaho News (KBOI 2, Boise)**, *Ada County Highway District approves $261 million fiscal 2027 budget in 5-0 vote* (News). Sources. Link: ok. <https://idahonews.com/news/local/ada-county-highway-district-approves-261-million-fiscal-2027-budget-in-5-0-vote>
- **Idaho News 6 (KIVI)**, *"This year is not the same": Ada County faces potential property tax increases amid budget pressure* (News). Sources. Link: ok. <https://www.kivitv.com/news/local-news/in-your-neighborhood/ada-county/this-year-is-not-the-same-what-ada-countys-budget-crunch-could-mean-for-your-property-taxes>

**Research & associations**

- **Lincoln Institute of Land Policy**, *Lincoln Institute, property tax rate limits summary tables (2022)* (Research & associations). Sources. Also cited by AL, FL, IA, KS, KY, LA, MA, MI, MO. Link: ok. <https://apps.lincolninst.edu/uploads/summary-tables/rate-limits-summary-tables/rate-limits-2022-4.xlsx>

**State government**

- **Idaho State Tax Commission**, *2026 Budget and Levy Training* (State government). Sources. Link: ok. <https://tax.idaho.gov/wp-content/uploads/pubs/EPR00112/EPR00112_05-05-2026.pdf>
- **Idaho State Tax Commission**, *Idaho State Tax Commission, homeowner's exemption* (State government). Sources. Link: ok. <https://tax.idaho.gov/taxes/property/homeowners/exemption/>
- **Idaho State Tax Commission**, *Idaho State Tax Commission, Market Values and Property Taxes for 2025 (Dec. 22, 2025)* (State government). Sources. Link: ok. <https://tax.idaho.gov/wp-content/uploads/reports/EPB00132/EPB00132_12-22-2025.pdf>
- **Idaho State Tax Commission**, *Idaho State Tax Commission, property tax reduction (circuit breaker)* (State government). Sources. Link: ok. <https://tax.idaho.gov/taxes/property/homeowners/reduction/>

### Illinois (`/state/il/`): 33 sources

**Bills & legislative documents**

- **Illinois General Assembly**, *HB 958 (104th General Assembly), bill status* (Bills & legislative documents). Sources. Link: no response. <https://www.ilga.gov/ftp/legislation/104/BillStatus/HTML/10400HB0958.html>
- **Illinois General Assembly**, *Public Act 104-0452 (senior freeze and deferral income limits)* (Bills & legislative documents). Sources. Link: no response. <https://www.ilga.gov/Documents/Legislation/PublicActs/104/PDF/104-0452.pdf>

**Constitution & statutes**

- **Illinois General Assembly**, *35 ILCS 200/18-185, PTELL definitions* (Constitution & statutes). Sources. Link: no response. <https://www.ilga.gov/legislation/ilcs/fulltext.asp?DocName=003502000K18-185>

**Free-market analysis**

- **Americans for Prosperity-Illinois**, *AFP-IL Finds Statewide Pattern of Taxpayer-Funded Referendum Campaigning, Urges Investigation* (Free-market analysis; Oct. 5, 2026). What taxpayer groups say. Link: ok. <https://americansforprosperity.org/press-release/afp-il-finds-statewide-pattern-of-taxpayer-funded-referendum-campaigning-urges-investigation/>
- **Illinois House Republicans**, *House Republicans Launch Property Tax Relief Conference, Issue Open Letter on Stadium Proposal* (Free-market analysis; April 9, 2026). What taxpayer groups say, Sources. Link: ok. <https://repugaste.com/2026/04/09/house-republicans-launch-property-tax-relief-conference-issue-open-letter-on-stadium-proposal/>
- **Illinois Policy Institute**, *Chicago property taxes jump — but unevenly* (Free-market analysis; March 5, 2026). What taxpayer groups say, Sources. Link: ok. <https://www.illinoispolicy.org/chicago-property-taxes-jump-but-unevenly/>
- **Illinois Policy Institute**, *Cook County TIFs cost taxpayers over $2 billion* (Free-market analysis; April 1, 2026). What taxpayer groups say. Link: ok. <https://www.illinoispolicy.org/cook-county-tifs-cost-taxpayers-over-2-billion/>
- **Illinois Policy Institute**, *Illinois property taxes up 27% under Pritzker* (Free-market analysis; April 13, 2026). What taxpayer groups say, Sources. Link: ok. <https://www.illinoispolicy.org/illinois-property-taxes-up-27-under-pritzker/>
- **Illinois Policy Institute**, *New data: Illinois homeowners pay country's highest property taxes* (Free-market analysis; May 27, 2026). What taxpayer groups say. Link: ok. <https://www.illinoispolicy.org/new-data-illinois-homeowners-pay-countrys-highest-property-taxes/>
- **Illinois Policy Institute**, *Taxed out: 10 reforms to stop Illinois from losing people and jobs* (Free-market analysis; Sept. 29, 2026). What taxpayer groups say. Link: ok. <https://www.illinoispolicy.org/reports/illinois-tax-reform-economic-growth/>
- **Truth in Accounting**, *Chicago's combined state and local taxpayer debt burden worst in the nation* (Free-market analysis; June 14, 2022). What taxpayer groups say, Sources. Link: ok. <https://www.truthinaccounting.org/news/detail/chicagos-combined-state-and-local-taxpayer-debt-burden-worst-in-the-nation>

**Free-market groups & GOP caucuses**

- **Illinois Policy Institute**, *Illinois lawmakers finally pass bill to end home equity theft* (Free-market groups & GOP caucuses; July 10, 2026). What taxpayer groups say, Sources. Link: ok. <https://www.illinoispolicy.org/illinois-lawmakers-finally-pass-bill-to-end-home-equity-theft/>
- **Tax Foundation**, *Tax Foundation, State and Local Sales Tax Rates, Midyear 2026* (Free-market groups & GOP caucuses). Sources. Also cited by AL, AR, AZ, CA, GA, KS, LA, NC, NM, WA. Link: ok. <https://taxfoundation.org/data/all/state/2026-sales-tax-rates-midyear/>
- **The Heartland Institute**, *PRESS RELEASE: Florida Gov. Ron DeSantis Speech in Chicago Pushed for Historic Property Tax Rollback* (Free-market groups & GOP caucuses; Sept. 5, 2026). What taxpayer groups say, Sources. Link: ok. <https://heartland.org/opinion/press-release-florida-gov-ron-desantis-speech-in-chicago-pushed-for-historic-property-tax-rollback/>

**Legislators & officials**

- **Illinois House Democrats**, *State Rep. Larry Walsh Jr. celebrates expansion of senior property tax relief* (Legislators & officials). Sources. Link: ok. <https://ilhousedems.com/2025/12/18/state-rep-larry-walsh-jr-celebrates-expansion-of-senior-property-tax-relief/>

**Local government**

- **Boone County, Illinois**, *Boone County, tax relief exemptions* (Local government). Sources. Link: ok. <https://www.boonecountyil.gov/government/departments/assessment_office/tax_relief_exemptions.php>
- **Cook County Treasurer**, *Cook County Treasurer, tax year 2024 bill analysis* (Local government). Sources. Link: ok. <https://www.cookcountytreasurer.com/pdfs/taxbillanalysisandstatistics/taxyear2024analysisenglishversion.pdf>
- **Cook County Treasurer**, *Cook County Treasurer, tax year 2025 bill analysis* (Local government). Sources. Link: ok. <https://cookcountytreasurer.com/pdfs/taxbillanalysisandstatistics/taxyear2025analysisenglishversion.pdf>
- **Edgar County, Illinois**, *Low-Income Senior Citizen Assessment Freeze Homestead Exemption (SCAFHE)* (Local government). Sources. Link: ok. <https://edgarcountyillinois.com/low-income-senior-citizen-assessment-freeze-homestead-exemption-scafhe/>
- **WTTW News (Chicago)**, *Cook County Clerk, tax year 2025 TIF report* (Local government). Sources. Link: ok. <https://news.wttw.com/sites/default/files/article/file-attachments/2025-tif-report.pdf>

**News**

- **CBS News**, *Chicago Board of Education property tax increase (CBS Chicago)* (News). Sources. Link: ok. <https://www.cbsnews.com/chicago/news/chicago-board-of-education-public-schools-property-tax-increase>
- **FOX 32 Chicago**, *Pritzker wants Illinois Senate to move on Mega Projects bill ‘soon,’ but hurdles remain* (News). Sources. Link: ok. <https://www.fox32chicago.com/news/bears-mega-projects-bill-senate-pritzker>
- **NBC Chicago**, *Suburban Chicago referendums on term limits, school bonds on election ballot* (News). Sources. Link: ok. <https://www.nbcchicago.com/illinois-election-2026/suburban-chicago-referendums-on-term-limits-school-bonds-on-election-ballot/3992419/>
- **NPR Illinois**, *Illinois House approves megaprojects bill, but the Bears want changes* (News). Sources. Link: ok. <https://www.nprillinois.org/illinois/2026-04-23/illinois-house-approves-megaprojects-bill-but-the-bears-want-changes>
- **WGLT (Bloomington-Normal)**, *Illinois voters approve an advisory referendum calling for higher taxes on income over $1 million* (News). Sources. Link: ok. <https://www.wglt.org/illinois/2024-11-06/illinois-voters-approve-an-advisory-referendum-calling-for-higher-taxes-on-income-over-1-million>
- **WTTW News (Chicago)**, *Megaprojects bill would mean $39M annual property tax break for Bears: Cook County Treasurer (WTTW)* (News). Sources. Link: ok. <https://news.wttw.com/2026/05/26/megaprojects-bill-would-mean-39m-annual-property-tax-break-bears-cook-county-treasurer-s>

**Research & associations**

- **Civic Federation (Chicago)**, *Cook County TIF Revenue Continues Record Growth* (Research & associations). Sources. Link: ok. <https://civicfed.org/blog/cook-county-tif-revenue-continues-record-growth>
- **Illinois Association of School Boards**, *Illinois Association of School Boards, November 2026 referenda results* (Research & associations). Sources. Link: ok. <https://www.iasb.com/news-listing/november-referenda-results-mixed>
- **Lincoln Institute of Land Policy**, *Lincoln Institute, levy limits summary tables (2022)* (Research & associations). Sources. Also cited by AK, AR, DE, MI. Link: ok. <https://www.lincolninst.edu/app/uploads/2025/01/levy_limits_2022.xlsx>
- **Lincoln Institute of Land Policy**, *Lincoln Institute, truth in taxation summary tables (2024)* (Research & associations). Sources. Also cited by DE, GA, IA, KY, MD, MI, MN, MO, NC, ND, NE, NM, NV, NY, OH, OK, OR, PA, RI, TN, TX, UT, VA, VT, WV. Link: ok. <https://www.lincolninst.edu/app/uploads/2024/10/truth_in_taxation_2024.xlsx>

**State government**

- **Illinois Department of Revenue**, *Illinois Dept. of Revenue, history of PTELL counties (Jan. 2016)* (State government). Sources. Link: ok. <https://tax.illinois.gov/content/dam/soi/en/web/tax/localgovernments/property/documents/ptellcounties.pdf>
- **Illinois Department of Revenue**, *Illinois Dept. of Revenue, Property Tax Extension Limitation Law (PTELL)* (State government). Sources. Link: ok. <https://tax.illinois.gov/localgovernments/property/ptell.html>
- **Illinois State Board of Education**, *Illinois State Board of Education, Property Tax Relief Grant* (State government). Sources. Link: ok. <https://www.isbe.net/Pages/Property-Tax-Relief-Grant.aspx>

### Indiana (`/state/in/`): 27 sources

**Bills & legislative documents**

- **Indiana General Assembly**, *SEA 1 (2025) enrolled fiscal note, Legislative Services Agency* (Bills & legislative documents). Sources. Link: ok. <https://iga.in.gov/pdf-documents/124/2025/senate/bills/SB0001/fiscal-notes/SB0001.05.ENRH.FN001.pdf>
- **Indiana General Assembly**, *SEA 1 (2025), bill history* (Bills & legislative documents). Sources. Link: ok. <https://iga.in.gov/legislative/2025/bills/senate/1>
- **Indiana General Assembly**, *Senate Enrolled Act 1 (2025), enrolled text* (Bills & legislative documents). Sources. Link: ok. <https://iga.in.gov/pdf-documents/124/2025/senate/bills/SB0001/SB0001.05.ENRH.pdf>

**Free-market analysis**

- **Americans for Prosperity-Indiana**, *AFP-IN and Community Partners Celebrate Victory for Taxpayers as Northwest Allen County Referendum Fails* (Free-market analysis; Nov. 4, 2025). What taxpayer groups say. Link: ok. <https://americansforprosperity.org/press-release/afp-in-and-community-partners-celebrate-victory-for-taxpayers-as-northwest-allen-county-referendum-fails/>
- **Americans for Prosperity-Indiana**, *AFP-IN Launches Campaign Urging Hoosiers to Vote NO on School Property Tax Referendums* (Free-market analysis; Aug. 21, 2026). What taxpayer groups say, Sources. Link: ok. <https://americansforprosperity.org/press-release/afp-in-launches-campaign-urging-hoosiers-to-vote-no-on-school-property-tax-referendums/>
- **Common Sense Institute**, *Iowa Leads the Nation in Property Tax Relief: Ranking State Reforms of the Past Decade* (Free-market analysis; August 6, 2026). What taxpayer groups say, Sources. Also cited by CO, GA, IA, NE, NJ, OH, SD, TX, WY. Link: ok. <https://commonsenseinstituteus.org/iowa/research/iowa-leads-the-nation-in-property-tax-relief-ranking-state-reforms-of-the-past-decade/>
- **Indiana Farm Bureau**, *Tax Facts: When it comes to property taxes, nothing is simple* (Free-market analysis; March 26, 2025). What taxpayer groups say, Sources. Link: ok. <https://www.infarmbureau.org/news/news-article/2025/03/26/tax-facts-when-it-comes-to-property-taxes-nothing-is-simple>
- **Indiana House Republicans**, *Northeast Indiana legislators: Legislation delivering robust property tax relief and reform to Hoosiers signed into law* (Free-market analysis; April 17, 2025). What taxpayer groups say. Link: ok. <https://www.indianahouserepublicans.com/news/press-releases/northeast-indiana-legislators-legislation-delivering-robust-property-tax-relief-and-reform-to-hoosiers-signed-into-law/>
- **Indiana Policy Review Foundation**, *Franke: Property-Tax Misery* (Free-market analysis; March 3, 2025). What taxpayer groups say. Link: ok. <https://inpolicy.org/franke-property-tax-misery/>
- **Tax Foundation (national)**, *Indiana Mulls Local Income and Property Tax Reforms* (Free-market analysis; March 26, 2025). What taxpayer groups say, Sources. Link: ok. <https://taxfoundation.org/blog/indiana-property-tax-reform-local-income-taxes/>

**News**

- **Chalkbeat**, *IPEC will ask voters for a tax increase. Here’s how it would be split between district and charter schools.* (News). Sources. Link: ok. <https://www.chalkbeat.org/indiana/2026/06/22/ipec-approves-referendum-for-fall-ballot/>
- **Indiana Capital Chronicle**, *36 Indiana school districts to seek referendums this fall (Indiana Capital Chronicle)* (News). Sources. Link: ok. <https://indianacapitalchronicle.com/2026/08/04/36-indiana-school-districts-to-seek-referendums-this-fall/>
- **Journal Gazette (Fort Wayne)**, *Fort Wayne officials present proposed 2026 budget amid tax revenue concerns* (News). Sources. Link: ok. <https://www.journalgazette.net/local/local-government/fort-wayne-officials-present-proposed-2026-budget-amid-tax-revenue-concerns/article_713632f7-e807-42bf-8209-df80c7c086e2.html>

**Research & associations**

- **Accelerate Indiana Municipalities**, *Accelerate Indiana Municipalities, SEA 1 debt service and controlled projects guide* (Research & associations). Sources. Link: ok. <https://aimindiana.org/wp-content/uploads/2025/07/Mini-Quick-Guide-SEA-1-Debt-Service-and-Controlled-Projects.pdf>
- **Frost Brown Todd (law firm)**, *Updates to Indiana's property tax process now in effect (Frost Brown Todd)* (Research & associations). Sources. Link: ok. <https://fbtgibbons.com/updates-to-indianas-property-tax-process-now-in-effect/>
- **Indiana Capital Chronicle**, *Larry DeBoer, The Indiana Property Tax Reform of 2025 (Nov. 2025)* (Research & associations). Sources. Link: ok. <https://indianacapitalchronicle.com/wp-content/uploads/2025/11/The-Indiana-Property-Tax-Reform-of-2025-Deboer-November-2025.pdf>
- **Indiana School Boards Association**, *Indiana School Boards Association, statement on 2026 school referendum results* (Research & associations). Sources. Link: ok. <https://isba-ind.org/isba-statement-on-historic-school-referendum-results/>

**State government**

- **Indiana Department of Local Government Finance**, *DLGF, county option circuit breaker tax credit (July 2025)* (State government). Sources. Link: ok. <https://www.in.gov/dlgf/files/2025-memos/250728-Cockerill-Memo-County-Option-Circuit-Breaker-Tax-Credit.pdf>
- **Indiana Department of Local Government Finance**, *DLGF, Indianapolis Public Education Corporation operating referendum determination* (State government). Sources. Link: ok. <https://www.in.gov/dlgf/files/referendum-documentation2/2026-november-referendum-documents/26-029-Indianapolis-Public-Education-Corporation-Operating-Determination.pdf>
- **Indiana Department of Local Government Finance**, *DLGF, legislation affecting deductions, credits and exemptions (May 27, 2026)* (State government). Sources. Link: ok. <https://www.in.gov/dlgf/files/2026-memos/260527-Cockerill-Memo-Legislation-Affecting-Deductions-Credits-and-Exemptions.pdf>
- **Indiana Department of Local Government Finance**, *DLGF, legislation affecting local budgeting matters (2026)* (State government). Sources. Link: ok. <https://www.in.gov/dlgf/files/2026-memos/Legislation-Affecting-Local-Budgeting-Matters.pdf>
- **Indiana Department of Local Government Finance**, *DLGF, legislative changes to property tax referenda and controlled projects (June 2025)* (State government). Sources. Link: ok. <https://www.in.gov/dlgf/files/2025-memos/250610-Cockerill-Memo-Legislative-Changes-to-Property-Tax-Referenda-and-Controlled-Projects.pdf>
- **Indiana Department of Local Government Finance**, *DLGF, veterans deductions FAQ (Aug. 12, 2026)* (State government). Sources. Link: ok. <https://www.in.gov/dlgf/files/2026-memos/Veterans-Deductions-FAQ_DLGF_08122026-1.pdf>
- **Indiana Department of Local Government Finance**, *DLGF: Legislation Affecting Local Income Taxes (2026)* (State government). Sources. Link: ok. <https://www.in.gov/dlgf/files/2026-memos/Legislation-Affecting-Local-Income-Taxes.pdf>
- **Indiana Department of Local Government Finance**, *DLGF: Referendum Information* (State government). Sources. Link: ok. <https://www.in.gov/dlgf/referendum-information/>
- **Indiana Department of Local Government Finance**, *State Budget Agency, maximum levy growth quotient for 2026 (July 2025)* (State government). Sources. Link: ok. <https://www.in.gov/dlgf/files/2025-memos/250702-State-Budget-Agency-Memo-Maximum-Levy-Growth-Quotient.pdf>
- **Indiana Department of Local Government Finance**, *State Budget Agency, maximum levy growth quotient for 2027 (July 2026)* (State government). Sources. Link: ok. <https://www.in.gov/dlgf/files/2026-memos/260701-State-Budget-Agency-Memo-Maximum-Levy-Growth-Quotient.pdf>

### Iowa (`/state/ia/`): 34 sources

**Bills & legislative documents**

- **Iowa Legislature**, *LSA, final fiscal note on SF 2472 (July 15, 2026)* (Bills & legislative documents). Sources. Link: ok. <https://www.legis.iowa.gov/docs/publications/FN/1615647.pdf>
- **Iowa Legislature**, *LSA, statewide property tax levy series (Department of Management data)* (Bills & legislative documents). Sources. Link: ok. <https://www.legis.iowa.gov/docs/publications/FCTA/1529551.pdf>
- **Iowa Legislature**, *SF 2472 (2026), bill history* (Bills & legislative documents). Sources. Link: ok. <https://www.legis.iowa.gov/legislation/BillBook?ga=91&ba=SF2472>
- **Iowa Legislature**, *SF 2472 (2026), enrolled text* (Bills & legislative documents). Sources. Link: ok. <https://www.legis.iowa.gov/docs/publications/LGE/91/SF2472.pdf>

**Constitution & statutes**

- **Iowa Legislature**, *Iowa Code ch. 441, assessment and valuation (2024)* (Constitution & statutes). Sources. Link: ok. <https://www.legis.iowa.gov/docs/code/2024/441.html>
- **Iowa Legislature**, *Iowa Code §24.2A, budget statements to owners* (Constitution & statutes). Sources. Link: ok. <https://www.legis.iowa.gov/docs/code/2026/24.2A.pdf>
- **Iowa Legislature**, *Iowa Code §364.2, city powers and franchise fees* (Constitution & statutes). Sources. Link: ok. <https://www.legis.iowa.gov/docs/code/2026/364.2.pdf>
- **Iowa Legislature**, *Iowa Code §384.15A (repealed 2023)* (Constitution & statutes). Sources. Link: ok. <https://www.legis.iowa.gov/docs/code/2026/384.15A.pdf>
- **Iowa Legislature**, *Iowa Code §39.2, special elections* (Constitution & statutes). Sources. Link: ok. <https://www.legis.iowa.gov/docs/code/2026/39.2.pdf>
- **Iowa Legislature**, *Iowa Code §441.21, actual, assessed and taxable value* (Constitution & statutes). Sources. Link: ok. <https://www.legis.iowa.gov/docs/code/2026/441.21.pdf>
- **Iowa Legislature**, *Iowa Code §75.1, bond elections* (Constitution & statutes). Sources. Link: ok. <https://www.legis.iowa.gov/docs/code/2026/75.1.pdf>

**Federal government & data**

- **U.S. Census Bureau**, *Census Bureau, State and Local Government Finances, FY2022 (Table 1)* (Federal government & data). Sources. Also cited by AL, AR, KS, KY, LA, MA, MD, ME, MI, MN, MO, MS, MT, NC, ND, NE, NH, NJ, NM, NV, NY, OH, OK, OR, PA, RI, SC, SD, TN, TX, UT, VA, VT, WA, WI, WV, WY. Link: ok. <https://www2.census.gov/programs-surveys/gov-finances/tables/2022/22slsstab1.xlsx>

**Free-market analysis**

- **Common Sense Institute**, *Iowa Leads the Nation in Property Tax Relief: Ranking State Reforms of the Past Decade* (Free-market analysis; August 6, 2026). What taxpayer groups say, Sources. Also cited by CO, GA, IN, NE, NJ, OH, SD, TX, WY. Link: ok. <https://commonsenseinstituteus.org/iowa/research/iowa-leads-the-nation-in-property-tax-relief-ranking-state-reforms-of-the-past-decade/>
- **Common Sense Institute Iowa**, *Counties, Cities, and the Cap—Iowa’s Local Payroll Growth Meets SF 2472* (Free-market analysis; Sept. 25, 2026). What taxpayer groups say. Link: ok. <https://commonsenseinstituteus.org/research/counties-cities-and-the-cap-iowas-local-payroll-growth-meets-sf-2472/>
- **Common Sense Institute Iowa**, *Iowa’s Largest Property Tax Reform in Decades Changes the U.S. Tax Burden Map* (Free-market analysis; June 5, 2026). What taxpayer groups say. Link: ok. <https://commonsenseinstituteus.org/iowa/research/taxes-and-fees/iowas-largest-property-tax-reform-in-decades-changes-the-us-tax-burden-map/>
- **Common Sense Institute Iowa**, *Property Tax Reform: Targeting Iowa’s High Local Tax Burden* (Free-market analysis; April 9, 2025). What taxpayer groups say. Link: ok. <https://commonsenseinstituteus.org/iowa/research/taxes-and-fees/property-tax-reform-targeting-iowas-high-local-tax-burden/>
- **Iowans for Tax Relief**, *New Law Puts Limits on Property Tax Levies in Iowa* (Free-market analysis; May 4, 2026). What taxpayer groups say. Link: ok. <https://itrfoundation.org/new-law-puts-limits-on-property-tax-levies-in-iowa/>
- **ITR Foundation**, *Does Iowa Really Have a Truth-in-Taxation Law?* (Free-market analysis; July 17, 2025). What taxpayer groups say. Link: ok. <https://itrfoundation.org/does-iowa-really-have-a-truth-in-taxation-law/>
- **ITR Foundation**, *From Waterloo to Keokuk: Where Property Taxes Hit Hardest in Iowa* (Free-market analysis; Sept. 5, 2025). What taxpayer groups say. Link: ok. <https://itrfoundation.org/from-waterloo-to-keokuk-where-property-taxes-hit-hardest-in-iowa/>
- **ITR Foundation**, *School Districts Blame SAVE Changes for Tax Hikes Already in the Works* (Free-market analysis; Aug. 31, 2026). What taxpayer groups say, Sources. Link: ok. <https://itrfoundation.org/school-districts-blame-save-changes-for-tax-hikes-already-in-the-works/>
- **ITR Foundation**, *Taxpayers Come First as Iowa Wraps Up 2026 Legislative Session* (Free-market analysis; May 8, 2026). What taxpayer groups say, Sources. Link: ok. <https://itrfoundation.org/taxpayers-come-first-as-iowa-wraps-up-2026-legislative-session/>
- **ITR Foundation (Iowans for Tax Relief Foundation)**, *A Few Votes, Long-Term Consequences: Results from Iowa’s September 2026 Special Elections* (Free-market analysis; Sept. 11, 2026). What taxpayer groups say. Link: ok. <https://itrfoundation.org/a-few-votes-long-term-consequences-results-from-iowas-september-2026-special-elections/>
- **Tax Foundation**, *Iowa Proposal to Rein in Property Taxes Misses the Mark* (Free-market analysis; Jan. 19, 2023). What taxpayer groups say. Link: ok. <https://taxfoundation.org/blog/iowa-property-tax-reform/>

**Local government**

- **City of Des Moines**, *Des Moines City Council, maximum property tax levy resolution (March 23, 2026)* (Local government). Sources. Link: ok. <https://councildocs.dsm.city/resolutions/20260323/3.pdf>

**News**

- **CBS 2 Iowa (KGAN)**, *Cedar Rapids releases $928 million budget for 2027* (News). Sources. Link: ok. <https://www.cbs2iowa.com/news/local/cedar-rapids-releases-928-million-budget-for-2027-fiscal-year-city-manager>
- **Iowa Capital Dispatch**, *Gov. Kim Reynolds signs property tax law projected to save $4.2 billion over 6 years (Iowa Capital Dispatch)* (News). Sources. Link: ok. <https://iowacapitaldispatch.com/2026/05/18/gov-kim-reynolds-signs-property-tax-law-projected-to-save-4-2-billion-over-6-years/>
- **Iowa Public Radio**, *2026 Iowa constitutional amendment election results (Iowa Public Radio)* (News). Sources. Link: ok. <https://www.iowapublicradio.org/political-news/2026-11-03/2026-iowa-constitutional-amendment-election-results>
- **KMA Land (Shenandoah, Iowa)**, *Governor signs Iowa property tax limitation into law* (News). Sources. Link: ok. <https://www.kmaland.com/news/governor-signs-iowa-property-tax-limitation-into-law/article_6dd323c4-87fe-4a0e-9754-ba8efdb8b750.html>
- **The Gazette (Cedar Rapids)**, *What’s in Iowa’s property tax legislation?* (News). Protections when taxes go up, Sources. Link: HTTP 429. <https://www.thegazette.com/news/state/what-s-in-iowa-s-property-tax-legislation/article_bccdd01a-d59f-48d6-a0eb-dddecf8fc473.html>

**Research & associations**

- **Iowa League of Cities**, *Iowa League of Cities, HF 718 with SF 2442 updates* (Research & associations). Sources. Link: ok. <https://iowaleague.org/resource/hf-718/>
- **Lincoln Institute of Land Policy**, *Lincoln Institute, property tax rate limits summary tables (2022)* (Research & associations). Sources. Also cited by AL, FL, ID, KS, KY, LA, MA, MI, MO. Link: ok. <https://apps.lincolninst.edu/uploads/summary-tables/rate-limits-summary-tables/rate-limits-2022-4.xlsx>
- **Lincoln Institute of Land Policy**, *Lincoln Institute, truth in taxation summary tables (2024)* (Research & associations). Sources. Also cited by DE, GA, IL, KY, MD, MI, MN, MO, NC, ND, NE, NM, NV, NY, OH, OK, OR, PA, RI, TN, TX, UT, VA, VT, WV. Link: ok. <https://www.lincolninst.edu/app/uploads/2024/10/truth_in_taxation_2024.xlsx>

**State government**

- **Iowa Department of Revenue**, *Iowa Dept. of Revenue, 2026 assessment limitation order* (State government). Sources. Link: ok. <https://revenue.iowa.gov/media/102/download?inline=>
- **Iowa Department of Revenue**, *Iowa Dept. of Revenue, homestead tax credit and exemption* (State government). Sources. Link: ok. <https://revenue.iowa.gov/taxes/tax-guidance/property-tax/homestead-tax-credit-and-exemption>

### Kansas (`/state/ks/`): 41 sources

**Bills & legislative documents**

- **Kansas Legislature**, *HB 2043 (2026), legislative summary* (Bills & legislative documents). Sources. Link: ok. <https://kslegislature.gov/b2025_26/documents/view-leg/?apn=b2025_26%2Fds_docs_li%2Fsummary_hb_2043_2026.pdf>
- **Kansas Legislature**, *HB 2745 (2026), enrolled* (Bills & legislative documents). Sources. Link: ok. <https://www.kslegislature.gov/b2025_26/documents/view-leg/?apn=b2025_26/year2/ready_for_publication/hb_2745/hb2745_enrolled.pdf>

**Constitution & statutes**

- **Kansas Office of Revisor of Statutes**, *K.S.A. 72-5142, 20-mill school levy* (Constitution & statutes). Sources. Link: ok. <https://www.ksrevisor.gov/statutes/chapters/ch72/072_051_0042.html>
- **Kansas Office of Revisor of Statutes**, *K.S.A. 76-6b01, university building levy (through tax year 2025)* (Constitution & statutes). Sources. Link: ok. <https://www.ksrevisor.gov/statutes/chapters/ch76/076_006b_0001.html>
- **Kansas Office of Revisor of Statutes**, *K.S.A. 76-6b04, institutions building levy (through tax year 2025)* (Constitution & statutes). Sources. Link: ok. <https://www.ksrevisor.gov/statutes/chapters/ch76/076_006b_0004.html>
- **Kansas Office of Revisor of Statutes**, *K.S.A. 79-201x, residential exemption from the school levy* (Constitution & statutes). Sources. Link: ok. <https://www.ksrevisor.gov/statutes/chapters/ch79/079_002_0001x.html>
- **Kansas Office of Revisor of Statutes**, *K.S.A. 79-2988, revenue neutral rate* (Constitution & statutes). Sources. Link: ok. <https://www.ksrevisor.gov/statutes/chapters/ch79/079_029_0088.html>

**Federal government & data**

- **U.S. Census Bureau**, *Census Bureau, State and Local Government Finances, FY2022 (Table 1)* (Federal government & data). Sources. Also cited by AL, AR, IA, KY, LA, MA, MD, ME, MI, MN, MO, MS, MT, NC, ND, NE, NH, NJ, NM, NV, NY, OH, OK, OR, PA, RI, SC, SD, TN, TX, UT, VA, VT, WA, WI, WV, WY. Link: ok. <https://www2.census.gov/programs-surveys/gov-finances/tables/2022/22slsstab1.xlsx>

**Free-market analysis**

- **Americans for Prosperity-Kansas**, *Americans for Prosperity-Kansas Issues Statement on School Bond Property Tax Vote* (Free-market analysis; Feb. 25, 2025). What taxpayer groups say, Sources. Link: ok. <https://americansforprosperity.org/press-release/americans-for-prosperity-kansas-issues-statement-on-school-bond-property-tax-vote/>
- **Kansas House Speaker Dan Hawkins (R)**, *Gov. Kelly vetoes property tax protest bill, Kansas House Speaker responds* (Free-market analysis; April 27, 2026). What taxpayer groups say, Sources. Link: ok. <https://www.wibw.com/2026/04/27/gov-kelly-vetoes-property-tax-protest-bill-kansas-house-speaker-responds/>
- **Kansas Policy Institute**, *Affordability issue #1: Property tax increases far exceed most Kansans' change in personal income* (Free-market analysis; June 22, 2026). What taxpayer groups say. Link: ok. <https://kansaspolicy.org/affordability-issue-property-tax-increases/>
- **Kansas Policy Institute**, *Cities and counties have more than $6 billion in cash reserves, including $1.8 billion tucked away in non-budgeted funds* (Free-market analysis; Sept. 23, 2026). What taxpayer groups say. Link: ok. <https://kansaspolicy.org/6-billion-cash-reserves-1-8-billion-non-budgeted/>
- **Kansas Policy Institute**, *Examining the issues and options for property tax relief in Kansas* (Free-market analysis; policy paper, Sept. 1, 2026). What taxpayer groups say, Sources. Link: ok. <https://kansaspolicy.org/examining-issues-options-property-tax-relief/>
- **Kansas Policy Institute**, *National group praises Kansas revenue-neutral system, says more must be done* (Free-market analysis; Feb. 25, 2026). What taxpayer groups say, Sources. Link: ok. <https://kansaspolicy.org/alec-praises-revenue-neutral-says-more-is-needed/>
- **Kansas Policy Institute**, *Options to eliminate property taxes* (Free-market analysis; July 16, 2026). What taxpayer groups say. Link: ok. <https://kansaspolicy.org/options-to-eliminate-property-taxes/>
- **Kansas Policy Institute**, *Revenue-neutral law is helping; additional property tax reform is needed* (Free-market analysis; Sept. 2, 2025). What taxpayer groups say. Link: ok. <https://kansaspolicy.org/revenue-neutral-helps-more-tax-reform-needed/>
- **Tax Foundation**, *Kansas Property Tax Reform Should Prioritize Neutrality and Minimize Economic Distortions* (Free-market analysis; March 18, 2026). What taxpayer groups say. Link: ok. <https://taxfoundation.org/blog/kansas-property-tax-reform/>

**Free-market groups & GOP caucuses**

- **Kansas Legislature**, *Kansas Policy Institute testimony to Senate Assessment and Taxation (March 17, 2025)* (Free-market groups & GOP caucuses). Protections when taxes go up, Sources. Link: ok. <https://kslegislature.gov/li/b2025_26/committees/ctte_s_assess_tax_1/documents/testimony/20250317_28.pdf>
- **Tax Foundation**, *2026 State and Local Sales Tax Rates (January)* (Free-market groups & GOP caucuses). Sources. Also cited by LA. Link: ok. <https://taxfoundation.org/data/all/state/sales-tax-rates/>
- **Tax Foundation**, *Tax Foundation, State and Local Sales Tax Rates, Midyear 2026* (Free-market groups & GOP caucuses). Sources. Also cited by AL, AR, AZ, CA, GA, IL, LA, NC, NM, WA. Link: ok. <https://taxfoundation.org/data/all/state/2026-sales-tax-rates-midyear/>

**Local government**

- **Sedgwick County, Kansas**, *Sedgwick County, 2027 budget adoption* (Local government). Sources. Link: ok. <https://www.sedgwickcounty.org/communications/news-releases/board-of-county-commissioners-approves-2027-budgets/>
- **Sedgwick County, Kansas**, *Sedgwick County, USD 259 bond official election summary (Feb. 25, 2025)* (Local government). Sources. Link: ok. <https://www.sedgwickcounty.org/media/68560/usd-259-official-election-summary-report.pdf>

**News**

- **High Plains Public Radio**, *Gov. Laura Kelly vetoes Kansas property tax relief plan as lawmakers' efforts falter again* (News). Sources. Link: ok. <https://www.hppr.org/hppr-news/2026-04-30/gov-laura-kelly-vetoes-kansas-property-tax-relief-plan-as-lawmakers-efforts-falter-again>
- **Hoodline**, *KCK Could See Up To $11M More In Property Taxes* (News). Sources. Link: ok. <https://hoodline.com/2026/07/kck-pols-crack-open-door-to-11-million-property-tax-hit/>
- **Johnson County Post**, *Johnson County passes $1.9B budget* (News). Sources. Link: ok. <https://johnsoncountypost.com/2026/09/04/johnson-county-2027-budget-295606/>
- **Johnson County Post**, *Johnson County's property tax rate is going down* (News). Sources. Link: ok. <https://johnsoncountypost.com/2023/08/25/johnson-county-property-tax-rate-210731/>
- **Kansas Reflector**, *Kansas governor rejects Legislature's property tax bill as a 'false promise' (Kansas Reflector)* (News). Sources. Link: ok. <https://kansasreflector.com/2026/04/28/kansas-governor-rejects-legislatures-property-tax-bill-as-a-false-promise/>
- **Kansas Reflector**, *Kansas Senate falls one vote short of approving constitutional amendment on property taxes (Kansas Reflector)* (News). Sources. Link: ok. <https://kansasreflector.com/2025/03/26/kansas-senate-falls-one-vote-short-of-approving-constitutional-amendment-on-property-taxes/>
- **KCTV5 (Kansas City)**, *Kansas Governor vetoes property tax bill, backs alternative plan* (News). Sources. Link: ok. <https://www.kctv5.com/2026/04/10/kansas-governor-vetoes-property-tax-bill-backs-alternative-plan>
- **KCTV5 (Kansas City)**, *Wyandotte County, KCK approve the possibility of a 2027 property tax rate hike* (News). Sources. Link: ok. <https://www.kctv5.com/2026/08/25/wyandotte-county-kansas-city-kansas-approve-possibility-property-tax-rate-hike-2027/>
- **KSN (Wichita)**, *No property tax relief for most with new Wichita budget* (News). Sources. Link: ok. <https://digital-release.ksn.com/news/local/no-property-tax-relief-for-most-with-new-wichita-budget>
- **KSNT 27 News (Topeka)**, *Could Kansas lawmakers call a special session to reverse property tax relief failures?* (News). Sources. Link: ok. <https://www.ksnt.com/capitol-bureau/could-kansas-lawmakers-call-a-special-session-to-reverse-property-tax-relief-failures/amp/>
- **KWCH 12 (Wichita)**, *Kansas House fails to advance property tax cap amendment* (News). Sources. Link: ok. <https://www.kwch.com/2026/03/13/kansas-house-fails-advance-property-tax-cap-amendment/>
- **KWCH 12 (Wichita)**, *Sedgwick County’s budget approval includes lowered mill levy, additional EMS resources* (News). Sources. Link: ok. <https://www.kwch.com/2026/08/26/sedgwick-countys-budget-approval-includes-lowered-mill-levy-additional-ems-resources/>
- **Lawrence Times (Kansas)**, *Kansas governor rejects Legislature’s property tax bill as a ‘false promise’* (News). Sources. Link: ok. <https://lawrencekstimes.com/2026/04/29/kelly-vetoes-property-tax-bill/>
- **Wyandotte Daily News**, *Commission holds tax rates flat for 2027 after a grueling budget fight (Wyandotte Daily News)* (News). Sources. Link: ok. <https://wyandottenewsdaily.com/commission-holds-tax-rates-flat-for-2027-after-a-grueling-budget-fight/>

**Research & associations**

- **Kansas Livestock Association**, *Kansas Legislature Wraps Up 2026 Session* (Research & associations). Sources. Link: ok. <https://www.kla.org/news-center/news-releases/news/details/47721/kansas-legislature-wraps-up-2026-session>
- **Lincoln Institute of Land Policy**, *Lincoln Institute, property tax rate limits summary tables (2022)* (Research & associations). Sources. Also cited by AL, FL, IA, ID, KY, LA, MA, MI, MO. Link: ok. <https://apps.lincolninst.edu/uploads/summary-tables/rate-limits-summary-tables/rate-limits-2022-4.xlsx>

**State government**

- **Kansas Department of Administration**, *Kansas Dept. of Administration, municipal budgets and RNR records* (State government). Sources. Link: ok. <https://admin.ks.gov/offices/accounts-reports/local-government/municipal-services/municipal-budgets/categories/f0f3c6887d324e61a8b18748e9dc5249>
- **Kansas Department of Revenue**, *Kansas Dept. of Revenue, 2025 annual report (building levy repeal)* (State government). Sources. Link: ok. <https://www.ksrevenue.gov/pdf/ar25complete.pdf>
- **Kansas Department of Revenue**, *Kansas Dept. of Revenue, homestead and senior property tax refunds* (State government). Sources. Link: ok. <https://www.ksrevenue.gov/perstaxtypeshs.html>

### Kentucky (`/state/ky/`): 24 sources

**Bills & legislative documents**

- **Kentucky General Assembly (Legislative Research Commission)**, *HB 233 (2026), bill record* (Bills & legislative documents). Sources. Link: ok. <https://apps.legislature.ky.gov/record/26rs/hb233.html>
- **Kentucky General Assembly (Legislative Research Commission)**, *SB 41 (2026), bill record* (Bills & legislative documents). Sources. Link: ok. <https://apps.legislature.ky.gov/record/26rs/sb41.html>
- **Kentucky General Assembly (Legislative Research Commission)**, *SB 41 (2026), local mandate fiscal impact statement* (Bills & legislative documents). Sources. Link: ok. <https://apps.legislature.ky.gov/recorddocuments/note/26RS/sb41/LM.pdf>
- **Kentucky General Assembly (Legislative Research Commission)**, *SB 51 (2026), fiscal note* (Bills & legislative documents). Sources. Link: ok. <https://apps.legislature.ky.gov/recorddocuments/note/26RS/sb51/FN.pdf>

**Constitution & statutes**

- **Kentucky General Assembly (Legislative Research Commission)**, *702 KAR 3:275, school compensating and 4% rate calculation* (Constitution & statutes). Sources. Link: ok. <https://apps.legislature.ky.gov/law/kar/titles/702/003/275/>
- **Kentucky General Assembly (Legislative Research Commission)**, *KRS 132.017, recall of tax rates (effective July 15, 2026)* (Constitution & statutes). Sources. Link: ok. <https://apps.legislature.ky.gov/law/Statutes/statute.aspx?id=57903>
- **Kentucky General Assembly (Legislative Research Commission)**, *KRS 160.470, school tax rate limits and recall* (Constitution & statutes). Protections when taxes go up, Sources. Link: ok. <https://apps.legislature.ky.gov/law/Statutes/statute.aspx?id=57653>

**Federal government & data**

- **U.S. Census Bureau**, *Census Bureau, State and Local Government Finances, FY2022 (Table 1)* (Federal government & data). Sources. Also cited by AL, AR, IA, KS, LA, MA, MD, ME, MI, MN, MO, MS, MT, NC, ND, NE, NH, NJ, NM, NV, NY, OH, OK, OR, PA, RI, SC, SD, TN, TX, UT, VA, VT, WA, WI, WV, WY. Link: ok. <https://www2.census.gov/programs-surveys/gov-finances/tables/2022/22slsstab1.xlsx>

**Free-market analysis**

- **Bluegrass Institute**, *KY's flawed property tax system allows silent increases* (Free-market analysis; January 26, 2026). What taxpayer groups say, Sources. Link: ok. <https://www.bluegrassinstitute.org/kys-flawed-property-tax-system-allows-silent-increases/>
- **Kentucky Senate Majority (Republican) Communications**, *Boswell bill strengthening taxpayer protections passes Senate* (Free-market analysis; March 11, 2026). What taxpayer groups say, Sources. Link: HTTP 429. <https://kysenaterepublicans.com/press-releases/2026/4/8/boswell-bill-strengthening-taxpayer-protections-passes-senate>
- **Tax Foundation**, *Aligning Kentucky's Tax Code for Growth* (Free-market analysis; November 30, 2021). What taxpayer groups say. Link: ok. <https://taxfoundation.org/research/all/state/kentucky-tax-reform/>

**Local government**

- **Fayette County Public Schools (Kentucky)**, *Fayette County Public Schools, 2026-27 tax rate adoption* (Local government). Sources. Link: blocked to scripts (403). <https://www.fcps.net/post-details/~board/fayette-county-public-schools-news/post/board-buzz-leadership-plan-for-2026-27>
- **Jefferson County Property Valuation Administrator (Kentucky)**, *Jefferson County PVA, 2026 tax rates* (Local government). Sources. Link: ok. <https://jeffersonpva.ky.gov/wp-content/uploads/2026/10/2026-Tax-Rates.pdf>

**News**

- **FOX19 NOW (Cincinnati)**, *Election 2026: Explaining Kentucky, Indiana’s ballot measures* (News). Sources. Link: ok. <https://www.fox19.com/2026/10/07/election-2026-explaining-kentucky-indianas-ballot-measures/>
- **WAVE 3 (Louisville)**, *JCPS board approves lower property tax rate* (News). Sources. Link: ok. <https://www.wave3.com/2025/08/20/jcps-board-approves-lower-property-tax-rate>
- **WBKO (Bowling Green)**, *State real property tax rate drops for 6th consecutive year* (News). Sources. Link: ok. <https://www.wbko.com/2026/07/16/state-real-property-tax-rate-drops-6th-consecutive-year/>
- **WKYT (Lexington)**, *Fayette County Board of Education to consider tax rate drop that still boosts total revenue* (News). Sources. Link: ok. <https://www.wkyt.com/2026/08/14/fayette-county-board-education-consider-tax-rate-drop-that-still-boosts-total-revenue/>

**Research & associations**

- **Lincoln Institute of Land Policy**, *Lincoln Institute, property tax rate limits summary tables (2022)* (Research & associations). Sources. Also cited by AL, FL, IA, ID, KS, LA, MA, MI, MO. Link: ok. <https://apps.lincolninst.edu/uploads/summary-tables/rate-limits-summary-tables/rate-limits-2022-4.xlsx>
- **Lincoln Institute of Land Policy**, *Lincoln Institute, truth in taxation summary tables (2024)* (Research & associations). Sources. Also cited by DE, GA, IA, IL, MD, MI, MN, MO, NC, ND, NE, NM, NV, NY, OH, OK, OR, PA, RI, TN, TX, UT, VA, VT, WV. Link: ok. <https://www.lincolninst.edu/app/uploads/2024/10/truth_in_taxation_2024.xlsx>

**State government**

- **Kentucky Department of Revenue**, *2025 State Real Property Tax Rate Drops to 10.6 cents* (State government). Sources. Link: ok. <https://revenue.ky.gov/Property/Pages/2025-State-Real-Property-Tax-Rate-Drops-to-10.6-cents.aspx>
- **Kentucky Department of Revenue**, *DOR Sets 2025-2026 Homestead Exemption* (State government). Sources. Link: ok. <https://revenue.ky.gov/News/Pages/DOR-Sets-2025-2026-Homestead-Exemption.aspx>
- **Kentucky Department of Revenue**, *Kentucky Dept. of Revenue, inventory tax credit* (State government). Sources. Link: ok. <https://revenue.ky.gov/Business/pages/inventory-tax-credit.aspx>
- **Kentucky Finance and Administration Cabinet**, *Finance and Administration Cabinet, 2026 state real property tax rate* (State government). Sources. Link: ok. <https://www.kentucky.gov/Pages/Activity-stream.aspx?n=FinanceandAdministrationCabinet&prId=386>
- **Kentucky State Board of Elections**, *Kentucky State Board of Elections, 2026 results* (State government). Sources. Link: ok. <https://elect.ky.gov/results/2020-2029/Pages/2026.aspx>

### Louisiana (`/state/la/`): 32 sources

**Ballot information**

- **Ballotpedia News**, *Louisiana voters will decide on 10 legislatively referred ballot measures in Nov. 2026 (Ballotpedia)* (Ballot information). Sources. Link: ok. <https://news.ballotpedia.org/2026/06/03/louisiana-voters-will-decide-on-10-legislatively-referred-ballot-measures-in-nov-2026/>

**Bills & legislative documents**

- **Louisiana House of Representatives**, *Louisiana House, local government finance guide (ch. 3, part D)* (Bills & legislative documents). Sources. Link: ok. <https://house.louisiana.gov/slg/PDF/Chapter%203%20Part%20D%20-%20Local%20Government%20Finance.pdf>
- **Louisiana State Legislature**, *HB 314 (2026), Act 905 digest (revenue sharing)* (Bills & legislative documents). Sources. Link: ok. <https://www.legis.la.gov/Legis/ViewDocument.aspx?d=1487590>

**Constitution & statutes**

- **Louisiana State Legislature**, *La. R.S. 47:1705, millage adjustment and roll-forward* (Constitution & statutes). Sources. Link: ok. <https://legis.la.gov/legis/LawPrint.aspx?d=101336>
- **Louisiana State Legislature**, *La. R.S. 47:6006, inventory tax credit* (Constitution & statutes). Sources. Link: ok. <https://legis.la.gov/Legis/LawPrint.aspx?d=102361>
- **Louisiana State Legislature**, *Louisiana Constitution, art. VII §§18-26* (Constitution & statutes). Sources. Link: ok. <https://www.legis.la.gov/legis/law.aspx?d=206546>

**Federal government & data**

- **U.S. Census Bureau**, *Census Bureau, State and Local Government Finances, FY2022 (Table 1)* (Federal government & data). Sources. Also cited by AL, AR, IA, KS, KY, MA, MD, ME, MI, MN, MO, MS, MT, NC, ND, NE, NH, NJ, NM, NV, NY, OH, OK, OR, PA, RI, SC, SD, TN, TX, UT, VA, VT, WA, WI, WV, WY. Link: ok. <https://www2.census.gov/programs-surveys/gov-finances/tables/2022/22slsstab1.xlsx>

**Free-market analysis**

- **Pelican Institute**, *Bringing Home the Bacon: The Relationship Between State and Local Government* (Free-market analysis; March 22, 2023). What taxpayer groups say. Link: ok. <https://pelicanpolicy.org/tax-budget/bringing-home-the-bacon-the-relationship-between-state-and-local-government/>
- **Pelican Institute**, *Fiscal Discipline: The Key to Lasting Tax Relief in Louisiana* (Free-market analysis; January 8, 2026). What taxpayer groups say. Link: ok. <https://pelicanpolicy.org/tax-budget/fiscal-discipline-the-key-to-lasting-tax-relief-in-louisiana/>
- **Pelican Institute**, *Pelican Institute's Guide to the Fall 2026 Constitutional Amendments* (Free-market analysis; September 23, 2026). What taxpayer groups say. Link: ok. <https://pelicanpolicy.org/local-government/fall2026constitutionalamendments/>
- **Pelican Institute**, *Proposed Constitutional Amendment 2: Driving Greater Economic Prosperity for Louisiana* (Free-market analysis; March 25, 2025). What taxpayer groups say. Link: ok. <https://pelicanpolicy.org/tax-budget/proposed-constitutional-amendment-2-driving-greater-economic-prosperity-for-louisiana/>
- **Pelican Institute**, *YES on Constitutional Amendment 4: Begin to End the Inventory Tax* (Free-market analysis; March 30, 2026). What taxpayer groups say, Sources. Link: ok. <https://pelicanpolicy.org/local-government/amendment4/>
- **Tax Foundation**, *Louisiana Considers Eliminating Corporate Franchise and Inventory Taxes* (Free-market analysis; May 25, 2023). What taxpayer groups say. Link: ok. <https://taxfoundation.org/blog/louisiana-franchise-tax-reform/>

**Free-market groups & GOP caucuses**

- **Tax Foundation**, *2026 State and Local Sales Tax Rates (January)* (Free-market groups & GOP caucuses). Sources. Also cited by KS. Link: ok. <https://taxfoundation.org/data/all/state/sales-tax-rates/>
- **Tax Foundation**, *State Tax Ballot Measures to Watch in 2026* (Free-market groups & GOP caucuses; Oct. 7, 2026). What taxpayer groups say, Sources. Also cited by AZ, CA, CO, FL, OH. Link: ok. <https://taxfoundation.org/research/state-tax/2026-state-tax-ballot-measures/>
- **Tax Foundation**, *Tax Foundation, State and Local Sales Tax Rates, Midyear 2026* (Free-market groups & GOP caucuses). Sources. Also cited by AL, AR, AZ, CA, GA, IL, KS, NC, NM, WA. Link: ok. <https://taxfoundation.org/data/all/state/2026-sales-tax-rates-midyear/>

**Local government**

- **Lafayette Parish Assessor (Louisiana)**, *Lafayette Parish Assessor, 2026 election results* (Local government). Sources. Link: ok. <https://www.lafayetteassessor.com/posts/2026-election-results>

**News**

- **710 KEEL (Shreveport radio)**, *What's On Your Louisiana Ballot: 2018 Amendment 6* (News). Sources. Link: ok. <https://710keel.com/whats-on-your-louisiana-ballot-2018-amendment-6/>
- **Louisiana Illuminator**, *Louisiana won't touch generous industrial property tax break amid Landry's overhaul (Louisiana Illuminator)* (News). Sources. Link: ok. <https://lailluminator.com/2024/11/11/louisiana-wont-touch-generous-industrial-property-tax-break-amid-landrys-overhaul/>
- **The Lens (New Orleans)**, *Cantrell administration to make case for increasing property taxes on Thursday* (News). Sources. Link: ok. <https://thelensnola.org/?p=473158>
- **Webster Parish Journal**, *Explaining the Constitutional Amendments* (News). Sources. Link: ok. <https://websterparishjournal.com/2026/09/04/explaining-the-constitutional-amendments/>
- **WWNO (New Orleans)**, *East Baton Rouge voters overwhelmingly approve funding renewals for library, other agencies* (News). Sources. Link: ok. <https://www.wwno.org/2026-06-27/east-baton-rouge-voters-overwhelmingly-approve-funding-renewals-for-library-other-agencies>
- **WWNO (New Orleans)**, *May 16 election results: Louisiana voters reject all 5 amendments; see full results* (News). Sources. Link: ok. <https://www.wwno.org/politics/2026-05-16/may-16-election-results-louisiana-voters-reject-all-5-amendments-see-full-results>
- **WWNO (New Orleans)**, *May 3 election: What's on the ballot?* (News). Sources. Link: ok. <https://www.wwno.org/politics/2025-04-29/may-3-election-whats-on-the-ballot>

**Research & associations**

- **Bureau of Governmental Research (New Orleans)**, *Bureau of Governmental Research, sheriff's tax renewal wins by two votes* (Research & associations). Sources. Link: ok. <https://www.bgr.org/sheriff-susan-hutsons-tax-renewal-wins-by-historically-close-margin-two-votes/>
- **Lincoln Institute of Land Policy**, *Lincoln Institute, assessment limits summary tables (2022)* (Research & associations). Sources. Also cited by CA, CT, FL, MD, MI, NY, SC. Link: ok. <https://www.lincolninst.edu/app/uploads/2024/12/assessment_limits_2022-3.xlsx>
- **Lincoln Institute of Land Policy**, *Lincoln Institute, property tax rate limits summary tables (2022)* (Research & associations). Sources. Also cited by AL, FL, IA, ID, KS, KY, MA, MI, MO. Link: ok. <https://apps.lincolninst.edu/uploads/summary-tables/rate-limits-summary-tables/rate-limits-2022-4.xlsx>
- **Liskow & Lewis (law firm)**, *Proposed Constitutional Amendment Would Expand Homestead Exemption for Senior Property Owners* (Research & associations). Sources. Link: ok. <https://www.liskow.com/insights/proposed-constitutional-amendment-would-expand-homestead-exemption-for-senior-pro-102mx4y/>
- **Mondaq (law-firm article syndication)**, *LDR Issues Guidance On Changes To The Inventory Tax Credit* (Research & associations). Sources. Link: ok. <https://webiis08.mondaq.com/unitedstates/tax-authorities/1770732/ldr-issues-guidance-on-changes-to-the-inventory-tax-credit>

**State government**

- **Louisiana Department of Revenue**, *Louisiana Dept. of Revenue, Revenue Information Bulletin 26-011 (inventory credit)* (State government). Sources. Link: ok. <https://dam.ldr.la.gov/lawspolicies/RIB%2026-011.pdf>
- **Louisiana Economic Development**, *Louisiana Economic Development, Industrial Tax Exemption Program* (State government). Sources. Link: ok. <https://www.opportunitylouisiana.gov/incentive/industrial-tax-exemption>
- **St. Tammany Parish Assessor (copy of a Louisiana Tax Commission report)**, *Louisiana Tax Commission, 2022 annual report* (State government). Sources. Link: ok. <https://stpao.org/wp-content/uploads/2025/04/LA-Tax-Commision-Annual-Report-2022-min.pdf>

### Maine (`/state/me/`): 32 sources

**Bills & legislative documents**

- **Maine Legislature**, *LD 140 (2025-26) bill status* (Bills & legislative documents). Sources. Link: ok. <https://legislature.maine.gov/LawMakerWeb/summary.asp?LD=140&SessionID=16>
- **Maine Legislature**, *LD 140 fiscal note* (Bills & legislative documents). Sources. Link: ok. <https://legislature.maine.gov/legis/bills/bills_132nd/fiscalnotes/FN014002.htm>
- **Maine Legislature**, *LD 290 engrossed fiscal note (2022 stabilization program)* (Bills & legislative documents). Sources. Link: ok. <https://legislature.maine.gov/legis/bills/bills_130th/fiscalnotes/FN029005.htm>
- **Maine Legislature**, *LD 542 (2025) bill status* (Bills & legislative documents). Sources. Link: ok. <https://legislature.maine.gov/LawMakerWeb/summary.asp?LD=542&SessionID=16>
- **Maine State Law and Legislative Reference Library**, *LD 2102 (2024) legislative history* (Bills & legislative documents). Sources. Link: ok. <https://lldc.mainelegislature.org/Open/Meta/LegHist/131/lh131-LD-2102.pdf>
- **Maine State Law and Legislative Reference Library**, *P.L. 2005, ch. 2 (LD 1)* (Bills & legislative documents). Sources. Link: ok. <https://lldc.mainelegislature.org/Open/Laws/2005/2005_PL_c002.pdf>
- **Maine State Law and Legislative Reference Library**, *P.L. 2023, ch. 603 (LD 2102), levy limit repeal* (Bills & legislative documents). Sources. Link: ok. <https://lldc.mainelegislature.org/Open/Laws/2023/2023_PL_c603.pdf>
- **Office of the Speaker, Maine House**, *MRS municipal commitment series (task force exhibit)* (Bills & legislative documents). Sources. Link: no response. <https://speaker.maine.gov/doc/12789>

**Constitution & statutes**

- **Maine Legislature**, *20-A M.R.S. §15690, local school budget articles* (Constitution & statutes). Sources. Link: ok. <https://legislature.maine.gov/statutes/20-A/title20-Asec15690.html>
- **Maine Legislature**, *30-A M.R.S. §706-A, county budget limit* (Constitution & statutes). Sources. Link: ok. <https://legislature.maine.gov/statutes/30-A/title30-Asec706-A.html>
- **Maine Legislature**, *36 M.R.S. §5219-KK, Property Tax Fairness Credit* (Constitution & statutes). Sources. Link: ok. <https://legislature.maine.gov/statutes/36/title36sec5219-KK.html>
- **Maine Legislature**, *36 M.R.S. §683-A, homestead and veteran exemptions from 2027* (Constitution & statutes). Sources. Link: no response. <https://legis.maine.gov/legis/statutes/36/title36sec683-A.html>
- **Maine Legislature**, *Title 36, §683: Exemption of homesteads* (Constitution & statutes). Sources. Link: ok. <https://legislature.maine.gov/statutes/36/title36sec683.html>
- **Maine Legislature**, *Title 36, §685: Duty of assessor; reimbursement by State* (Constitution & statutes). Sources. Link: ok. <https://legislature.maine.gov/statutes/36/title36sec685.html>

**Federal government & data**

- **U.S. Census Bureau**, *Census Bureau, State and Local Government Finances, FY2022 (Table 1)* (Federal government & data). Sources. Also cited by AL, AR, IA, KS, KY, LA, MA, MD, MI, MN, MO, MS, MT, NC, ND, NE, NH, NJ, NM, NV, NY, OH, OK, OR, PA, RI, SC, SD, TN, TX, UT, VA, VT, WA, WI, WV, WY. Link: ok. <https://www2.census.gov/programs-surveys/gov-finances/tables/2022/22slsstab1.xlsx>

**Free-market analysis**

- **Maine House Republicans**, *LD 2102 WILL RAISE PROPERTY TAXES* (Free-market analysis; March 16, 2024). What taxpayer groups say, Sources. Link: ok. <https://mainehousegop.org/newsroom/ld-2102-will-raise-property-taxes/>
- **Maine Policy Institute**, *Maine's Teacher Salary Mandate Comes at Taxpayers' Expense* (Free-market analysis; Aug. 28, 2026). What taxpayer groups say. Link: ok. <https://mainepolicy.org/maine-teacher-salary-mandate/>
- **Maine Policy Institute**, *Property tax stabilization program shifts burden to state taxpayers* (Free-market analysis; July 25, 2022). What taxpayer groups say. Link: ok. <https://mainepolicy.org/property-tax-stabilization-program-shifts-burden-to-state-taxpayers/>
- **Maine Policy Institute**, *Testimony in Support of LD 542: “An Act Regarding Municipal Property Tax Levy Limits”* (Free-market analysis; March 17, 2025). What taxpayer groups say. Link: ok. <https://legislature.maine.gov/testimony/resources/SLG20250317Van%20Pate133864749170285597.pdf>
- **Maine Policy Institute**, *Testimony: Protecting Property Taxpayers from Unsustainable Increases (LD 2102)* (Free-market analysis; Feb. 22, 2024). What taxpayer groups say. Link: ok. <https://mainepolicy.org/testimonies/testimony-protecting-property-taxpayers-from-unsustainable-increases-ld-2102/>
- **Maine Policy Institute**, *The Good, Bad, and Ugly of 2nd Session Bill Requests* (Free-market analysis; Oct. 27, 2025). What taxpayer groups say. Link: ok. <https://mainepolicy.org/the-good-bad-and-ugly-of-2nd-session-bill-requests/>
- **Maine Senate Republicans**, *Maine can’t become more affordable by taking more from taxpayers* (Free-market analysis; Sept. 11, 2026). What taxpayer groups say. Link: ok. <https://mesenategop.com/2026/09/11/maine-cant-become-more-affordable-by-taking-more-from-taxpayers/>
- **Maine Senate Republicans**, *Property taxes are becoming an existential threat to Maine’s homeowners* (Free-market analysis; Sept. 2, 2024). What taxpayer groups say, Sources. Link: ok. <https://mesenategop.com/2024/09/02/property-taxes-are-becoming-an-existential-threat-to-maines-homeowners/>

**Local government**

- **Portland Public Schools (Maine)**, *Portland Public Schools, voters approve FY27 budget* (Local government). Sources. Link: blocked to scripts (403). <https://www.portlandschools.org/calendars/news/~board/district-school-news/post/voters-decisively-approve-fy27-budget>
- **Town of Kennebunk, Maine**, *Exemptions and Tax Credits – Kennebunk, ME* (Local government). Sources. Link: ok. <https://kennebunkmaine.us/470/Exemptions-and-Tax-Credits>

**News**

- **Maine Morning Star**, *Legislature trying to reimburse municipalities after repeal of failed senior tax relief program* (News). Sources. Link: ok. <https://mainemorningstar.com/2024/02/13/legislature-trying-to-reimburse-municipalities-after-repeal-of-failed-senior-tax-relief-program/>
- **Spectrum News**, *Lewiston considers layoffs, hiring freezes to lower budget* (News). Sources. Link: ok. <https://spectrumlocalnews.com/me/maine/news/2026/04/16/lewiston-considers-layoffs--hiring-freezes-to-lower-budget>
- **Spectrum News**, *New Maine task force looks to find ways lower property taxes* (News). Sources. Link: ok. <https://spectrumlocalnews.com/me/maine/politics/2025/09/12/new-maine-task-force-looks-to-find-ways-lower-property-taxes>
- **Spectrum News**, *Portland taxpayers to bear increase after council approves municipal budget (Spectrum News)* (News). Sources. Link: ok. <https://spectrumlocalnews.com/me/maine/news/2026/06/02/portland-taxpayers-to-bear-5-7--increase-after-council-approves-municipal-budget>

**State government**

- **Maine Department of Treasury (tax administration)**, *Maine Revenue Services, municipal valuation return statistical summaries* (State government). Sources. Link: ok. <https://www.maine.gov/revenue/taxes/property-tax/municipal-services/valuation-return-statistical-summary>
- **Maine Legislature**, *Real Estate Property Tax Relief Task Force* (State government). Sources. Link: ok. <https://legislature.maine.gov/real-estate-property-tax-relief-task-force>
- **Maine State Law and Legislative Reference Library**, *LD 1 progress report (2014)* (State government). Sources. Link: ok. <https://lldc.mainelegislature.org/Open/Rpts/kf6784_z99m254_2014.pdf>

### Maryland (`/state/md/`): 42 sources

**Bills & legislative documents**

- **Maryland Department of Legislative Services**, *2023 - The 90 Day Report, A Review of the 2023 Legislative Session* (Bills & legislative documents). Sources. Link: ok. <https://dls.maryland.gov/pubs/prod/RecurRpt/23rs_90_Day_Report.pdf>
- **Maryland Department of Legislative Services**, *2024 - 90 Day Report, A Review of the 2024 Legislative Session* (Bills & legislative documents). Sources. Link: ok. <https://dls.maryland.gov/pubs/prod/RecurRpt/24rs_90_Day_Report.pdf>
- **Maryland Department of Legislative Services**, *2025 - 90 Day Report, A Review of the 2025 Legislative Session* (Bills & legislative documents). Sources. Link: ok. <https://dls.maryland.gov/pubs/prod/RecurRpt/25rs_90_Day_Report.pdf>
- **Maryland Department of Legislative Services**, *2026 - 90 Day Report, A Review of the 2026 Legislative Session* (Bills & legislative documents). Sources. Link: ok. <https://dls.maryland.gov/pubs/prod/RecurRpt/26rs_90_Day_Report.pdf>
- **Maryland Department of Legislative Services**, *DLS, homestead property tax credit tables (FY2025-27)* (Bills & legislative documents). Sources. Link: ok. <https://dls.maryland.gov/pubs/prod/NoPblTabPDF/2026HomesteadPropertyTaxCredit.pdf>
- **Maryland General Assembly**, *HB 133 (2025) fiscal note* (Bills & legislative documents). Sources. Link: ok. <https://mgaleg.maryland.gov/2025RS/fnotes/bil_0003/hb0133.pdf>
- **Maryland General Assembly**, *SB 114 (2023) fiscal note* (Bills & legislative documents). Sources. Link: ok. <https://mgaleg.maryland.gov/2023RS/fnotes/bil_0004/sb0114.pdf>
- **Maryland General Assembly**, *SB 204 (2025), Chapter 230* (Bills & legislative documents). Sources. Link: ok. <https://mgaleg.maryland.gov/2025rs/Chapters_noln/CH_230_sb0204t.pdf>
- **Maryland General Assembly**, *SB 740 (2012) fiscal note* (Bills & legislative documents). Sources. Link: ok. <https://mgaleg.maryland.gov/2012rs/fnotes/bil_0000/sb0740.pdf>
- **Maryland General Assembly**, *SB 848 (2012) fiscal note, school exception to charter limits* (Bills & legislative documents). Sources. Link: ok. <https://mgaleg.maryland.gov/2012rs/fnotes/bil_0008/sb0848.pdf>

**Constitution & statutes**

- **Maryland General Assembly**, *Md. Code, Educ. §5-235, local school funding* (Constitution & statutes). Sources. Link: ok. <https://mgaleg.maryland.gov/2026RS/Statute_Web/ged/5-235.pdf>
- **Maryland General Assembly**, *Md. Code, Tax-Prop. §2-205, constant yield rate* (Constitution & statutes). Sources. Link: ok. <https://mgaleg.maryland.gov/mgawebsite/Laws/StatuteText?article=gtp&section=2-205&enactments=false>
- **Maryland General Assembly**, *Md. Code, Tax-Prop. §6-308, rate increase notice and hearing* (Constitution & statutes). Sources. Link: ok. <https://mgaleg.maryland.gov/mgawebsite/Laws/StatuteText?article=gtp&section=6-308&enactments=false>

**Courts**

- **Maryland Judiciary**, *Maryland Supreme Court opinion, Renew Baltimore charter amendment (2025)* (Courts). Sources. Link: blocked to scripts (403). <https://www.mdcourts.gov/data/opinions/coa/2025/35a23.pdf>

**Federal government & data**

- **U.S. Census Bureau**, *Census Bureau, State and Local Government Finances, FY2022 (Table 1)* (Federal government & data). Sources. Also cited by AL, AR, IA, KS, KY, LA, MA, ME, MI, MN, MO, MS, MT, NC, ND, NE, NH, NJ, NM, NV, NY, OH, OK, OR, PA, RI, SC, SD, TN, TX, UT, VA, VT, WA, WI, WV, WY. Link: ok. <https://www2.census.gov/programs-surveys/gov-finances/tables/2022/22slsstab1.xlsx>

**Free-market analysis**

- **Committee to Control Montgomery County Spending (taxpayer ballot committee)**, *Stop the Spend Charter Amendment Fails* (Free-market analysis; Montgomery Perspective, Aug. 17, 2026). What taxpayer groups say, Sources. Link: ok. <https://montgomeryperspective.com/2026/08/17/stop-the-spend-charter-amendment-fails/>
- **Committee to Control Montgomery County Spending (taxpayer ballot committee)**, *Stop the Spend Initiative Submits over 11,200 Signatures* (Free-market analysis; July 21, 2026). What taxpayer groups say, Sources. Link: ok. <https://montgomeryperspective.com/2026/07/22/will-stop-the-spend-get-on-the-ballot/>
- **Maryland Public Policy Institute**, *(untitled)* (Free-market analysis). What taxpayer groups say. Link: ok. <https://www.mdpolicy.org/library/doclib/2023/06/Poll-Results-Kirwan-Tax-June-2023.pdf>
- **Renew Baltimore (taxpayer ballot committee)**, *There will be no baby bonus and no property tax cut on Baltimore City ballot* (Free-market analysis; WYPR, Aug. 29, 2024). What taxpayer groups say. Link: ok. <https://www.wypr.org/wypr-news/2024-08-29/there-will-be-no-baby-bonus-and-no-property-tax-cut-on-baltimore-city-ballot>
- **Tax Foundation**, *Two Virginia Income Tax Proposals Would Make the State Less Affordable* (Free-market analysis; Feb. 4, 2026). What taxpayer groups say, Sources. Link: ok. <https://taxfoundation.org/blog/virginia-income-tax-proposals-2026/>

**Local government**

- **Montgomery County, Maryland**, *Montgomery County Bill 47-26 (enacted Nov. 17, 2026)* (Local government). Sources. Link: ok. <https://apps.montgomerycountymd.gov/ccllims/DownloadFilePage?FileName=2934_1_27143_Bill_47-26_Enacted_20261117.pdf>
- **Montgomery County, Maryland**, *Montgomery County Council minutes, May 25, 2023* (Local government). Sources. Link: ok. <https://www.montgomerycountymd.gov/COUNCIL/Resources/Files/agenda/col/2023/20230525/minutes-05252023.pdf>
- **Montgomery County, Maryland**, *Montgomery County Resolution 20-1143 (Income Tax Offset Credit, FY2027)* (Local government). Sources. Link: ok. <https://apps.montgomerycountymd.gov/ccllims/DownloadFilePage?FileName=12830_1_26811_Resolution_20-1143_Adopted_20260521.pdf>
- **Prince George's County, Maryland**, *Prince George's County, FY2025 approved operating budget (revenue history)* (Local government). Sources. Link: blocked to scripts (403). <https://www.princegeorgescountymd.gov/sites/default/files/media-document/FY%20%202025%20Approved%20Operating%20Budget.pdf>

**News**

- **Montgomery Community Media**, *Councilmembers Support 4.7-Cent Property Tax Increase* (News). Sources. Link: ok. <https://www.mymcmedia.org/councilmembers-support-4-7-cent-property-tax-increase/>
- **Montgomery Perspective (Adam Pagnucco blog)**, *Another Tax Hike? - Montgomery Perspective* (News). Sources. Link: ok. <https://montgomeryperspective.com/2026/08/03/another-tax-hike/>
- **Montgomery Perspective (Adam Pagnucco blog)**, *How the Council Voted on Making Property Tax Hikes Easier* (News). Sources. Link: HTTP 511. <https://montgomeryperspective.com/2024/07/24/how-the-council-voted-on-making-property-tax-hikes-easier/>
- **Montgomery Perspective (Adam Pagnucco blog)**, *MoCo’s Shocking Homeowner Tax Hike* (News). Sources. Link: ok. <https://montgomeryperspective.com/2026/07/02/mocos-shocking-homeowner-tax-hike/>
- **Montgomery Perspective (Adam Pagnucco blog)**, *More Outrage Over Taxes: Top Stories, August 2026* (News). Sources. Link: ok. <https://montgomeryperspective.com/2026/09/04/more-outrage-over-taxes-top-stories-august-2026/>
- **Montgomery Perspective (Adam Pagnucco blog)**, *Should We Make Property Tax Hikes Easier? Part Two* (News). Sources. Link: ok. <https://montgomeryperspective.com/2024/07/18/should-we-make-property-tax-hikes-easier-part-two/>
- **Montgomery Perspective (Adam Pagnucco blog)**, *The Challenge of Getting to Eight* (News). Sources. Link: ok. <https://montgomeryperspective.com/2026/05/13/the-challenge-of-getting-to-eight/>

**Research & associations**

- **Lincoln Institute of Land Policy**, *Lincoln Institute, assessment limits summary tables (2022)* (Research & associations). Sources. Also cited by CA, CT, FL, LA, MI, NY, SC. Link: ok. <https://www.lincolninst.edu/app/uploads/2024/12/assessment_limits_2022-3.xlsx>
- **Lincoln Institute of Land Policy**, *Lincoln Institute, truth in taxation summary tables (2024)* (Research & associations). Sources. Also cited by DE, GA, IA, IL, KY, MI, MN, MO, NC, ND, NE, NM, NV, NY, OH, OK, OR, PA, RI, TN, TX, UT, VA, VT, WV. Link: ok. <https://www.lincolninst.edu/app/uploads/2024/10/truth_in_taxation_2024.xlsx>
- **Lincoln Institute of Land Policy (PDF on Pardot storage)**, *Um, truth-in-taxation working paper (Lincoln Institute, 2024)* (Research & associations). Sources. Link: ok. <https://storage.pardot.com/153411/1721770738w2cOfbLK/Um_WP24YU1.pdf>
- **Maryland Association of Counties (Conduit Street)**, *Montgomery Residents Vote to Remodel Property Tax Structure, Expand Council Membership* (Research & associations). Sources. Link: ok. <https://conduitstreet.mdcounties.org/2020/11/04/montgomery-residents-vote-to-remodel-property-tax-structure-expand-council-membership/>

**State government**

- **Maryland Board of Public Works**, *Board of Public Works, FY2027 state property tax rate* (State government). Sources. Link: ok. <https://bpw.maryland.gov/Documents/State%20Tax%20Rate/2027%20-%20State%20Tax%20Rate.pdf>
- **Maryland State Board of Elections**, *Maryland State Board of Elections, 2026 general election sample ballot (Cecil)* (State government). Sources. Link: ok. <https://www.elections.maryland.gov/elections/2026/general_ballots/Cecil.pdf>
- **Maryland State Board of Elections**, *Montgomery County 2020 ballot question results (official)* (State government). Sources. Link: ok. <https://elections.maryland.gov/elections/archive/2020/results/General/gen_qresults_2020_4_16_1.html>
- **Maryland State Department of Assessments and Taxation**, *Constant Yield Tax Rates* (State government). Sources. Link: ok. <https://dat.maryland.gov/realproperty/Pages/Constant-Yield-Tax-Rates.aspx>
- **Maryland State Department of Assessments and Taxation**, *SDAT tax rates and homestead credit caps, 2025-26* (State government). Sources. Link: ok. <https://dat.maryland.gov/Documents/Accessible%20Documents/Real%20Property%20Reports/Tax%20Rates%20and%20Homestead%20Cap%20Percentages/County%20%26%20Municipal%20property%20tax%20rates%20%26%20Homestead%20Credit%20Caps%20in%20effect%20for%20July%201%2c%202025%20tax%20bills_0426-A%20%281%29.pdf>
- **Maryland State Department of Assessments and Taxation**, *SDAT tax rates, 2023-24* (State government). Sources. Link: ok. <https://dat.maryland.gov/Documents/Accessible%20Documents/Real%20Property%20Reports/Tax%20Rates%20and%20Homestead%20Cap%20Percentages/County%20%26%20Municipal%20property%20tax%20rates%20in%20effect%20for%20July%201%2c%202023%20tax%20bills_0426-A.pdf>
- **Maryland State Department of Assessments and Taxation**, *Tax Rates 2026-2027 - Tax Table & Homestead Credit Caps* (State government). Sources. Link: ok. <https://dat.maryland.gov/SiteAssets/Pages/Tax-Rates/Tax%20Rates%202026-2027%20-%20Tax%20Table%20&%20Homestead%20Credit%20Caps_July%202026_0726-A.pdf>

### Massachusetts (`/state/ma/`): 51 sources

**Bills & legislative documents**

- **Massachusetts General Court**, *Bill S.2902* (Bills & legislative documents). Sources. Link: ok. <https://malegislature.gov/Bills/194/S2902>
- **Massachusetts General Court**, *Bill S.2917* (Bills & legislative documents). Sources. Link: ok. <https://malegislature.gov/Bills/194/S2917>
- **Massachusetts General Court**, *Massachusetts Senate press release, property tax relief package (Jan. 15, 2026)* (Bills & legislative documents). Sources. Link: ok. <https://malegislature.gov/PressRoom/Detail?pressReleaseId=309>
- **Massachusetts General Court**, *Senate Journal, Jan. 15, 2026* (Bills & legislative documents). Sources. Link: ok. <https://malegislature.gov/Journal/Senate/194/1123/sj01152026_0100PM.pdf>

**Constitution & statutes**

- **Massachusetts General Court**, *General Law - Part I, Title IX, Chapter 58, Section 1A* (Constitution & statutes). Sources. Link: no response. <https://malegislature.gov/Laws/GeneralLaws/PartI/TitleIX/Chapter58/Section1A>
- **Massachusetts General Court**, *General Law - Part I, Title IX, Chapter 59, Section 21C* (Constitution & statutes). Sources. Link: ok. <https://malegislature.gov/Laws/GeneralLaws/PartI/TitleIX/Chapter59/Section21C>
- **Massachusetts General Court**, *General Law - Part I, Title IX, Chapter 59, Section 5C* (Constitution & statutes). Sources. Link: ok. <https://malegislature.gov/Laws/GeneralLaws/PartI/TitleIX/Chapter59/Section5C>
- **Massachusetts General Court**, *General Law - Part I, Title VII, Chapter 40, Section 56* (Constitution & statutes). Sources. Link: no response. <https://malegislature.gov/Laws/GeneralLaws/PartI/TitleVII/Chapter40/Section56>
- **Massachusetts General Court**, *General Law - Part I, Title VII, Chapter 44B, Section 3* (Constitution & statutes). Sources. Link: ok. <https://malegislature.gov/Laws/GeneralLaws/PartI/TitleVII/Chapter44B/Section3>

**Courts**

- **Justia (copies of state codes)**, *Supreme Judicial Court, SJC-13885 (2026)* (Courts). Sources. Link: blocked to scripts (403). <https://law.justia.com/cases/massachusetts/supreme-court/2026/sjc-13885.html>

**Federal government & data**

- **U.S. Census Bureau**, *Census Bureau, State and Local Government Finances, FY2022 (Table 1)* (Federal government & data). Sources. Also cited by AL, AR, IA, KS, KY, LA, MD, ME, MI, MN, MO, MS, MT, NC, ND, NE, NH, NJ, NM, NV, NY, OH, OK, OR, PA, RI, SC, SD, TN, TX, UT, VA, VT, WA, WI, WV, WY. Link: ok. <https://www2.census.gov/programs-surveys/gov-finances/tables/2022/22slsstab1.xlsx>

**Free-market analysis**

- **Fiscal Alliance Foundation**, *Proposition 2½ saves homeowners thousands and remains a critical protection* (Free-market analysis; May 5, 2026). What taxpayer groups say. Link: ok. <https://www.fiscalalliancefoundation.org/prop-2-5-study>
- **Fiscal Alliance Foundation**, *Rent control ballot measure would raise property taxes on homeowners* (Free-market analysis; June 4, 2026). What taxpayer groups say. Link: ok. <https://www.fiscalalliancefoundation.org/rent-control-property-taxes>
- **Massachusetts Fiscal Alliance (State Policy Network associate)**, *Defend Proposition 2 ½. Protect Taxpayers. Stop the Property Tax Grab.* (Free-market analysis; online by Jan. 22, 2026, its first archive.org capture). What taxpayer groups say. Link: ok. <https://www.votervoice.net/MASSFISCAL/Campaigns/132431/Respond>
- **Massachusetts Fiscal Alliance (State Policy Network associate)**, *MassFiscal Responds to Mayor Wu’s Call to Undermine Proposition 2½* (Free-market analysis; Sept. 23, 2025). What taxpayer groups say. Link: blocked to scripts (403). <https://www.massfiscal.org/massfiscal_responds_to_mayor_wu_s_call_to_undermine_proposition_2>
- **Massachusetts Fiscal Alliance (State Policy Network associate)**, *The Push to Weaken Prop 2 ½* (Free-market analysis; Dec. 17, 2025). What taxpayer groups say. Link: blocked to scripts (403). <https://www.massfiscal.org/the_push_to_weaken_prop_2>
- **Pioneer Institute**, *Mayor Wu’s Commercial Property Tax Proposal: A Solution or a Snuff?* (Free-market analysis; April 2, 2024). What taxpayer groups say. Link: ok. <https://pioneerinstitute.org/mayor-wus-commercial-property-tax-proposal-a-solution-or-a-snuff/>
- **Pioneer Institute (Pioneer New England Legal Foundation)**, *Pioneer Calls on MA Leaders to Probe Department Of Revenue’s Inaction* (Free-market analysis; Sept. 21, 2026). What taxpayer groups say, Sources. Link: ok. <https://pioneerinstitute.org/pioneer-calls-on-ma-leaders-to-probe-department-of-revenues-inaction/>
- **Pioneer Institute (Pioneer New England Legal Foundation)**, *Pioneer New England Legal Foundation Urges DOR to Reopen Tax Assessments Probe After Boston Makes Initial Disclosure of 150 Properties Affected by Retaliatory Assessment Increases* (Free-market analysis; Aug. 18, 2026). What taxpayer groups say, Sources. Link: ok. <https://pioneerinstitute.org/pioneer-new-england-legal-foundation-urges-dor-to-reopen-tax-assessments-probe-after-boston-makes-initial-disclosure-of-150-properties-affected-by-retaliatory-assessment-increases/>
- **Tax Foundation**, *Massachusetts Proposition 2½ Is Working* (Free-market analysis; Nov. 14, 2025). What taxpayer groups say, Sources. Link: ok. <https://taxfoundation.org/research/all/state/massachusetts-property-tax-proposition-2-12/>

**Free-market groups & GOP caucuses**

- **Citizens for Limited Taxation (Massachusetts)**, *Citizens for Limited Taxation (archived; ceased operations in 2022)* (Free-market groups & GOP caucuses). Sources. Link: no response. <https://cltg.org/>

**Local government**

- **City of Boston**, *FY27 Property Taxes* (Local government). Sources. Link: ok. <https://boston.gov/departments/budget/fy27-property-taxes>
- **City of Cambridge, Massachusetts**, *Cambridge, FY2027 tax rate letter* (Local government). Sources. Link: ok. <https://www.cambridgema.gov/-/media/files/financedepartment/propertytaxnewsletters/fy27/taxrateletterfy27.pdf>
- **Town of Marblehead, Massachusetts**, *Town of Marblehead, official June 9, 2026 election results* (Local government). Sources. Link: blocked to scripts (403). <https://marbleheadma.gov/wp-content/uploads/2026/06/Town-election-official-results-June-9-2026.pdf>

**News**

- **Boston Globe**, *Across Massachusetts, towns are asking for record property tax hikes to meet rising costs* (News). Sources. Link: ok. <https://www.bostonglobe.com/2026/03/24/metro/massachusetts-overrides-roundup/>
- **Boston.com**, *Brookline voters overwhelmingly approve tax override to avoid school, public safety cuts* (News). Sources. Link: ok. <https://www.boston.com/news/local-news/2026/05/11/brookline-voters-overwhelmingly-approve-tax-override-to-avoid-school-public-safety-cuts/>
- **Cambridge Day**, *Council approves tax increase, warns of difficult budget season ahead* (News). Sources. Link: ok. <https://www.cambridgeday.com/2026/09/29/council-apptax-increase-difficult-budget/>
- **CommonWealth Beacon**, *The geography of Proposition 2½ overrides (CommonWealth Beacon)* (News). Sources. Link: ok. <https://commonwealthbeacon.org/economy/the-geography-of-proposition-2frac12-overrides/>
- **Daily News of Newburyport**, *Report: Prop 2½ keeping local taxes down* (News). Sources. Link: ok. <https://www.newburyportnews.com/news/report-prop-2-keeping-local-taxes-down/article_f96e818f-7dc4-5342-b9f9-94c644cebeb4.html>
- **GBH (Boston)**, *Income tax cut ballot question tossed by state’s highest court* (News). Sources. Link: ok. <https://www.wgbh.org/news/local/2026-06-18/income-tax-cut-ballot-question-tossed-by-states-highest-court>
- **Marblehead Independent**, *NEWS ANALYSIS: Marblehead’s $17.3 million night ranks second in state history* (News). Sources. Link: ok. <https://www.marbleheadindependent.com/news-analysis-marbleheads-17-3-million-override-night-ranks-second-in-state-history/>
- **WBUR (Boston)**, *Boston City Council sets property tax rates, effectively approving 13% residential hike* (News). Sources. Link: ok. <https://www.wbur.org/news/2025/12/10/boston-city-council-property-tax-increase>
- **WBUR (Boston)**, *Mass. senators are still blocking Wu's property tax shift plan. Here's what they want to do instead* (News). Sources. Link: ok. <https://www.wbur.org/news/2025/12/10/boston-tax-shift-home-rule-senate-plan-brownsberger-collins>
- **WBUR (Boston)**, *Massachusetts Senate rejects Boston Mayor Michelle Wu’s tax-shift proposal* (News). Sources. Link: ok. <https://www.wbur.org/news/2026/01/15/massachusetts-senate-boston-wu-tax-shift>
- **WBUR (Boston)**, *Mayor Wu: Boston residents' property taxes to increase 13% in January* (News). Sources. Link: ok. <https://www.wbur.org/news/2025/12/03/mayor-wu-boston-property-taxes-residential-increase-home-rule>
- **Western Mass News**, *Prop. 2-1/2 override explained: Why 54 Massachusetts towns want higher taxes* (News). Sources. Link: ok. <https://www.westernmassnews.com/2026/06/08/prop-2-12-override-explained-why-54-massachusetts-towns-want-higher-taxes/>
- **YourArlington**, *Arlington voters overwhelmingly approve $14.8 million override* (News). Sources. Link: ok. <https://yourarlington.com/2026/04/town-election-override03282026/>

**Research & associations**

- **Community Preservation Coalition (Massachusetts)**, *Community Preservation Coalition* (Research & associations). Sources. Link: blocked to scripts (403). <https://www.communitypreservation.org/>
- **Lincoln Institute of Land Policy**, *Lincoln Institute, property tax rate limits summary tables (2022)* (Research & associations). Sources. Also cited by AL, FL, IA, ID, KS, KY, LA, MI, MO. Link: ok. <https://apps.lincolninst.edu/uploads/summary-tables/rate-limits-summary-tables/rate-limits-2022-4.xlsx>
- **Massachusetts Municipal Association**, *3 ballot questions raise concerns for local leaders* (Research & associations). Sources. Link: ok. <https://www.mma.org/3-ballot-questions-raise-concerns-for-local-leaders/>
- **Massachusetts Municipal Association**, *Gov. Healey signs FY27 state budget with $40M UGGA increase* (Research & associations). Sources. Link: ok. <https://www.mma.org/gov-healey-signs-fy27-state-budget-with-40m-ugga-increase/>
- **Massachusetts Municipal Association**, *Key sections of Municipal Empowerment Act move in House* (Research & associations). Sources. Link: ok. <https://www.mma.org/key-sections-of-municipal-empowerment-act-move-in-house/>
- **Massachusetts Municipal Association**, *Municipal Empowerment Act awaits action in House* (Research & associations). Sources. Link: ok. <https://www.mma.org/municipal-empowerment-act-awaits-action-in-house/>

**State government**

- **Massachusetts Department of Revenue**, *DOR TIR 25-7, senior circuit breaker update (tax year 2025)* (State government). Sources. Link: blocked to scripts (403). <https://mass.gov/technical-information-release/tir-25-7-annual-update-of-real-estate-tax-credit-for-certain-persons-age-65-and-older>
- **Massachusetts Department of Revenue**, *DOR TIR 26-6, senior circuit breaker update (tax year 2026)* (State government). Sources. Link: blocked to scripts (403). <https://www.mass.gov/technical-information-release/tir-26-6-annual-update-of-real-estate-tax-credit-for-certain-persons-age-65-and-older>
- **Massachusetts Division of Local Services, Department of Revenue**, *DLS, analyzing FY2026 new growth* (State government). Sources. Link: blocked to scripts (403). <https://www.mass.gov/info-details/analyzing-fy2026-new-growth>
- **Massachusetts Division of Local Services, Department of Revenue**, *DLS, FY2026 excess levy capacity and levy limits* (State government). Sources. Link: blocked to scripts (403). <https://www.mass.gov/info-details/examining-fy26-excess-levy-capacity-and-levy-limits>
- **Massachusetts Division of Local Services, Department of Revenue**, *DLS, FY2026 tax levies, assessed values and tax rates* (State government). Sources. Link: blocked to scripts (403). <https://www.mass.gov/info-details/fy2026-tax-levies-assessed-values-and-tax-rates>
- **Massachusetts Division of Local Services, Department of Revenue**, *DLS, Proposition 2½ election results and FY2026 analysis* (State government). Sources. Link: blocked to scripts (403). <https://www.mass.gov/info-details/reporting-proposition-2-12-election-results-and-related-fy2026-analysis>
- **Secretary of the Commonwealth of Massachusetts**, *Secretary of the Commonwealth, 2026 Information for Voters* (State government). Sources. Link: ok. <https://www.sec.state.ma.us/divisions/elections/download/information-for-voters/archive/IFV_2026%20English.pdf>
- **Secretary of the Commonwealth of Massachusetts**, *Secretary of the Commonwealth, statewide ballot question results* (State government). Sources. Link: ok. <https://www.sec.state.ma.us/divisions/elections/research-and-statistics/balmresults-open.htm>

### Michigan (`/state/mi/`): 51 sources

**Bills & legislative documents**

- **Michigan Legislature**, *Act No. 179 Public Acts of 2015* (Bills & legislative documents). Sources. Link: ok. <https://www.legislature.mi.gov/documents/2015-2016/publicact/pdf/2015-PA-0179.pdf>
- **Michigan Legislature**, *House Bill 5872 of 2026* (Bills & legislative documents). Sources. Link: ok. <https://www.legislature.mi.gov/Bills/Bill?ObjectName=2026-HB-5872>
- **Michigan Legislature**, *House Bill 5873 of 2026* (Bills & legislative documents). Sources. Link: ok. <https://www.legislature.mi.gov/Bills/Bill?ObjectName=2026-HB-5873>
- **Michigan Legislature**, *House Bill 5878 of 2026* (Bills & legislative documents). Sources. Link: ok. <https://www.legislature.mi.gov/Bills/Bill?ObjectName=2026-HB-5878>
- **Michigan Legislature**, *House Bill 5880 of 2026* (Bills & legislative documents). Sources. Link: ok. <https://www.legislature.mi.gov/Bills/Bill?ObjectName=2026-HB-5880>
- **Michigan Legislature**, *House Fiscal Agency analysis, HB 5872 (uncapping)* (Bills & legislative documents). Sources. Link: ok. <https://legislature.mi.gov/documents/2025-2026/billanalysis/House/pdf/2026-HLA-5872-4GXWSY83.pdf>
- **Michigan Legislature**, *House Fiscal Agency analysis, HB 5873 (State Education Tax)* (Bills & legislative documents). Sources. Link: ok. <https://www.legislature.mi.gov/documents/2025-2026/billanalysis/House/pdf/2026-HLA-5873-6YRMXD9J.pdf>
- **Michigan Legislature**, *House Fiscal Agency analysis, HB 5878 (personal property)* (Bills & legislative documents). Sources. Link: ok. <https://legislature.mi.gov/documents/2025-2026/billanalysis/House/pdf/2026-HLA-5878-CWPMHR6N.pdf>
- **Michigan Legislature**, *House Legislative Analysis, truth in budgeting (1995)* (Bills & legislative documents). Sources. Link: ok. <https://www.legislature.mi.gov/documents/1995-1996/billanalysis/House/pdf/1995-HLA-4518-B.pdf>
- **Michigan Legislature**, *Senate Bill 1039 of 2026* (Bills & legislative documents). Sources. Link: ok. <https://www.legislature.mi.gov/Bills/Bill?ObjectName=2026-SB-1039>

**Constitution & statutes**

- **Michigan Legislature**, *MCL - Article IX § 31* (Constitution & statutes). Sources. Link: ok. <https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-Article-IX-31>
- **Michigan Legislature**, *MCL - Section 141.412* (Constitution & statutes). Sources. Link: ok. <https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-141-412>
- **Michigan Legislature**, *MCL - Section 141.436* (Constitution & statutes). Sources. Link: ok. <https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-141-436>
- **Michigan Legislature**, *MCL - Section 206.520* (Constitution & statutes). Sources. Link: ok. <https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-206-520>
- **Michigan Legislature**, *MCL - Section 206.522* (Constitution & statutes). Sources. Link: ok. <https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-206-522>
- **Michigan Legislature**, *MCL - Section 211.24e* (Constitution & statutes). Sources. Link: ok. <https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-211-24e>
- **Michigan Legislature**, *MCL - Section 211.27a* (Constitution & statutes). Sources. Link: ok. <https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-211-27a>
- **Michigan Legislature**, *MCL - Section 211.34d* (Constitution & statutes). Sources. Link: ok. <https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-211-34d>
- **Michigan Legislature**, *MCL - Section 211.7b* (Constitution & statutes). Sources. Link: ok. <https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-211-7b>
- **Michigan Legislature**, *MCL 168.641, election dates* (Constitution & statutes). Sources. Link: ok. <https://www.legislature.mi.gov/Laws/MCL?objectName=MCL-168-641>
- **Michigan Legislature**, *MCL 380.1211, school operating millage* (Constitution & statutes). Sources. Link: ok. <https://www.legislature.mi.gov/Laws/MCL?objectName=MCL-380-1211>
- **Michigan Legislature**, *Michigan Constitution, article IX* (Constitution & statutes). Sources. Link: ok. <https://www.legislature.mi.gov/documents/mcl/pdf/mcl-Constitution-IX.pdf>

**Federal government & data**

- **U.S. Census Bureau**, *Census Bureau, State and Local Government Finances, FY2022 (Table 1)* (Federal government & data). Sources. Also cited by AL, AR, IA, KS, KY, LA, MA, MD, ME, MN, MO, MS, MT, NC, ND, NE, NH, NJ, NM, NV, NY, OH, OK, OR, PA, RI, SC, SD, TN, TX, UT, VA, VT, WA, WI, WV, WY. Link: ok. <https://www2.census.gov/programs-surveys/gov-finances/tables/2022/22slsstab1.xlsx>

**Free-market analysis**

- **Mackinac Center for Public Policy**, *A look at Michigan’s property tax* (Free-market analysis; June 2, 2026). What taxpayer groups say, Sources. Link: ok. <https://www.mackinac.org/blog/2026/a-look-at-michigans-property-tax>
- **Mackinac Center for Public Policy**, *Michigan’s local tax votes shouldn’t happen when turnout is lowest* (Free-market analysis; Sept. 29, 2026). What taxpayer groups say. Link: ok. <https://www.mackinac.org/blog/2026/michigans-local-tax-votes-shouldnt-happen-when-turnout-is-lowest>
- **Mackinac Center for Public Policy**, *Senior discount won’t solve Michigan’s property tax problem* (Free-market analysis; Feb. 11, 2026). What taxpayer groups say, Sources. Link: ok. <https://www.mackinac.org/blog/2026/senior-discount-wont-solve-michigans-property-tax-problem>
- **Mackinac Center for Public Policy**, *Some Detroiters pay high property taxes, others don’t* (Free-market analysis; May 12, 2026). What taxpayer groups say, Sources. Link: ok. <https://www.mackinac.org/blog/2026/some-detroiters-pay-high-property-taxes-others-dont>
- **Michigan House Republicans**, *Rep. Bohnak announces monumental $5 billion state property tax relief plan* (Free-market analysis; April 22, 2026). What taxpayer groups say. Link: ok. <https://gophouse.org/posts/rep-bohnak-announces-monumental-5-billion-state-property-tax-relief-plan>
- **Michigan House Republicans**, *Rep. Robinson secures House approval of major property tax relief plan lowering costs for Michigan families* (Free-market analysis; May 22, 2026). What taxpayer groups say. Link: ok. <https://gophouse.org/posts/rep-robinson-secures-house-approval-of-major-property-tax-relief-plan-lowering-costs-for-michigan-families>
- **Michigan Senate Republicans**, *Nesbitt bill would eliminate state property tax* (Free-market analysis; June 11, 2026). What taxpayer groups say. Link: ok. <https://www.senatoraricnesbitt.com/nesbitt-bill-would-eliminate-state-property-tax/>

**Free-market groups & GOP caucuses**

- **Mackinac Center for Public Policy**, *Voters can lower their own property taxes under Michigan rules* (Free-market groups & GOP caucuses). What taxpayer groups say, Sources. Link: ok. <https://www.mackinac.org/blog/2026/voters-can-lower-their-own-property-taxes-under-michigan-rules>

**Local government**

- **Presque Isle Township (Michigan)**, *Presque Isle Township assessor, Proposal A and the 2026 multiplier* (Local government). Sources. Link: ok. <https://presqueisletwp.org/wp-content/uploads/2026/01/Proposal-A-26.pdf>

**News**

- **Bridge Michigan**, *Property tax elimination proposal fails to make Michigan ballot — again* (News). Sources. Link: ok. <https://bridgemi.com/michigan-government/property-tax-elimination-proposal-fails-to-make-michigan-ballot-again/>
- **Michigan Public**, *House passes property tax cut bills, holds off on tax increases to fill budget hole* (News). Sources. Link: ok. <https://www.michiganpublic.org/politics-government/2026-05-21/house-passes-property-tax-cut-bills-holds-off-on-tax-increases-to-fill-budget-hole>
- **Michigan Public**, *Michigan's November 2026 ballot is official, and includes two questions for all voters* (News). Sources. Link: ok. <https://www.michiganpublic.org/politics-government/2026-09-04/michigans-november-2026-ballot-is-official-includes-two-questions-for-all-voters>

**Research & associations**

- **Lincoln Institute of Land Policy**, *Lincoln Institute, assessment limits summary tables (2022)* (Research & associations). Sources. Also cited by CA, CT, FL, LA, MD, NY, SC. Link: ok. <https://www.lincolninst.edu/app/uploads/2024/12/assessment_limits_2022-3.xlsx>
- **Lincoln Institute of Land Policy**, *Lincoln Institute, levy limits summary tables (2022)* (Research & associations). Sources. Also cited by AK, AR, DE, IL. Link: ok. <https://www.lincolninst.edu/app/uploads/2025/01/levy_limits_2022.xlsx>
- **Lincoln Institute of Land Policy**, *Lincoln Institute, property tax rate limits summary tables (2022)* (Research & associations). Sources. Also cited by AL, FL, IA, ID, KS, KY, LA, MA, MO. Link: ok. <https://apps.lincolninst.edu/uploads/summary-tables/rate-limits-summary-tables/rate-limits-2022-4.xlsx>
- **Lincoln Institute of Land Policy**, *Lincoln Institute, truth in taxation summary tables (2024)* (Research & associations). Sources. Also cited by DE, GA, IA, IL, KY, MD, MN, MO, NC, ND, NE, NM, NV, NY, OH, OK, OR, PA, RI, TN, TX, UT, VA, VT, WV. Link: ok. <https://www.lincolninst.edu/app/uploads/2024/10/truth_in_taxation_2024.xlsx>
- **Michigan Municipal League**, *Headlee Rollback and Headlee Override Introduction* (Research & associations). Sources. Link: ok. <https://mml.org/wp-content/uploads/2025/12/x-FS-Headlee-Plus-2026.pdf>
- **Michigan Municipal League**, *House Rushes Through Property Tax Cut Bills Without Replacement Revenue* (Research & associations). Sources. Link: ok. <https://mml.org/inside208/2026/05/21/house-rushes-through-property-tax-cut-bills-without-replacement-revenue/>

**State government**

- **Michigan Department of State**, *Board of State Canvassers certifies 2026 general election* (State government). Sources. Link: ok. <https://www.michigan.gov/sos/resources/news/2026/11/23/michigan-board-of-state-canvassers-certifies-record-breaking-2026-general-election>
- **Michigan Department of State**, *Statewide Petition Status 2025-6* (State government). Sources. Link: ok. <https://www.michigan.gov/sos/-/media/Project/Websites/sos/BSC-Announcements/Statewide-Petition-Status.pdf>
- **Michigan Department of the Treasury**, *Michigan Taxpayers Encouraged to Check Eligibility for Homestead Property Tax Credit* (State government). Sources. Link: ok. <https://www.michigan.gov/treasury/news/2026/03/06/michigan-taxpayers-encouraged-to-check-eligibility-for-homestead-property-tax-credit>
- **Michigan Department of the Treasury**, *State Tax Commission Bulletin 15 of 2026, 2027 inflation rate multiplier* (State government). Sources. Link: ok. <https://www.michigan.gov/treasury/-/media/Project/Websites/treasury/STC/Bulletins/2026/Bulletin-15-of-2026---IRM.pdf>
- **Michigan Department of the Treasury**, *State Tax Commission Bulletin 2 of 2026, millage rollback* (State government). Sources. Link: ok. <https://www.michigan.gov/taxes/-/media/Project/Websites/treasury/STC/Bulletins/2026/Bulletin-2-of-2026---Millage-Rollback.pdf>
- **Michigan Department of Treasury (tax administration)**, *Local Community Stabilization Share (LCSS) Revenue Available* (State government). Sources. Link: ok. <https://www.michigan.gov/taxes/property/ppt/reimburse/lcss-revenue-available>
- **Michigan Department of Treasury (tax administration)**, *Revenue Administrative Bulletin 2021-25* (State government). Sources. Link: ok. <https://www.michigan.gov/taxes/rep-legal/rab/rabhtml/2021/revenue-administrative-bulletin-2021-25>
- **Michigan Department of Treasury (tax administration)**, *Tax Year 2025 Information* (State government). Sources. Link: ok. <https://www.michigan.gov/taxes/iit/tax-guidance/tax-year-info/tax-year-2025-guidance>
- **Michigan Department of Treasury (tax administration)**, *Treasury, 2025 ad valorem tax levy report* (State government). Sources. Link: ok. <https://www.michigan.gov/taxes/-/media/Project/Websites/taxes/Tax-Levy-Reports/2025-Ad-Valorem-Tax-Levy-Report.pdf>
- **Michigan Office of the Governor**, *Gov. Whitmer Signs Bills to Extend Property Tax Relief, Support the Detroit/Wayne County Port Authority, and More* (State government). Sources. Link: ok. <https://michigan.gov/whitmer/news/press-releases/2026/07/27/whitmer-signs-bills-to-extend-property-tax-relief-support-the-detroit-wayne-county-port-authority>

### Minnesota (`/state/mn/`): 40 sources

**Bills & legislative documents**

- **Minnesota House of Representatives**, *House GOP pushes for $4 billion property tax refund as DFL warns of risks to MN's hospitals, schools - Session Daily* (Bills & legislative documents). Sources. Link: ok. <https://www.house.mn.gov/SessionDaily/Story/19081>
- **Minnesota House of Representatives**, *House Research Department, Levy Limits (December 2024)* (Bills & legislative documents). Sources. Link: ok. <https://www.house.mn.gov/hrd/pubs/ss/sslvylmt.pdf>
- **Minnesota House of Representatives**, *New Laws - Minnesota House Public Information Services (5642)* (Bills & legislative documents). Sources. Link: ok. <https://www.house.mn.gov/NewLaws/story/2025/5642>
- **Minnesota House of Representatives**, *New Laws - Minnesota House Public Information Services (5779)* (Bills & legislative documents). Sources. Link: ok. <https://www.house.mn.gov/NewLaws/story/2026/5779>
- **Minnesota House of Representatives**, *Omnibus tax bill headed to governor's desk after lawmakers strike Sunday night deal - Session Daily* (Bills & legislative documents). Sources. Link: ok. <https://www.house.mn.gov/SessionDaily/Story/19199>
- **Minnesota Office of the Revisor of Statutes**, *Laws 2026, chapter 128 (omnibus tax law)* (Bills & legislative documents). Sources. Link: ok. <https://www.revisor.mn.gov/laws/2026/0/Session%2BLaw/Chapter/128/2026-07-20%2015%3A30%3A31%2B00%3A00/pdf>
- **Minnesota Office of the Revisor of Statutes**, *SF 4608 (2026) bill status* (Bills & legislative documents). Sources. Link: ok. <https://www.revisor.mn.gov/bills/94/2026/0/SF/4608>
- **Minnesota Office of the Revisor of Statutes**, *SF 4756 (2026), Kreun levy limit bill* (Bills & legislative documents). Sources. Link: ok. <https://www.revisor.mn.gov/bills/94/2026/0/SF/4756/versions/0/pdf/>

**Constitution & statutes**

- **Minnesota Office of the Revisor of Statutes**, *Sec. 126C.17 MN Statutes* (Constitution & statutes). Sources. Link: ok. <https://www.revisor.mn.gov/statutes/cite/126C.17>
- **Minnesota Office of the Revisor of Statutes**, *Sec. 273.13 MN Statutes* (Constitution & statutes). Sources. Link: ok. <https://www.revisor.mn.gov/statutes/cite/273.13>
- **Minnesota Office of the Revisor of Statutes**, *Sec. 275.025 MN Statutes* (Constitution & statutes). Sources. Link: ok. <https://www.revisor.mn.gov/statutes/cite/275.025>
- **Minnesota Office of the Revisor of Statutes**, *Sec. 275.065 MN Statutes* (Constitution & statutes). Sources. Link: ok. <https://www.revisor.mn.gov/statutes/cite/275.065>
- **Minnesota Office of the Revisor of Statutes**, *Sec. 275.70 MN Statutes* (Constitution & statutes). Sources. Link: ok. <https://www.revisor.mn.gov/statutes/cite/275.70>
- **Minnesota Office of the Revisor of Statutes**, *Sec. 275.71 MN Statutes* (Constitution & statutes). Sources. Link: ok. <https://www.revisor.mn.gov/statutes/cite/275.71>
- **Minnesota Office of the Revisor of Statutes**, *Sec. 290.0693 MN Statutes* (Constitution & statutes). Sources. Link: ok. <https://www.revisor.mn.gov/statutes/cite/290.0693>
- **Minnesota Office of the Revisor of Statutes**, *Sec. 290A.04 MN Statutes* (Constitution & statutes). Sources. Link: ok. <https://www.revisor.mn.gov/statutes/cite/290A.04>
- **Minnesota Office of the Revisor of Statutes**, *Sec. 290B.03 MN Statutes* (Constitution & statutes). Sources. Link: ok. <https://www.revisor.mn.gov/statutes/cite/290B.03>
- **Minnesota Office of the Revisor of Statutes**, *Sec. 477A.03 MN Statutes* (Constitution & statutes). Sources. Link: ok. <https://www.revisor.mn.gov/statutes/cite/477A.03>

**Federal government & data**

- **U.S. Census Bureau**, *Census Bureau, State and Local Government Finances, FY2022 (Table 1)* (Federal government & data). Sources. Also cited by AL, AR, IA, KS, KY, LA, MA, MD, ME, MI, MO, MS, MT, NC, ND, NE, NH, NJ, NM, NV, NY, OH, OK, OR, PA, RI, SC, SD, TN, TX, UT, VA, VT, WA, WI, WV, WY. Link: ok. <https://www2.census.gov/programs-surveys/gov-finances/tables/2022/22slsstab1.xlsx>

**Free-market analysis**

- **Alpha News (State Policy Network associate)**, *Local governments raising property taxes as poll finds 60% are very concerned about increases* (Free-market analysis; Dec. 23, 2025). What taxpayer groups say. Link: ok. <https://alphanews.org/local-governments-raising-property-taxes-as-poll-finds-60-are-very-concerned-about-increases/>
- **Center of the American Experiment**, *As property taxes surge again, hammering affordability, it's time for Minnesotans to say 'Taxed Enough Already'* (Free-market analysis; Aug. 17, 2026). What taxpayer groups say, Sources. Link: ok. <https://www.americanexperiment.org/as-property-taxes-surge-again-hammering-affordability-its-time-for-minnesotans-to-say-taxed-enough-already/>
- **Center of the American Experiment**, *How the DFL trifecta hiked property taxes and hit affordability* (Free-market analysis; Sept. 28, 2026). What taxpayer groups say, Sources. Link: ok. <https://www.americanexperiment.org/how-the-dfl-trifecta-hiked-property-taxes-and-hit-affordability/>
- **Center of the American Experiment**, *Property taxes: The spending is the problem* (Free-market analysis; April 7, 2026). What taxpayer groups say. Link: ok. <https://www.americanexperiment.org/property-taxes-the-spending-is-the-problem/>
- **Center of the American Experiment**, *Republican plan to restrain property tax hikes will help with affordability* (Free-market analysis; March 4, 2026). What taxpayer groups say. Link: ok. <https://www.americanexperiment.org/republican-plan-to-restrain-property-tax-hikes-will-help-with-affordability/>
- **Center of the American Experiment**, *Tanking commercial property values in downtown Minneapolis push up residential property taxes* (Free-market analysis; March 27, 2025). What taxpayer groups say. Link: ok. <https://www.americanexperiment.org/tanking-commercial-property-values-in-downtown-minneapolis-push-up-residential-property-taxes/>
- **Freedom Foundation of Minnesota**, *Minnesota Legislature Takes Away Taxpayer's Right to Vote* (Free-market analysis; April 14, 2024). What taxpayer groups say, Sources. Link: ok. <https://freedomfoundationofminnesota.com/minnesota-legislature-takes-away-taxpayers-right-to-vote/>
- **Minnesota Senate Republicans**, *Senate Republicans propose 'Tax Relief that Makes a Difference'* (Free-market analysis; March 2, 2026). What taxpayer groups say. Link: ok. <https://www.mnsenaterepublicans.com/senate-republicans-propose-tax-relief-that-makes-a-difference/>
- **Opportunity for All Kids (State Policy Network associate)**, *Rochester's Proposed Referendum Shows It's Time to Start Spending Smarter When It Comes to Education* (Free-market analysis; May 16, 2024). What taxpayer groups say. Link: ok. <https://oakmn.org/rochesters-proposed-referendum-shows-its-time-to-start-spending-smarter-when-it-comes-to-education/>

**Research & associations**

- **Lincoln Institute of Land Policy**, *Lincoln Institute, truth in taxation summary tables (2024)* (Research & associations). Sources. Also cited by DE, GA, IA, IL, KY, MD, MI, MO, NC, ND, NE, NM, NV, NY, OH, OK, OR, PA, RI, TN, TX, UT, VA, VT, WV. Link: ok. <https://www.lincolninst.edu/app/uploads/2024/10/truth_in_taxation_2024.xlsx>

**State government**

- **Minnesota Department of Revenue**, *2025 Property Tax Refund Return (M1PR) Instructions* (State government). Sources. Link: ok. <https://www.revenue.state.mn.us/sites/default/files/2026-06/m1pr-inst-25.pdf>
- **Minnesota Department of Revenue**, *Certified 2026 Property Tax Levies* (State government). Sources. Link: ok. <https://www.revenue.state.mn.us/certified-property-tax-levies>
- **Minnesota Department of Revenue**, *Department of Revenue, 2025 property tax law summary* (State government). Sources. Link: ok. <https://www.revenue.state.mn.us/sites/default/files/2025-07/2025-property-tax-law-summary.pdf>
- **Minnesota Department of Revenue**, *Department of Revenue, 2026 property tax law summary* (State government). Sources. Link: ok. <https://www.revenue.state.mn.us/sites/default/files/2026-07/2026-property-tax-law-summary_0.pdf>
- **Minnesota Department of Revenue**, *Department of Revenue, certified levies workbook (payable 2024)* (State government). Sources. Link: ok. <https://www.revenue.state.mn.us/sites/default/files/2024-03/2024-certified-levies-website.xlsx>
- **Minnesota Department of Revenue**, *Department of Revenue, certified levies workbook (payable 2026)* (State government). Sources. Link: ok. <https://www.revenue.state.mn.us/sites/default/files/2026-02/2026-certified-levies-website.xlsx>
- **Minnesota Department of Revenue**, *Department of Revenue, preliminary property tax levies for 2027* (State government). Sources. Link: ok. <https://www.revenue.state.mn.us/press-release/2026-11-12/preliminary-property-tax-levies-2027>
- **Minnesota Department of Revenue**, *Homeowner's Homestead Credit Refund* (State government). Sources. Link: ok. <https://www.revenue.state.mn.us/homeowners-homestead-credit-refund>
- **Minnesota Department of Revenue**, *Minnesota Revenue announces guidance for one-time increase to homeowner refunds* (State government). Sources. Link: ok. <https://www.revenue.state.mn.us/press-release/2026-06-05/minnesota-revenue-announces-guidance-one-time-increase-homeowner-refunds>
- **Minnesota Department of Revenue**, *Preliminary Property Tax Levies for 2026* (State government). Sources. Link: ok. <https://revenue.state.mn.us/press-release/2025-11-13/preliminary-property-tax-levies-2026>
- **Minnesota Department of Revenue**, *Renter's Credit – Minnesota Department of Revenue* (State government). Sources. Link: ok. <https://www.revenue.state.mn.us/renters-credit>

### Mississippi (`/state/ms/`): 22 sources

**Bills & legislative documents**

- **Mississippi Legislature**, *HB 1 (2025) bill history* (Bills & legislative documents). Sources. Link: ok. <https://billstatus.ls.state.ms.us/2025/pdf/history/HB/HB0001.xml>
- **Mississippi Legislature**, *HB 4044 (2026), as signed* (Bills & legislative documents). Sources. Link: ok. <https://billstatus.ls.state.ms.us/documents/2026/html/HB/4000-4099/HB4044SG.htm>
- **Mississippi Legislature**, *HB 4130 (2024), school funding formula, as signed* (Bills & legislative documents). Sources. Link: ok. <https://billstatus.ls.state.ms.us/documents/2024/html/HB/4100-4199/HB4130SG.htm>
- **Mississippi Legislature**, *HB 420 (2026), as signed* (Bills & legislative documents). Sources. Link: ok. <https://billstatus.ls.state.ms.us/documents/2026/html/HB/0400-0499/HB0420SG.htm>
- **Mississippi Legislature**, *Mississippi Legislature, 2026 measures index* (Bills & legislative documents). Sources. Link: ok. <https://billstatus.ls.state.ms.us/2026/pdf/all_measures/allmsrs.xml>
- **Mississippi Legislature**, *Senate Bill 3328 (2026), as signed* (Bills & legislative documents). Sources. Link: ok. <https://billstatus.ls.state.ms.us/documents/2026/html/SB/3300-3399/SB3328SG.htm>

**Courts & legal codes**

- **FindLaw (Thomson Reuters)**, *Mississippi Code § 27-39-203* (Courts & legal codes). Sources. Link: blocked to scripts (403). <https://codes.findlaw.com/ms/title-27-taxation-and-finance/ms-code-sect-27-39-203/>
- **FindLaw (Thomson Reuters)**, *Mississippi Code § 27-39-321* (Courts & legal codes). Sources. Link: blocked to scripts (403). <https://codes.findlaw.com/ms/title-27-taxation-and-finance/ms-code-sect-27-39-321/>
- **FindLaw (Thomson Reuters)**, *Mississippi Code § 37-57-107* (Courts & legal codes). Sources. Link: blocked to scripts (403). <https://codes.findlaw.com/ms/title-37-education/ms-code-sect-37-57-107/>

**Federal government & data**

- **U.S. Census Bureau**, *Census Bureau, State and Local Government Finances, FY2022 (Table 1)* (Federal government & data). Sources. Also cited by AL, AR, IA, KS, KY, LA, MA, MD, ME, MI, MN, MO, MT, NC, ND, NE, NH, NJ, NM, NV, NY, OH, OK, OR, PA, RI, SC, SD, TN, TX, UT, VA, VT, WA, WI, WV, WY. Link: ok. <https://www2.census.gov/programs-surveys/gov-finances/tables/2022/22slsstab1.xlsx>

**Free-market analysis**

- **Magnolia Tribune**, *Are property taxes going up in Mississippi?* (Free-market analysis; July 29, 2025). What taxpayer groups say. Link: ok. <https://magnoliatribune.com/2025/07/29/are-property-taxes-going-up-in-mississippi/>
- **Magnolia Tribune**, *Cut school taxes to provide tax relief* (Free-market analysis; May 26, 2024). What taxpayer groups say. Link: ok. <https://magnoliatribune.com/2024/05/26/cut-school-taxes-to-provide-tax-relief/>
- **Magnolia Tribune**, *Will state legislative leaders join growing national trend toward property tax limits?* (Free-market analysis; Aug. 21, 2024). What taxpayer groups say. Link: ok. <https://magnoliatribune.com/2024/08/21/will-state-legislative-leaders-join-growing-national-trend-toward-property-tax-limits/>
- **Magnolia Tribune (State Policy Network associate)**, *House lawmakers exploring ways to cut Mississippi property taxes, car tag fees* (Free-market analysis; Sept. 18, 2026). What taxpayer groups say. Link: ok. <https://magnoliatribune.com/2026/09/18/house-lawmakers-exploring-ways-to-cut-mississippi-property-taxes-car-tag-fees/>
- **Mississippi Center for Public Policy (State Policy Network affiliate)**, *Want to know how your tax money is spent?* (Free-market analysis; June 28, 2026). What taxpayer groups say. Link: ok. <https://mspolicy.org/Clarion-Ledger.pdf>
- **Mississippi Office of the State Auditor (Auditor Shad White, R)**, *A Review of Car Tag Prices Across Mississippi* (Free-market analysis; Jan. 5, 2026). What taxpayer groups say. Link: ok. <https://www.osa.ms.gov/sites/default/files/osa/files/reports/25A%20Review%20of%20Car%20Tag%20Prices%20Across%20Mississippi.pdf>
- **Tax Foundation (national)**, *Property Tax Limitation Regimes: A Primer* (Free-market analysis; updated April 2, 2025). What taxpayer groups say, Sources. Also cited by AR, CA. Link: ok. <https://taxfoundation.org/research/all/state/property-tax-limitation-regimes-primer/>

**News**

- **WJTV 12 (Jackson)**, *Mississippi lawmakers consider cutting property taxes* (News). Sources. Link: ok. <https://www.wjtv.com/news/politics/mississippi-politics/mississippi-lawmakers-consider-cutting-property-taxes/amp/>

**Research & associations**

- **Lincoln Institute of Land Policy**, *Lincoln Institute, Mississippi state highlights (2021)* (Research & associations). Sources. Link: ok. <https://www.lincolninst.edu/app/uploads/legacy-files/ms_june_2021.pdf>

**State government**

- **Mississippi Department of Revenue**, *Department of Revenue, FY2025 annual report* (State government). Sources. Link: ok. <https://www.dor.ms.gov/sites/default/files/statistics/annual-reports/Annual%20Report%20FY2025%20final%2012052025.pdf>
- **Mississippi Department of Revenue**, *Department of Revenue, motor vehicle ad valorem taxes* (State government). Sources. Link: ok. <https://www.dor.ms.gov/motor-vehicle/motor-vehicle-ad-valorem-taxes>
- **Mississippi Secretary of State**, *Secretary of State, 2026 general election results, Hinds County* (State government). Sources. Link: ok. <https://www.sos.ms.gov/elections/electionresults/2026General/Hinds%20County.pdf>

### Missouri (`/state/mo/`): 30 sources

**Bills & legislative documents**

- **Missouri House of Representatives**, *Missouri House, HJR 78 (2024) bill page* (Bills & legislative documents). Sources. Link: ok. <https://house.mo.gov/Bill.aspx?bill=HJR78&year=2024&code=R>

**Constitution & statutes**

- **Missouri Revisor of Statutes**, *RSMo 135.025, property tax credit base* (Constitution & statutes). Sources. Link: ok. <https://revisor.mo.gov/main/OneSection.aspx?section=135.025>
- **Missouri Revisor of Statutes**, *RSMo 135.030, credit income schedule* (Constitution & statutes). Sources. Link: ok. <https://revisor.mo.gov/main/OneSection.aspx?section=135.030>
- **Missouri Revisor of Statutes**, *RSMo 137.073, rate ceiling rollback* (Constitution & statutes). Sources. Link: ok. <https://revisor.mo.gov/main/OneSection.aspx?section=137.073>
- **Missouri Revisor of Statutes**, *RSMo 137.1050, county senior freeze* (Constitution & statutes). Sources. Link: ok. <https://revisor.mo.gov/main/OneSection.aspx?section=137.1050>
- **Missouri Revisor of Statutes**, *RSMo 137.1055, SB 3 homestead credit* (Constitution & statutes). Sources. Link: ok. <https://revisor.mo.gov/main/OneSection.aspx?section=137.1055>

**Federal government & data**

- **U.S. Census Bureau**, *Census Bureau, State and Local Government Finances, FY2022 (Table 1)* (Federal government & data). Sources. Also cited by AL, AR, IA, KS, KY, LA, MA, MD, ME, MI, MN, MS, MT, NC, ND, NE, NH, NJ, NM, NV, NY, OH, OK, OR, PA, RI, SC, SD, TN, TX, UT, VA, VT, WA, WI, WV, WY. Link: ok. <https://www2.census.gov/programs-surveys/gov-finances/tables/2022/22slsstab1.xlsx>

**Free-market analysis**

- **Show-Me Institute**, *Does the Hancock Amendment Mean Anything to Town and Country?* (Free-market analysis; November 22, 2024). What taxpayer groups say. Link: blocked to scripts (403). <https://showmeinstitute.org/article/taxes/does-the-hancock-amendment-mean-anything-to-town-and-country/>
- **Show-Me Institute**, *Property Tax Reform* (Free-market analysis; November 12, 2025). What taxpayer groups say. Link: blocked to scripts (403). <https://showmeinstitute.org/publication/economy/property-tax-reform-2/>
- **Show-Me Institute**, *Senate Bill 3 and Property Tax Adjustments* (Free-market analysis; June 10, 2025). What taxpayer groups say, Sources. Link: blocked to scripts (403). <https://showmeinstitute.org/wp-content/uploads/2025/06/20250610-Property-Tax-SS.pdf>
- **Show-Me Institute**, *Senate Joint Resolution 111 and Property Taxes* (Free-market analysis; February 18, 2026). What taxpayer groups say. Link: blocked to scripts (403). <https://showmeinstitute.org/wp-content/uploads/2026/02/20260218-Property-Taxes-SJR-111-Stokes.pdf>
- **Show-Me Institute**, *The Wrong Way to Fix Property Taxes* (Free-market analysis; March 20, 2026). What taxpayer groups say. Link: blocked to scripts (403). <https://showmeinstitute.org/article/taxes/the-wrong-way-to-fix-property-taxes-2/>
- **Show-Me Institute**, *Why County Tax Increases Can Be Tricky* (Free-market analysis; September 18, 2026). What taxpayer groups say. Link: blocked to scripts (403). <https://showmeinstitute.org/article/economy/why-county-tax-increases-can-be-tricky/>

**News**

- **Governing**, *Missouri Voters Approved Property Tax Caps. Now Comes the Hard Part.* (News). Sources. Link: ok. <https://www.governing.com/finance/missouri-voters-approved-property-tax-caps-now-comes-the-hard-part>
- **KCTV5 (Kansas City)**, *Jackson County to limit 2025 residential property tax assessment increases to 15%* (News). Sources. Link: ok. <https://www.kctv5.com/2025/04/17/jackson-county-limit-2025-residential-property-tax-assessment-increases-15>
- **KSMU Ozarks Public Radio**, *Property tax relief is a priority in last week of Missouri legislative session* (News). Sources. Link: ok. <https://www.ksmu.org/news/2026-05-11/property-tax-relief-is-a-priority-in-last-week-of-missouri-legislative-session>
- **Missouri Independent**, *Judge promises quick decision on challenge to Missouri property tax caps • Missouri Independent* (News). Sources. Link: ok. <https://missouriindependent.com/2026/07/30/judge-promises-quick-decision-on-challenge-to-missouri-property-tax-caps/>
- **Missouri Independent**, *Judge rejects constitutional challenge to Missouri property tax caps tied to stadium bill* (News). Sources. Link: ok. <https://missouriindependent.com/?p=33472>
- **Missouri Independent**, *Missouri governor allows more spending, property tax cap as he pursues stadium deal • Missouri Independent* (News). Sources. Link: ok. <https://missouriindependent.com/2025/06/05/missouri-governor-allows-more-spending-property-tax-cap-as-he-pursues-stadium-deal/>
- **News Tribune (Jefferson City)**, *Aug. 4 Primary Results: Missouri Constitution Amendments – Jefferson City News-Tribune* (News). Sources. Link: ok. <https://www.newstribune.com/news/2026/aug/04/aug-4-primary-results-missouri-constitution-amendments/>
- **News Tribune (Jefferson City)**, *Bernskoetter recognized for keeping Cole County off tax cap – Jefferson City News-Tribune* (News). Sources. Link: ok. <https://www.newstribune.com/news/2025/jun/08/bernskoetter-recognized-for-keeping-cole-county/>
- **St. Louis Public Radio**, *Missouri legislature ends drama-reduced week with key agenda items now up to voters* (News). Sources. Link: ok. <https://www.stlpr.org/government-politics-issues/2026-05-15/missouri-legislature-ends-drama-reduced-week-with-key-agenda-items-now-up-to-voters>
- **The Beacon (Kansas City)**, *Kansas City earnings tax renewed (The Beacon)* (News). Sources. Link: ok. <https://thebeaconnews.org/stories/2026/04/08/kansas-city-earnings-tax-renewed-results>

**Research & associations**

- **EY Tax News**, *Voters renew the St. Louis, Missouri earnings tax for another five years* (Research & associations). Sources. Link: ok. <https://taxnews.ey.com/news/2026-0995-voters-renew-the-st-louis-missouri-earnings-tax-for-another-five-years>
- **Lincoln Institute of Land Policy**, *Lincoln Institute, property tax rate limits summary tables (2022)* (Research & associations). Sources. Also cited by AL, FL, IA, ID, KS, KY, LA, MA, MI. Link: ok. <https://apps.lincolninst.edu/uploads/summary-tables/rate-limits-summary-tables/rate-limits-2022-4.xlsx>
- **Lincoln Institute of Land Policy**, *Lincoln Institute, truth in taxation summary tables (2024)* (Research & associations). Sources. Also cited by DE, GA, IA, IL, KY, MD, MI, MN, NC, ND, NE, NM, NV, NY, OH, OK, OR, PA, RI, TN, TX, UT, VA, VT, WV. Link: ok. <https://www.lincolninst.edu/app/uploads/2024/10/truth_in_taxation_2024.xlsx>

**State government**

- **Missouri Secretary of State**, *2026 Ballot Measures* (State government). Sources. Link: ok. <https://www.sos.mo.gov/elections/petitions/2026BallotMeasures>
- **Missouri Secretary of State**, *Missouri Secretary of State, election results* (State government). Sources. Link: ok. <https://www.sos.mo.gov/elections/results>
- **Missouri State Auditor**, *Missouri State Auditor, 2025 property tax rates report* (State government). Sources. Link: ok. <https://auditor.mo.gov/AuditReport/ViewReport?report=2026006>
- **Office of the Governor of Missouri**, *Governor Kehoe Signs Special Session Legislation into Law* (State government). Sources. Link: ok. <https://governor.mo.gov/press-releases/archive/governor-kehoe-signs-special-session-legislation-law>

### Montana (`/state/mt/`): 31 sources

**Constitution & statutes**

- **Montana Legislature (archive)**, *15-10-420. Procedure for calculating levy, MCA* (Constitution & statutes). Sources. Link: ok. <https://archive.legmt.gov/bills/mca/title_0150/chapter_0100/part_0040/section_0200/0150-0100-0040-0200.html>
- **Montana Legislature (archive)**, *15-10-425. Mill levy election, MCA* (Constitution & statutes). Sources. Link: ok. <https://archive.legmt.gov/bills/mca/title_0150/chapter_0100/part_0040/section_0250/0150-0100-0040-0250.html>
- **Montana Legislature (archive)**, *15-30-2338. Residential property tax credit for elderly -- eligibility -- disallowance or adjustment, MCA* (Constitution & statutes). Sources. Link: ok. <https://archive.legmt.gov/bills/mca/title_0150/chapter_0300/part_0230/section_0380/0150-0300-0230-0380.html>
- **Montana Legislature (archive)**, *15-6-134. Class four property -- description -- taxable percentage -- definitions, MCA* (Constitution & statutes). Sources. Link: ok. <https://archive.legmt.gov/bills/mca/title_0150/chapter_0060/part_0010/section_0340/0150-0060-0010-0340.html>
- **Montana Legislature (archive)**, *15-6-305. Property tax assistance program -- fixed or limited income -- inflation adjustments, MCA* (Constitution & statutes). Sources. Link: ok. <https://archive.legmt.gov/bills/mca/title_0150/chapter_0060/part_0030/section_0050/0150-0060-0030-0050.html>
- **Montana Legislature (archive)**, *20-9-360. State equalization aid levy, MCA* (Constitution & statutes). Sources. Link: ok. <https://archive.legmt.gov/bills/mca/title_0200/chapter_0090/part_0030/section_0600/0200-0090-0030-0600.html>
- **Montana Legislature (archive)**, *20-9-428. Determination of approval or rejection of proposition at bond election, MCA* (Constitution & statutes). Sources. Link: ok. <https://archive.legmt.gov/bills/mca/title_0200/chapter_0090/part_0040/section_0280/0200-0090-0040-0280.html>

**Courts**

- **Montana Judicial Branch**, *Montana Supreme Court opinion synopsis, 2023 MT 225* (Courts). Sources. Link: ok. <https://juddocumentservice.mt.gov/getDocByCTrackId?DocId=452814>

**Federal government & data**

- **U.S. Census Bureau**, *Census Bureau, State and Local Government Finances, FY2022 (Table 1)* (Federal government & data). Sources. Also cited by AL, AR, IA, KS, KY, LA, MA, MD, ME, MI, MN, MO, MS, NC, ND, NE, NH, NJ, NM, NV, NY, OH, OK, OR, PA, RI, SC, SD, TN, TX, UT, VA, VT, WA, WI, WV, WY. Link: ok. <https://www2.census.gov/programs-surveys/gov-finances/tables/2022/22slsstab1.xlsx>

**Free-market analysis**

- **Americans for Prosperity-Montana**, *AFP–Montana Launches Statewide Accountability Campaign on Property Taxes* (Free-market analysis; January 28, 2026). What taxpayer groups say. Link: ok. <https://americansforprosperity.org/press-release/afp-montana-launches-statewide-accountability-campaign-on-property-taxes/>
- **Frontier Institute**, *2026 Real Government Budgets* (Free-market analysis; June 16, 2026). What taxpayer groups say. Link: ok. <https://frontierinstitute.org/reports/2026-real-government-budgets/>
- **Frontier Institute**, *Eliminate Montana's $35 Million University Property Tax* (Free-market analysis; August 7, 2026). What taxpayer groups say, Sources. Link: ok. <https://frontierinstitute.org/eliminate-montanas-35-million-university-property-tax/>
- **Frontier Institute**, *More Property Tax Relief Needed* (Free-market analysis; April 14, 2026). What taxpayer groups say. Link: ok. <https://frontierinstitute.org/more-property-tax-relief-needed/>
- **Frontier Institute**, *Permanent Tax Relief Requires Limiting Government Budget Growth* (Free-market analysis; August 28, 2026). What taxpayer groups say, Sources. Link: ok. <https://frontierinstitute.org/permanent-tax-relief-requires-limiting-government-budget-growth/>
- **Frontier Institute**, *The One-Way Property Tax Ratchet* (Free-market analysis; February 19, 2025). What taxpayer groups say. Link: ok. <https://frontierinstitute.org/the-one-way-property-tax-ratchet/>
- **Montana Taxpayers Association**, *Revenue Interim Committee* (Free-market analysis; July 11, 2025). What taxpayer groups say. Link: ok. <https://archive.legmt.gov/content/Committees/Interim/2025-2026/RIC/Meetings/July_11_2025/4.3.MonTax%20public_comment.pdf>
- **Mountain States Policy Center**, *(untitled)* (Free-market analysis). What taxpayer groups say. Link: ok. <https://www.mountainstatespolicy.org/post/improving-the-transparency-and-competitiveness-of-montana-s-taxes>

**Free-market groups & GOP caucuses**

- **Frontier Institute**, *The Latest Levy Report Card* (Free-market groups & GOP caucuses; May 8, 2026). What taxpayer groups say, Sources. Link: ok. <https://frontierinstitute.org/the-latest-levy-report-card/>

**Local government**

- **City of Missoula, Montana**, *City of Missoula, FY2027 budget in brief* (Local government). Sources. Link: ok. <https://ci.missoula.mt.us/DocumentCenter/View/83140/FY27-Budget-in-Brief>
- **Yellowstone County, Montana**, *Yellowstone County, Nov. 3, 2026 canvass abstract* (Local government). Sources. Link: ok. <https://www.yellowstonecountymt.gov/elections/results/Canvas_Abstract.pdf>

**News**

- **Daily Montanan**, *Montana Supreme Court denies governor's request to take up property tax case • Daily Montanan* (News). Sources. Link: ok. <https://dailymontanan.com/2026/03/31/montana-supreme-court-denies-governors-request-to-take-up-property-tax-case/>
- **Montana Free Press**, *City to put $5.3 levy before voters this spring* (News). Sources. Link: ok. <https://montanafreepress.org/2026/09/21/city-to-put-5-3-levy-before-voters-this-spring/>
- **Montana Free Press**, *Criminal system advocates watch, wait as voters mull $175M jail expansion* (News). Sources. Link: ok. <https://montanafreepress.org/2026/10/05/yellowstone-county-jail-expansion/>
- **Montana Free Press**, *Montana GOP asks court to nix Gianforte-backed property tax law* (News). Sources. Link: ok. <https://montanafreepress.org/2026/04/17/montana-gop-asks-court-to-nix-gianforte-backed-property-tax-law/>
- **Montana Free Press**, *Republican legislator rolls out new property tax cap initiative* (News). Sources. Link: ok. <https://montanafreepress.org/2026/03/23/republican-legislator-rolls-out-new-property-tax-cap-initiative/>

**Research & associations**

- **Parsons Behle & Latimer (law firm)**, *New Montana State Income and Property Taxes for 2025 & 2026* (Research & associations). Sources. Link: ok. <https://parsonsbehle.com/insights/new-montana-state-income-and-property-taxes-for-2025-and-2026>

**State government**

- **Montana Department of Revenue**, *2026 Tax Information for Montana Property Owners* (State government). Sources. Link: ok. <https://revenue.mt.gov/property/property-tax-changes/2026-property-tax-information>
- **Montana Department of Revenue**, *Department of Revenue biennial report, property taxes (2022-2024)* (State government). Sources. Link: ok. <https://revenue.mt.gov/files/DOR-Publications/Biennial-Reports/July-1-2022-June-30-2024-Biennial-Report/Biennial-Report-7-1-2022-6-30-2024-Property-Taxes.pdf>
- **Montana Department of Revenue**, *Department of Revenue, 2026 homestead rate refund* (State government). Sources. Link: ok. <https://revenue.mt.gov/property/property-tax-changes/refund/>
- **Montana Department of Revenue**, *Department of Revenue, property tax relief programs* (State government). Sources. Link: no response. <https://www.revenue.mt.gov/property/property-tax-help/>
- **Montana Secretary of State**, *Proposed 2026 Ballot Issues - Official Montana Secretary of State Website* (State government). Sources. Link: ok. <https://sosmt.gov/elections/ballot_issues/proposed-2026-ballot-issues/>

### Nebraska (`/state/ne/`): 43 sources

**Bills & legislative documents**

- **Nebraska Legislature**, *LB 243 (2023), final reading copy* (Bills & legislative documents). Sources. Link: ok. <https://www.NebraskaLegislature.gov/FloorDocs/108/PDF/Final/LB243.pdf>
- **Nebraska Legislature**, *LB 803 (2026), slip law* (Bills & legislative documents). Sources. Link: ok. <https://nebraskalegislature.gov/FloorDocs/109/PDF/Slip/LB803.pdf>
- **Nebraska Legislature**, *Property tax relief increased, school revenue growth capped* (Bills & legislative documents). Sources. Link: ok. <https://update.legislature.ne.gov/?p=34462>
- **Nebraska Legislature**, *Session Review: Education* (Bills & legislative documents). Sources. Link: ok. <https://update.legislature.ne.gov/?p=34653>

**Constitution & statutes**

- **Nebraska Legislature**, *Neb. Const. art. VIII §1A* (Constitution & statutes). Sources. Link: ok. <https://nebraskalegislature.gov/laws/articles.php?article=VIII-1A>
- **Nebraska Legislature**, *Neb. Rev. Stat. §13-3403* (Constitution & statutes). Sources. Link: ok. <https://nebraskalegislature.gov/laws/statutes.php?statute=13-3403>
- **Nebraska Legislature**, *Neb. Rev. Stat. §13-3404* (Constitution & statutes). Sources. Link: ok. <https://nebraskalegislature.gov/laws/statutes.php?statute=13-3404>
- **Nebraska Legislature**, *Neb. Rev. Stat. §13-3405* (Constitution & statutes). Sources. Link: ok. <https://nebraskalegislature.gov/laws/statutes.php?statute=13-3405>
- **Nebraska Legislature**, *Neb. Rev. Stat. §13-3406* (Constitution & statutes). Sources. Link: no response. <https://nebraskalegislature.gov/laws/statutes.php?statute=13-3406>
- **Nebraska Legislature**, *Neb. Rev. Stat. §13-519* (Constitution & statutes). Sources. Link: ok. <https://nebraskalegislature.gov/laws/statutes.php?statute=13-519>
- **Nebraska Legislature**, *Neb. Rev. Stat. §77-1631* (Constitution & statutes). Sources. Link: ok. <https://nebraskalegislature.gov/laws/statutes.php?statute=77-1631>
- **Nebraska Legislature**, *Neb. Rev. Stat. §77-1633* (Constitution & statutes). Sources. Link: ok. <https://nebraskalegislature.gov/laws/statutes.php?statute=77-1633>
- **Nebraska Legislature**, *Neb. Rev. Stat. §77-201* (Constitution & statutes). Sources. Link: ok. <https://nebraskalegislature.gov/laws/statutes.php?statute=77-201>
- **Nebraska Legislature**, *Neb. Rev. Stat. §77-3442* (Constitution & statutes). Sources. Link: ok. <https://nebraskalegislature.gov/laws/statutes.php?statute=77-3442>
- **Nebraska Legislature**, *Neb. Rev. Stat. §77-3444* (Constitution & statutes). Sources. Link: ok. <https://nebraskalegislature.gov/laws/statutes.php?statute=77-3444>
- **Nebraska Legislature**, *Neb. Rev. Stat. §77-3501.01* (Constitution & statutes). Sources. Link: ok. <https://nebraskalegislature.gov/laws/statutes.php?statute=77-3501.01>
- **Nebraska Legislature**, *Neb. Rev. Stat. §77-4212* (Constitution & statutes). Sources. Link: ok. <https://nebraskalegislature.gov/laws/statutes.php?statute=77-4212>
- **Nebraska Legislature**, *Neb. Rev. Stat. §77-7305* (Constitution & statutes). Sources. Link: ok. <https://nebraskalegislature.gov/laws/statutes.php?statute=77-7305>
- **Nebraska Legislature**, *Neb. Rev. Stat. §79-1023* (Constitution & statutes). Sources. Link: ok. <https://nebraskalegislature.gov/laws/statutes.php?statute=79-1023>
- **Nebraska Legislature**, *Neb. Rev. Stat. §79-3402* (Constitution & statutes). Sources. Link: ok. <https://nebraskalegislature.gov/laws/statutes.php?statute=79-3402>
- **Nebraska Legislature**, *Neb. Rev. Stat. §79-3405* (Constitution & statutes). Sources. Link: ok. <https://nebraskalegislature.gov/laws/statutes.php?statute=79-3405>

**Federal government & data**

- **U.S. Census Bureau**, *Census Bureau, State and Local Government Finances, FY2022 (Table 1)* (Federal government & data). Sources. Also cited by AL, AR, IA, KS, KY, LA, MA, MD, ME, MI, MN, MO, MS, MT, NC, ND, NH, NJ, NM, NV, NY, OH, OK, OR, PA, RI, SC, SD, TN, TX, UT, VA, VT, WA, WI, WV, WY. Link: ok. <https://www2.census.gov/programs-surveys/gov-finances/tables/2022/22slsstab1.xlsx>

**Free-market analysis**

- **Americans for Prosperity-Nebraska**, *AFP-Nebraska Response to Pillen Tax Plan Press Conference* (Free-market analysis; July 18, 2024). What taxpayer groups say. Link: ok. <https://americansforprosperity.org/press-release/afp-nebraska-response-to-pillen-tax-plan-press-conference/>
- **Common Sense Institute**, *Iowa Leads the Nation in Property Tax Relief: Ranking State Reforms of the Past Decade* (Free-market analysis; August 6, 2026). What taxpayer groups say, Sources. Also cited by CO, GA, IA, IN, NJ, OH, SD, TX, WY. Link: ok. <https://commonsenseinstituteus.org/iowa/research/iowa-leads-the-nation-in-property-tax-relief-ranking-state-reforms-of-the-past-decade/>
- **Platte Institute**, *How Lincoln Raised Property Taxes Without Raising Rates* (Free-market analysis; July 8, 2026). What taxpayer groups say, Sources. Link: ok. <https://platteinstitute.org/how-lincoln-raised-property-taxes-without-raising-rates/>
- **Platte Institute**, *How Nebraska Can Improve Truth-in-Taxation: Lessons from Utah's Property Tax Reform* (Free-market analysis; September 16, 2025). What taxpayer groups say. Link: ok. <https://platteinstitute.org/how-nebraska-can-improve-truth-in-taxation-lessons-from-utahs-property-tax-reform/>
- **Platte Institute**, *Nebraska Property Taxes Keep Rising Despite Tax Caps* (Free-market analysis; September 25, 2025). What taxpayer groups say. Link: ok. <https://platteinstitute.org/nebraska-property-taxes-keep-rising-despite-tax-caps/>
- **Platte Institute**, *Nebraska's Property Tax 'Caps' Are Not the Same as Iowa's* (Free-market analysis; June 3, 2026). What taxpayer groups say, Sources. Link: ok. <https://platteinstitute.org/nebraskas-property-tax-caps-are-not-the-same-as-iowas/>
- **Platte Institute**, *Policy Pathway for Principled Tax Reform* (Free-market analysis; January 20, 2026). What taxpayer groups say. Link: ok. <https://files.platteinstitute.org/uploads/2026/01/FINAL-Policy-Pathway-for-Principled-Tax-Reform.pdf>

**News**

- **KMTV 3 News Now (Omaha)**, *'We are holding the line on the levy:' Mayor Ewing unveils proposed 2027 budget, keeps property tax rates flat* (News). Sources. Link: ok. <https://www.3newsnow.com/central-omaha/we-are-holding-the-line-on-the-levy-mayor-ewing-unveils-proposed-2027-budget-keeps-property-tax-rates-flat>
- **KMTV 3 News Now (Omaha)**, *Omaha City Council approves 2027 budget after debate over property tax amendment* (News). Sources. Link: ok. <https://www.3newsnow.com/central-omaha/omaha-city-council-approves-2027-budget-after-debate-over-property-tax-amendment>
- **Nebraska Examiner**, *Nebraska Examiner: 'Absolute minimum' property tax relief plan advances (Aug. 16, 2024)* (News). Sources. Link: ok. <https://nebraskaexaminer.com/2024/08/16/absolute-minimum-property-tax-relief-plan-advances-in-nebraska-legislature-with-few-changes/>
- **Nebraska Examiner**, *Nebraska Examiner: Advocates end property tax petition effort (June 10, 2026)* (News). Sources. Link: ok. <https://nebraskaexaminer.com/2026/06/10/advocates-end-nebraska-property-tax-winner-take-all-hand-count-ballots-petition-effort/>
- **Nebraska Examiner**, *Nebraska Examiner: Petition seeks to halve property taxes (Aug. 25, 2025)* (News). Sources. Link: ok. <https://nebraskaexaminer.com/2025/08/25/petition-effort-seeks-to-halve-nebraska-property-taxes-cap-valuations/>
- **Nebraska Examiner**, *Nebraska Examiner: Pillen vetoes snow, ice and flood emergency bill (Apr. 16, 2026)* (News). Sources. Link: ok. <https://nebraskaexaminer.com/2026/04/16/pillen-vetoes-bill-defining-snow-ice-removal-flood-management-as-emergency-management-duties/>
- **WOWT 6 News (Omaha)**, *Nebraska Unicameral fails to override any of Gov. Pillen’s vetoes* (News). Sources. Link: ok. <https://www.wowt.com/2026/04/17/nebraska-unicameral-fails-override-any-gov-pillens-vetoes/>
- **WOWT 6 News (Omaha)**, *Omaha Public Schools raises property tax levy after $50.6M budget error* (News). Sources. Link: ok. <https://www.wowt.com/2026/09/22/omaha-public-schools-raises-property-tax-levy-after-506m-budget-error/>

**Research & associations**

- **Lincoln Institute of Land Policy**, *Lincoln Institute, truth in taxation summary tables (2024)* (Research & associations). Sources. Also cited by DE, GA, IA, IL, KY, MD, MI, MN, MO, NC, ND, NM, NV, NY, OH, OK, OR, PA, RI, TN, TX, UT, VA, VT, WV. Link: ok. <https://www.lincolninst.edu/app/uploads/2024/10/truth_in_taxation_2024.xlsx>

**State government**

- **Nebraska Auditor of Public Accounts**, *Auditor of Public Accounts: 2025 budget updates (LB 34 compliance)* (State government). Sources. Link: ok. <https://auditors.nebraska.gov/Budget_Info/B2025-2026/2025_Budget_Updates_Slides.pdf>
- **Nebraska Department of Revenue**, *2026 Household Income Table* (State government). Sources. Link: ok. <https://revenue.nebraska.gov/sites/default/files/doc/pad/homestead/2026%20Income%20Table.pdf>
- **Nebraska Department of Revenue**, *2026 Nebraska Legislative Changes* (State government). Sources. Link: ok. <https://revenue.nebraska.gov/about/2026-nebraska-legislative-changes>
- **Nebraska Department of Revenue**, *Table 3A 2015 - 2025 Annual and Cumulative % Change in Nebraska's Property Valuation & Taxes Levied by Local Governments and* (State government). Protections when taxes go up, Sources. Link: ok. <https://revenue.nebraska.gov/sites/default/files/doc/pad/research/annual-reports/2025/annrpt2025%20table%203.pdf>
- **Nebraska Secretary of State**, *2026 Elections – Nebraska Secretary of State* (State government). Sources. Link: ok. <https://sos.nebraska.gov/elections>

### Nevada (`/state/nv/`): 17 sources

**Bills & legislative documents**

- **Nevada Legislature**, *AB 377 (2025), enrolled* (Bills & legislative documents). Sources. Link: ok. <https://www.leg.state.nv.us/Session/83rd2025/Bills/AB/AB377_EN.pdf>
- **Nevada Legislature**, *NRS chapter 354: local financial administration* (Bills & legislative documents). Sources. Link: ok. <https://www.leg.state.nv.us/NRS/NRS-354.html>
- **Nevada Legislature**, *NRS chapter 361: property tax* (Bills & legislative documents). Sources. Link: ok. <https://www.leg.state.nv.us/NRS/NRS-361.html>
- **Nevada Legislature**, *NRS chapter 387: financial support of school system* (Bills & legislative documents). Sources. Link: ok. <https://www.leg.state.nv.us/NRS/NRS-387.html>
- **Nevada Legislature**, *SB 451 (2025), enrolled* (Bills & legislative documents). Sources. Link: ok. <https://www.leg.state.nv.us/Session/83rd2025/Bills/SB/SB451_EN.pdf>
- **Nevada Legislature (archive)**, *SB 96 (2023), as introduced* (Bills & legislative documents). Sources. Link: ok. <https://archive.leg.state.nv.us/Session/82nd2023/Bills/SB/SB96.pdf>

**Federal government & data**

- **U.S. Census Bureau**, *Census Bureau, State and Local Government Finances, FY2022 (Table 1)* (Federal government & data). Sources. Also cited by AL, AR, IA, KS, KY, LA, MA, MD, ME, MI, MN, MO, MS, MT, NC, ND, NE, NH, NJ, NM, NY, OH, OK, OR, PA, RI, SC, SD, TN, TX, UT, VA, VT, WA, WI, WV, WY. Link: ok. <https://www2.census.gov/programs-surveys/gov-finances/tables/2022/22slsstab1.xlsx>

**Free-market analysis**

- **Nevada Policy**, *Bill to Sharply Increase State Property Tax Fails* (Free-market analysis; April 27, 2023). What taxpayer groups say, Sources. Link: ok. <https://nevadapolicy.org/bill-to-sharply-increase-state-property-tax-fails/>
- **Nevada Policy (formerly Nevada Policy Research Institute)**, *Week 8 Under the Dome: Key Hearings & Work Sessions* (Free-market analysis; March 25, 2025). What taxpayer groups say. Link: ok. <https://nevadapolicy.org/week-8-under-the-dome-key-hearings-work-sessions/>
- **Nevada Taxpayers Association**, *Real Property Claim to Partial Abatement* (Free-market analysis; August 5, 2026). What taxpayer groups say. Link: ok. <https://tax.nv.gov/wp-content/uploads/2026/08/R098-26-Public-Comment-Nevada-Taxpayers-Assn.pdf>

**News**

- **FOX5 Las Vegas**, *Nevada releases 2026 ballot question guide ahead of General Election* (News). Sources. Link: ok. <https://www.fox5vegas.com/2026/09/30/nevada-releases-2026-ballot-question-guide-ahead-general-election/>
- **News 3 Las Vegas (KSNV)**, *Nevadans will only vote on two statewide ballot questions this year, the fewest since 2012* (News). Sources. Link: ok. <https://news3lv.com/news/election/nevadans-will-only-vote-on-two-statewide-ballot-questions-this-year-the-fewest-since-2012-voter-id-identification-abortion-rights>
- **The Nevada Independent**, *Is Lombardo staying true to his no taxes pledge? A bill signing raises questions* (News). Sources. Link: ok. <https://thenevadaindependent.com/article/is-lombardo-staying-true-to-his-no-taxes-pledge-a-bill-signing-raises-questions>

**Research & associations**

- **Lincoln Institute of Land Policy**, *Lincoln Institute, truth in taxation summary tables (2024)* (Research & associations). Sources. Also cited by DE, GA, IA, IL, KY, MD, MI, MN, MO, NC, ND, NE, NM, NY, OH, OK, OR, PA, RI, TN, TX, UT, VA, VT, WV. Link: ok. <https://www.lincolninst.edu/app/uploads/2024/10/truth_in_taxation_2024.xlsx>

**State government**

- **Nevada Department of Taxation**, *Nevada Department of Taxation: FY2026-27 tax rates levied (state rate book)* (State government). Sources. Link: ok. <https://tax.nv.gov/wp-content/uploads/2026/06/FY-2026-2027-Tax-Levied-Revised-page-iii.pdf>
- **Nevada Legislature**, *Regulation R098-26 (approved Sept. 24, 2026)* (State government). Sources. Link: ok. <https://www.leg.state.nv.us/Register/2026Register/R098-26AP.pdf>
- **Nevada Secretary of State**, *Nevada Secretary of State: 2026 election information* (State government). Sources. Link: ok. <https://nvsos.gov/sos/elections/election-information/2026-election-information>

### New Hampshire (`/state/nh/`): 30 sources

**Ballot information**

- **Ballotpedia (Lucy Burns Institute)**, *New Hampshire 2026 ballot measures* (Ballot information). Sources. Link: ok. <https://ballotpedia.org/New_Hampshire_2026_ballot_measures>
- **New Hampshire Secretary of State**, *NH Secretary of State: 2026 general election results* (Ballot information). Sources. Link: blocked to scripts (403). <https://www.sos.nh.gov/2026-general-election-results>
- **sdganh.org (New Hampshire school-district results compilation; publisher not named on the page title)**, *School district Question 2 results by district and SAU (Nov. 2026 compilation)* (Ballot information). Sources. Link: blocked to scripts (403). <https://sdganh.org/wp-content/uploads/2026/11/HB1300-Tax-Cap-Question-2-by-School-District-and-SAU.pdf>

**Constitution & statutes**

- **New Hampshire General Court**, *RSA 32:5-b: local tax caps* (Constitution & statutes). Sources. Link: no response. <https://gc.nh.gov/rsa/html/III/32/32-5-b.htm>
- **New Hampshire General Court**, *RSA 32:5-c: adoption of tax caps* (Constitution & statutes). Sources. Link: no response. <https://gc.nh.gov/rsa/html/III/32/32-5-c.htm>
- **New Hampshire General Court**, *RSA 32:5-i: school district and SAU caps (HB 1300, 2026)* (Constitution & statutes). Sources. Link: no response. <https://gc.nh.gov/rsa/html/III/32/32-5-i.htm>
- **New Hampshire General Court**, *RSA 33:8-a: bond hearings* (Constitution & statutes). Sources. Link: no response. <https://www.gc.nh.gov/rsa/html/III/33/33-8-a.htm>
- **New Hampshire General Court**, *RSA 33:8: bond and note votes* (Constitution & statutes). Sources. Link: no response. <https://gc.nh.gov/rsa/html/III/33/33-8.htm>
- **New Hampshire General Court**, *RSA 40:13: official ballot and default budgets* (Constitution & statutes). Sources. Link: no response. <https://gc.nh.gov/rsa/html/III/40/40-13.htm>

**Courts & legal codes**

- **Courthouse News Service**, *Rand v. State, N.H. Supreme Court opinion (June 10, 2025)* (Courts & legal codes). Sources. Link: ok. <https://www.courthousenews.com/wp-content/uploads/2025/06/new-hampshire-property-tax-not-unconstitutional.pdf>
- **Education Law Center**, *ConVal v. State, N.H. Supreme Court opinion (July 1, 2025)* (Courts & legal codes). Sources. Link: ok. <https://edlawcenter.org/wp-content/uploads/2025/07/ConVal-v.-State-Supreme-Court-Opinion-2025.pdf>

**Federal government & data**

- **U.S. Census Bureau**, *Census Bureau, State and Local Government Finances, FY2022 (Table 1)* (Federal government & data). Sources. Also cited by AL, AR, IA, KS, KY, LA, MA, MD, ME, MI, MN, MO, MS, MT, NC, ND, NE, NJ, NM, NV, NY, OH, OK, OR, PA, RI, SC, SD, TN, TX, UT, VA, VT, WA, WI, WV, WY. Link: ok. <https://www2.census.gov/programs-surveys/gov-finances/tables/2022/22slsstab1.xlsx>

**Free-market analysis**

- **Americans for Prosperity-New Hampshire**, *Ayotte Signs 20 Bills, Including the Controversial Local School Budget Cap HB 1300* (Free-market analysis; July 15, 2026, as reported by InDepthNH). What taxpayer groups say, Sources. Link: ok. <https://indepthnh.org/2026/07/15/ayotte-signs-20-bills-including-the-controversial-local-school-budget-cap-hb-1300/>
- **Josiah Bartlett Center for Public Policy**, *An income tax for New Hampshire? Delaware & Connecticut offer a warning* (Free-market analysis; March 3, 2026). What taxpayer groups say. Link: ok. <https://jbartlett.org/2026/03/an-income-tax-for-new-hampshire-delaware-connecticut-offer-a-warning/>
- **Josiah Bartlett Center for Public Policy**, *Capping school district budget growth (and property taxes) the Massachusetts way* (Free-market analysis; July 29, 2026). What taxpayer groups say. Link: ok. <https://jbartlett.org/2026/07/capping-school-district-budget-growth-and-property-taxes-the-massachusetts-way/>
- **Josiah Bartlett Center for Public Policy**, *Claremont's missing word* (Free-market analysis; Aug. 28, 2026). What taxpayer groups say, Sources. Link: ok. <https://jbartlett.org/2026/08/claremonts-missing-word/>
- **Josiah Bartlett Center for Public Policy**, *How both sides lost the ConVal school funding case* (Free-market analysis; July 1, 2025). What taxpayer groups say. Link: ok. <https://jbartlett.org/2025/07/how-both-sides-lost-the-conval-school-funding-case/>
- **Josiah Bartlett Center for Public Policy**, *Legislators vote to strengthen local tax caps, especially for school districts* (Free-market analysis; May 10, 2024). What taxpayer groups say. Link: ok. <https://jbartlett.org/2024/05/legislators-vote-to-strengthen-local-tax-caps-especially-for-school-districts/>
- **Josiah Bartlett Center for Public Policy**, *New Hampshire's first statewide chance to cap property tax growth comes in November* (Free-market analysis; Sept. 18, 2026). What taxpayer groups say, Sources. Link: ok. <https://jbartlett.org/2026/09/new-hampshires-first-statewide-chance-to-cap-property-tax-growth-comes-in-november/>
- **Josiah Bartlett Center for Public Policy**, *Per-pupil spending in NH nearly doubles from 2001-2024 as district public schools spend $1.25 billion more on 54,000 fewer students* (Free-market analysis; June 4, 2025). What taxpayer groups say. Link: ok. <https://jbartlett.org/2025/06/per-pupil-spending-in-nh-nearly-doubles-from-2001-2024-as-district-public-schools-spend-1-25-billion-more-on-54000-fewer-students/>
- **New Hampshire House Republican Caucus**, *HOUSE REPUBLICANS APPLUAD GOV. AYOTTE FOR SIGNING TAXPAYER PROTECTION ACT* (Free-market analysis; posted Aug. 5, 2026). What taxpayer groups say. Link: ok. <https://www.nhhousegop.com/press-releases/house-republicans-appluad-gov-ayotte-for-signing-taxpayer-protection-act/>

**Local government**

- **City of Concord, New Hampshire**, *City of Concord: Nov. 3, 2026 ward returns* (Local government). Sources. Link: ok. <https://www.concordnh.gov/ArchiveCenter/ViewFile/Item/9722>

**News**

- **Bloomberg Tax**, *New Hampshire Requires School District Property Tax Cap Vote* (News). Sources. Link: ok. <https://news.bloombergtax.com/daily-tax-report-state/new-hampshire-requires-school-district-property-tax-cap-vote>
- **Concord Monitor**, *Concord Monitor: N.H. Supreme Court ruling in Rand v. State (June 10, 2025)* (News). Sources. Link: ok. <https://www.concordmonitor.com/2025/06/10/new-hampshire-supreme-court-ruling-rand-v-nh-education-funding-61692049/>
- **InDepthNH**, *Distant Dome: NH Supreme Court Decision Takes Lawmakers Off the Hook* (News). Sources. Link: ok. <https://indepthnh.org/2025/06/14/nh-supreme-court-decision-takes-lawmakers-off-the-hook/>
- **InDepthNH**, *NH Supreme Court Sides with School Districts on Adequate Funding* (News). Sources. Link: ok. <https://indepthnh.org/2025/07/01/nh-supreme-court-sides-with-school-districts-on-adequate-funding/>
- **New Hampshire Business Review**, *NH Supreme Court rules wealthy municipalities can keep excess education property tax* (News). Sources. Link: ok. <https://www.nhbr.com/nh-supreme-court-rules-wealthy-municipalities-can-keep-excess-education-property-tax/>
- **New Hampshire Public Radio**, *Ayotte signs bill to put local school tax cap question on November ballot* (News). Sources. Link: ok. <https://www.nhpr.org/politics/2026-07-15/ayotte-signs-bill-local-school-tax-cap-question-november-ballot>

**State government**

- **New Hampshire Department of Revenue Administration**, *NH Department of Revenue Administration: exemptions and tax credits* (State government). Sources. Link: blocked to scripts (403). <https://www.revenue.nh.gov/sites/g/files/ehbemt736/files/inline-documents/sonh/exemptions-and-tax-credits-info-sheet.pdf>
- **New Hampshire Department of Revenue Administration**, *NH Department of Revenue Administration: property tax rates and related data* (State government). Sources. Link: blocked to scripts (403). <https://www.revenue.nh.gov/property-tax-rates-related-data>

### New Jersey (`/state/nj/`): 37 sources

**Federal government & data**

- **U.S. Census Bureau**, *Census Bureau, State and Local Government Finances, FY2022 (Table 1)* (Federal government & data). Sources. Also cited by AL, AR, IA, KS, KY, LA, MA, MD, ME, MI, MN, MO, MS, MT, NC, ND, NE, NH, NM, NV, NY, OH, OK, OR, PA, RI, SC, SD, TN, TX, UT, VA, VT, WA, WI, WV, WY. Link: ok. <https://www2.census.gov/programs-surveys/gov-finances/tables/2022/22slsstab1.xlsx>

**Free-market analysis**

- **Common Sense Institute**, *Iowa Leads the Nation in Property Tax Relief: Ranking State Reforms of the Past Decade* (Free-market analysis; August 6, 2026). What taxpayer groups say, Sources. Also cited by CO, GA, IA, IN, NE, OH, SD, TX, WY. Link: ok. <https://commonsenseinstituteus.org/iowa/research/iowa-leads-the-nation-in-property-tax-relief-ranking-state-reforms-of-the-past-decade/>
- **Garden State Initiative**, *Governor's Budget Insufficient to Improve Business Climate, Won't Reduce Property Taxes* (Free-market analysis; Feb. 28, 2023). What taxpayer groups say. Link: ok. <https://www.gardenstateinitiative.org/press-release/gsis-egea-governors-budget-insufficient-to-improve-business-climate-wont-reduce-property-taxes/>
- **Garden State Initiative**, *New Jersey needs a plan to slay its property tax dragon* (Free-market analysis; June 30, 2022). What taxpayer groups say, Sources. Link: ok. <https://www.gardenstateinitiative.org/op-ed/new-jersey-needs-a-plan-to-slay-its-property-tax-dragon/>
- **Garden State Initiative**, *Rebalancing the Scales: How to Achieve a Fairer, More Transparent School Funding Formula in New Jersey* (Free-market analysis; Feb. 24, 2026). What taxpayer groups say. Link: ok. <https://www.gardenstateinitiative.org/app/uploads/2026/02/GSI-School-Funding-2.26.pdf>
- **Jersey 1st**, *Recycled rebate checks can't paper over need for real reform* (Free-market analysis; June 16, 2022). What taxpayer groups say. Link: ok. <https://jersey1st.org/recycled-rebate-checks-cant-paper-over-need-for-real-reform-opinion/>
- **New Jersey Policy Institute**, *The New Jersey School Funding Crisis: A Problem in Need of Solutions* (Free-market analysis; Aug. 28, 2026). What taxpayer groups say. Link: ok. <https://newjerseypolicyinstitute.org/2026/08/the-new-jersey-school-funding-crisis-a-problem-in-need-of-solutions/>

**Free-market groups & GOP caucuses**

- **Garden State Initiative**, *GSI Opinion: Here’s Why Your New Jersey Property Taxes Will Never Go Down (Unless There’s Radical Change)* (Free-market groups & GOP caucuses; June 29, 2022). What taxpayer groups say, Sources. Link: ok. <https://www.gardenstateinitiative.org/op-ed/gsi-opinion-heres-why-your-new-jersey-property-taxes-will-never-go-down-unless-theres-radical-change/>

**News**

- **Bloomberg Tax**, *Bloomberg Tax: New Jersey property tax tweak is positive step* (News). Sources. Link: ok. <https://news.bloombergtax.com/daily-tax-report/week-in-insights-new-jersey-property-tax-tweak-is-positive-step>
- **InsiderNJ**, *Governor Murphy Signs Legislation Providing Support to School Districts Seeing Reductions in School Funding Aid* (News). Sources. Link: ok. <https://insidernj.com/governor-murphy-signs-legislation-providing-support-to-school-districts-seeing-reductions-in-school-funding-aid>
- **Morris Focus (New Jersey)**, *N.J. Assembly Quietly Votes to End 2% Property Tax Cap for Schools* (News). Sources. Link: ok. <https://morrisfocus.com/2024/04/18/n-j-assembly-quietly-votes-to-end-2-property-tax-cap-for-schools/>
- **NJBIZ**, *Moody's: Jersey City tax abatement audits show promise for schools* (News). Sources. Link: ok. <https://njbiz.com/moodys-jersey-city-tax-abatement-audits-promising-sign-local-schools>

**Other**

- **New Jersey Legislature**, *OLS fiscal estimate, Stay NJ (A1, 2nd reprint)* (Other). Sources. Link: ok. <https://pub.njleg.state.nj.us/Bills/2022/A0500/1_E2.HTM>
- **New Jersey Legislature**, *P.L.2007, c.62 (4% levy cap and homestead rebates)* (Other). Sources. Link: ok. <https://pub.njleg.gov/bills/2006/PL07/62_.PDF>
- **New Jersey Legislature**, *P.L.2010, c.44 (2% levy cap)* (Other). Sources. Link: ok. <https://pub.njleg.gov/bills/2010/PL10/44_.PDF>
- **New Jersey Legislature**, *P.L.2011, c.202 (November school elections)* (Other). Sources. Link: ok. <https://pub.njleg.gov/bills/2010/PL11/202_.PDF>
- **New Jersey Legislature**, *P.L.2018, c.55 (PFRS board of trustees)* (Other). Sources. Link: ok. <https://pub.njleg.gov/bills/2018/PL18/55_.HTM>
- **New Jersey Legislature**, *P.L.2023, c.289 (April school budget votes)* (Other). Sources. Link: ok. <https://pub.njleg.gov/bills/2022/PL23/289_.PDF>
- **New Jersey Legislature**, *P.L.2023, c.75 (Stay NJ)* (Other). Sources. Link: ok. <https://pub.njleg.gov/bills/2022/PL23/75_.PDF>
- **New Jersey Legislature**, *P.L.2024, c.13 (A4161, school aid reductions)* (Other). Sources. Link: ok. <https://pub.njleg.gov/bills/2024/PL24/13_.PDF>
- **New Jersey State Library**, *P.L.1976, c.68 legislative history (Local Government Cap Law)* (Other). Sources. Link: ok. <https://repo.njstatelib.org/handle/10929.1/25986>
- **Rutgers Center on the American Governor**, *Gov. Brendan Byrne, 1977 Annual Message* (Other). Sources. Link: ok. <https://governors.rutgers.edu/wp-content/uploads/2020/07/byrne_speech_1977SoS.pdf>

**State government**

- **New Jersey Department of Community Affairs, Division of Local Government Services**, *DCA Local Finance Notice 2025-14 (CY2026 caps)* (State government). Sources. Link: ok. <https://nj.gov/dca/dlgs/lfns/2025/2025-14.pdf>
- **New Jersey Department of Community Affairs, Division of Local Government Services**, *DCA municipal and county budgets (user-friendly budget data)* (State government). Sources. Link: ok. <https://www.nj.gov/dca/dlgs/programs/mc_budgets.shtml>
- **New Jersey Department of Community Affairs, Division of Local Government Services**, *DCA property tax information* (State government). Sources. Link: ok. <https://www.nj.gov/dca/dlgs/resources/Property_Tax_info.shtml>
- **New Jersey Department of Community Affairs, Division of Local Government Services**, *NJ DCA: Division of Local Government Services* (State government). Sources. Link: ok. <https://www.nj.gov/dca/dlgs/>
- **New Jersey Department of the Treasury**, *Treasury: first Stay NJ payments (Feb. 9, 2026)* (State government). Sources. Link: ok. <https://www.nj.gov/treasury/news/2026/02092026.shtml>
- **New Jersey Department of the Treasury**, *Treasury: FY2027 budget signed (July 1, 2026)* (State government). Sources. Link: ok. <https://nj.gov/treasury/news/2026/07012026.shtml>
- **New Jersey Division of Elections**, *NJ Division of Elections: 2026 election information* (State government). Sources. Link: ok. <https://www.nj.gov/state/elections/election-information-2026.shtml>
- **New Jersey Division of Pensions and Benefits**, *PERS employer contributions by location, FY2027* (State government). Sources. Link: ok. <https://www.nj.gov/treasury/pensions/documents/financial/2027-pers-comparison.pdf>
- **New Jersey Division of Pensions and Benefits**, *SHBP local rate-setting analysis, plan year 2026* (State government). Sources. Link: ok. <https://www.nj.gov/treasury/pensions/documents/hb/rate-renewal/py2026-rate-setting-analysis-local.pdf>
- **New Jersey Division of Pensions and Benefits (Police and Firemen's Retirement System)**, *PFRS actuarial valuation, July 1, 2025* (State government). Sources. Link: ok. <https://www.nj.gov/pfrs/documents/pdf/financial/2025-PFRSNJ-Valuation.pdf>
- **New Jersey Division of Pensions and Benefits (Police and Firemen's Retirement System)**, *PFRS employer contributions by location, FY2027* (State government). Sources. Link: ok. <https://www.nj.gov/treasury/pensions/documents/financial/2027-pfrs-comparison.pdf>
- **New Jersey Division of Taxation**, *NJ Division of Taxation: Stay NJ* (State government). Sources. Link: ok. <https://www.nj.gov/treasury/taxation/staynj/>
- **New Jersey Office of Management and Budget**, *FY2009 Budget in Brief* (State government). Sources. Link: ok. <https://www.nj.gov/treasury/omb/publications/09bib/BIB.pdf>
- **New Jersey Office of Management and Budget**, *FY2011 Budget in Brief* (State government). Sources. Link: ok. <https://www.nj.gov/treasury/omb/publications/11bib/BIB.pdf>
- **New Jersey Office of the Governor**, *Governor Sherrill Signs FY 2027 Appropriations Act* (State government). Sources. Link: ok. <https://www.nj.gov/governor/news/2026/20260630d.shtml>

### New Mexico (`/state/nm/`): 22 sources

**Bills & legislative documents**

- **New Mexico Legislature**, *HB 103 (2026), bill text* (Bills & legislative documents). Sources. Link: ok. <https://www.nmlegis.gov/Sessions/26%20Regular/bills/house/HB0103.HTML>
- **New Mexico Legislature**, *HB 103 (2026): legislative history* (Bills & legislative documents). Sources. Link: ok. <https://www.nmlegis.gov/Legislation/Legislation?chamber=H&legType=B&legNo=103&year=26>
- **New Mexico Legislature**, *HB 377 (2013), bill text* (Bills & legislative documents). Sources. Link: ok. <https://www.nmlegis.gov/Sessions/13%20Regular/bills/house/HB0377.HTML>
- **New Mexico Legislature**, *HB 47 (2025), final version* (Bills & legislative documents). Sources. Link: ok. <https://nmlegis.gov/Sessions/25%20Regular/final/HB0047.pdf>
- **New Mexico Legislature**, *Legislative Finance Committee: HB 47 (2025) fiscal impact report* (Bills & legislative documents). Sources. Link: ok. <https://www.nmlegis.gov/Sessions/25%20Regular/firs/HB0047.PDF>
- **New Mexico Legislature**, *SJR 5 (2026): legislative history* (Bills & legislative documents). Sources. Link: ok. <https://www.nmlegis.gov/Legislation/Legislation?chamber=S&legType=JR&legNo=5&year=26>

**Federal government & data**

- **U.S. Census Bureau**, *Census Bureau, State and Local Government Finances, FY2022 (Table 1)* (Federal government & data). Sources. Also cited by AL, AR, IA, KS, KY, LA, MA, MD, ME, MI, MN, MO, MS, MT, NC, ND, NE, NH, NJ, NV, NY, OH, OK, OR, PA, RI, SC, SD, TN, TX, UT, VA, VT, WA, WI, WV, WY. Link: ok. <https://www2.census.gov/programs-surveys/gov-finances/tables/2022/22slsstab1.xlsx>

**Free-market analysis**

- **Rio Grande Foundation (State Policy Network affiliate)**, *A conservative looks (down) the New Mexico ballot* (Free-market analysis; Oct. 10, 2022). What taxpayer groups say. Link: ok. <https://riograndefoundation.org/a-conservative-looks-down-the-new-mexico-ballot/>
- **Rio Grande Foundation (State Policy Network affiliate)**, *OAK NM in ABQ Journal: Educate yourself and vote on school board, bond, mill levy* (Free-market analysis; Oct. 18, 2021). What taxpayer groups say. Link: ok. <https://riograndefoundation.org/oak-nm-in-abq-journal-educate-yourself-and-vote-on-school-board-bond-mill-levy/>
- **Rio Grande Foundation (State Policy Network affiliate)**, *RGF op-ed: Mayor's Downtown taxing plans won't work because they don't address crime and vagrancy* (Free-market analysis; Sept. 16, 2024). What taxpayer groups say. Link: ok. <https://riograndefoundation.org/rgf-op-ed-mayors-downtown-taxing-plans-wont-work-because-they-dont-address-crime-and-vagrancy/>
- **Rio Grande Foundation (State Policy Network affiliate)**, *RGF opinion piece: Data centers are coming: How to handle them* (Free-market analysis; Jan. 15, 2026). What taxpayer groups say, Sources. Link: ok. <https://riograndefoundation.org/rgf-opinion-piece-data-centers-are-coming-how-to-handle-them/>
- **Rio Grande Foundation (State Policy Network affiliate)**, *RGF opinion piece: Voters should be skeptical of $350 million bond for APS* (Free-market analysis; Oct. 14, 2025). What taxpayer groups say, Sources. Link: ok. <https://riograndefoundation.org/rgf-opinion-piece-voters-should-be-skeptical-of-350-million-bond-for-aps/>

**Free-market groups & GOP caucuses**

- **Tax Foundation**, *Tax Foundation, State and Local Sales Tax Rates, Midyear 2026* (Free-market groups & GOP caucuses). Sources. Also cited by AL, AR, AZ, CA, GA, IL, KS, LA, NC, WA. Link: ok. <https://taxfoundation.org/data/all/state/2026-sales-tax-rates-midyear/>
- **Tax Foundation**, *Taxes in New Mexico* (Free-market groups & GOP caucuses). Sources. Link: ok. <https://taxfoundation.org/location/new-mexico/>

**Local government**

- **Albuquerque Public Schools**, *Albuquerque Public Schools: voters approve $350M bond (Nov. 2025)* (Local government). Sources. Link: blocked to scripts (403). <https://www.aps.edu/news/news-from-2025-2026/aps-voters-approve-350m-bond-elect-four-to-board-of-education-1>

**News**

- **KANW (Albuquerque public radio)**, *APS Voters Approve $350M Bond, Elect Four to Board of Education* (News). Sources. Link: ok. <https://www.kanw.org/new-mexico-news/2025-11-05/aps-voters-approve-350m-bond-elect-four-to-board-of-education>
- **Source NM**, *Source NM: 2026 constitutional amendments 1-3 (Sept. 17, 2026)* (News). Sources. Link: ok. <https://sourcenm.com/2026/09/17/new-mexico-election-2026-constitutional-amendments-1-3/>

**Research & associations**

- **Greater Albuquerque Association of Realtors**, *Election Update: 2025 ABQ Regular Local Election* (Research & associations). Sources. Link: ok. <https://www.gaar.com/blog/article/election-update-2025-abq-regular-local-election>
- **Lincoln Institute of Land Policy**, *Lincoln Institute, truth in taxation summary tables (2024)* (Research & associations). Sources. Also cited by DE, GA, IA, IL, KY, MD, MI, MN, MO, NC, ND, NE, NV, NY, OH, OK, OR, PA, RI, TN, TX, UT, VA, VT, WV. Link: ok. <https://www.lincolninst.edu/app/uploads/2024/10/truth_in_taxation_2024.xlsx>
- **New Mexico School Boards Association**, *New Mexico School Boards Association: HB 98 Local Election Act briefing* (Research & associations). Sources. Link: ok. <https://www.nmsba.org/wp-content/uploads/2015/09/HB-98-Local-Election-Act-Briefing-Sheet.pdf>
- **University of New Mexico Health Sciences**, *New Mexico voters approve general obligation bonds, mill levy and constitutional amendment* (Research & associations). Sources. Link: no response. <https://hsc.unm.edu/news/2024/11/hsc-newsroom-post-nm-voters-approve-bonds-mill-levy.html>

**State government**

- **New Mexico Secretary of State**, *New Mexico Secretary of State: State Canvassing Board certifies 2026 general election results* (State government). Sources. Link: ok. <https://www.sos.nm.gov/2026/11/24/state-canvassing-board-certifies-2026-general-election-results/>

### New York (`/state/ny/`): 19 sources

**Ballot information**

- **New York State Board of Elections**, *New York State Board of Elections: ballot certification index* (Ballot information). Sources. Link: ok. <https://elections.ny.gov/node/306>

**Federal government & data**

- **U.S. Census Bureau**, *Census Bureau, State and Local Government Finances, FY2022 (Table 1)* (Federal government & data). Sources. Also cited by AL, AR, IA, KS, KY, LA, MA, MD, ME, MI, MN, MO, MS, MT, NC, ND, NE, NH, NJ, NM, NV, OH, OK, OR, PA, RI, SC, SD, TN, TX, UT, VA, VT, WA, WI, WV, WY. Link: ok. <https://www2.census.gov/programs-surveys/gov-finances/tables/2022/22slsstab1.xlsx>

**Free-market analysis**

- **Empire Center for Public Policy (State Policy Network affiliate)**, *A Tale of Two Levies* (Free-market analysis; May 16, 2023). What taxpayer groups say. Link: ok. <https://www.empirecenter.org/publications/a-tale-of-two-levies/>
- **Empire Center for Public Policy (State Policy Network affiliate)**, *Empire Index: State's On Wrong Track, Tax Cap Popular And More* (Free-market analysis; June 5, 2024). What taxpayer groups say. Link: ok. <https://www.empirecenter.org/publications/empire-index-june-2024/>
- **Empire Center for Public Policy (State Policy Network affiliate)**, *Four Problems with a Statewide Pied-à-Terre Tax* (Free-market analysis; May 4, 2026). What taxpayer groups say. Link: ok. <https://www.empirecenter.org/publications/four-problems-with-a-statewide-pied-a-terre-tax/>
- **Empire Center for Public Policy (State Policy Network affiliate)**, *New York's School Districts Plan To Spend Over $37K Per Student* (Free-market analysis; May 18, 2026). What taxpayer groups say, Sources. Link: ok. <https://www.empirecenter.org/publications/new-yorks-school-districts-plan-to-spend-over-37k-per-student/>
- **Empire Center for Public Policy (State Policy Network affiliate)**, *Two Dozen School Districts Are Returning to the Polls for Budget Revotes* (Free-market analysis; June 16, 2025). What taxpayer groups say. Link: ok. <https://www.empirecenter.org/publications/two-dozen-school-districts-are-returning-to-the-polls-for-budget-revotes/>
- **Manhattan Institute (State Policy Network associate)**, *Mamdani Closes New York City's $12 Billion Budget Gap—For Now* (Free-market analysis; May 14, 2026). What taxpayer groups say, Sources. Link: ok. <https://www.city-journal.org/article/mamdani-closes-12-billion-new-york-city-budget-gap>

**Local government**

- **New York City Comptroller**, *New York City Comptroller: comments on the FY2027 executive budget* (Local government). Sources. Link: ok. <https://comptroller.nyc.gov/reports/comments-on-new-york-citys-executive-budget-for-fiscal-year-2027-and-financial-plan-for-fiscal-years-2026-2030/>

**News**

- **Evening Sun (Norwich, N.Y.)**, *Before You Change the Constitution, Think Twice* (News). Sources. Link: ok. <https://www.evesun.com/news/stories/2026-08-31/45426/author-story/>
- **New York Focus**, *Can Mamdani Fix Property Taxes After Adams Failed?* (News). Sources. Link: blocked to scripts (403). <https://nysfocus.com/2026/03/02/mamdani-eric-adams-property-tax-plan>

**Research & associations**

- **Lincoln Institute of Land Policy**, *Lincoln Institute, assessment limits summary tables (2022)* (Research & associations). Sources. Also cited by CA, CT, FL, LA, MD, MI, SC. Link: ok. <https://www.lincolninst.edu/app/uploads/2024/12/assessment_limits_2022-3.xlsx>
- **Lincoln Institute of Land Policy**, *Lincoln Institute, truth in taxation summary tables (2024)* (Research & associations). Sources. Also cited by DE, GA, IA, IL, KY, MD, MI, MN, MO, NC, ND, NE, NM, NV, OH, OK, OR, PA, RI, TN, TX, UT, VA, VT, WV. Link: ok. <https://www.lincolninst.edu/app/uploads/2024/10/truth_in_taxation_2024.xlsx>
- **New York State School Boards Association**, *Voters approve 96% of school district budgets* (Research & associations). Sources. Link: ok. <https://www.nyssba.org/news/2026/05/20/press-releases/voters-approve-96-of-school-district-budgets/>
- **Smith Moses (New York budget tracker)**, *Smith Moses budget tracker: STAR property tax relief, FY2027* (Research & associations). Sources. Link: HTTP 429. <https://www.smithmoses.com/2026/budget/agency/star>

**State government**

- **New York State Comptroller**, *DiNapoli: Growing Number of Local Governments Reporting Plans to Override Property Tax Cap* (State government). Protections when taxes go up, Sources. Link: ok. <https://www.osc.ny.gov/press/releases/2026/08/dinapoli-growing-number-local-governments-reporting-plans-override-property-tax-cap>
- **New York State Comptroller**, *Increase in Planned Tax Cap Overrides Suggests Growing Fiscal Pressure* (State government). Sources. Link: ok. <https://www.osc.ny.gov/files/local-government/publications/pdf/planned-tax-cap-overrides.pdf>
- **New York State Comptroller**, *Office of the State Comptroller: school tax levy limit summary* (State government). Sources. Link: ok. <https://www.osc.ny.gov/files/local-government/publications/pdf/schooltaxlevylimits.pdf>
- **Office of the Governor of New York**, *Governor Hochul: nearly 3 million New Yorkers receive over $2 billion in STAR relief (June 2026)* (State government). Sources. Link: blocked to scripts (403). <https://www.governor.ny.gov/news/governor-hochul-announces-nearly-3-million-new-yorkers-receive-over-2-billion-tax-relief>

### North Carolina (`/state/nc/`): 56 sources

**Bills & legislative documents**

- **North Carolina General Assembly**, *Fiscal Research Division: HB 1089 fiscal note* (Bills & legislative documents). Sources. Link: ok. <https://ncleg.gov/Sessions/2025/FiscalNotes/House/PDF/HFN1089v1.pdf>
- **North Carolina General Assembly**, *Fiscal Research Division: SB 889 fiscal note* (Bills & legislative documents). Sources. Link: ok. <https://www.ncleg.gov/Sessions/2025/FiscalNotes/Senate/PDF/SFN889v1.pdf>
- **North Carolina General Assembly**, *House Bill 1042 (2025-2026 Session)* (Bills & legislative documents). Sources. Link: ok. <https://www.ncleg.gov/BillLookUp/2025/H1042>
- **North Carolina General Assembly**, *House Bill 1089 / SL 2026-5 (2025-2026 Session)* (Bills & legislative documents). Sources. Link: ok. <https://www.ncleg.gov/BillLookUp/2025/H1089>
- **North Carolina General Assembly**, *SL 2026-47 (SB 474)* (Bills & legislative documents). Sources. Link: ok. <https://ncleg.gov/EnactedLegislation/SessionLaws/HTML/2025-2026/SL2026-47.html>
- **North Carolina General Assembly**, *SL 2026-5 (HB 1089)* (Bills & legislative documents). Sources. Link: ok. <https://www.ncleg.gov/EnactedLegislation/SessionLaws/HTML/2025-2026/SL2026-5.html>
- **North Carolina General Assembly**, *SL 2026-8 (SB 889)* (Bills & legislative documents). Sources. Link: ok. <https://ncleg.gov/EnactedLegislation/SessionLaws/HTML/2025-2026/SL2026-8.html>

**Constitution & statutes**

- **North Carolina General Assembly**, *G.S. 105-277.1* (Constitution & statutes). Sources. Link: ok. <https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_105/GS_105-277.1.html>
- **North Carolina General Assembly**, *G.S. 105-277.1B* (Constitution & statutes). Sources. Link: ok. <https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_105/GS_105-277.1B.html>
- **North Carolina General Assembly**, *G.S. 105-277.1C* (Constitution & statutes). Sources. Link: ok. <https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_105/GS_105-277.1C.html>
- **North Carolina General Assembly**, *G.S. 105-277.4* (Constitution & statutes). Sources. Link: ok. <https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_105/GS_105-277.4.html>
- **North Carolina General Assembly**, *G.S. 105-286* (Constitution & statutes). Sources. Link: ok. <https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_105/GS_105-286.html>
- **North Carolina General Assembly**, *G.S. 105-287* (Constitution & statutes). Sources. Link: ok. <https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_105/GS_105-287.html>
- **North Carolina General Assembly**, *G.S. 115C-429* (Constitution & statutes). Sources. Link: ok. <https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_115C/GS_115C-429.html>
- **North Carolina General Assembly**, *G.S. 115C-431* (Constitution & statutes). Sources. Link: ok. <https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_115C/GS_115C-431.html>
- **North Carolina General Assembly**, *G.S. 115C-501* (Constitution & statutes). Sources. Link: ok. <https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_115C/GS_115C-501.html>
- **North Carolina General Assembly**, *G.S. 115C-511* (Constitution & statutes). Sources. Link: ok. <https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_115C/GS_115C-511.html>
- **North Carolina General Assembly**, *G.S. 130A-62* (Constitution & statutes). Sources. Link: ok. <https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_130A/GS_130A-62.html>
- **North Carolina General Assembly**, *G.S. 153A-149* (Constitution & statutes). Sources. Link: ok. <https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_153A/GS_153A-149.html>
- **North Carolina General Assembly**, *G.S. 153A-301* (Constitution & statutes). Sources. Link: ok. <https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_153A/GS_153A-301.html>
- **North Carolina General Assembly**, *G.S. 153A-307* (Constitution & statutes). Sources. Link: ok. <https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_153A/GS_153A-307.html>
- **North Carolina General Assembly**, *G.S. 159-11* (Constitution & statutes). Sources. Link: ok. <https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_159/GS_159-11.html>
- **North Carolina General Assembly**, *G.S. 159-12* (Constitution & statutes). Sources. Link: ok. <https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_159/GS_159-12.html>
- **North Carolina General Assembly**, *G.S. 159-17* (Constitution & statutes). Sources. Link: ok. <https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_159/GS_159-17.html>
- **North Carolina General Assembly**, *G.S. 160A-20* (Constitution & statutes). Sources. Link: ok. <https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_160A/GS_160A-20.html>
- **North Carolina General Assembly**, *G.S. 160A-209* (Constitution & statutes). Sources. Link: ok. <https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_160A/GS_160A-209.html>
- **North Carolina General Assembly**, *G.S. 160A-542* (Constitution & statutes). Sources. Link: ok. <https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_160A/GS_160A-542.html>
- **North Carolina General Assembly**, *G.S. 163-287* (Constitution & statutes). Sources. Link: ok. <https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_163/GS_163-287.html>
- **North Carolina General Assembly**, *G.S. 69-25.4* (Constitution & statutes). Sources. Link: ok. <https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_69/GS_69-25.4.html>
- **North Carolina General Assembly**, *N.C. Const. art. V* (Constitution & statutes). Sources. Link: ok. <https://www.ncleg.gov/Laws/Constitution/Article5>

**Federal government & data**

- **U.S. Census Bureau**, *Census Bureau, State and Local Government Finances, FY2022 (Table 1)* (Federal government & data). Sources. Also cited by AL, AR, IA, KS, KY, LA, MA, MD, ME, MI, MN, MO, MS, MT, ND, NE, NH, NJ, NM, NV, NY, OH, OK, OR, PA, RI, SC, SD, TN, TX, UT, VA, VT, WA, WI, WV, WY. Link: ok. <https://www2.census.gov/programs-surveys/gov-finances/tables/2022/22slsstab1.xlsx>

**Free-market analysis**

- **John Locke Foundation**, *How much is too much? An analysis of property tax revenue growth in the state's most populous counties* (Free-market analysis; March 16, 2026). What taxpayer groups say, Sources. Link: ok. <https://www.johnlocke.org/how-much-is-too-much-an-analysis-of-property-tax-revenue-growth-in-the-states-most-populous-counties/>
- **John Locke Foundation**, *Lower rates, higher bills: North Carolina's property tax reality* (Free-market analysis; January 15, 2026). What taxpayer groups say. Link: ok. <https://www.johnlocke.org/lower-rates-higher-bills-north-carolinas-property-tax-reality/>
- **John Locke Foundation**, *Model legislation: How North Carolina's property tax levy limit needs to be designed* (Free-market analysis; May 26, 2026). What taxpayer groups say, Sources. Link: ok. <https://www.johnlocke.org/model-legislation-how-north-carolinas-property-tax-levy-limit-needs-to-be-designed/>
- **John Locke Foundation**, *Not all property tax levy limits are created equal* (Free-market analysis; February 4, 2026). What taxpayer groups say. Link: ok. <https://www.johnlocke.org/not-all-property-tax-levy-limits-are-created-equal/>
- **John Locke Foundation (State Policy Network affiliate)**, *Is a tax revolt brewing?* (Free-market analysis; October 2, 2026). What taxpayer groups say, Sources. Link: ok. <https://www.johnlocke.org/is-a-tax-revolt-brewing/>
- **Tax Foundation**, *Avenues for Property Tax Reform in North Carolina* (Free-market analysis; March 24, 2026). What taxpayer groups say. Link: ok. <https://taxfoundation.org/blog/north-carolina-property-tax-reform/>

**Free-market groups & GOP caucuses**

- **Carolina Journal (John Locke Foundation)**, *NC House sends property tax reappraisal delay to Stein's desk* (Free-market groups & GOP caucuses). Sources. Link: ok. <https://www.carolinajournal.com/nc-house-sends-property-tax-reappraisal-delay-to-steins-desk/>
- **Tax Foundation**, *Tax Foundation, State and Local Sales Tax Rates, Midyear 2026* (Free-market groups & GOP caucuses). Sources. Also cited by AL, AR, AZ, CA, GA, IL, KS, LA, NM, WA. Link: ok. <https://taxfoundation.org/data/all/state/2026-sales-tax-rates-midyear/>

**Local government**

- **Durham County, North Carolina**, *Durham County: Understanding the tax reappraisal process (FAQ, June 20, 2026)* (Local government). Sources. Link: ok. <https://dconc.gov/Public-Information1/Documents/Publications/FAQ---Understanding-Durham-Countys-Tax-Reappraisal-Process.6.20.26-final.pdf>
- **Guilford County, North Carolina**, *Board of Commissioners Adopts Balanced Fiscal Year 2027 Budget* (Local government). Sources. Link: ok. <https://www.guilfordcountync.gov/news/press-releases/2026/06/25/board-commissioners-adopts-balanced-fiscal-year-2027-budget>
- **Guilford County, North Carolina**, *Property Tax Moratorium Information Hub* (Local government). Sources. Link: ok. <https://www.guilfordcountync.gov/government/departments-and-agencies/tax-department/property-tax-moratorium-information-hub>
- **Mecklenburg County, North Carolina**, *Board of County Commissioners Adopts $2.36 Billion Operating Budget for FY2024* (Local government). Sources. Link: ok. <https://news.mecknc.gov/board-county-commissioners-adopts-236-billion-operating-budget-fy2024>
- **Wake County, North Carolina**, *Fiscal Year 2027 Adopted Budget* (Local government). Sources. Link: ok. <https://wake.gov/budget>
- **Yadkin County, North Carolina**, *NCDOR: 2026 homestead income eligibility limits (memo posted by Yadkin County)* (Local government). Sources. Link: ok. <https://www.yadkincountync.gov/DocumentCenter/View/6548/2026-Homestead-Income-Eligibility-Limits-Memo>

**News**

- **ABC11 WTVD (Raleigh-Durham)**, *Wake County adopts $2.08 billion budget heavy on school funding* (News). Sources. Link: ok. <https://abc11.com/post/wake-county-adopts-208-billion-budget-heavy-school/14907919/>

**Research & associations**

- **Lincoln Institute of Land Policy**, *Lincoln Institute, truth in taxation summary tables (2024)* (Research & associations). Sources. Also cited by DE, GA, IA, IL, KY, MD, MI, MN, MO, ND, NE, NM, NV, NY, OH, OK, OR, PA, RI, TN, TX, UT, VA, VT, WV. Link: ok. <https://www.lincolninst.edu/app/uploads/2024/10/truth_in_taxation_2024.xlsx>
- **Maynard Nexsen (law firm)**, *Examining Changes to North Carolina Property Tax Law: Levy Limits and the Affordable Housing Exemption* (Research & associations). Sources. Link: ok. <https://www.maynardnexsen.com/publication-examining-changes-to-north-carolina-property-tax-law-levy-limits-and-the-affordable-housing-exemption>
- **UNC School of Government**, *Property Tax Legislation Round Up* (Research & associations). Sources. Link: blocked to scripts (403). <https://www.sog.unc.edu/node/374630>
- **UNC School of Government (Legislative Reporting Service)**, *Bill Summary for H 1122 (2025-2026)* (Research & associations). Sources. Link: ok. <https://lrs.sog.unc.edu/node/576819>
- **UNC School of Government (Legislative Reporting Service)**, *Bill Summary for H 683 (2025-2026)* (Research & associations). Sources. Link: ok. <https://lrs.sog.unc.edu/node/563122>

**State government**

- **North Carolina Department of Public Instruction**, *NC DPI: Highlights of the North Carolina Public School Budget (2026)* (State government). Sources. Link: ok. <https://www.dpi.nc.gov/documents/fbs/budget/highlights-2026-finalpdf/download?attachment>
- **North Carolina Department of Revenue**, *NCDOR: 2025-26 county, municipal and special district tax rates (workbook)* (State government). Sources. Link: ok. <https://www.ncdor.gov/2025-2026taxratesxlsx/open>
- **North Carolina Department of Revenue**, *NCDOR: county property tax rates for the last five years (2025-26)* (State government). Sources. Link: ok. <https://www.ncdor.gov/2025-2026-county-tax-rates-finalpdf/open>
- **North Carolina State Board of Elections**, *NC State Board of Elections: State Board unanimously certifies midterm elections (Nov. 24, 2026)* (State government). Sources. Link: ok. <https://www.ncsbe.gov/news/press-releases/2026/11/24/state-board-unanimously-certifies-midterm-elections>
- **North Carolina State Board of Elections (file hosted on Amazon S3)**, *NC State Board of Elections: certified 2026 statewide canvass (Nov. 24, 2026)* (State government). Sources. Link: ok. <https://s3.amazonaws.com/dl.ncsbe.gov/State_Board_Meeting_Docs/2026-11-24/Canvass/State_Composite_Abstract_Report-Contest-redacted_NCH62_DA21_w.pdf>

### North Dakota (`/state/nd/`): 28 sources

**Bills & legislative documents**

- **North Dakota Legislative Branch**, *HB 1158 (2023), bill overview* (Bills & legislative documents). Sources. Link: ok. <https://ndlegis.gov/assembly/68-2023/regular/bill-overview/bo1158.html>
- **North Dakota Legislative Branch**, *HB 1176 (2025), bill overview* (Bills & legislative documents). Sources. Link: ok. <https://ndlegis.gov/assembly/69-2025/regular/bill-overview/bo1176.html>
- **North Dakota Legislative Branch**, *HB 1176 (2025), enrolled* (Bills & legislative documents). Sources. Link: ok. <https://ndlegis.gov/assembly/69-2025/regular/documents/25-1003-07000.pdf>
- **North Dakota Legislative Branch**, *Legislative Council memorandum 25.9276.02000 (levy limit)* (Bills & legislative documents). Sources. Link: ok. <https://ndlegis.gov/sites/default/files/resource/committee-memorandum/25.9276.02000.pdf>
- **North Dakota Legislative Branch**, *N.D.C.C. chapter 15.1-27: school finance* (Bills & legislative documents). Sources. Link: ok. <https://ndlegis.gov/cencode/t15-1c27.pdf>
- **North Dakota Legislative Branch**, *N.D.C.C. chapter 40-05.1: home rule in cities* (Bills & legislative documents). Sources. Link: ok. <https://ndlegis.gov/cencode/t40c05-1.pdf>
- **North Dakota Legislative Branch**, *N.D.C.C. chapter 57-02: general property assessment* (Bills & legislative documents). Sources. Link: ok. <https://ndlegis.gov/cencode/t57c02.pdf>
- **North Dakota Legislative Branch**, *N.D.C.C. chapter 57-15: tax levies and limitations* (Bills & legislative documents). Sources. Link: ok. <https://ndlegis.gov/cencode/t57c15.pdf>
- **North Dakota Legislative Branch**, *Tax Reform and Relief Advisory Committee: minutes, June 23, 2026* (Bills & legislative documents). Sources. Link: ok. <https://ndlegis.gov/assembly/69-2025/interim/27-5152-03000-meeting-minutes.pdf>

**Constitution & statutes**

- **North Dakota Legislative Branch**, *N.D. Const. art. X: finance and public debt* (Constitution & statutes). Sources. Link: ok. <https://ndlegis.gov/constit/a10.pdf>

**Federal government & data**

- **U.S. Census Bureau**, *Census Bureau, State and Local Government Finances, FY2022 (Table 1)* (Federal government & data). Sources. Also cited by AL, AR, IA, KS, KY, LA, MA, MD, ME, MI, MN, MO, MS, MT, NC, NE, NH, NJ, NM, NV, NY, OH, OK, OR, PA, RI, SC, SD, TN, TX, UT, VA, VT, WA, WI, WV, WY. Link: ok. <https://www2.census.gov/programs-surveys/gov-finances/tables/2022/22slsstab1.xlsx>

**Free-market analysis**

- **Americans for Prosperity-North Dakota**, *Americans for Prosperity-North Dakota Announces 2025 "Pathway to Prosperity" Legislative Agenda* (Free-market analysis; February 4, 2025). What taxpayer groups say. Link: ok. <https://americansforprosperity.org/press-release/americans-for-prosperity-north-dakota-announces-2025-pathway-to-prosperity-legislative-agenda/>
- **Roughrider Institute (Roughrider Policy Center; State Policy Network affiliate)**, *ND Legislature Hits Home Stretch* (Free-market analysis; March 1, 2023). What taxpayer groups say, Sources. Link: ok. <https://roughriderinstitute.org/nd-legislature-hits-home-stretch/>
- **Tax Foundation**, *North Dakota Considers Eliminating Property Taxes* (Free-market analysis; Sept. 4, 2024). What taxpayer groups say, Sources. Link: ok. <https://taxfoundation.org/blog/north-dakota-property-tax-ballot-measure/>
- **Tax Foundation**, *North Dakota's Property Tax Reform Proposals: A Three-Part Approach* (Free-market analysis; April 9, 2025). What taxpayer groups say, Sources. Link: ok. <https://taxfoundation.org/blog/north-dakota-property-tax-relief-reform/>

**Local government**

- **City of Fargo**, *City of Fargo: 2026 preliminary budget presentation* (Local government). Sources. Link: ok. <https://download.fargond.gov/0/preliminary_budget_presentation.pdf>

**News**

- **Gigafact**, *Did every single county in North Dakota vote against a ban on property taxes in 2024?* (News). Sources. Link: ok. <https://gigafact.org/fact-briefs/did-every-single-county-in-north-dakota-vote-against-a-ban-on-property-taxes-in-2024/>
- **KFYR-TV (Bismarck)**, *Bismarck City Commission approves final 2026 budget* (News). Sources. Link: ok. <https://www.kfyrtv.com/2025/09/11/bismarck-city-commission-approves-final-2026-budget/>
- **North Dakota Monitor**, *North Dakota Monitor (legislative and local reaction)* (News). Sources. Link: ok. <https://northdakotamonitor.com/?p=17847>
- **North Dakota Monitor**, *North Dakota Monitor (Measure 4)* (News). Sources. Link: ok. <https://northdakotamonitor.com/?p=7039>

**Research & associations**

- **Lincoln Institute of Land Policy**, *Lincoln Institute, truth in taxation summary tables (2024)* (Research & associations). Sources. Also cited by DE, GA, IA, IL, KY, MD, MI, MN, MO, NC, NE, NM, NV, NY, OH, OK, OR, PA, RI, TN, TX, UT, VA, VT, WV. Link: ok. <https://www.lincolninst.edu/app/uploads/2024/10/truth_in_taxation_2024.xlsx>

**State government**

- **North Dakota Office of Management and Budget**, *City of Bismarck: HB 1176 submission to OMB (Aug. 2025)* (State government). Sources. Link: ok. <https://www.omb.nd.gov/sites/www/files/documents/news/HB%201176%20City%20of%20Bismarck_%20August%202025.pdf>
- **North Dakota Office of State Tax Commissioner**, *Property Tax Credits for North Dakota Homeowners and Renters* (State government). Sources. Link: ok. <https://www.tax.nd.gov/sites/www/files/documents/guidelines/homestead-veterans-renters/credits-for-nd-homeowners-renters-guideline.pdf>
- **North Dakota Office of State Tax Commissioner**, *Tax Commissioner: Property Tax Statistical Report 2025* (State government). Sources. Link: ok. <https://www.tax.nd.gov/sites/default/files/documents/property-tax/2025-property-tax-statistical-report.pdf>
- **North Dakota Secretary of State**, *Secretary of State: 2026 general election measure guide* (State government). Sources. Link: ok. <https://www.sos.nd.gov/sites/default/files/documents/elections/2026-general-measure-guide.pdf>
- **North Dakota Secretary of State**, *Secretary of State: election results* (State government). Sources. Link: ok. <https://www.sos.nd.gov/elections/election-results>
- **North Dakota Secretary of State**, *Secretary of State: news* (State government). Sources. Link: ok. <https://sos.nd.gov/news>
- **North Dakota Secretary of State**, *Secretary of State: State Canvassing Board certifies 2026 general election results (Nov. 18, 2026)* (State government). Sources. Link: ok. <https://www.sos.nd.gov/news/state-canvassing-board-certifies-2026-general-election-results>

### Ohio (`/state/oh/`): 51 sources

**Bills & legislative documents**

- **Ohio General Assembly (Legislative Information Systems)**, *H.B. 186 (2025), enrolled* (Bills & legislative documents). Sources. Link: ok. <https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/hb186/07_EN/html/>
- **Ohio General Assembly (Legislative Information Systems)**, *H.B. 96 (2025), enrolled* (Bills & legislative documents). Sources. Link: ok. <https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/hb96/07_EN/html/>
- **Ohio General Assembly (Legislative Information Systems)**, *LSC final analysis: H.B. 129 (2025)* (Bills & legislative documents). Sources. Link: ok. <https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/hb129/05_EN/attachments/analysis>
- **Ohio General Assembly (Legislative Information Systems)**, *LSC final analysis: H.B. 186 (2025)* (Bills & legislative documents). Sources. Link: ok. <https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/hb186/07_EN/attachments/analysis>
- **Ohio General Assembly (Legislative Information Systems)**, *LSC final analysis: H.B. 309 (2025)* (Bills & legislative documents). Sources. Link: ok. <https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/hb309/05_EN/attachments/analysis>
- **Ohio General Assembly (Legislative Information Systems)**, *LSC final analysis: H.B. 335 (2025)* (Bills & legislative documents). Sources. Link: ok. <https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/hb335/05_EN/attachments/analysis>
- **Ohio General Assembly (Legislative Information Systems)**, *LSC final analysis: H.B. 479 (2026)* (Bills & legislative documents). Sources. Link: ok. <https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/hb479/07_EN/attachments/analysis>

**Constitution & statutes**

- **Ohio Legislative Service Commission (Ohio Laws)**, *Ohio Const. art. XII §2* (Constitution & statutes). Sources. Link: ok. <https://codes.ohio.gov/ohio-constitution/section-12.2>
- **Ohio Legislative Service Commission (Ohio Laws)**, *R.C. 319.301* (Constitution & statutes). Sources. Link: ok. <https://codes.ohio.gov/ohio-revised-code/section-319.301>
- **Ohio Legislative Service Commission (Ohio Laws)**, *R.C. 319.302* (Constitution & statutes). Sources. Link: ok. <https://codes.ohio.gov/ohio-revised-code/section-319.302>
- **Ohio Legislative Service Commission (Ohio Laws)**, *R.C. 323.152* (Constitution & statutes). Sources. Link: ok. <https://codes.ohio.gov/ohio-revised-code/section-323.152>
- **Ohio Legislative Service Commission (Ohio Laws)**, *R.C. 3501.01* (Constitution & statutes). Sources. Link: ok. <https://codes.ohio.gov/ohio-revised-code/section-3501.01>
- **Ohio Legislative Service Commission (Ohio Laws)**, *R.C. 3501.022* (Constitution & statutes). Sources. Link: ok. <https://codes.ohio.gov/ohio-revised-code/section-3501.022>
- **Ohio Legislative Service Commission (Ohio Laws)**, *R.C. 5705.02* (Constitution & statutes). Sources. Link: ok. <https://codes.ohio.gov/ohio-revised-code/section-5705.02>
- **Ohio Legislative Service Commission (Ohio Laws)**, *R.C. 5705.10* (Constitution & statutes). Sources. Link: ok. <https://codes.ohio.gov/ohio-revised-code/section-5705.10>
- **Ohio Legislative Service Commission (Ohio Laws)**, *R.C. 5705.19* (Constitution & statutes). Sources. Link: ok. <https://codes.ohio.gov/ohio-revised-code/section-5705.19>
- **Ohio Legislative Service Commission (Ohio Laws)**, *R.C. 5705.194* (Constitution & statutes). Sources. Link: ok. <https://codes.ohio.gov/ohio-revised-code/section-5705.194>
- **Ohio Legislative Service Commission (Ohio Laws)**, *R.C. 5705.197* (Constitution & statutes). Sources. Link: ok. <https://codes.ohio.gov/ohio-revised-code/section-5705.197>
- **Ohio Legislative Service Commission (Ohio Laws)**, *R.C. 5705.199* (Constitution & statutes). Sources. Link: ok. <https://codes.ohio.gov/ohio-revised-code/section-5705.199>
- **Ohio Legislative Service Commission (Ohio Laws)**, *R.C. 5705.21* (Constitution & statutes). Sources. Link: ok. <https://codes.ohio.gov/ohio-revised-code/section-5705.21>
- **Ohio Legislative Service Commission (Ohio Laws)**, *R.C. 5705.316* (Constitution & statutes). Sources. Link: ok. <https://codes.ohio.gov/ohio-revised-code/section-5705.316>
- **Ohio Legislative Service Commission (Ohio Laws)**, *R.C. 5705.32* (Constitution & statutes). Sources. Link: ok. <https://codes.ohio.gov/ohio-revised-code/section-5705.32>
- **Ohio Legislative Service Commission (Ohio Laws)**, *R.C. 5705.60* (Constitution & statutes). Sources. Link: ok. <https://codes.ohio.gov/ohio-revised-code/section-5705.60>
- **Ohio Legislative Service Commission (Ohio Laws)**, *R.C. 5748.02* (Constitution & statutes). Sources. Link: ok. <https://codes.ohio.gov/ohio-revised-code/section-5748.02>

**Federal government & data**

- **U.S. Census Bureau**, *2022 Census of Governments, Organization Tables* (Federal government & data). Sources. Link: ok. <https://www.census.gov/data/tables/2022/econ/gus/2022-governments.html>
- **U.S. Census Bureau**, *Census Bureau, State and Local Government Finances, FY2022 (Table 1)* (Federal government & data). Sources. Also cited by AL, AR, IA, KS, KY, LA, MA, MD, ME, MI, MN, MO, MS, MT, NC, ND, NE, NH, NJ, NM, NV, NY, OK, OR, PA, RI, SC, SD, TN, TX, UT, VA, VT, WA, WI, WV, WY. Link: ok. <https://www2.census.gov/programs-surveys/gov-finances/tables/2022/22slsstab1.xlsx>

**Free-market analysis**

- **Americans for Prosperity-Ohio**, *AFP-OH Applauds Ohio House for Overriding Property Tax Veto, Rallies Support Ahead of Senate Vote* (Free-market analysis; July 21, 2025). What taxpayer groups say. Link: ok. <https://americansforprosperity.org/press-release/afp-oh-applauds-ohio-house-for-overriding-property-tax-veto-rallies-support-ahead-of-senate-vote/>
- **Americans for Prosperity-Ohio**, *AFP-OH Statement on House Passage of Property Tax Reform Bills HB 186 and HB 335* (Free-market analysis; Oct. 22, 2025). What taxpayer groups say. Link: ok. <https://americansforprosperity.org/press-release/afp-oh-statement-on-house-passage-of-property-tax-reform-bills-hb-186-and-hb-335/>
- **Common Sense Institute**, *Iowa Leads the Nation in Property Tax Relief: Ranking State Reforms of the Past Decade* (Free-market analysis; August 6, 2026). What taxpayer groups say, Sources. Also cited by CO, GA, IA, IN, NE, NJ, SD, TX, WY. Link: ok. <https://commonsenseinstituteus.org/iowa/research/iowa-leads-the-nation-in-property-tax-relief-ranking-state-reforms-of-the-past-decade/>
- **The Buckeye Institute**, *The Buckeye Institute Offers 10 Specific Recommendations to Lower Property Taxes* (Free-market analysis; July 23, 2025). What taxpayer groups say, Sources. Link: ok. <https://www.buckeyeinstitute.org/research/detail/the-buckeye-institute-offers-10-specific-recommendations-to-lower-property-taxes>
- **The Buckeye Institute**, *The Buckeye Institute: Policies in Ohio HB 344 Increase Property Tax Transparency* (Free-market analysis; Feb. 6, 2024). What taxpayer groups say. Link: ok. <https://www.buckeyeinstitute.org/research/detail/the-buckeye-institute-policies-in-ohio-hb-344-increase-property-tax-transparency>
- **The Buckeye Institute (State Policy Network affiliate)**, *Buckeye Institute Recommended Policies to Lower Property Taxes Signed into Law* (Free-market analysis; Dec. 19, 2025). What taxpayer groups say, Sources. Link: ok. <https://www.buckeyeinstitute.org/research/detail/buckeye-institute-recommended-policies-to-lower-property-taxes-signed-into-law>

**Free-market groups & GOP caucuses**

- **Tax Foundation**, *State Tax Ballot Measures to Watch in 2026* (Free-market groups & GOP caucuses; Oct. 7, 2026). What taxpayer groups say, Sources. Also cited by AZ, CA, CO, FL, LA. Link: ok. <https://taxfoundation.org/research/state-tax/2026-state-tax-ballot-measures/>

**Local government**

- **Ashtabula County Auditor (Ohio)**, *Ashtabula County Auditor: homestead savings and income update (tax year 2026)* (Local government). Sources. Link: ok. <https://auditor.ashtabulacounty.gov/dnn/Announcements/ArtMID/518/ArticleID/1466/Homestead-Savings-and-Income-Update-for-2026>
- **Hamilton County Board of Elections (Ohio)**, *Hamilton County Board of Elections: Nov. 3, 2026 official canvass* (Local government). Sources. Link: ok. <https://votehamiltoncountyohio.gov/wp-content/uploads/2026/11/Cumulative-Final.pdf>
- **Lorain County Auditor (Ohio)**, *Lorain County Auditor: homestead exemption* (Local government). Sources. Link: ok. <https://loraincountyauditor.gov/homestead-exemption-ohio>

**News**

- **FOX19 NOW (Cincinnati)**, *Cincinnati school board rescinds income tax levy vote, seeks property tax hike instead* (News). Sources. Link: ok. <https://www.fox19.com/2026/08/04/cincinnati-public-schools-board-puts-earned-income-tax-levy-fall-ballot/>
- **Geauga County Maple Leaf**, *Property Tax Repeal Effort Fails to Make November Ballot* (News). Sources. Link: ok. <https://www.geaugamapleleaf.com/news/property-tax-repeal-effort-fails-to-make-november-ballot/>
- **News 5 Cleveland (WEWS)**, *Constitutional amendment to eliminate property taxes in Ohio will not appear on November ballot* (News). Sources. Link: ok. <https://www.news5cleveland.com/news/politics/ohio-politics/constitutional-amendment-to-eliminate-property-taxes-in-ohio-will-not-appear-on-november-ballot>
- **Ohio Capital Journal**, *Ohio Capital Journal: Constitutional amendment to eliminate property taxes will not appear on November ballot (June 9, 2026)* (News). Sources. Link: ok. <https://ohiocapitaljournal.com/2026/06/09/constitutional-amendment-to-eliminate-property-taxes-in-ohio-will-not-appear-on-november-ballot/>
- **Statehouse News Bureau (Ohio)**, *Statehouse News Bureau: Ohio Senate overrides veto, eliminating some kinds of tax levies (Oct. 1, 2025)* (News). Sources. Link: ok. <https://www.statenews.org/government-politics/2025-10-01/ohio-senate-overrides-veto-eliminating-some-kinds-of-tax-levies>
- **The Vindicator (Youngstown)**, *Senate overrides governor’s veto on levy issues* (News). Sources. Link: ok. <https://www.vindy.com/news/local-news/2025/10/senate-overrides-governors-veto-on-levy-issues>
- **WCPO 9 (Cincinnati)**, *Cincinnati Public Schools board votes to rescind earned income tax levy, adds property tax levy to ballot* (News). Sources. Link: ok. <https://www.wcpo.com/news/local-news/cincinnati-public-schools-board-votes-to-rescind-earned-income-tax-levy>
- **WOSU (Columbus)**, *Development tax breaks increase 140% since 2016 in Franklin Co., new report questions its impact* (News). Sources. Link: ok. <https://www.wosu.org/politics-government/2025-12-12/development-tax-breaks-increase-140-since-2016-in-franklin-co-new-report-questions-its-impact>
- **WYSO (Yellow Springs)**, *DeWine signs package of bills aimed at lowering property tax bill spikes in Ohio* (News). Sources. Link: ok. <https://www.wyso.org/2025-12-19/dewine-signs-package-of-bills-aimed-at-lowering-property-tax-bill-spikes-in-ohio>
- **WYSU (Youngstown)**, *District leaders digging into data after two-thirds of school levies fail across Ohio* (News). Sources. Link: ok. <https://wysu.org/ohio-news/2026-05-08/district-leaders-digging-into-data-after-two-thirds-of-school-levies-fail-across-ohio>
- **WYSU (Youngstown)**, *Ohio officials fear steep surge in sales taxes if property taxes abolished* (News). Sources. Link: ok. <https://wysu.org/ohio-news/2026-02-11/state-officials-fear-steep-surge-in-sales-taxes-if-property-taxes-abolished>
- **WYSU (Youngstown)**, *WYSU: Ohio Senate overrides veto, eliminating some kinds of tax levies (Oct. 1, 2025)* (News). Sources. Link: ok. <https://wysu.org/ohio-news/2025-10-01/ohio-senate-overrides-veto-eliminating-some-kinds-of-tax-levies>

**Research & associations**

- **Lincoln Institute of Land Policy**, *Lincoln Institute, truth in taxation summary tables (2024)* (Research & associations). Sources. Also cited by DE, GA, IA, IL, KY, MD, MI, MN, MO, NC, ND, NE, NM, NV, NY, OK, OR, PA, RI, TN, TX, UT, VA, VT, WV. Link: ok. <https://www.lincolninst.edu/app/uploads/2024/10/truth_in_taxation_2024.xlsx>
- **Ohio School Boards Association**, *Howard Fleeter: testimony to the Joint Committee on Property Tax Review and Reform (May 8, 2024)* (Research & associations). Sources. Link: ok. <https://ohioschoolboards.org/sites/default/files/uploads/Fleeter_Joint_Property_Tax_Committee_Testimony_5-8-24_Final.pdf>
- **Ohio School Boards Association**, *Ohio School Boards Association: May 2025 primary election results* (Research & associations). Sources. Link: ok. <https://www.ohioschoolboards.org/sites/default/files/uploads/MayPrimaryElectionResults_0.pdf>

### Oklahoma (`/state/ok/`): 34 sources

**Bills & legislative documents**

- **Oklahoma Legislature**, *HJR 1087 (2026), enrolled* (Bills & legislative documents). Sources. Link: ok. <https://www.oklegislature.gov/cf_pdf/2025-26%20ENR/hres/HJR1087%20ENR.PDF>
- **Oklahoma Legislature**, *HJR 1087 bill history* (Bills & legislative documents). Sources. Link: ok. <https://www.oklegislature.gov/BillInfo.aspx?Bill=HJR1087&Session=2600>
- **Oklahoma Legislature**, *SB 1993 bill history* (Bills & legislative documents). Sources. Link: ok. <https://www.oklegislature.gov/BillInfo.aspx?Bill=SB1993&Session=2600>
- **Oklahoma Legislature**, *SB 2000 bill history* (Bills & legislative documents). Sources. Link: ok. <https://www.oklegislature.gov/BillInfo.aspx?Bill=SB2000&Session=2600>
- **Oklahoma Legislature**, *SJR 39 (2026), enrolled* (Bills & legislative documents). Sources. Link: ok. <https://www.oklegislature.gov/cf_pdf/2025-26%20ENR/sres/SJR39%20ENR.PDF>
- **Oklahoma Legislature**, *SJR 39 bill history* (Bills & legislative documents). Sources. Link: ok. <https://www.oklegislature.gov/BillInfo.aspx?Bill=SJR39&Session=2600>

**Constitution & statutes**

- **Oklahoma Legislature**, *Oklahoma Constitution, article X* (Constitution & statutes). Sources. Link: ok. <https://www.oklegislature.gov/OKStatutes/CompleteTitles/oc10.rtf>
- **Oklahoma Legislature**, *Oklahoma Statutes, Title 26 (elections)* (Constitution & statutes). Sources. Link: ok. <https://www.oklegislature.gov/OK_Statutes/CompleteTitles/os26.rtf>
- **Oklahoma Legislature**, *Oklahoma Statutes, Title 31 (homestead)* (Constitution & statutes). Sources. Link: ok. <https://www.oklegislature.gov/OK_Statutes/CompleteTitles/os31.rtf>
- **Oklahoma Legislature**, *Oklahoma Statutes, Title 62 (public finance)* (Constitution & statutes). Sources. Link: ok. <https://www.oklegislature.gov/OK_Statutes/CompleteTitles/os62.rtf>
- **Oklahoma Legislature**, *Oklahoma Statutes, Title 68 (revenue and taxation)* (Constitution & statutes). Sources. Link: ok. <https://www.oklegislature.gov/OK_Statutes/CompleteTitles/os68.rtf>
- **Oklahoma Legislature**, *Oklahoma Statutes, Title 70 (schools)* (Constitution & statutes). Sources. Link: ok. <https://www.oklegislature.gov/OK_Statutes/CompleteTitles/os70.rtf>
- **Oklahoma State School Boards Association**, *OSSBA School Law Book 2023 (art. X §9 annotation on voter qualification)* (Constitution & statutes). Sources. Link: ok. <https://www.ossba.org/wp-content/uploads/2023/11/OSSBA-School-Law-Book-2023.pdf>

**Federal government & data**

- **U.S. Census Bureau**, *Census Bureau, State and Local Government Finances, FY2022 (Table 1)* (Federal government & data). Sources. Also cited by AL, AR, IA, KS, KY, LA, MA, MD, ME, MI, MN, MO, MS, MT, NC, ND, NE, NH, NJ, NM, NV, NY, OH, OR, PA, RI, SC, SD, TN, TX, UT, VA, VT, WA, WI, WV, WY. Link: ok. <https://www2.census.gov/programs-surveys/gov-finances/tables/2022/22slsstab1.xlsx>

**Free-market analysis**

- **Oklahoma Council of Public Affairs**, *How Oklahoma can deliver property-tax relief the smart way* (Free-market analysis; November 11, 2025). What taxpayer groups say, Sources. Link: blocked to scripts (403). <https://ocpathink.org/post/analysis/how-oklahoma-can-deliver-property-tax-relief-the-smart-way>
- **Oklahoma Council of Public Affairs**, *Lawmakers differ on reining in inflated tax bills* (Free-market analysis; June 8, 2022). What taxpayer groups say. Link: blocked to scripts (403). <https://ocpathink.org/post/independent-journalism/lawmakers-differ-on-reining-in-inflated-tax-bills>
- **Oklahoma Council of Public Affairs**, *Oklahoma schools with sky-high per-student funding are sitting on millions in reserves—and aren't necessarily producing the highest academic results* (Free-market analysis; September 15, 2026). What taxpayer groups say. Link: blocked to scripts (403). <https://ocpathink.org/post/independent-journalism/oklahoma-schools-with-sky-high-per-student-funding-are-sitting-on-millions-in-reserves-and-arent-necessarily-producing-the-highest-academic-results>
- **Oklahoma Council of Public Affairs (State Policy Network affiliate)**, *Judges and property taxes: What Oklahoma voters should know about SQ 845 and SQ 847* (Free-market analysis; September 15, 2026). What taxpayer groups say. Link: blocked to scripts (403). <https://ocpathink.org/post/analysis/judges-and-property-taxes-what-oklahoma-voters-should-know-about-sq-845-and-sq-847>
- **Oklahoma Senate Republicans**, *Standridge Champions Bills to Lower Property Taxes* (Free-market analysis; Jan. 27, 2026). What taxpayer groups say, Sources. Link: ok. <https://www.oksenate.gov/press-releases/standridge-champions-bills-lower-property-taxes>

**News**

- **High Plains Public Radio**, *Oklahoma Supreme Court declares property tax state question unconstitutional* (News). Sources. Link: ok. <https://www.hppr.org/hppr-news/2026-10-08/oklahoma-supreme-court-declares-property-tax-state-question-unconstitutional>
- **KJRH 2 News (Tulsa)**, *PASSED: Voters approve TPS $609M bond package* (News). Sources. Link: ok. <https://www.kjrh.com/news/local-news/passed-voters-approve-tps-609m-bond-package>
- **NonDoc (Oklahoma)**, *NonDoc: SQ 833 rejected (Nov. 5, 2024)* (News). Sources. Link: ok. <https://nondoc.com/2024/11/05/state-questions-sq-833s-public-infrastructure-districts-rejected-while-sq-834-passes/>
- **Oklahoma Voice**, *Oklahoma Voice: Measure heading to August ballot could cost counties, schools millions (Apr. 13, 2026)* (News). Sources. Link: ok. <https://oklahomavoice.com/2026/04/13/measure-heading-to-august-ballot-could-cost-counties-oklahoma-schools-millions/>
- **States Newsroom (News From The States)**, *States Newsroom: Oklahoma high court hears challenge to property tax initiative petition* (News). Sources. Link: blocked to scripts (403). <https://www.newsfromthestates.com/article/oklahoma-high-court-hears-challenge-property-tax-initiative-petition>
- **Tulsa Flyer**, *Oklahoma voters say no to State Question 844* (News). Sources. Link: ok. <https://tulsaflyer.org/2026/08/25/schools-families/post/oklahoma-voters-say-no-to-sq-844/>
- **Watonga Republican**, *Property Tax Relief the Smart Way* (News). Sources. Link: ok. <https://www.thewatongarepublican.com/node/10012>

**Research & associations**

- **Lincoln Institute of Land Policy**, *Lincoln Institute, truth in taxation summary tables (2024)* (Research & associations). Sources. Also cited by DE, GA, IA, IL, KY, MD, MI, MN, MO, NC, ND, NE, NM, NV, NY, OH, OR, PA, RI, TN, TX, UT, VA, VT, WV. Link: ok. <https://www.lincolninst.edu/app/uploads/2024/10/truth_in_taxation_2024.xlsx>
- **Lincoln Institute of Land Policy**, *Significant Features of the Property Tax®* (Research & associations). Sources. Link: ok. <https://www.lincolninst.edu/data/significant-features-property-tax/access-database/>
- **Oklahoma Policy Institute**, *2026 FACT SHEET SQ 844: AMENDING CERTAIN TAX REVENUE* (Research & associations). Sources. Link: ok. <https://okpolicy.org/wp-content/uploads/UPDATED-2026-SQ-844-Factsheet.pdf>
- **Oklahoma Policy Institute**, *State Question 847 – Changing assessment caps for property tax* (Research & associations). Sources. Link: ok. <https://okpolicy.org/state-question-847-changing-assessment-caps-for-property-tax/>
- **Oklahoma Policy Institute**, *What’s on the ballot for the November 3, 2026 elections in Oklahoma?* (Research & associations). Sources. Link: ok. <https://okpolicy.org/november2026elections/>

**State government**

- **Oklahoma Office of the Governor**, *Governor Stitt signs SB 227 (Apr. 13, 2026)* (State government). Sources. Link: ok. <https://oklahoma.gov/governor/newsroom/newsroom/2026/governor-stitt-signs-2-bills-into-law1.html>
- **Oklahoma Secretary of State**, *Secretary of State: state question docket* (State government). Sources. Link: ok. <https://www.sos.ok.gov/gov/questions.aspx>
- **Oklahoma State Election Board**, *Oklahoma State Election Board: Nov. 3, 2026 general election results* (State government). Sources. Link: ok. <https://oklahoma.gov/elections/elections-results/election-results/2026-election-results/november-general-election.html>

### Oregon (`/state/or/`): 44 sources

**Ballot information**

- **Ballotpedia (Lucy Burns Institute)**, *Oregon 2026 ballot measures* (Ballot information). Sources. Link: ok. <https://ballotpedia.org/Oregon_2026_ballot_measures>

**Bills & legislative documents**

- **Oregon State Legislature**, *HB 2321 (2025) staff measure summary* (Bills & legislative documents). Sources. Link: ok. <https://apps.oregonlegislature.gov/liz/2025R1/Downloads/MeasureAnalysisDocument/92874>
- **Oregon State Legislature**, *Joint Ways and Means: State School Fund budget document (2025)* (Bills & legislative documents). Sources. Link: ok. <https://apps.oregonlegislature.gov/liz/2025R1/Downloads/CommitteeMeetingDocument/307212>
- **Oregon State Legislature**, *SJR 3 (2025), text* (Bills & legislative documents). Sources. Link: ok. <https://apps.oregonlegislature.gov/liz/2025R1/Downloads/MeasureDocument/SJR3>
- **Oregon State Legislature (OLIS)**, *HB 2321 (2025) bill history* (Bills & legislative documents). Sources. Link: ok. <https://olis.oregonlegislature.gov/liz/2025R1/Measures/Overview/HB2321>
- **Oregon State Legislature (OLIS)**, *SB 5516 (2025) bill history* (Bills & legislative documents). Sources. Link: ok. <https://olis.oregonlegislature.gov/liz/2025R1/Measures/Overview/SB5516>
- **Oregon State Legislature (OLIS)**, *SJR 3 (2025) bill history* (Bills & legislative documents). Sources. Link: ok. <https://olis.oregonlegislature.gov/liz/2025R1/Measures/Overview/SJR3>

**Constitution & statutes**

- **Oregon State Legislature**, *Oregon Constitution* (Constitution & statutes). Sources. Link: ok. <https://www.oregonlegislature.gov/bills_laws/Pages/OrConst.aspx>
- **Oregon State Legislature**, *ORS chapter 203 (counties)* (Constitution & statutes). Sources. Link: ok. <https://www.oregonlegislature.gov/bills_laws/ors/ors203.html>
- **Oregon State Legislature**, *ORS chapter 221 (cities)* (Constitution & statutes). Sources. Link: ok. <https://www.oregonlegislature.gov/bills_laws/ors/ors221.html>
- **Oregon State Legislature**, *ORS chapter 255 (special district elections)* (Constitution & statutes). Sources. Link: ok. <https://www.oregonlegislature.gov/bills_laws/ors/ors255.html>
- **Oregon State Legislature**, *ORS chapter 280 (local option taxes)* (Constitution & statutes). Sources. Link: ok. <https://www.oregonlegislature.gov/bills_laws/ors/ors280.html>
- **Oregon State Legislature**, *ORS chapter 294 (Local Budget Law)* (Constitution & statutes). Sources. Link: ok. <https://www.oregonlegislature.gov/bills_laws/ors/ors294.html>
- **Oregon State Legislature**, *ORS chapter 307 (exemptions)* (Constitution & statutes). Sources. Link: ok. <https://www.oregonlegislature.gov/bills_laws/ors/ors307.html>
- **Oregon State Legislature**, *ORS chapter 308 (assessment)* (Constitution & statutes). Sources. Link: ok. <https://www.oregonlegislature.gov/bills_laws/ors/ors308.html>
- **Oregon State Legislature**, *ORS chapter 310 (tax levies, Measure 5 and 50)* (Constitution & statutes). Sources. Link: ok. <https://www.oregonlegislature.gov/bills_laws/ors/ors310.html>
- **Oregon State Legislature**, *ORS chapter 311 (collection; senior deferral)* (Constitution & statutes). Sources. Link: ok. <https://www.oregonlegislature.gov/bills_laws/ors/ors311.html>
- **Oregon State Legislature**, *ORS chapter 327 (State School Fund)* (Constitution & statutes). Sources. Link: ok. <https://www.oregonlegislature.gov/bills_laws/ors/ors327.html>
- **Oregon State Legislature**, *ORS chapter 457 (urban renewal)* (Constitution & statutes). Sources. Link: ok. <https://www.oregonlegislature.gov/bills_laws/ors/ors457.html>

**Federal government & data**

- **U.S. Census Bureau**, *Census Bureau, State and Local Government Finances, FY2022 (Table 1)* (Federal government & data). Sources. Also cited by AL, AR, IA, KS, KY, LA, MA, MD, ME, MI, MN, MO, MS, MT, NC, ND, NE, NH, NJ, NM, NV, NY, OH, OK, PA, RI, SC, SD, TN, TX, UT, VA, VT, WA, WI, WV, WY. Link: ok. <https://www2.census.gov/programs-surveys/gov-finances/tables/2022/22slsstab1.xlsx>

**Free-market analysis**

- **Cascade Policy Institute**, *HB 2089 Brings Oregon into Compliance with the Supreme Court's Tyler Ruling on Property Rights and Home Equity* (Free-market analysis; July 9, 2025). What taxpayer groups say. Link: ok. <https://cascadepolicy.org/tax-and-budget/hb-2089-brings-oregon-into-compliance-with-the-supreme-courts-tyler-ruling-on-property-rights-and-home-equity/>
- **Cascade Policy Institute**, *No on Measure 26-225: Metro's Parks and Nature Program Needs a Reset* (Free-market analysis; October 25, 2022). What taxpayer groups say. Link: ok. <https://cascadepolicy.org/tax-and-budget/no-on-measure-26-225-metros-parks-and-nature-program-needs-a-reset/>
- **Cascade Policy Institute**, *PPS Bond Request Is Too Big and Too Vague* (Free-market analysis; January 7, 2025). What taxpayer groups say. Link: ok. <https://cascadepolicy.org/tax-and-budget/pps-bond-request-is-too-big-and-too-vague/>
- **Cascade Policy Institute**, *Taxpayers Have Been Generous to Portland Schools* (Free-market analysis; November 16, 2023). What taxpayer groups say. Link: ok. <https://cascadepolicy.org/tax-and-budget/taxpayers-have-been-generous-to-portland-schools/>
- **Cascade Policy Institute**, *Testimony before the Multnomah County Tax Supervising and Conservation Commission regarding the PPS general obligation bond budget* (Free-market analysis; May 5, 2025). What taxpayer groups say, Sources. Link: ok. <https://cascadepolicy.org/tax-and-budget/testimony-before-the-multnomah-county-tax-supervising-and-conservation-commission-regarding-the-pps-general-obligation-bond-budget/>
- **Cascade Policy Institute**, *We Can't Afford Metro's Affordable Housing* (Free-market analysis; June 24, 2026). What taxpayer groups say, Sources. Link: ok. <https://cascadepolicy.org/tax-and-budget/we-cant-afford-metros-affordable-housing/>
- **Taxpayers Association of Oregon**, *No on SB 712* (Free-market analysis; March 26, 2025). What taxpayer groups say. Link: ok. <https://apps.oregonlegislature.gov/liz/2025R1/Downloads/PublicTestimonyDocument/169367>

**Free-market groups & GOP caucuses**

- **Common Sense Institute**, *Common Sense Institute Oregon: research index* (Free-market groups & GOP caucuses). Sources. Link: ok. <https://commonsenseinstituteus.org/oregon/research/?topic=taxes-and-fees>

**Local government**

- **City of Portland, Oregon**, *City of Portland, Metro and Multnomah County remind residents: File and pay your taxes by April 15* (Local government). Sources. Link: ok. <https://www.portland.gov/revenue/news/2026/3/15/city-portland-metro-and-multnomah-county-remind-residents-file-and-pay-your>
- **City of Portland, Oregon**, *Portland City Auditor: Nov. 4, 2025 special election results* (Local government). Sources. Link: ok. <https://www.portland.gov/auditor/elections/2025-november-special-election-results>
- **City of Portland, Oregon**, *Portland Revenue Division: SHS and PFA personal income tax thresholds* (Local government). Sources. Link: ok. <https://www.portland.gov/revenue/personal-tax>
- **Clackamas County, Oregon**, *A Voter’s Guide to the November 3, 2026 General Election* (Local government). Sources. Link: ok. <https://www.clackamas.us/elections/a-voters-guide-to-the-november-3-2026-general-election>
- **Metro (Portland regional government)**, *Metro affordable housing bond 2025 annual report* (Local government). Sources. Link: not found (404). <https://www.oregonmetro.gov/sites/default/files/2026-06/metro_affordable_housing_bond_2025_annual_report_05.01.2026.pdf>

**News**

- **KOIN 6 (Portland)**, *Metro OKs $250M homeless tax measure for ballot* (News). Sources. Link: ok. <https://digital-release.koin.com/news/civic-affairs/metro-oks-250m-homeless-tax-measure-for-ballot/amp/>
- **Oregon Public Broadcasting**, *Late to the party? Here’s what you need to know about Portland Public Schools’ 2025 bond* (News). Sources. Link: ok. <https://www.opb.org/article/2025/05/11/oregon-education-portland-public-schools-2025-bond-budget-building-improvements/>
- **Oregon Public Broadcasting**, *Portland’s parks levy passage favored in early returns on election night* (News). Sources. Link: ok. <https://www.opb.org/article/2025/11/04/portland-parks-levy-ballot-measure-renew-appears-approved/>
- **Portland Tribune**, *Portland Public Schools extends its lead in passage of bond measure* (News). Sources. Link: ok. <https://portlandtribune.com/?p=2506>

**Research & associations**

- **Lincoln Institute of Land Policy**, *Lincoln Institute, truth in taxation summary tables (2024)* (Research & associations). Sources. Also cited by DE, GA, IA, IL, KY, MD, MI, MN, MO, NC, ND, NE, NM, NV, NY, OH, OK, PA, RI, TN, TX, UT, VA, VT, WV. Link: ok. <https://www.lincolninst.edu/app/uploads/2024/10/truth_in_taxation_2024.xlsx>
- **Oregon Realtors**, *Oregon Realtors: 2026 legislative report* (Research & associations). Sources. Link: ok. <https://oregonrealtors.org/wp-content/uploads/2026-Legislative-Report-3.16.2026-FINAL.pdf>
- **Tonkon Torp (law firm)**, *Oregon’s Property Tax Compression Problem Is Back in Spotlight* (Research & associations). Sources. Link: ok. <https://tonkon.com/ear-to-the-ground-blog/oregons-property-tax-compression-problem-is-back-in-spotlight/>

**State government**

- **Oregon Business Oregon**, *Business Oregon: enterprise zone temporary rule (2026)* (State government). Sources. Link: ok. <https://www.oregon.gov/biz/Publications/StatutesAndRules/TemporaryRules/123_EZ_Temp2026.pdf>
- **Oregon Department of Revenue**, *FY 2025-26 Oregon Property Tax Statistics Report* (State government). Sources. Link: ok. <https://www.oregon.gov/dor/programs/gov-research/Documents/FY%202025-26%20Oregon%20Property%20Tax%20Statistics%20Report-UA.pdf>
- **Oregon Department of Revenue**, *Oregon DOR: Active Duty Military Service Member's Exemption Claim (150-303-084)* (State government). Sources. Link: ok. <https://www.oregon.gov/dor/forms/FormsPubs/active-military-exemption_303-084.pdf>
- **Oregon Department of Revenue**, *Oregon Property Tax Deferral for Disabled and Senior Homeowners Program* (State government). Sources. Link: ok. <https://www.oregon.gov/dor/programs/property/Pages/deferral.aspx>

### Pennsylvania (`/state/pa/`): 51 sources

**Bills & legislative documents**

- **Pennsylvania General Assembly**, *HB 1649 (2025-26) bill history* (Bills & legislative documents). Sources. Link: ok. <https://www.palegis.us/legislation/bills/2025/hb1649>
- **Pennsylvania General Assembly**, *HB 310 (2025-26) bill history* (Bills & legislative documents). Sources. Link: ok. <https://www.palegis.us/legislation/bills/2025/hb310>
- **Pennsylvania General Assembly**, *SB 962 (2025-26) bill history* (Bills & legislative documents). Sources. Link: ok. <https://www.palegis.us/legislation/bills/2025/sb962>
- **Pennsylvania Independent Fiscal Office**, *IFO: Recent County Reassessment Outcomes (Sept. 2026)* (Bills & legislative documents). Sources. Link: no response. <https://www.ifo.state.pa.us/releases/963/Recent-County-Reassessment-Outcomes/>
- **Pennsylvania Independent Fiscal Office**, *IFO: School District Property Tax Update* (Bills & legislative documents). Sources. Link: no response. <https://www.ifo.state.pa.us/releases/935/School-District-Property-Tax-Update/>
- **Pennsylvania Local Government Commission**, *Local Government Commission* (Bills & legislative documents). Sources. Link: ok. <https://www.lgc.state.pa.us/incorpCountyCode.cfm>

**Constitution & statutes**

- **FindLaw (Thomson Reuters)**, *16 P.S. §4980.2 (second class county reassessment limit)* (Constitution & statutes). Sources. Link: blocked to scripts (403). <https://codes.findlaw.com/pa/title-16-ps-counties/pa-st-sect-16-4980-2/>
- **Pennsylvania General Assembly**, *53 Pa.C.S. §2962 (home rule limitations)* (Constitution & statutes). Sources. Link: ok. <https://www.palegis.us/statutes/consolidated/view-statute?txtType=PDF&ttl=53&div=0&chapter=29&section=62&subsctn=0>
- **Pennsylvania General Assembly**, *53 Pa.C.S. §8586 (homestead exclusion limits)* (Constitution & statutes). Sources. Link: ok. <https://www.palegis.us/statutes/consolidated/view-statute?txtType=PDF&ttl=53&div=0&chapter=85&section=86&subsctn=0>
- **Pennsylvania General Assembly**, *53 Pa.C.S. §8801 (scope of Consolidated County Assessment Law)* (Constitution & statutes). Sources. Link: ok. <https://www.palegis.us/statutes/consolidated/view-statute?txtType=PDF&ttl=53&div=0&chapter=88&section=1&subsctn=0>
- **Pennsylvania General Assembly**, *53 Pa.C.S. §8823 (reassessment rollback)* (Constitution & statutes). Sources. Link: ok. <https://www.palegis.us/statutes/consolidated/view-statute?txtType=PDF&ttl=53&div=0&chapter=88&section=23&subsctn=0>
- **Pennsylvania General Assembly**, *8 Pa.C.S. §1302 (borough taxes)* (Constitution & statutes). Sources. Link: ok. <https://www.palegis.us/statutes/consolidated/view-statute?txtType=PDF&ttl=8&div=0&chapter=13&section=2&subsctn=0>
- **Pennsylvania General Assembly**, *Act 14 of 2024 (County Code, Title 16)* (Constitution & statutes). Sources. Link: ok. <https://www.palegis.us/statutes/unconsolidated/law-information/view-statute?txtType=PDF&SessYr=2024&SessInd=0&ActNum=0014>
- **Pennsylvania General Assembly**, *Act 20 of 2026* (Constitution & statutes). Sources. Link: ok. <https://www.palegis.us/statutes/unconsolidated/law-information?ActNum=20&SessInd=0&SessYr=2026>
- **Pennsylvania General Assembly**, *Act 67 of 2015 (Third Class City Code)* (Constitution & statutes). Sources. Link: ok. <https://www.palegis.us/statutes/unconsolidated/law-information/view-statute?txtType=PDF&SessYr=2015&SessInd=0&ActNum=0067>
- **Pennsylvania General Assembly**, *Act 7 of 2026 (First Class Township Code, Title 73)* (Constitution & statutes). Sources. Link: no response. <https://www.palegis.us/statutes/unconsolidated/law-information/view-statute?txtType=PDF&SessYr=2026&SessInd=0&ActNum=0007>
- **Pennsylvania General Assembly**, *Local Tax Enabling Act (Act 511 of 1965)* (Constitution & statutes). Sources. Link: ok. <https://www.palegis.us/statutes/unconsolidated/law-information/view-statute?txtType=PDF&SessYr=1965&SessInd=0&ActNum=0511>
- **Pennsylvania General Assembly**, *Pennsylvania Constitution, art. VIII §2* (Constitution & statutes). Sources. Link: ok. <https://www.palegis.us/statutes/consolidated/view-statute?txtType=PDF&ttl=00&div=0&chapter=8&section=2&subsctn=0>
- **Pennsylvania General Assembly**, *Public School Code (Act 14 of 1949)* (Constitution & statutes). Sources. Link: ok. <https://www.palegis.us/statutes/unconsolidated/law-information/view-statute?txtType=PDF&SessYr=1949&SessInd=0&ActNum=0014>
- **Pennsylvania General Assembly**, *Second Class Township Code (Act 69 of 1933)* (Constitution & statutes). Sources. Link: ok. <https://www.palegis.us/statutes/unconsolidated/law-information/view-statute?txtType=PDF&SessYr=1933&SessInd=0&ActNum=0069>
- **Pennsylvania General Assembly**, *Tax Reform Code of 1971 (PURTA, Article XI-A)* (Constitution & statutes). Sources. Link: ok. <https://www.palegis.us/statutes/unconsolidated/law-information/view-statute?txtType=PDF&SessYr=1971&SessInd=0&ActNum=0002>
- **Pennsylvania General Assembly**, *Taxpayer Relief Act (Act 1 of 2006, Special Session 1)* (Constitution & statutes). Sources. Link: ok. <https://www.palegis.us/statutes/unconsolidated/law-information/view-statute?txtType=PDF&SessYr=2006&SessInd=1&ActNum=0001>

**Federal government & data**

- **U.S. Census Bureau**, *Census Bureau, State and Local Government Finances, FY2022 (Table 1)* (Federal government & data). Sources. Also cited by AL, AR, IA, KS, KY, LA, MA, MD, ME, MI, MN, MO, MS, MT, NC, ND, NE, NH, NJ, NM, NV, NY, OH, OK, OR, RI, SC, SD, TN, TX, UT, VA, VT, WA, WI, WV, WY. Link: ok. <https://www2.census.gov/programs-surveys/gov-finances/tables/2022/22slsstab1.xlsx>

**Free-market analysis**

- **Pennsylvania House Republicans**, *Independent Fiscal Office Report Confirms Keefer's Senate Bill 962 & Fink's House Bill 1649 Boost Business Investment and Deliver Immediate Relief to Families* (Free-market analysis; March 11, 2026). What taxpayer groups say. Link: ok. <https://repwendyfink.com/News/37669/Latest-News/Independent-Fiscal-Office-Report-Confirms-Keefer-s-Senate-Bill-962---Fink-s-House-Bill-1649-Boost-Business-Investment-and-Deliver-Immediate-Relief-to-Families>
- **Pennsylvania House Republicans**, *Property Taxes – time to eliminate* (Free-market analysis; August 30, 2021). What taxpayer groups say. Link: ok. <https://www.pagoppolicy.com/Display/SiteFiles/428/Documents/2021/PropertyTaxReform083021/RepRyan.pdf>
- **Pennsylvania House Republicans**, *Turning the key to property tax elimination* (Free-market analysis; Broad + Liberty op-ed, Sept. 15, 2025). What taxpayer groups say. Link: ok. <https://broadandliberty.com/2025/09/15/turning-the-key-to-property-tax-elimination/>

**Local government**

- **City of Philadelphia**, *City of Philadelphia to Mail 2027 Property Assessments and Launch Expanded Outreach to Connect Homeowners to Tax Relief* (Local government). Sources. Link: ok. <https://www.phila.gov/2026-06-30-city-of-philadelphia-to-mail-2027-property-assessments-and-launch-expanded-outreach-to-connect-homeowners-to-tax-relief/>
- **City of Philadelphia**, *Get the Homestead Exemption* (Local government). Sources. Link: ok. <https://www.phila.gov/services/property-lots-housing/property-taxes/get-real-estate-tax-relief/get-the-homestead-exemption/>
- **City of Philadelphia**, *Wage Tax (employers)* (Local government). Sources. Link: ok. <https://www.phila.gov/services/payments-assistance-taxes/business-taxes/wage-tax-employers/>
- **Delaware County, Pennsylvania**, *Delaware County: Nov. 3, 2026 general election notice* (Local government). Sources. Link: ok. <https://www.delcopa.gov/sites/default/files/2026-08/GE2026-UMOVA-Notice_8-8-2026.pdf>
- **Delaware County, Pennsylvania**, *Delaware County: open space bond referendum approved* (Local government). Sources. Link: ok. <https://delcopa.gov/news/2026/delaware-county-open-space-bond-referendum-approved-by-voters>
- **Philadelphia City Commissioners**, *Philadelphia: Nov. 3, 2026 general election notice* (Local government). Sources. Link: ok. <https://vote.phila.gov/media/UMOVA_NOTICE_2026_GENERAL_ELECTION.pdf>

**News**

- **Hoodline**, *Pennsylvania Pushes To Eliminate School Property Taxes* (News). Sources. Link: ok. <https://hoodline.com/2026/07/pa-tax-earthquake-keefer-plan-targets-school-property-bills/>
- **Lewistown Sentinel (Pennsylvania)**, *Property Tax/Rent Rebate program tops $1.1 billion* (News). Sources. Link: ok. <https://www.lewistownsentinel.com/news/local-news/2026/08/property-tax-rent-rebate-program-tops-1-1-billion/>
- **WESA (Pittsburgh)**, *Allegheny County Council passes 2025 budget with ‘compromise’ 36% tax increase* (News). Sources. Link: ok. <https://www.wesanews.org/politics-government/2024-12-03/innamorato-and-county-council-announce-budget-compromise-for-allegheny-county>

**Research & associations**

- **Lincoln Institute of Land Policy**, *Lincoln Institute, truth in taxation summary tables (2024)* (Research & associations). Sources. Also cited by DE, GA, IA, IL, KY, MD, MI, MN, MO, NC, ND, NE, NM, NV, NY, OH, OK, OR, RI, TN, TX, UT, VA, VT, WV. Link: ok. <https://www.lincolninst.edu/app/uploads/2024/10/truth_in_taxation_2024.xlsx>

**State government**

- **Pennsylvania Department of Education**, *2026-27 Report on Referendum Exceptions* (State government). Sources. Link: ok. <https://www.pa.gov/content/dam/copapwp-pagov/en/education/documents/schools/property-tax-relief/referendumexceptions/2026-27%20report%20on%20referendum%20exceptions.pdf>
- **Pennsylvania Department of Education**, *2027 & 2028 Act 1 Timeline for CY School Districts* (State government). Sources. Link: ok. <https://www.pa.gov/content/dam/copapwp-pagov/en/education/documents/schools/property-tax-relief/ssact1%20timeline%202027-28%20calendar.pdf>
- **Pennsylvania Department of Education**, *Act 1 Index* (State government). Sources. Link: ok. <https://www.pa.gov/agencies/education/programs-and-services/schools/grants-and-funding/property-tax-relief/act-1-index>
- **Pennsylvania Department of Education**, *Base Index History (updated for 2027-28)* (State government). Sources. Link: ok. <https://www.pa.gov/content/dam/copapwp-pagov/en/education/documents/schools/property-tax-relief/act1index/ssact1%20baseindexhistory%202027-28.pdf>
- **Pennsylvania Department of Education**, *PDE: Act 1 adjusted index by district, 2027-28* (State government). Sources. Link: ok. <https://www.pa.gov/content/dam/copapwp-pagov/en/education/documents/schools/property-tax-relief/act1index/ssact1%20adjindex%202027-28.xlsx>
- **Pennsylvania Department of Education**, *PDE: property tax reduction allocations, 2026-27* (State government). Sources. Link: ok. <https://www.pa.gov/content/dam/copapwp-pagov/en/education/documents/schools/property-tax-relief/allocations/2026-27sptra.xlsx>
- **Pennsylvania Department of Education**, *Property Tax Reduction Allocations* (State government). Sources. Link: ok. <https://www.pa.gov/agencies/education/programs-and-services/schools/grants-and-funding/property-tax-relief/property-tax-reduction-allocations>
- **Pennsylvania Department of Education**, *Property Tax Relief* (State government). Sources. Link: ok. <https://www.pa.gov/agencies/education/programs-and-services/schools/grants-and-funding/property-tax-relief>
- **Pennsylvania Department of Education**, *Referendum Exceptions* (State government). Sources. Link: ok. <https://www.pa.gov/agencies/education/programs-and-services/schools/grants-and-funding/property-tax-relief/referendum-exceptions>
- **Pennsylvania Department of Education**, *SSAct1 Timeline 2026-27 Fiscal Nov 2026 Election* (State government). Sources. Link: ok. <https://www.pa.gov/content/dam/copapwp-pagov/en/education/documents/schools/property-tax-relief/ssact1%20timeline%202026-27%20fiscal%20nov2026%20election.pdf>
- **Pennsylvania Department of Revenue**, *Department of Revenue: Property Tax/Rent Rebate instructions (PA-1000 booklet)* (State government). Sources. Link: ok. <https://www.pa.gov/content/dam/copapwp-pagov/en/revenue/documents/formsandpublications/formsforindividuals/ptrr/documents/dfo-03.pdf>
- **Pennsylvania Department of Revenue**, *Shapiro Administration Announces $226 Million Headed to Nearly 376,000 Pennsylvanians through Expanded Property Tax/Rent Rebate Program; Deadline to Apply Extended to December 31* (State government). Sources. Link: ok. <https://www.pa.gov/agencies/revenue/newsroom/shapiro-administration-announces--226-million-headed-to-nearly-376,000-pennsylvanians-through-expanded-property-tax-rent-rebate-program--deadline-to-apply-extended-to-december-31>
- **Pennsylvania Independent Fiscal Office**, *IFO letter on SB 962/HB 1649 (Feb. 23, 2026)* (State government). Sources. Link: ok. <https://www.ifo.state.pa.us/getfile.cfm?file=Resources%2FDocuments%2FIFO_Response_Letter_February_23_2026.pdf&view=true>
- **Pennsylvania Office of the Governor**, *Shapiro Admin Expands Property Tax/Rent Rebates Aid to 376K Pennsylvanians* (State government). Sources. Link: ok. <https://www.pa.gov/governor/newsroom/2026-press-releases/shapiro-admin-expands-property-tax-rent-rebates-aid-to-376k-penn>
- **Pennsylvania Treasury**, *Treasurer Stacy Garrity: $224 Million in Property Tax/Rent Rebate Payments Sent to Pennsylvanians* (State government). Sources. Link: ok. <https://patreasury.gov/newsroom/archive/2026/07-01-PTRR.html>

### Rhode Island (`/state/ri/`): 30 sources

**Ballot information**

- **Ballotpedia News**, *Rhode Island voters will weigh in on five bond issues in Nov. 2026 included in the state's budget* (Ballot information). Sources. Link: ok. <https://news.ballotpedia.org/2026/06/16/rhode-island-voters-will-weigh-in-on-five-bond-issues-in-nov-2026-included-in-the-states-budget>

**Bills & legislative documents**

- **Rhode Island General Assembly**, *H 7047 (2026), text* (Bills & legislative documents). Sources. Link: no response. <https://webserver.rilegislature.gov/BillText26/HouseText26/H7047.htm>
- **Rhode Island General Assembly**, *H 7299 (2026), text* (Bills & legislative documents). Sources. Link: no response. <https://webserver.rilegislature.gov/BillText26/HouseText26/H7299.htm>
- **Rhode Island General Assembly**, *House Fiscal Advisory Staff: State Aid to Local Governments (2025)* (Bills & legislative documents). Sources. Link: ok. <https://rilegislature.gov/housefiscalreport/2020/Local%20Aid%202025%20Edition.pdf>

**Constitution & statutes**

- **Rhode Island General Assembly**, *R.I. Gen. Laws §44-33-9 (property tax relief credit)* (Constitution & statutes). Sources. Link: ok. <http://webserver.rilegislature.gov/Statutes/TITLE44/44-33/44-33-9.htm>
- **Rhode Island General Assembly**, *R.I. Gen. Laws §44-5-11.18 (Providence classification)* (Constitution & statutes). Sources. Link: ok. <https://webserver.rilegislature.gov/Statutes/TITLE44/44-5/44-5-11.18.htm>
- **Rhode Island General Assembly**, *R.I. Gen. Laws §44-5-2 (levy cap)* (Constitution & statutes). Sources. Link: ok. <http://webserver.rilegislature.gov/Statutes/TITLE44/44-5/44-5-2.htm>

**Federal government & data**

- **U.S. Census Bureau**, *Census Bureau, State and Local Government Finances, FY2022 (Table 1)* (Federal government & data). Sources. Also cited by AL, AR, IA, KS, KY, LA, MA, MD, ME, MI, MN, MO, MS, MT, NC, ND, NE, NH, NJ, NM, NV, NY, OH, OK, OR, PA, SC, SD, TN, TX, UT, VA, VT, WA, WI, WV, WY. Link: ok. <https://www2.census.gov/programs-surveys/gov-finances/tables/2022/22slsstab1.xlsx>

**Free-market analysis**

- **Rhode Island Center for Freedom and Prosperity**, *The Left's Assault on RI Families* (Free-market analysis; March 6, 2024). What taxpayer groups say, Sources. Link: ok. <https://rifreedom.org/2024/03/the-lefts-assault-on-ri-families/>
- **Rhode Island Center for Freedom and Prosperity (State Policy Network affiliate)**, *New Report Shows RI's Big Government Gamble has Failed Residents* (Free-market analysis; July 22, 2026). What taxpayer groups say, Sources. Link: ok. <https://rifreedom.org/2026/07/big-government-report/>
- **Rhode Island House Republicans**, *2026 Rhode Island Republican State of the State Rebuttal* (Free-market analysis; January 13, 2026). What taxpayer groups say. Link: blocked to scripts (403). <https://www.rihousegop.org/news-media/2026-rhode-island-republican-state-of-the-state-rebuttal>
- **Rhode Island Public Expenditure Council (RIPEC)**, *Rhode Island Property Taxes in FY 2026: Higher Increases and Growing Tax Shifts* (Free-market analysis; June 15, 2026). What taxpayer groups say. Link: ok. <https://ripec.org/property-taxes-2026/>
- **Tax Foundation**, *2026 Rhode Island Tax Rates & Rankings* (Free-market analysis; 2026). What taxpayer groups say, Sources. Link: ok. <https://taxfoundation.org/location/rhode-island/>
- **The Ocean State Current**, *Dave Talan & Angel Connell: No To Providence's Big Tax Hike* (Free-market analysis; April 18, 2025). What taxpayer groups say. Link: ok. <https://oceanstatecurrent.com/dave-talan-angel-connell-no-to-providences-big-tax-hike/>
- **The Ocean State Current (news bureau of the Rhode Island Center for Freedom and Prosperity)**, *Rhode Island's Property Tax Bite: Painful, But Not the Region's Worst* (Free-market analysis; March 23, 2026). What taxpayer groups say. Link: ok. <https://oceanstatecurrent.com/rhode-islands-property-tax-bite-painful-but-not-the-regions-worst/>

**Local government**

- **City of Providence**, *Providence FY2027 adopted ordinance book* (Local government). Sources. Link: ok. <https://www.providenceri.gov/wp-content/uploads/2026/06/FY27-Adopted-Ordinance-Book-Web.pdf>
- **City of Providence**, *Providence: Brown University Health PILOT agreement* (Local government). Sources. Link: ok. <https://www.providenceri.gov/mayor-smiley-signs-pilot-agreement-with-brown-university-health/>

**News**

- **Bloomberg Law**, *‘Taylor Swift Tax’ Draws Suit From Rhode Island Homeowners (1)* (News). Sources. Link: ok. <https://news.bloomberglaw.com/daily-tax-report/taylor-swift-tax-draws-first-suit-from-rhode-island-homeowners>
- **Boston Globe**, *Mayor Smiley unveils proposed FY2027 Providence budget with lowest spending growth in at least five years* (News). Sources. Link: ok. <https://www.bostonglobe.com/2026/04/16/metro/providence-smiley-fy2027-budget/>
- **Brown Daily Herald**, *Five takeaways from Providence’s PILOT agreements with local colleges and universities* (News). Sources. Link: ok. <https://www.browndailyherald.com/article/2024/11/five-takeaways-from-providences-pilot-agreements-with-local-colleges-and-universities>
- **Brown Daily Herald**, *Lifespan, soon Brown University Health, agrees to $1.5m PILOT* (News). Sources. Link: ok. <https://www.browndailyherald.com/article/2024/10/lifespan-soon-brown-university-health-agrees-to-pay-15-million-to-city-in-lieu-of-taxes>
- **Providence Business News**, *Providence City Council leaders, Smiley agree to seek 5.85% tax levy hike* (News). Sources. Link: ok. <https://pbn.com/providence-city-council-leaders-smiley-agree-to-seek-5-85-tax-levy-hike/>
- **WPRI 12 (Providence)**, *‘Taylor Swift tax’ goes into effect in Rhode Island. Here’s how many could pay* (News). Sources. Link: ok. <https://www.wpri.com/target-12/taylor-swift-tax-goes-into-effect-in-rhode-island-heres-how-many-could-pay/amp/>

**Research & associations**

- **Lincoln Institute of Land Policy**, *Lincoln Institute, truth in taxation summary tables (2024)* (Research & associations). Sources. Also cited by DE, GA, IA, IL, KY, MD, MI, MN, MO, NC, ND, NE, NM, NV, NY, OH, OK, OR, PA, TN, TX, UT, VA, VT, WV. Link: ok. <https://www.lincolninst.edu/app/uploads/2024/10/truth_in_taxation_2024.xlsx>
- **Pierce Atwood (law firm)**, *New Rhode Island Tax on Non-Owner-Occupied Properties Assessed at $1 Million or More* (Research & associations). Sources. Link: ok. <https://www.pierceatwood.com/alerts/new-rhode-island-tax-non-owner-occupied-properties-assessed-1-million-or-more>

**State government**

- **Rhode Island Board of Elections**, *Rhode Island Board of Elections: 2026 statewide general election results* (State government). Sources. Link: ok. <https://electionresults.ri.gov/results/public/RhodeIsland/elections/2026StatewideGeneralElection?st=%24>
- **Rhode Island Department of State (regulations)**, *280-RICR-20-75-1 (Non-Owner-Occupied Property Tax rule)* (State government). Sources. Link: ok. <https://rules.sos.ri.gov/Regulations/Part/280-20-75-1>
- **Rhode Island Division of Municipal Finance**, *Division of Municipal Finance: Report on the Property Tax Cap (FY2026)* (State government). Sources. Link: ok. <https://municipalfinance.ri.gov/sites/g/files/xkgbur546/files/2025-11/Report%20on%20the%20Property%20Tax%20Cap%202026.pdf>
- **Rhode Island Division of Taxation**, *Division of Taxation: 2025 RI-1040H (property tax relief credit)* (State government). Sources. Link: ok. <https://tax.ri.gov/sites/g/files/xkgbur541/files/2026-01/2025%201040H_w.pdf>
- **Rhode Island Division of Taxation**, *Division of Taxation: Non-Owner-Occupied Property Tax guidance* (State government). Sources. Link: ok. <https://tax.ri.gov/tax-sections/sales-excise-taxes/non-owner-occupied-property-tax>

### South Carolina (`/state/sc/`): 25 sources

**Bills & legislative documents**

- **South Carolina Legislature**, *2025-2026 Bill 439: Manufacturing property tax exemption* (Bills & legislative documents). Sources. Link: ok. <https://www.scstatehouse.gov/sess126_2025-2026/bills/439.htm>
- **South Carolina Legislature**, *2025-2026 Bill 768: Homestead exemption* (Bills & legislative documents). Sources. Link: ok. <https://www.scstatehouse.gov/sess126_2025-2026/bills/768.htm>
- **South Carolina Legislature**, *2025-2026 Bill H.5126, Budget for FY 2026-2027 - Part IB - Ratified Version* (Bills & legislative documents). Sources. Link: ok. <https://www.scstatehouse.gov/sess126_2025-2026/appropriations2026/tap1b.htm>
- **South Carolina Legislature**, *RFA fiscal impact statement, S.768 (Feb. 19, 2026)* (Bills & legislative documents). Sources. Link: ok. <https://www.scstatehouse.gov/sess126_2025-2026/fiscalimpactstatements/S0768%202026-02-19%20amended.pdf>

**Constitution & statutes**

- **South Carolina Legislature**, *S.C. Code Title 12, Chapter 37 (property tax; exemptions; rollback)* (Constitution & statutes). Sources. Link: ok. <https://www.scstatehouse.gov/code/t12c037.php>
- **South Carolina Legislature**, *S.C. Code Title 6, Chapter 1 (millage cap; budget notice)* (Constitution & statutes). Sources. Link: ok. <https://www.scstatehouse.gov/code/t06c001.php>

**Federal government & data**

- **U.S. Census Bureau**, *Census Bureau, State and Local Government Finances, FY2022 (Table 1)* (Federal government & data). Sources. Also cited by AL, AR, IA, KS, KY, LA, MA, MD, ME, MI, MN, MO, MS, MT, NC, ND, NE, NH, NJ, NM, NV, NY, OH, OK, OR, PA, RI, SD, TN, TX, UT, VA, VT, WA, WI, WV, WY. Link: ok. <https://www2.census.gov/programs-surveys/gov-finances/tables/2022/22slsstab1.xlsx>

**Free-market analysis**

- **Palmetto Promise Institute**, *Achieving Prosperity, Stability, & Fairness – Essential South Carolina Tax Reforms* (Free-market analysis; Jan. 6, 2025). What taxpayer groups say. Link: ok. <https://palmettopromise.org/report-achieving-prosperity-stability-fairness-essential-south-carolina-tax-reforms/>
- **Palmetto Promise Institute**, *South Carolina's Hidden Tax: How Manufacturing Property Taxes Could Threaten Our State's Growth* (Free-market analysis; Oct. 22, 2025). What taxpayer groups say, Sources. Link: ok. <https://palmettopromise.org/south-carolinas-hidden-tax-how-manufacturing-property-taxes-could-threaten-our-states-growth/>
- **Palmetto Promise Institute**, *What Tax to Cut? Property or Income?* (Free-market analysis; April 30, 2024). What taxpayer groups say. Link: ok. <https://palmettopromise.org/what-tax-to-cut-property-or-income/>
- **Palmetto Promise Institute (State Policy Network affiliate)**, *Taxing Times for South Carolina Renters, Investors, Vacationers* (Free-market analysis; Dec. 4, 2025). What taxpayer groups say, Sources. Link: ok. <https://palmettopromise.org/taxing-times-for-south-carolina-renters-investors-vacationers/>
- **South Carolina Policy Council (State Policy Network affiliate)**, *S.C. Senate moves to expand property tax homestead exemption* (Free-market analysis; Feb. 19, 2026). What taxpayer groups say. Link: blocked to scripts (403). <https://www.scpolicycouncil.org/s_c_senate_moves_to_expand_property_tax_homestead_exemption>
- **Tax Foundation**, *2026 South Carolina Tax Rates & Rankings* (Free-market analysis; 2026). What taxpayer groups say. Link: ok. <https://taxfoundation.org/location/south-carolina/>

**Free-market groups & GOP caucuses**

- **Palmetto Promise Institute**, *The Legislative Session is (Mostly) Over. What Got Done?* (Free-market groups & GOP caucuses; May 22, 2026). What taxpayer groups say, Sources. Link: ok. <https://palmettopromise.org/the-legislative-session-is-mostly-over-what-got-done/>

**Local government**

- **Charleston County, South Carolina**, *Charleston County: Nov. 5, 2024 official election results* (Local government). Sources. Link: ok. <https://www.charlestoncounty.gov/departments/bevr/files/10110524-ElectionResults.pdf>
- **City of Columbia, South Carolina**, *Columbia FY2026-27 approved budget* (Local government). Sources. Link: blocked to scripts (403). <https://budget.columbiasc.gov/wp-content/uploads/2026/07/FY_26-27_Approved-Budget-Final.pdf>

**News**

- **Live 5 News WCSC (Charleston)**, *Charleston County voters defeat half-cent sales tax referendum* (News). Sources. Link: ok. <https://www.live5news.com/2024/11/06/charleston-county-voters-defeat-half-cent-sales-tax-referendum>
- **WIS (Columbia, S.C.)**, *Richland County leaders approve property tax increase. Here’s what you need to know* (News). Sources. Link: ok. <https://www.wistv.com/2025/05/23/richland-county-leaders-are-looking-increase-property-taxes-heres-what-you-need-know/>

**Other**

- **Municipal Association of South Carolina**, *Municipal Association of South Carolina: budget update (Aug. 14, 2026)* (Other). Sources. Link: ok. <https://www.masc.sc/node/8079>

**Research & associations**

- **Lincoln Institute of Land Policy**, *Lincoln Institute, assessment limits summary tables (2022)* (Research & associations). Sources. Also cited by CA, CT, FL, LA, MD, MI, NY. Link: ok. <https://www.lincolninst.edu/app/uploads/2024/12/assessment_limits_2022-3.xlsx>

**State government**

- **South Carolina Department of Revenue**, *SCDOR: 2026 legislative update (IL 26-23)* (State government). Sources. Link: ok. <https://www.dor.sc.gov/sites/dor/files/policies/IL26-23.pdf>
- **South Carolina Department of Revenue**, *SCDOR: property tax exemptions* (State government). Sources. Link: ok. <https://www.dor.sc.gov/property/property-tax-exemptions>
- **South Carolina Revenue and Fiscal Affairs Office**, *Property Tax Reimbursement Projections – South Carolina Revenue & Fiscal Affairs Office* (State government). Sources. Link: ok. <https://www.rfa.sc.gov/resources/local-government/property-tax-reports/property-tax-reimbursement-projections>
- **South Carolina Revenue and Fiscal Affairs Office**, *RFA: Homestead Exemption Fund (Tier III) revenues and expenditures* (State government). Sources. Link: ok. <https://rfa.sc.gov/media/11411>
- **South Carolina Revenue and Fiscal Affairs Office**, *RFA: Trust Fund for Tax Relief projections* (State government). Sources. Link: ok. <https://rfa.sc.gov/media/11413>

### South Dakota (`/state/sd/`): 29 sources

**Bills & legislative documents**

- **South Dakota Legislature**, *HB 1051 (2026), enrolled* (Bills & legislative documents). Sources. Link: ok. <https://mylrc.sdlegislature.gov/api/Documents/Bill/306737.pdf?Year=2026>
- **South Dakota Legislature**, *HB 1323 (2026) action log* (Bills & legislative documents). Sources. Link: ok. <https://sdlegislature.gov/api/Bills/ActionLog/26534>
- **South Dakota Legislature**, *HB1323 An Act to modify the requirements to refer an ordinance or resolution to the voters of a political subdivision. (Senate Engrossed)* (Bills & legislative documents). Sources. Link: ok. <https://mylrc.sdlegislature.gov/api/Documents/306606.html>
- **South Dakota Legislature**, *SB 21 (2026), session law* (Bills & legislative documents). Sources. Link: ok. <https://mylrc.sdlegislature.gov/api/Documents/SessionLaw/305067.pdf?Year=2026>
- **South Dakota Legislature**, *SB 216 (2025), enrolled* (Bills & legislative documents). Sources. Link: ok. <https://mylrc.sdlegislature.gov/api/Documents/284483.pdf>
- **South Dakota Legislature**, *SB 216 (2025), Senate amendment 216C* (Bills & legislative documents). Sources. Link: ok. <https://mylrc.sdlegislature.gov/api/Documents/282923.html>
- **South Dakota Legislature**, *SB 96 (2026), session law* (Bills & legislative documents). Sources. Link: ok. <https://mylrc.sdlegislature.gov/api/Documents/SessionLaw/306478.pdf?Year=2026>

**Federal government & data**

- **U.S. Census Bureau**, *Census Bureau, State and Local Government Finances, FY2022 (Table 1)* (Federal government & data). Sources. Also cited by AL, AR, IA, KS, KY, LA, MA, MD, ME, MI, MN, MO, MS, MT, NC, ND, NE, NH, NJ, NM, NV, NY, OH, OK, OR, PA, RI, SC, TN, TX, UT, VA, VT, WA, WI, WV, WY. Link: ok. <https://www2.census.gov/programs-surveys/gov-finances/tables/2022/22slsstab1.xlsx>

**Free-market analysis**

- **Americans for Prosperity-South Dakota**, *AFP-SD Issues Fresh Call for Tax Transparency Legislation on Filing Day* (Free-market analysis; April 15, 2026). What taxpayer groups say. Link: HTTP 301. <https://americansforprosperity.org/press-release/afp-sd-issues-fresh-call-for-tax-transparency-legislation-on-filing-day/>
- **Americans for Prosperity-South Dakota**, *AFP-South Dakota Criticizes House Defeat of Senate Bill 85* (Free-market analysis; Feb. 4, 2026). What taxpayer groups say, Sources. Link: ok. <https://americansforprosperity.org/press-release/afp-south-dakota-criticizes-house-defeat-of-senate-bill-85/>
- **Common Sense Institute**, *Iowa Leads the Nation in Property Tax Relief: Ranking State Reforms of the Past Decade* (Free-market analysis; August 6, 2026). What taxpayer groups say, Sources. Also cited by CO, GA, IA, IN, NE, NJ, OH, TX, WY. Link: ok. <https://commonsenseinstituteus.org/iowa/research/iowa-leads-the-nation-in-property-tax-relief-ranking-state-reforms-of-the-past-decade/>
- **South Dakota Legislature**, *Comprehensive Property Tax Task Force Announces Recommendations* (Free-market analysis; Oct. 24, 2025). What taxpayer groups say, Sources. Link: ok. <https://mylrc.sdlegislature.gov/api/Documents/PressRelease/287260.pdf>
- **Tax Foundation**, *2026 State Tax Competitiveness Index* (Free-market analysis; Oct. 30, 2025). What taxpayer groups say, Sources. Link: ok. <https://taxfoundation.org/location/south-dakota/>
- **Tax Foundation**, *Excise Taxes Cannot Replace Property Taxes* (Free-market analysis; Dec. 15, 2025). What taxpayer groups say, Sources. Link: ok. <https://taxfoundation.org/blog/excise-taxes-cannot-replace-property-taxes/>

**Free-market groups & GOP caucuses**

- **Americans for Prosperity**, *ICYMI: AFP-SD Continues Grassroots Engagement in Back-to-Back Property Tax Town Halls with Gov. Rhoden* (Free-market groups & GOP caucuses; Feb. 18, 2026). What taxpayer groups say, Sources. Link: ok. <https://americansforprosperity.org/press-release/icymi-afp-sd-continues-grassroots-engagement-in-back-to-back-property-tax-town-halls-with-gov-rhoden/>

**News**

- **Dakota News Now**, *Governor Rhoden, Americans For Prosperity host property tax town hall* (News). Sources. Link: ok. <https://www.dakotanewsnow.com/2026/02/14/governor-rhoden-americans-prosperity-host-property-tax-town-hall/>
- **Dakota News Now**, *Local group opposes Sioux Falls School District opt-out* (News). Sources. Link: ok. <https://www.dakotanewsnow.com/2025/07/05/local-group-opposes-sioux-falls-school-district-opt-out>
- **Dakota News Now**, *Rhoden signs property tax bill into law* (News). Sources. Link: ok. <https://www.dakotanewsnow.com/2025/03/13/rhoden-signs-property-tax-bill-into-law>
- **KOTA Territory News (Rapid City)**, *“These bills topped them all” Rhoden signs what he says is the largest property tax cut into law* (News). Sources. Link: ok. <https://www.kotatv.com/2026/03/13/these-bills-topped-them-all-rhoden-signs-what-he-says-is-largest-property-tax-cut-into-law>
- **Rapid City Post**, *Effort to require elections for excess school taxation falters in state House* (News). Sources. Link: ok. <https://rapidcitypost.com/effort-to-require-elections-for-excess-school-taxation-falters-in-state-house/>
- **Rapid City Post**, *Trading property tax for sales tax: Legislature moves forward with parts of homeowner relief package* (News). Sources. Link: ok. <https://rapidcitypost.com/?p=173628>
- **South Dakota Public Broadcasting**, *Governor signs property tax bills into law* (News). Sources. Link: ok. <https://www.sdpb.org/politics/2026-03-12/governor-signs-property-tax-bills-into-law>
- **South Dakota Public Broadcasting**, *Group fails to get homeowner property tax relief law on November ballot* (News). Sources. Link: ok. <https://www.sdpb.org/politics/2026-06-29/group-fails-to-get-homeowner-property-tax-relief-law-on-november-ballot>
- **States Newsroom (News From The States)**, *Governor signs bills to reduce homeowner property taxes with higher sales taxes (SD Searchlight)* (News). Sources. Link: blocked to scripts (403). <https://www.newsfromthestates.com/article/governor-signs-bills-reduce-homeowner-property-taxes-higher-sales-taxes>

**State government**

- **South Dakota Department of Revenue**, *Department of Revenue: property tax relief programs* (State government). Sources. Link: ok. <https://dor.sd.gov/individuals/taxes/property-tax/relief-programs/>
- **South Dakota Department of Revenue**, *Department of Revenue: six counties implement property tax cut (Nov. 2026)* (State government). Sources. Link: ok. <https://dor.sd.gov/newsroom/six-counties-implement-governor-rhoden-s-property-tax-cut/>
- **South Dakota Legislature**, *SDCL §10-12-43 (school opt-outs)* (State government). Sources. Link: ok. <https://sdlegislature.gov/Statutes/10-12-43>
- **South Dakota Secretary of State**, *Secretary of State: 2026 ballot questions* (State government). Sources. Link: ok. <https://sdsos.gov/elections-voting/upcoming-elections/general-information/2026%20Election%20Information/2026-ballot-questions.aspx>
- **South Dakota Secretary of State**, *Secretary of State: Nov. 3, 2026 ballot question results* (State government). Sources. Link: ok. <https://electionresults.sd.gov/resultsSW.aspx?type=BQ>

### Tennessee (`/state/tn/`): 24 sources

**Ballot information**

- **Ballotpedia News**, *Ballotpedia: voters in seven states to decide 13 property tax measures (Aug. 2026)* (Ballot information). Sources. Also cited by TX, UT, VA, WA, WI, WV, WY. Link: ok. <https://news.ballotpedia.org/2026/08/27/voters-in-seven-states-to-decide-13-property-tax-measures-in-2026/>

**Bills & legislative documents**

- **Tennessee General Assembly**, *HB 162 / Public Chapter 1049 (2026) bill history* (Bills & legislative documents). Sources. Link: ok. <https://wapp.capitol.tn.gov/apps/BillInfo/Default?BillNumber=HB0162&GA=114>
- **Tennessee General Assembly**, *HB 2607 (2026) bill history* (Bills & legislative documents). Sources. Link: ok. <https://wapp.capitol.tn.gov/apps/BillInfo/Default.aspx?BillNumber=HB2607&GA=114>

**Federal government & data**

- **U.S. Census Bureau**, *Census Bureau, State and Local Government Finances, FY2022 (Table 1)* (Federal government & data). Sources. Also cited by AL, AR, IA, KS, KY, LA, MA, MD, ME, MI, MN, MO, MS, MT, NC, ND, NE, NH, NJ, NM, NV, NY, OH, OK, OR, PA, RI, SC, SD, TX, UT, VA, VT, WA, WI, WV, WY. Link: ok. <https://www2.census.gov/programs-surveys/gov-finances/tables/2022/22slsstab1.xlsx>

**Free-market analysis**

- **Americans for Prosperity-Tennessee**, *AFP-TN and Conservative Coalition Launches Campaign to Fight Property Tax Increase in Nashville* (Free-market analysis; April 24, 2025). What taxpayer groups say. Link: ok. <https://americansforprosperity.org/press-release/afp-tn-and-conservative-coalition-launches-campaign-to-fight-property-tax-increase-in-nashville/>
- **Beacon Center of Tennessee (State Policy Network affiliate)**, *Taxing 9 to 5: What Does the Research Say About Property Tax Caps?* (Free-market analysis; Oct. 12, 2026). What taxpayer groups say. Link: ok. <https://www.beacontn.org/taxing-9-to-5-what-does-the-research-say-about-property-tax-caps/>
- **Beacon Center of Tennessee (State Policy Network affiliate)**, *Tennessee Leads the Nation—In Property Tax Hikes* (Free-market analysis; Aug. 14, 2026). What taxpayer groups say, Sources. Link: ok. <https://www.beacontn.org/tennessee-leads-the-nation-in-property-tax-hikes>
- **Beacon Center of Tennessee (State Policy Network affiliate)**, *Volunteering for Higher Taxes? Assessing Tennessee's Uncapped Property Taxes* (Free-market analysis; Nov. 12, 2025). What taxpayer groups say, Sources. Link: ok. <https://www.beacontn.org/wp-content/uploads/2025/11/PropertyTaxBrief_BeaconCenter_11.12.25_3.pdf>
- **Beacon Center of Tennessee (State Policy Network affiliate)**, *Why Tennessee Doesn't Need a State Property Tax* (Free-market analysis; March 3, 2026). What taxpayer groups say. Link: ok. <https://www.beacontn.org/why-tennessee-doesnt-need-a-state-property-tax/>
- **Tax Foundation**, *2026 State Tax Competitiveness Index* (Free-market analysis; Oct. 30, 2025). What taxpayer groups say, Sources. Link: ok. <https://taxfoundation.org/location/tennessee/>
- **Tennessee House Republican Caucus**, *Rep. Bud Hulsey proposes limiting local property tax hikes* (Free-market analysis; Feb. 18, 2026). What taxpayer groups say, Sources. Link: ok. <https://tnhousegop.org/press-releases/2026/02/rep-bud-hulsey-proposes-limiting-local-property-tax-hikes/>
- **Tennessee House Republican Caucus**, *Rep. Tandy Darby: Amendment 2 to keep Tennessee free from a state property tax* (Free-market analysis; Oct. 12, 2026). What taxpayer groups say. Link: ok. <https://tnhousegop.org/press-releases/2026/10/rep-tandy-darby-amendment-2-to-keep-tennessee-free-from-a-state-property-tax/>

**Local government**

- **Grainger County Trustee (Tennessee)**, *Tax relief brochure, 2026 program (Grainger County Trustee)* (Local government). Sources. Link: ok. <https://www.graingercountytrustee.com/wp-content/uploads/2026/06/Tax-Relief-Brochure-2026.pdf>

**News**

- **Bloomberg Tax**, *Tennessee Authorizes Certain Local Property Tax Refund Credits* (News). Sources. Link: ok. <https://news.bloombergtax.com/daily-tax-report-state/tennessee-authorizes-certain-local-property-tax-refund-credits>
- **WPLN (Nashville)**, *Nashville’s next city budget includes a substantial property tax increase* (News). Sources. Link: ok. <https://wpln.org/post/nashvilles-next-city-budget-includes-a-substantial-property-tax-increase/>
- **WSMV 4 (Nashville)**, *Mayor O’Connell signs new Nashville budget, property tax rate increase* (News). Sources. Link: ok. <https://www.wsmv.com/2025/06/18/mayor-oconnell-signs-new-nashville-budget-property-tax-rate-increase/>
- **WSMV 4 (Nashville)**, *Tennessee has the worst property tax hikes in the nation, new report says. Here’s why* (News). Sources. Link: ok. <https://www.wsmv.com/2026/08/17/tennessee-has-worst-property-tax-hikes-nation-new-report-says-heres-why/>
- **WSMV 4 (Nashville)**, *Tennessee voters approve Amendment 2 (Nov. 2026)* (News). Sources. Link: ok. <https://www.wsmv.com/2026/11/04/tn-constitutional-amendment-2-which-prohibits-state-imposing-property-tax-passes/>

**Research & associations**

- **Lincoln Institute of Land Policy**, *Lincoln Institute, truth in taxation summary tables (2024)* (Research & associations). Sources. Also cited by DE, GA, IA, IL, KY, MD, MI, MN, MO, NC, ND, NE, NM, NV, NY, OH, OK, OR, PA, RI, TX, UT, VA, VT, WV. Link: ok. <https://www.lincolninst.edu/app/uploads/2024/10/truth_in_taxation_2024.xlsx>
- **Tennessee Farm Bureau**, *Tennessee Farm Bureau: 2026 constitutional amendments* (Research & associations). Sources. Link: ok. <https://tnfarmbureau.org/wp-content/uploads/2025/08/2026-Election-Constitutional-Amendments.pdf>
- **University of Tennessee County Technical Assistance Service**, *UT CTAS: levying a rate above the certified tax rate* (Research & associations). Sources. Link: no response. <https://www.ctas.tennessee.edu/levy-tax-rate-excess-certified-tax-rate>

**State government**

- **Tennessee Comptroller of the Treasury**, *Comptroller: property tax reappraisal and certified tax rate* (State government). Sources. Link: ok. <https://comptroller.tn.gov/boards/state-board-of-equalization/sboe-resources/certified-tax-rate.html>
- **Tennessee Comptroller of the Treasury**, *Comptroller: property tax relief program and vouchers* (State government). Sources. Link: ok. <https://comptroller.tn.gov/office-functions/pa/property-taxes/property-tax-programs/tax-relief>
- **Tennessee Secretary of State**, *Proposed Constitutional Amendments* (State government). Sources. Link: ok. <https://sos.tn.gov/elections/announcements/2026-proposed-constitutional-amendments>

### Texas (`/state/tx/`): 29 sources

**Ballot information**

- **Ballotpedia News**, *Ballotpedia: voters in seven states to decide 13 property tax measures (Aug. 2026)* (Ballot information). Sources. Also cited by TN, UT, VA, WA, WI, WV, WY. Link: ok. <https://news.ballotpedia.org/2026/08/27/voters-in-seven-states-to-decide-13-property-tax-measures-in-2026/>

**Bills & legislative documents**

- **Texas Legislative Budget Board**, *LBB: Foundation School Program and property taxes* (Bills & legislative documents). Sources. Link: ok. <https://lbb.texas.gov/Documents/HAC_Summary_Recs/89R/8963_HAC_FSP_Property_Tax_Overview.pdf>
- **Texas Legislature Online**, *SB 10 (89th Leg., 2nd C.S.) bill history* (Bills & legislative documents). Sources. Link: ok. <https://capitol.texas.gov/BillLookup/History.aspx?LegSess=892&Bill=SB10>

**Courts & legal codes**

- **Public.Law (copy of Texas statutes)**, *Texas Tax Code Section 23.231 – Circuit Breaker Limitation on Appraised Value of Real Property Other than Residence Homestead* (Courts & legal codes). Sources. Link: ok. <https://texas.public.law/statutes/tex._tax_code_section_23.231>
- **Public.Law (copy of Texas statutes)**, *Texas Tax Code Section 26.05* (Courts & legal codes). Sources. Link: ok. <https://texas.public.law/statutes/tex._tax_code_section_26.05>
- **Texas Legislative Council**, *Texas Tax Code chapter 26 (official)* (Courts & legal codes). Sources. Link: ok. <https://tcss.legis.texas.gov/resources/tx/pdf/tx.26.pdf>

**Federal government & data**

- **U.S. Census Bureau**, *Census Bureau, State and Local Government Finances, FY2022 (Table 1)* (Federal government & data). Sources. Also cited by AL, AR, IA, KS, KY, LA, MA, MD, ME, MI, MN, MO, MS, MT, NC, ND, NE, NH, NJ, NM, NV, NY, OH, OK, OR, PA, RI, SC, SD, TN, UT, VA, VT, WA, WI, WV, WY. Link: ok. <https://www2.census.gov/programs-surveys/gov-finances/tables/2022/22slsstab1.xlsx>

**Free-market analysis**

- **Americans for Prosperity-Texas**, *AFP-Texas Launches Task Force of Local Officials for Property Tax Reform* (Free-market analysis; March 11, 2026). What taxpayer groups say. Link: ok. <https://americansforprosperity.org/press-release/afp-texas-launches-task-force-of-local-officials-for-property-tax-reform/>
- **Common Sense Institute**, *Iowa Leads the Nation in Property Tax Relief: Ranking State Reforms of the Past Decade* (Free-market analysis; August 6, 2026). What taxpayer groups say, Sources. Also cited by CO, GA, IA, IN, NE, NJ, OH, SD, WY. Link: ok. <https://commonsenseinstituteus.org/iowa/research/iowa-leads-the-nation-in-property-tax-relief-ranking-state-reforms-of-the-past-decade/>
- **Tax Foundation**, *2026 State Tax Competitiveness Index* (Free-market analysis; Oct. 30, 2025). What taxpayer groups say, Sources. Also cited by UT, VT. Link: ok. <https://taxfoundation.org/research/all/state/2026-state-tax-competitiveness-index/>
- **Texas Public Policy Foundation**, *Just the Facts: Local Government Spending* (Free-market analysis; Aug. 10, 2026). What taxpayer groups say, Sources. Link: ok. <https://www.texaspolicy.com/just-the-facts-local-government-spending/>
- **Texas Public Policy Foundation**, *Just the Facts: Property Taxes in Texas' Most Populous Cities, Counties, and School Districts 4th Edition* (Free-market analysis; April 3, 2026). What taxpayer groups say. Link: ok. <https://www.texaspolicy.com/just-the-facts-property-taxes-in-texas-most-populous-cities-counties-and-school-districts-4th-edition/>
- **Texas Public Policy Foundation**, *Stop the Steal: How to Prevent Local Governments from Eroding State-Directed Tax Relief* (Free-market analysis; Aug. 15, 2025). What taxpayer groups say. Link: ok. <https://www.texaspolicy.com/wp-content/uploads/2025/08/2025-08-TPP-Stop-the-Steal-Special-Session-Quintero.pdf>
- **Texas Public Policy Foundation**, *These 12 Small & Mid-Sized Cities and Counties are Threatening Huge Tax Hikes* (Free-market analysis; Sept. 14, 2026). What taxpayer groups say, Sources. Link: ok. <https://www.texaspolicy.com/these-12-small-mid-sized-cities-and-counties-are-threatening-huge-tax-hikes/>
- **Texas Senate**, *Bettencourt's SB 4 & SB 23 Head to Gov's Desk, Part of $10 Billion in Property Tax Cuts & Relief* (Free-market analysis; May 30, 2025). What taxpayer groups say. Link: ok. <https://senate.texas.gov/press.php?id=7-20250530a>

**Local government**

- **City of Austin**, *City of Austin: Nov. 4, 2025 election canvass* (Local government). Sources. Link: ok. <https://services.austintexas.gov/edims/document.cfm?id=463101>
- **City of Houston**, *City of Houston Finance: revenue cap presentation (Oct. 7, 2025)* (Local government). Sources. Link: ok. <https://preflight.houstontx.gov/council/committees/bfacommittee/20251007/revenue-cap.pdf>

**News**

- **City Cast Austin**, *Voters Defeat Prop Q in Election That Saw Big Turnout in Austin* (News). Sources. Link: ok. <https://austin.citycast.fm/local-civics/prop-q-fails-election-voting-turnout-election-austin>
- **Community Impact**, *City Council approves Austin's trimmed budget, lower tax rate following Prop Q election* (News). Sources. Link: ok. <https://communityimpact.com/north-central-austin/government/city-council-approves-austins-trimmed-budget-lower-tax-rate-following-prop-q-election/>
- **Excellent Thought (Substack newsletter)**, *Property Taxes Up Again in 2024 Despite Promises of Tax Relief in 2023* (News). Protections when taxes go up, Sources. Link: ok. <https://excellentthought.substack.com/p/property-taxes-up-again-in-2024-despite>
- **KTSM 9 News (El Paso)**, *Texas House approves stricter limits on cities and counties when it comes to raising property taxes* (News). Sources. Link: ok. <https://www.ktsm.com/news/national-news/texas-house-approves-stricter-limits-on-cities-and-counties-when-it-comes-to-raising-property-taxes/amp/>
- **KWTX (Waco)**, *Texas Gov. Greg Abbott touts ‘taxpayer empowerment’ property tax plan in Bullard* (News). Sources. Link: ok. <https://www.kwtx.com/2026/06/30/texas-gov-greg-abbott-touts-taxpayer-empowerment-property-tax-plan-bullard/>
- **The Texan**, *Texas’ Largest City Budgets Outpace Population, Inflation Growth* (News). Sources. Link: ok. <https://thetexan.news/issues/texas-taxes-spending/texas-largest-city-budgets-outpace-population-inflation-growth/article_df965de5-f3a4-4f5b-8f06-340786eafc65.html>

**Research & associations**

- **Greenberg Traurig (law firm)**, *Greenberg Traurig: Texas voters approve all 17 constitutional amendments (Nov. 2025)* (Research & associations). Sources. Link: ok. <https://www.gtlaw.com/en/insights/2025/11/election-day-update-texas-voters-approve-all-17-constitutional-amendments>
- **Lincoln Institute of Land Policy**, *Lincoln Institute, truth in taxation summary tables (2024)* (Research & associations). Sources. Also cited by DE, GA, IA, IL, KY, MD, MI, MN, MO, NC, ND, NE, NM, NV, NY, OH, OK, OR, PA, RI, TN, UT, VA, VT, WV. Link: ok. <https://www.lincolninst.edu/app/uploads/2024/10/truth_in_taxation_2024.xlsx>
- **Ownwell (property tax appeal firm)**, *What Happens When the Texas 20% Appraisal Cap Expires in 2027* (Research & associations). Sources. Link: ok. <https://www.ownwell.com/blog/texas-20-percent-appraisal-cap-expiration-2027>

**State government**

- **Texas Bond Review Board**, *Bond Review Board: FY2024 local government annual report* (State government). Sources. Link: ok. <https://www.brb.texas.gov/wp-content/uploads/2025/01/2024LocalARFinal.pdf>
- **Texas Comptroller of Public Accounts**, *Comptroller: truth-in-taxation basics (98-1080)* (State government). Sources. Link: ok. <https://Comptroller.Texas.Gov/taxes/property-tax/docs/98-1080.pdf>
- **Texas Comptroller of Public Accounts**, *Comptroller: truth-in-taxation tax rate adoption* (State government). Sources. Link: ok. <https://www.comptroller.texas.gov/taxes/property-tax/truth-in-taxation/index.php>

### Utah (`/state/ut/`): 25 sources

**Ballot information**

- **Ballotpedia News**, *Ballotpedia: voters in seven states to decide 13 property tax measures (Aug. 2026)* (Ballot information). Sources. Also cited by TN, TX, VA, WA, WI, WV, WY. Link: ok. <https://news.ballotpedia.org/2026/08/27/voters-in-seven-states-to-decide-13-property-tax-measures-in-2026/>
- **Ballotpedia News**, *Utah legislature refers a constitutional amendment to 2026 ballot that would require initiatives making tax changes to receive a 60% vote of approval* (Ballot information). Sources. Link: ok. <https://news.ballotpedia.org/2025/03/10/utah-legislature-refers-a-constitutional-amendment-to-2026-ballot-that-would-require-initiatives-making-tax-changes-to-receive-a-60-vote-of-approval/>

**Bills & legislative documents**

- **Utah State Legislature**, *HB 236 (2026), enrolled* (Bills & legislative documents). Sources. Link: ok. <https://le.utah.gov/Session/2026/bills/enrolled/HB0236.pdf>
- **Utah State Legislature**, *SB 238 (2026), enrolled* (Bills & legislative documents). Sources. Link: ok. <https://le.utah.gov/Session/2026/bills/enrolled/SB0238.pdf>

**Constitution & statutes**

- **Utah State Legislature**, *Utah Code §59-2-908 (county maximum levy)* (Constitution & statutes). Sources. Link: ok. <https://le.utah.gov/xcode/Title59/Chapter2/59-2-S908.html>

**Federal government & data**

- **U.S. Census Bureau**, *Census Bureau, State and Local Government Finances, FY2022 (Table 1)* (Federal government & data). Sources. Also cited by AL, AR, IA, KS, KY, LA, MA, MD, ME, MI, MN, MO, MS, MT, NC, ND, NE, NH, NJ, NM, NV, NY, OH, OK, OR, PA, RI, SC, SD, TN, TX, VA, VT, WA, WI, WV, WY. Link: ok. <https://www2.census.gov/programs-surveys/gov-finances/tables/2022/22slsstab1.xlsx>

**Free-market analysis**

- **American Legislative Exchange Council**, *Utah's Truth-in-Taxation for Property Taxes* (Free-market analysis; July 23, 2019). What taxpayer groups say, Sources. Link: ok. <https://alec.org/article/utahs-truth-in-taxation-for-property-taxes/>
- **Libertas Institute**, *Elderly people shouldn't become homeless because of property taxes* (Free-market analysis; Feb. 22, 2022). What taxpayer groups say. Link: blocked to scripts (403). <https://libertas.institute/op-eds/elderly-people-shouldnt-become-homeless-because-of-property-taxes/>
- **Libertas Institute**, *SB 29: More “Truth” in Truth in Taxation* (Free-market analysis; Jan. 26, 2024). What taxpayer groups say. Link: blocked to scripts (403). <https://libertas.institute/bill/sb-29-more-truth-in-truth-in-taxation/>
- **National Taxpayers Union**, *Opinion: Don't undermine 40 years of success with tax hikes* (Free-market analysis; Aug. 8, 2025). What taxpayer groups say. Link: ok. <https://www.deseret.com/opinion/2025/08/08/utah-tax-hike-hurts-40-years-policy-success>
- **Tax Foundation**, *2026 State Tax Competitiveness Index* (Free-market analysis; Oct. 30, 2025). What taxpayer groups say, Sources. Also cited by TX, VT. Link: ok. <https://taxfoundation.org/research/all/state/2026-state-tax-competitiveness-index/>
- **Utah House of Representatives (Republican majority)**, *Opinion: It's Time to Make Truth in Taxation Work Better* (Free-market analysis; Jan. 14, 2026). What taxpayer groups say. Link: ok. <https://house.utleg.gov/opinion-its-time-to-make-truth-in-taxation-work-better/>
- **Utah Taxpayers Association**, *2026 Legislative Scorecard* (Free-market analysis; March 2026). What taxpayer groups say, Sources. Link: ok. <https://utahtaxpayers.org/wp-content/uploads/2026/03/Legislative-Scorecard-2026-v2.pdf>
- **Utah Taxpayers Association**, *President's Message June 2025 – Keeping Property Taxes Affordable* (Free-market analysis; May 29, 2025). What taxpayer groups say. Link: ok. <https://utahtaxpayers.org/presidents-message-june-2025-keeping-property-taxes-affordable/>
- **Utah Taxpayers Association**, *See Who Is Proposing a Property Tax Increase* (Free-market analysis; Aug. 3, 2026). What taxpayer groups say. Link: ok. <https://utahtaxpayers.org/see-who-is-proposing-a-property-tax-increase/>

**Local government**

- **Davis County, Utah**, *Davis County: 2026 certification of ballot propositions* (Local government). Sources. Link: ok. <https://www.daviscountyutah.gov/Sitefinity/WebsiteTemplates/ClerkAuditor/2026%20General%20Notice.pdf>

**News**

- **Deseret News**, *Utah tax officials deny tax hikes from 35 cities, school districts and other entities* (News). Protections when taxes go up, Sources. Link: ok. <https://www.deseret.com/utah/2025/10/02/utah-tax-officials-deny-tax-hikes-from-35-cities-school-districts-and-other-entities/>
- **KSL (Salt Lake City)**, *These Utah cities, school districts, other entities are seeking property tax hikes* (News). Sources. Link: ok. <https://www.ksl.com/article/51357666/these-utah-cities-school-districts-other-entities-are-seeking-property-tax-hikes>
- **KSL (Salt Lake City)**, *Why are your taxes increasing? Numerous Utah cities pursue property tax hikes* (News). Sources. Link: ok. <https://www.ksl.com/article/news/politics/why-are-your-taxes-increasing-numerous-utah-cities-pursue-property-tax-hikes/51546349>
- **KUER (Salt Lake City public radio)**, *Phase out of Utah’s circuit breaker tax relief might be a mixed bag for seniors* (News). Sources. Link: ok. <https://www.kuer.org/politics-government/2025-03-24/phase-out-of-utahs-circuit-breaker-tax-relief-might-be-a-mixed-bag-for-seniors>
- **KUTV 2 (Salt Lake City)**, *Utah voters reject Amendment B's higher threshold for tax initiatives* (News). Sources. Link: ok. <https://kutv.com/news/local/utah-voters-reject-amendment-bs-higher-threshold-for-tax-initiatives>
- **Utah News Dispatch**, *Utah Taxpayers Association: 2026 truth-in-taxation list* (News). Sources. Link: ok. <https://utahnewsdispatch.com/wp-content/uploads/2026/08/2026-Truth-in-Taxation-list-Sheet1-2.pdf>

**Research & associations**

- **Lincoln Institute of Land Policy**, *Lincoln Institute, truth in taxation summary tables (2024)* (Research & associations). Sources. Also cited by DE, GA, IA, IL, KY, MD, MI, MN, MO, NC, ND, NE, NM, NV, NY, OH, OK, OR, PA, RI, TN, TX, VA, VT, WV. Link: ok. <https://www.lincolninst.edu/app/uploads/2024/10/truth_in_taxation_2024.xlsx>

**State government**

- **Utah State Tax Commission**, *Tax Commission: 2026 renter refund application (TC-90CB)* (State government). Sources. Link: ok. <https://files.tax.utah.gov/tax/forms/current/tc-90cb.pdf>
- **Utah State Tax Commission**, *Tax Commission: property tax increases (truth in taxation)* (State government). Sources. Link: blocked to scripts (403). <https://tax.utah.gov/propertytax/tax-increases/>

### Vermont (`/state/vt/`): 21 sources

**Bills & legislative documents**

- **Vermont General Assembly**, *Act 169 (2026), as enacted (H.949)* (Bills & legislative documents). Sources. Link: ok. <https://legislature.vermont.gov/Documents/2026/Docs/ACTS/ACT169/ACT169%20As%20Enacted.pdf>
- **Vermont General Assembly**, *Act 73 (2025) summary* (Bills & legislative documents). Sources. Link: ok. <https://legislature.vermont.gov/Documents/2026/Docs/ACTS/ACT073/ACT073%20Act%20Summary.pdf>
- **Vermont General Assembly**, *Bill Status H.955 (Act 170)* (Bills & legislative documents). Sources. Link: ok. <https://legislature.vermont.gov/bill/status/2026/H.955>

**Constitution & statutes**

- **Vermont General Assembly**, *32 V.S.A. § 5401. Definitions* (Constitution & statutes). Sources. Link: ok. <https://legislature.vermont.gov/statutes/section/32/135/05401>

**Federal government & data**

- **U.S. Census Bureau**, *Census Bureau, State and Local Government Finances, FY2022 (Table 1)* (Federal government & data). Sources. Also cited by AL, AR, IA, KS, KY, LA, MA, MD, ME, MI, MN, MO, MS, MT, NC, ND, NE, NH, NJ, NM, NV, NY, OH, OK, OR, PA, RI, SC, SD, TN, TX, UT, VA, WA, WI, WV, WY. Link: ok. <https://www2.census.gov/programs-surveys/gov-finances/tables/2022/22slsstab1.xlsx>

**Free-market analysis**

- **Americans for Prosperity**, *AFP Responds to Governor Phil Scott's State of the State Address* (Free-market analysis; Jan. 8, 2026). What taxpayer groups say. Link: ok. <https://americansforprosperity.org/press-release/afp-responds-to-governor-phil-scotts-state-of-the-state-address/>
- **Ethan Allen Institute**, *Property Tax Limits: a Modest Proposal from 46 States* (Free-market analysis; July 16, 2021). What taxpayer groups say, Sources. Link: no response. <https://www.ethanallen.org/a_modest_proposal_from_46_states_property_tax_limitations>
- **Fiscal Alliance Foundation**, *Vermont issue page* (Free-market analysis; 2026). What taxpayer groups say, Sources. Link: ok. <https://fiscalalliancefoundation.org/vermont.html>
- **Fiscal Alliance Foundation**, *Vermont poll finds broad affordability concerns across party lines* (Free-market analysis; Sept. 3, 2026). What taxpayer groups say. Link: ok. <https://fiscalalliancefoundation.org/vermont-affordability-poll>
- **Fiscal Alliance Foundation (State Policy Network affiliate)**, *Locked In: The Economic and Fiscal Effects of Vermont's Proposal 3* (Free-market analysis; Oct. 6, 2026). What taxpayer groups say, Sources. Link: ok. <https://fiscalalliancefoundation.org/proposal3/>
- **Tax Foundation**, *2026 State Tax Competitiveness Index* (Free-market analysis; Oct. 30, 2025). What taxpayer groups say, Sources. Also cited by TX, UT. Link: ok. <https://taxfoundation.org/research/all/state/2026-state-tax-competitiveness-index/>
- **Vermont Senate and House Republican leaders**, *House and Senate Response to Education Tax Letter* (Free-market analysis; Dec. 1, 2025). What taxpayer groups say, Sources. Link: ok. <https://vermontbiz.com/node/240664>

**News**

- **Valley News (New Hampshire/Vermont)**, *Vermonters approve constitutional amendments (Nov. 4, 2026)* (News). Sources. Link: ok. <https://vnews.com/2026/11/04/vermonters-approve-constitutional-amendments/>
- **Vermont Business Magazine**, *Boots on the Ground: The Final Bow* (News). Sources. Link: ok. <https://vermontbiz.com/node/243690>
- **WAMC Northeast Public Radio**, *Vermonters to decide two state constitutional amendments* (News). Sources. Link: ok. <https://www.wamc.org/news/2026-07-28/vermonters-to-decide-two-state-constitutional-amendments>

**Other**

- **Vermont Joint Fiscal Office**, *Education Finance Update, All-Member Briefing (Dec. 3, 2025)* (Other). Sources. Link: ok. <https://ljfo.vermont.gov/assets/Publications/All-Legislative-Briefing-December-3-2025/GENERAL-385649-v3-2025_All_Member_Briefing_-_Education_Finance_Update_120325_Final_FixedLinks.pdf>

**Research & associations**

- **Lincoln Institute of Land Policy**, *Lincoln Institute, truth in taxation summary tables (2024)* (Research & associations). Sources. Also cited by DE, GA, IA, IL, KY, MD, MI, MN, MO, NC, ND, NE, NM, NV, NY, OH, OK, OR, PA, RI, TN, TX, UT, VA, WV. Link: ok. <https://www.lincolninst.edu/app/uploads/2024/10/truth_in_taxation_2024.xlsx>

**State government**

- **Vermont Agency of Education**, *Agency of Education: education transformation* (State government). Sources. Link: ok. <https://education.vermont.gov/node/22021>
- **Vermont Agency of Education**, *Agency of Education: statewide education property tax* (State government). Sources. Link: blocked to scripts (403). <https://education.vermont.gov/content/statewide-education-property-tax>
- **Vermont Department of Taxes**, *Department of Taxes: Form HS-122 instructions* (State government). Sources. Link: ok. <https://tax.vermont.gov/instructions/form-HS-122>
- **Vermont Department of Taxes**, *Department of Taxes: property tax credit* (State government). Sources. Link: ok. <https://tax.vermont.gov/property/property-tax-credit>

### Virginia (`/state/va/`): 21 sources

**Ballot information**

- **Ballotpedia News**, *Ballotpedia: voters in seven states to decide 13 property tax measures (Aug. 2026)* (Ballot information). Sources. Also cited by TN, TX, UT, WA, WI, WV, WY. Link: ok. <https://news.ballotpedia.org/2026/08/27/voters-in-seven-states-to-decide-13-property-tax-measures-in-2026/>

**Bills & legislative documents**

- **Virginia General Assembly (budget system)**, *2026 Appropriation Act, Item 258 (car tax relief)* (Bills & legislative documents). Sources. Link: ok. <https://budget.lis.virginia.gov/item/2026/2/HB30/Chapter/1/258/>

**Constitution & statutes**

- **Virginia General Assembly (Code of Virginia)**, *Va. Code §58.1-3219.9 (line-of-duty surviving spouse exemption)* (Constitution & statutes). Sources. Link: ok. <https://law.lis.virginia.gov/vacode/title58.1/chapter32/section58.1-3219.9/>
- **Virginia General Assembly (Code of Virginia)**, *Va. Code §58.1-3321 (reassessment rate rollback and hearing)* (Constitution & statutes). Sources. Link: ok. <https://law.lis.virginia.gov/vacode/title58.1/chapter32/section58.1-3321/>
- **Virginia General Assembly (Code of Virginia)**, *Va. Code §58.1-3524 (car tax relief)* (Constitution & statutes). Sources. Link: ok. <https://law.lis.virginia.gov/vacode/title58.1/chapter35/section58.1-3524/>
- **Virginia General Assembly (Code of Virginia)**, *Va. Const. art. X §6-A (veteran and surviving spouse exemptions)* (Constitution & statutes). Sources. Link: ok. <https://law.lis.virginia.gov/constitution/article10/section6-a/>

**Federal government & data**

- **U.S. Census Bureau**, *Census Bureau, State and Local Government Finances, FY2022 (Table 1)* (Federal government & data). Sources. Also cited by AL, AR, IA, KS, KY, LA, MA, MD, ME, MI, MN, MO, MS, MT, NC, ND, NE, NH, NJ, NM, NV, NY, OH, OK, OR, PA, RI, SC, SD, TN, TX, UT, VT, WA, WI, WV, WY. Link: ok. <https://www2.census.gov/programs-surveys/gov-finances/tables/2022/22slsstab1.xlsx>

**Free-market analysis**

- **Jefferson Forum**, *Data Center Misinformation is Killing the Golden Goose* (Free-market analysis; August 15, 2026). What taxpayer groups say. Link: ok. <https://www.jeffersonforum.org/data-center-misinformation-is-killing-the-golden-goose/>
- **Jefferson Forum**, *First They Came for the Data Centers, But Will It Stop There?* (Free-market analysis; March 1, 2026). What taxpayer groups say. Link: no response. <https://www.jeffersonforum.org/first-they-came-for-the-data-centers-but-will-it-stop-there/>
- **Thomas Jefferson Institute for Public Policy**, *It's Car Tax Day, Let's Move Forward on Governor Gilmore's 'No Car Tax' Pledge* (Free-market analysis; October 7, 2024). What taxpayer groups say, Sources. Link: ok. <https://www.thomasjeffersoninst.org/its-car-tax-day-lets-move-forward-on-governor-gilmores-no-car-tax-pledge/>
- **Thomas Jefferson Institute for Public Policy (merged into the Jefferson Forum in 2026)**, *Standard Deductions, Opportunity Scholarships and Car Taxes: Gov. Youngkin Proposes Three of TJI's Key Policy Priorities* (Free-market analysis; December 19, 2024). What taxpayer groups say. Link: ok. <https://www.thomasjeffersoninst.org/standard-deductions-opportunity-scholarships-and-car-taxes-gov-youngkin-proposes-three-of-tjis-key-policy-priorities/>
- **Virginia House Republicans**, *House Republicans Roll Out Affordability Done Right Agenda to Lower Costs for Virginians* (Free-market analysis; January 19, 2026). What taxpayer groups say. Link: ok. <https://virginiahouse.gop/2026/01/19/house-republicans-roll-out-affordability-done-right-agenda-to-lower-costs-for-virginians/>

**Local government**

- **Fairfax County, Virginia**, *Fairfax County FY2027 advertised budget (General Fund)* (Local government). Sources. Link: ok. <https://www.fairfaxcounty.gov/budget/sites/budget/files/Assets/documents/fy2027/advertised/FY2027%20Advertised%20BAAG%20-%20FINAL.pdf>
- **Loudoun County, Virginia**, *Loudoun County: current budget* (Local government). Sources. Link: ok. <https://www.loudoun.gov/2857/Current-Budget>

**News**

- **Axios**, *Richmond, Chesterfield approve 1% sales tax hikes (Nov. 4, 2026)* (News). Sources. Link: blocked to scripts (403). <https://www.axios.com/local/richmond/2026/11/04/richmond-chesterfield-election-results-sales-tax-2026>
- **Potomac Local News**, *Prince William bills to rise $203 under flat tax rate* (News). Sources. Link: ok. <https://www.potomaclocal.com/2026/02/18/prince-william-bills-to-rise-203-under-flat-tax-rate/>
- **Virginia Mercury**, *Virginia voters split on 1% sales tax for school construction (Nov. 5, 2026)* (News). Sources. Link: ok. <https://virginiamercury.com/2026/11/05/virginia-voters-split-on-1-sales-tax-for-school-construction/>
- **VPM (Virginia public media)**, *Virginians Approve Tax Exemption for Military Spouses* (News). Sources. Link: blocked to scripts (403). <https://www.vpm.org/elections/2024-11-07/virginia-constitution-amendment-surviving-spouses-property-tax>
- **WMRA (Harrisonburg public radio)**, *Study of car tax repeal clears House of Delegates* (News). Sources. Link: ok. <https://www.wmra.org/2026-02-03/study-of-car-tax-repeal-clears-house-of-delegates>

**Research & associations**

- **Lincoln Institute of Land Policy**, *Lincoln Institute, truth in taxation summary tables (2024)* (Research & associations). Sources. Also cited by DE, GA, IA, IL, KY, MD, MI, MN, MO, NC, ND, NE, NM, NV, NY, OH, OK, OR, PA, RI, TN, TX, UT, VT, WV. Link: ok. <https://www.lincolninst.edu/app/uploads/2024/10/truth_in_taxation_2024.xlsx>

**State government**

- **Virginia Department of Elections**, *Department of Elections: November 2026 constitutional amendments and local referenda* (State government). Sources. Link: blocked to scripts (403). <https://www.elections.virginia.gov/casting-a-ballot/candidate-list/november-2026-proposed-constitutional-amendments/>

### Washington (`/state/wa/`): 24 sources

**Ballot information**

- **Ballotpedia (Lucy Burns Institute)**, *Washington 2026 ballot measures* (Ballot information). Sources. Link: ok. <https://ballotpedia.org/Washington_2026_ballot_measures>
- **Ballotpedia News**, *Ballotpedia: voters in seven states to decide 13 property tax measures (Aug. 2026)* (Ballot information). Sources. Also cited by TN, TX, UT, VA, WI, WV, WY. Link: ok. <https://news.ballotpedia.org/2026/08/27/voters-in-seven-states-to-decide-13-property-tax-measures-in-2026/>

**Bills & legislative documents**

- **Washington State Legislature**, *ESHB 2049 final bill report (2025)* (Bills & legislative documents). Sources. Link: ok. <https://lawfilesext.leg.wa.gov/biennium/2025-26/Pdf/Bill%20Reports/House/2049-S.E%20HBR%20FBR%2025.pdf>
- **Washington State Legislature**, *ESSB 6162 final bill report (2026)* (Bills & legislative documents). Sources. Link: ok. <https://lawfilesext.leg.wa.gov/biennium/2025-26/Pdf/Bill%20Reports/Senate/6162-S.E%20SBR%20FBR%2026.pdf>
- **Washington State Legislature**, *HB 2049 (2025) bill history* (Bills & legislative documents). Sources. Link: ok. <https://app.leg.wa.gov/billsummary?BillNumber=2049&Year=2025>
- **Washington State Legislature**, *SB 6162 (2026) bill history* (Bills & legislative documents). Sources. Link: ok. <https://app.leg.wa.gov/billsummary?BillNumber=6162&Year=2026>
- **Washington State Senate Democrats**, *KHQ: Washington law makes more people eligible for property tax exemption* (Bills & legislative documents). Sources. Link: ok. <https://senatedemocrats.wa.gov/blog/2026/03/23/khq-washington-law-makes-more-people-eligible-for-property-tax-exemption/>

**Constitution & statutes**

- **Washington State Legislature**, *RCW 84.36.381 (senior, disabled and veteran exemption)* (Constitution & statutes). Sources. Link: ok. <https://app.leg.wa.gov/RCW/default.aspx?cite=84.36.381>
- **Washington State Legislature**, *RCW 84.55.050 (levy lid lifts)* (Constitution & statutes). Sources. Link: ok. <https://app.leg.wa.gov/rcw/default.aspx?cite=84.55.050>
- **Washington State Legislature**, *RCW 84.55.120 (revenue hearing; increase ordinance)* (Constitution & statutes). Sources. Link: ok. <https://app.leg.wa.gov/rcw/default.aspx?cite=84.55.120>

**Federal government & data**

- **U.S. Census Bureau**, *Census Bureau, State and Local Government Finances, FY2022 (Table 1)* (Federal government & data). Sources. Also cited by AL, AR, IA, KS, KY, LA, MA, MD, ME, MI, MN, MO, MS, MT, NC, ND, NE, NH, NJ, NM, NV, NY, OH, OK, OR, PA, RI, SC, SD, TN, TX, UT, VA, VT, WI, WV, WY. Link: ok. <https://www2.census.gov/programs-surveys/gov-finances/tables/2022/22slsstab1.xlsx>

**Free-market analysis**

- **Citizen Action Defense Fund**, *Back . . . Back in the Northwest Groove!!* (Free-market analysis; April 4, 2025). What taxpayer groups say. Link: ok. <https://citizenactiondefense.org/back-back-in-the-northwest-groove/>
- **Mountain States Policy Center**, *Washington lawmakers propose billions in new tax increases* (Free-market analysis; March 24, 2025). What taxpayer groups say. Link: ok. <https://www.mountainstatespolicy.org/post/washington-lawmakers-propose-billions-in-new-tax-increases>
- **Washington Policy Center**, *House Bill 1334 would allow municipalities to increase property taxes significantly* (Free-market analysis; January 23, 2025). What taxpayer groups say. Link: ok. <https://www.washingtonpolicy.org/publications/detail/house-bill-1334-would-allow-municipalities-to-increase-property-taxes-significantly>
- **Washington Policy Center**, *Senate Bill 5798 is a massive tax increase on the homeowners of Washington* (Free-market analysis; March 28, 2025). What taxpayer groups say, Sources. Link: ok. <https://washingtonpolicy.org/publications/detail/senate-bill-5798-is-a-massive-tax-increase-on-the-homeowners-of-washington>
- **Washington State House Republicans**, *Tax increases passed by Democrats* (Free-market analysis; January 22, 2026). What taxpayer groups say. Link: ok. <https://houserepublicans.wa.gov/tax-increases/>
- **Washington State House Republicans**, *The largest tax increase in state history: How Democrats are taxing you* (Free-market analysis; March 18, 2026). What taxpayer groups say. Link: ok. <https://houserepublicans.wa.gov/how-democrats-are-taxing-you/>
- **Washington State Senate Republican Caucus**, *Democrat legislators still on track for supporting property-tax hikes, just by a different route* (Free-market analysis; April 21, 2025). What taxpayer groups say. Link: ok. <https://src.wastateleg.org/?p=23212>

**Free-market groups & GOP caucuses**

- **Tax Foundation**, *Tax Foundation, State and Local Sales Tax Rates, Midyear 2026* (Free-market groups & GOP caucuses). Sources. Also cited by AL, AR, AZ, CA, GA, IL, KS, LA, NC, NM. Link: ok. <https://taxfoundation.org/data/all/state/2026-sales-tax-rates-midyear/>

**Local government**

- **GovDelivery (government email bulletins; issuing agency named in title)**, *Statement from Mayor Wilson on Library Levy Election Results* (Local government). Sources. Link: ok. <https://content.govdelivery.com/accounts/WASEATTLE/bulletins/423ae08>

**News**

- **KOMO News (Seattle)**, *Seattle voters to decide $480M library levy that would raise property taxes* (News). Sources. Link: ok. <https://komonews.com/news/local/seattle-voters-to-decide-480m-library-levy-that-would-raise-property-taxes-27-branches-operating-budget-public-library-august-4-building-maintenance-services-tom-fay>
- **The Center Square**, *Impact of WA property tax reform bill debated at House Finance Committee* (News). Sources. Link: ok. <https://thecentersquare.com/washington/article_e0ea71b0-85dd-40b8-8be4-7180d00692a6.html>
- **Washington State Standard**, *Washington Democrats abandon property tax hike (Washington State Standard, April 21, 2025)* (News). Sources. Link: ok. <https://washingtonstatestandard.com/2025/04/21/washington-democrats-abandon-property-tax-hike/>
- **Yakima Herald-Republic**, *Seattle’s appetite for new property taxes approaching its legal limit* (News). Sources. Link: blocked to scripts (403). <https://www.yakimaherald.com/news/seattle-s-appetite-for-new-property-taxes-approaching-its-legal-limit/article_77c48458-9ad9-51a6-8615-4cb07ebca280.html>

### West Virginia (`/state/wv/`): 27 sources

**Ballot information**

- **Ballotpedia (Lucy Burns Institute)**, *West Virginia 2026 ballot measures* (Ballot information). Sources. Link: ok. <https://ballotpedia.org/West_Virginia_2026_ballot_measures>
- **Ballotpedia News**, *Ballotpedia: voters in seven states to decide 13 property tax measures (Aug. 2026)* (Ballot information). Sources. Also cited by TN, TX, UT, VA, WA, WI, WY. Link: ok. <https://news.ballotpedia.org/2026/08/27/voters-in-seven-states-to-decide-13-property-tax-measures-in-2026/>

**Bills & legislative documents**

- **West Virginia Legislature**, *SB 144 (2026) bill history* (Bills & legislative documents). Sources. Link: ok. <https://www.wvlegislature.gov/Bill_Status/Bills_history.cfm?input=144&year=2026&sessiontype=RS&btype=bill>
- **West Virginia Legislature**, *SB 167 (2026) bill history* (Bills & legislative documents). Sources. Link: ok. <https://bills.wvlegislature.gov/bill/history/2026/RS/SB167>
- **West Virginia Legislature**, *SB 724 (2025) bill history* (Bills & legislative documents). Sources. Link: ok. <https://www.wvlegislature.gov/Bill_Status/Bills_history.cfm?input=724&year=2025&sessiontype=RS&btype=bill>
- **West Virginia Legislature**, *West Virginia Constitution* (Bills & legislative documents). Sources. Link: ok. <https://www.wvlegislature.gov/WVCODE/WV_CON.cfm>
- **West Virginia Legislature (code)**, *W. Va. Code §11-8-16 (excess levy elections)* (Bills & legislative documents). Sources. Link: ok. <https://code.wvlegislature.gov/11-8-16/>
- **West Virginia Legislature (code)**, *W. Va. Code §11-8-6e (county and municipal rollback)* (Bills & legislative documents). Sources. Link: ok. <https://code.wvlegislature.gov/11-8-6E/>
- **West Virginia Legislature (code)**, *W. Va. Code §11-8-6f (school levy rollback)* (Bills & legislative documents). Sources. Link: ok. <https://code.wvlegislature.gov/11-8-6F/>
- **West Virginia Legislature (code)**, *W. Va. Code §11-8-6g* (Bills & legislative documents). Sources. Link: ok. <https://code.wvlegislature.gov/11-8-6G/>

**Federal government & data**

- **U.S. Census Bureau**, *Census Bureau, State and Local Government Finances, FY2022 (Table 1)* (Federal government & data). Sources. Also cited by AL, AR, IA, KS, KY, LA, MA, MD, ME, MI, MN, MO, MS, MT, NC, ND, NE, NH, NJ, NM, NV, NY, OH, OK, OR, PA, RI, SC, SD, TN, TX, UT, VA, VT, WA, WI, WY. Link: ok. <https://www2.census.gov/programs-surveys/gov-finances/tables/2022/22slsstab1.xlsx>

**Free-market analysis**

- **Americans for Prosperity-West Virginia**, *Americans for Prosperity West Virginia Steps Up Ballot Measure and Candidate Engagement* (Free-market analysis; September 21, 2022). What taxpayer groups say. Link: ok. <https://americansforprosperity.org/press-release/americans-for-prosperity-west-virginia-steps-up-ballot-measure-and-candidate-engagement/>
- **Americans for Prosperity-West Virginia**, *WTAS: Historic Tax Reform for West Virginians* (Free-market analysis; February 15, 2023). What taxpayer groups say. Link: ok. <https://americansforprosperity.org/press-release/wtas-historic-tax-reform-for-west-virginians/>
- **Cardinal Institute for West Virginia Policy**, *Amendment 2: What You Need To Know* (Free-market analysis; September 29, 2022). What taxpayer groups say, Sources. Link: ok. <https://cardinalinstitute.com/amendment-2-what-you-need-to-know/>
- **Cardinal Institute for West Virginia Policy**, *How K-12 Funding Works in West Virginia* (Free-market analysis; February 17, 2026). What taxpayer groups say. Link: ok. <https://cardinalinstitute.com/research/how-k-12-funding-works-in-west-virginia/>
- **Cardinal Institute for West Virginia Policy**, *Keep the Receipt for Tax Rebates* (Free-market analysis; February 17, 2023). What taxpayer groups say, Sources. Link: ok. <https://cardinalinstitute.com/tax-debates-and-tax-rebates/>
- **Tax Foundation**, *Good Policy Leads to More Tax Cuts for West Virginia* (Free-market analysis; July 26, 2024). What taxpayer groups say. Link: ok. <https://taxfoundation.org/blog/west-virginia-tax-cuts/>
- **Tax Foundation**, *West Virginia Lawmakers Reach Deal on Tax Relief* (Free-market analysis; March 1, 2023). What taxpayer groups say. Link: ok. <https://taxfoundation.org/blog/west-virginia-tax-relief/>
- **Tax Foundation**, *West Virginia Voters Will Determine the Scope of Potential State Tax Reform* (Free-market analysis; October 12, 2022). What taxpayer groups say. Link: ok. <https://taxfoundation.org/blog/west-virginia-amendment-2/>
- **West Virginia Senate (Republican majority)**, *Senate Releases Comprehensive Plan to Provide Tax Relief to West Virginians* (Free-market analysis; February 8, 2023). What taxpayer groups say. Link: ok. <https://home.wvlegislature.gov/senate-releases-comprehensive-plan-to-provide-tax-relief-to-west-virginians/>

**News**

- **WCHS (Charleston, W.Va.)**, *School excess, public library levies approved in Kanawha County* (News). Sources. Link: ok. <https://wchstv.com/news/local/school-excess-public-library-levies-approved-in-kanawha-county>
- **WV MetroNews**, *Vehicle Tax Credit Confusion* (News). Sources. Link: ok. <https://wvmetronews.com/2023/07/25/vehicle-tax-credit-confusion/>
- **Yahoo News (syndicated)**, *County, municipalities, BOE 'lay the levy' for the 2026 fiscal year* (News). Sources. Link: ok. <https://www.yahoo.com/news/county-municipalities-boe-lay-levy-023400449.html>

**Research & associations**

- **Lincoln Institute of Land Policy**, *Lincoln Institute, truth in taxation summary tables (2024)* (Research & associations). Sources. Also cited by DE, GA, IA, IL, KY, MD, MI, MN, MO, NC, ND, NE, NM, NV, NY, OH, OK, OR, PA, RI, TN, TX, UT, VA, VT. Link: ok. <https://www.lincolninst.edu/app/uploads/2024/10/truth_in_taxation_2024.xlsx>
- **West Virginia Center on Budget and Policy**, *LIVE BLOG: WVPB Follows The 2026 Primary Election* (Research & associations). Sources. Link: ok. <https://wvpolicy.org/live-blog-wvpb-follows-the-2026-primary-election/>
- **West Virginia Center on Budget and Policy**, *Voters in 10 Counties Have the Opportunity to Support Their Public Schools May 12* (Research & associations). Sources. Link: ok. <https://wvpolicy.org/voters-in-10-counties-have-the-opportunity-to-support-their-public-schools-may-12/>

**State government**

- **West Virginia Tax Division**, *Tax Division: income tax credits for property taxes paid* (State government). Sources. Link: ok. <https://tax.wv.gov/Individuals/Pages/IncomeTaxCreditsForPropertyTaxesPaid.aspx>

### Wisconsin (`/state/wi/`): 24 sources

**Ballot information**

- **Ballotpedia (Lucy Burns Institute)**, *Wisconsin 2026 ballot measures* (Ballot information). Sources. Link: ok. <https://ballotpedia.org/Wisconsin_2026_ballot_measures>
- **Ballotpedia News**, *Ballotpedia: voters in seven states to decide 13 property tax measures (Aug. 2026)* (Ballot information). Sources. Also cited by TN, TX, UT, VA, WA, WV, WY. Link: ok. <https://news.ballotpedia.org/2026/08/27/voters-in-seven-states-to-decide-13-property-tax-measures-in-2026/>

**Constitution & statutes**

- **Wisconsin State Legislature**, *Wis. Stat. §66.0602 (municipal and county levy limits)* (Constitution & statutes). Sources. Link: no response. <https://docs.legis.wisconsin.gov/statutes/statutes/66/vi/0602>

**Federal government & data**

- **U.S. Census Bureau**, *Census Bureau, State and Local Government Finances, FY2022 (Table 1)* (Federal government & data). Sources. Also cited by AL, AR, IA, KS, KY, LA, MA, MD, ME, MI, MN, MO, MS, MT, NC, ND, NE, NH, NJ, NM, NV, NY, OH, OK, OR, PA, RI, SC, SD, TN, TX, UT, VA, VT, WA, WV, WY. Link: ok. <https://www2.census.gov/programs-surveys/gov-finances/tables/2022/22slsstab1.xlsx>

**Free-market analysis**

- **Americans for Prosperity-Wisconsin**, *AFP-WI: Crowley's 'Affordability' Ad Omits the $12 Million Property Tax Increase in His Own Budget* (Free-market analysis; August 21, 2026). What taxpayer groups say. Link: ok. <https://americansforprosperity.org/press-release/afp-wi-crowleys-affordability-ad-omits-the-12-million-property-tax-increase-in-his-own-budget/>
- **Badger Institute**, *Badger Institute urges 'no' vote on MPS referendum* (Free-market analysis; March 14, 2024). What taxpayer groups say, Sources. Link: ok. <https://www.badgerinstitute.org/badger-institute-urges-no-vote-on-mps-referendum/>
- **Badger Institute**, *Governor Evers' property tax relief plan fails to constrain property tax growth* (Free-market analysis; January 21, 2026). What taxpayer groups say. Link: ok. <https://www.badgerinstitute.org/governor-evers-property-tax-relief-plan-fails-to-constrain-property-tax-growth/>
- **Badger Institute**, *How a development tool can increase property taxes* (Free-market analysis; August 20, 2026). What taxpayer groups say, Sources. Link: ok. <https://www.badgerinstitute.org/how-a-development-tool-can-increase-property-taxes/>
- **Badger Institute**, *School levy tax credits reward big spenders at the expense of frugal districts* (Free-market analysis; February 19, 2026). What taxpayer groups say. Link: ok. <https://www.badgerinstitute.org/school-levy-tax-credits-reward-big-spenders-at-the-expense-of-frugal-districts/>
- **Institute for Reforming Government**, *Court Watch: Property Taxes Could Skyrocket if Supreme Court Overturns Act 10* (Free-market analysis; February 5, 2025). What taxpayer groups say. Link: ok. <https://reforminggovernment.org/court-watch-property-taxes-could-skyrocket-if-supreme-court-overturns-act-10/>
- **Institute for Reforming Government**, *Decoupling vote has IRG talking about property taxes, again* (Free-market analysis; January 27, 2026). What taxpayer groups say, Sources. Link: ok. <https://reforminggovernment.org/decoupling-vote-has-irg-talking-about-property-taxes-again/>
- **MacIver Institute**, *On the Ballot: City and Village Referendums* (Free-market analysis; January 29, 2025). What taxpayer groups say. Link: ok. <https://www.maciverinstitute.com/research/on-the-ballot-city-and-village-referendums>
- **Wisconsin Institute for Law & Liberty**, *Analysis: Property Taxes in Wisconsin are Heating Up!* (Free-market analysis; September 2, 2026). What taxpayer groups say. Link: ok. <https://will-law.org/analysis-property-taxes-in-wisconsin-are-heating-up/>
- **Wisconsin Institute for Law & Liberty**, *Wisconsin's Referendum Process Results in Misleading Tax Increases, Leaves Voters in the Dark* (Free-market analysis; April 9, 2024). What taxpayer groups say. Link: ok. <https://will-law.org/wisconsins-referendum-process-results-in-misleading-tax-increases-leave-voters-in-the-dark/>
- **Wisconsin Senate President Mary Felzkowski (R-Tomahawk)**, *Felzkowski Responds to Court Upholding Evers' 400 Year Property Tax Increase* (Free-market analysis; April 18, 2025). What taxpayer groups say. Link: no response. <https://legis.wisconsin.gov/senate/12/Felzkowski/media/i3hjvqyr/20250418-400-year-veto-upheld.pdf>

**Free-market groups & GOP caucuses**

- **Badger Institute**, *Failure of tax-and-schools deal offers chance to do better* (Free-market groups & GOP caucuses; May 14, 2026). What taxpayer groups say, Sources. Link: ok. <https://www.badgerinstitute.org/failure-of-tax-and-schools-deal-offers-chance-to-do-better/>

**News**

- **BizTimes Milwaukee**, *Report: School funding gaps widen as referendum approval rates slip* (News). Sources. Link: ok. <https://biztimes.com/report-school-funding-gaps-widen-as-referendum-approval-rates-slip/>
- **Spectrum News 1**, *Support for Wisconsin school referenda continues to weaken* (News). Sources. Link: ok. <https://spectrumnews1.com/wi/milwaukee/news/2026/05/18/support-for-school-referenda-weakens>
- **TMJ4 (Milwaukee)**, *Voters approve $252 million referendum for Milwaukee Public Schools* (News). Sources. Link: ok. <https://www.tmj4.com/america-votes/voters-approve-252-million-referendum-for-milwaukee-public-schools>
- **Wisconsin Examiner**, *Wisconsin voters pass two of three constitutional amendments (Nov. 4, 2026)* (News). Sources. Link: ok. <https://wisconsinexaminer.com/2026/11/04/wisconsin-voters-pass-two-of-three-constitutional-amendments/>
- **WXPR (Rhinelander)**, *Study finds Wisconsin voters approved a record number of school referenda* (News). Sources. Link: ok. <https://www.wxpr.org/election/2024-11-14/study-finds-wisconsin-voters-approved-a-record-number-of-school-referenda>

**Research & associations**

- **Stafford Rosenbaum (law firm)**, *Stafford Rosenbaum: Supreme Court upholds the 400-year veto* (Research & associations). Sources. Link: ok. <https://www.staffordlaw.com/blog/litigation/wisconsin-supreme-court-upholds-governors-400-year-veto-and-affirms-expansive-partial-veto-power/>

**State government**

- **Wisconsin Department of Revenue**, *Department of Revenue: levy limit FAQs* (State government). Sources. Link: ok. <https://www.revenue.wi.gov/Pages/FAQS/slf-levy.aspx>
- **Wisconsin Department of Revenue**, *Department of Revenue: state school levies credit (2025)* (State government). Sources. Link: ok. <https://www.revenue.wi.gov/DORReports/School_Levy_Paper_2025.pdf>

### Wyoming (`/state/wy/`): 24 sources

**Ballot information**

- **Ballotpedia (Lucy Burns Institute)**, *Wyoming 2026 ballot measures* (Ballot information). Sources. Link: ok. <https://ballotpedia.org/Wyoming_2026_ballot_measures>
- **Ballotpedia News**, *Ballotpedia: Initiative 1 qualifies for the ballot (Jan. 2025)* (Ballot information). Sources. Link: ok. <https://news.ballotpedia.org/2025/01/08/wyoming-voters-to-decide-on-ballot-initiative-to-exempt-50-of-home-property-value-from-taxes-the-first-initiative-to-appear-on-the-states-ballot-in-30-years/>
- **Ballotpedia News**, *Ballotpedia: voters in seven states to decide 13 property tax measures (Aug. 2026)* (Ballot information). Sources. Also cited by TN, TX, UT, VA, WA, WI, WV. Link: ok. <https://news.ballotpedia.org/2026/08/27/voters-in-seven-states-to-decide-13-property-tax-measures-in-2026/>

**Bills & legislative documents**

- **Wyoming Legislature**, *2024 HB 45 (Enrolled Act 54): 4% residential assessment cap* (Bills & legislative documents). Sources. Link: ok. <https://wyoleg.gov/2024/Enroll/HB0045.pdf>
- **Wyoming Legislature**, *2025 SF 69 (Enrolled Act 60): 25% homeowner exemption* (Bills & legislative documents). Sources. Link: ok. <https://wyoleg.gov/2025/Enroll/SF0069.pdf>
- **Wyoming Legislature**, *2026 HB 45 (Enrolled Act 23): long-term homeowner exemption* (Bills & legislative documents). Sources. Link: ok. <https://wyoleg.gov/2026/Enroll/HB0045.pdf>
- **Wyoming Legislature**, *Legislative digest of 2026 HB 45* (Bills & legislative documents). Sources. Link: ok. <https://wyoleg.gov/2026/Digest/HB0045.pdf>

**Federal government & data**

- **U.S. Census Bureau**, *Census Bureau, State and Local Government Finances, FY2022 (Table 1)* (Federal government & data). Sources. Also cited by AL, AR, IA, KS, KY, LA, MA, MD, ME, MI, MN, MO, MS, MT, NC, ND, NE, NH, NJ, NM, NV, NY, OH, OK, OR, PA, RI, SC, SD, TN, TX, UT, VA, VT, WA, WI, WV. Link: ok. <https://www2.census.gov/programs-surveys/gov-finances/tables/2022/22slsstab1.xlsx>

**Free-market analysis**

- **Common Sense Institute**, *Iowa Leads the Nation in Property Tax Relief: Ranking State Reforms of the Past Decade* (Free-market analysis; August 6, 2026). What taxpayer groups say, Sources. Also cited by CO, GA, IA, IN, NE, NJ, OH, SD, TX. Link: ok. <https://commonsenseinstituteus.org/iowa/research/iowa-leads-the-nation-in-property-tax-relief-ranking-state-reforms-of-the-past-decade/>
- **Mountain States Policy Center**, *Ballot Guide 2026: Wyoming's Initiative 1 (Property taxes)* (Free-market analysis; October 6, 2026). What taxpayer groups say. Link: ok. <https://www.mountainstatespolicy.org/post/ballot-guide-2026-wyoming-s-initiative-1>
- **Mountain States Policy Center**, *Wyoming property tax relief law won’t stop bills from rising* (Free-market analysis; April 3, 2025). What taxpayer groups say. Link: ok. <https://www.mountainstatespolicy.org/post/wyoming-property-tax-relief-law-won-t-stop-bills-from-rising>
- **Republican Party of Wyoming (state party)**, *Wyoming Republican Party backs property tax cut ballot initiative* (Free-market analysis; September 22, 2026). What taxpayer groups say. Link: HTTP 500. <https://www.wyomingnews.com/news/elections/wyoming-republican-party-backs-property-tax-cut-ballot-initiative/article_a8dff312-4616-467c-a20b-7c7dd3c1ea22.html>
- **Tax Foundation**, *Wyoming Voters to Consider Property Tax Changes, but Sound Property Tax Relief Is Not on the Ballot* (Free-market analysis; September 12, 2024). What taxpayer groups say. Link: ok. <https://taxfoundation.org/blog/wyoming-property-tax-ballot-measure/>
- **Wyoming Freedom Caucus (Republican legislative caucus)**, *Wyoming Freedom Caucus calls for more tax cuts* (Free-market analysis; November 3, 2025). What taxpayer groups say. Link: ok. <https://newslj.com/wyoming-freedom-caucus-calls-more-tax-cuts>
- **Wyoming Liberty Group**, *WY 2026 HJ 4 - Residential Property Tax Value – Constitutional Amendment* (Free-market analysis; February 11, 2026). What taxpayer groups say, Sources. Link: ok. <https://wyliberty.org/blog/political-perspectives/wy-2026-hj-4-residential-property-tax-value-constitutional-amendment>
- **Wyoming Liberty Group**, *WY 2026 SF 39 - Long-Term Homeowner Tax Exemption - Sunset Repeal* (Free-market analysis; February 11, 2026). What taxpayer groups say. Link: ok. <https://wyliberty.org/blog/political-perspectives/wy-2026-sf-39-long-term-homeowner-tax-exemption-sunset-repeal>
- **Wyoming Taxpayers Association**, *REFORM, DON’T BREAK: Wyoming Taxpayers Association Opposes Prop 1* (Free-market analysis; September 30, 2026). What taxpayer groups say. Link: ok. <https://wyotax.org/reform-dont-break-wyoming-taxpayers-association-opposes-prop-1/>

**News**

- **Cowboy State Daily**, *Cowboy State Daily: voters reject Proposition 1 (Nov. 3, 2026)* (News). Sources. Link: ok. <https://cowboystatedaily.com/2026/11/03/voters-reject-proposition-1-to-cut-wyoming-property-tax-50/>
- **Cowboy State Daily**, *Judge Orders Wyoming Board Of Equalization To Enforce 4% Property Tax Cap — For Now* (News). Sources. Link: ok. <https://cowboystatedaily.com/2026/06/19/judge-orders-wyoming-board-of-equalization-to-enforce-4-property-tax-cap-for-now/>
- **WTOP (Washington)**, *Wyoming local governments’ ability to collect property taxes in limbo due to uncertainty over 4% cap* (News). Sources. Link: ok. <https://wtop.com/news/2026/06/wyoming-local-governments-ability-to-collect-property-taxes-in-limbo-due-to-uncertainty-over-4-cap/>
- **WyoFile**, *WyoFile: Equalization board agrees to apply tax cap while legal battle unfolds (July 2026)* (News). Sources. Link: ok. <https://wyofile.com/equalization-board-agrees-to-apply-tax-cap-while-legal-battle-unfolds/>
- **Wyoming Tribune Eagle**, *Seven property tax bills killed on introduction so far* (News). Sources. Link: HTTP 500. <https://www.wyomingnews.com/rawlinstimes/seven-property-tax-bills-killed-on-introduction-so-far/article_3d1fbbd2-f501-47d8-b755-29808c24a59e.html>

**Other**

- **Wyoming Secretary of State**, *Secretary of State: 2026 statewide ballot propositions* (Other). Sources. Link: HTTP 503. <https://sos.wyo.gov/Elections/Docs/2026/2026_Statewide_Ballot_Propositions.pdf>

**Research & associations**

- **AARP**, *AARP Wyoming: property tax relief from the 2025 session* (Research & associations). Sources. Link: ok. <https://www.aarp.org/states/wyoming/property-tax-relief-from-the-2025-legislative-session/>

## 5. Legal authorities by state and rule

The guide records the constitutional provisions, statutes and session laws behind each rule in a field the live state pages do not display (the rule rows show the status and explanation only). They appear on screen only in lab layout 3 (`/lab/fl-3/`, `/lab/hi-3/`, `/lab/ne-3/`). Most are also linked from the state's Sources list under Constitution & statutes.


**Alabama**

- Assessment cap: Code of Ala. §40-7-2.2 (Act 2024-344, HB 73, signed May 2024).
- Homestead exemption: Code of Ala. §§40-9-19 to 40-9-21.
- Rate cap: Ala. Const. §217 (Amendment 373, "Lid Bill," ratified Nov. 1978); §§214-216; §269.08 (Amendment 778, 2006, 10-mill school minimum).
- State subsidies: Ala. Code § 40-9-1; HB 543 (2025 Reg. Sess.); Ala. Admin. Code r. 810-4-1-.14; Ala. Code § 16-13-231.
- Supermajority: Ala. Const. §269 (three-fifths); §269.01; §217(f).

**Alaska**

- Homestead exemption: AS 29.45.030(e); AS 29.45.050, including (dd)-(ee) added by ch. 25, SLA 2026 (HB 13).
- Levy limit: AS 29.45.090, 29.45.100 (enacted 1972; sliding schedule since 2014); Alaska Taxable 2025, pp. 8, 29-31.
- Rate cap: AS 29.45.090; AS 29.45.590 (second-class cities); AS 29.45.100 (debt excluded).
- Spending limit: Anchorage Municipal Charter §14.03; Anchorage Municipal Code 12.25.
- Statewide property tax: AS 43.56.010; 15 AAC 56.050.
- State subsidies: AS 29.45.030(e); AS 29.45.030(g); AS 14.17.410; AS 29.60.850.

**Arizona**

- Assessment cap: Ariz. Const. art. IX §18(3)-(7) (Prop 117, approved Nov. 2012; senior freeze, Prop 104, 2000); A.R.S. §42-13301 et seq.
- Credits and circuit breakers: A.R.S. §15-972; §43-1072.
- Homestead exemption: Ariz. Const. art. IX §2.1-2.2; A.R.S. §42-11111.
- Levy limit: Ariz. Const. art. IX §19 (1980; amended by Prop 101, 2006); A.R.S. §42-17051; A.R.S. §48-807 (fire districts).
- November ballot: A.R.S. §16-204(F)(4) (and parallel paragraphs).
- Rate cap: Ariz. Const. art. IX §18(1)-(2) (1980); A.R.S. §15-972(E), (K).
- Rollback: A.R.S. §41-1276; §42-17051; §42-17107.
- Spending limit: Ariz. Const. art. IX §20 (cities, towns, counties; 1980) and §21 (schools, community colleges; Prop 109, 1980).
- State subsidies: Ariz. Const. art. IX, § 18; A.R.S. § 15-972; A.R.S. § 41-1276; JLBC FY2027 Appropriations Report (Department of Education).
- Supermajority: Ariz. Const. art. IX §20(2), (6); §21(3); A.R.S. §42-17107(A)(4); §41-1276(G).
- Truth in taxation: A.R.S. §42-17107; §15-1461.01; §15-905.01; §41-1276(E)-(G).

**Arkansas**

- Assessment cap: Ark. Const. amend. 79 (approved Nov. 2000); Ark. Code Ann. §26-26-1123; Act 410 of 2025; DFA Assessment Coordination Division.
- Credits and circuit breakers: Ark. Code Ann. §26-26-1118.
- Homestead exemption: Ark. Const. amend. 79; Ark. Code Ann. §26-26-1118.
- Levy limit: Ark. Const. amend. 59 (ratified 1980, 649,307 to 152,629), as modified by amend. 74 (1996) and amend. 79 (2000).
- Rate cap: Ark. Const. art. 12 §4 (cities) and art. 16 §9 (counties), with later amendments authorizing library, road and pension millage; amend. 74 (25-mill school minimum).
- Statewide property tax: Ark. Const. amend. 74 (1996).
- State subsidies: Ark. Const. amend. 79; Ark. Code Ann. §§ 26-26-1118, 26-26-310; Act 330 of 2025; Act 174 of 2026; DFA Fiscal Impact Statement, HB1103 (2026).

**California**

- Assessment cap: Cal. Const. art. XIII A §2 (Prop 13, June 1978, 64.8% yes); Props 58 (1986), 193 (1996), 60/90 (1986/1988), 19 (2020); Rev. & Tax. Code §§60-69.5.
- Homestead exemption: Cal. Const. art. XIII §3(k); Rev. & Tax. Code §§218, 205.5.
- November ballot: Cal. Const. art. XIII C §2(b) (Prop 218, 1996).
- Rate cap: Cal. Const. art. XIII A §1 (Prop 13, 1978); Prop 46 (1986); Prop 39 (2000).
- Spending limit: Cal. Const. art. XIII B, incl. §9(c) (Prop 4, 1979; amended by Prop 111, 1990).
- State subsidies: Cal. Const. art. XIII, §§ 3(k), 25; Rev. & Tax. Code § 218; Gov. Code §§ 16120-16122; 2026-27 Enacted Budget, 9100 Tax Relief.
- Supermajority: Cal. Const. art. XIII A §§3-4; art. XIII C §2 (Prop 218, 1996); art. XVI §18.

**Colorado**

- Assessment cap: C.R.S. 39-1-104, 39-1-104.2 (as amended by HB24B-1001, 2024).
- Credits and circuit breakers: C.R.S. 39-31-101 et seq.
- Homestead exemption: Colo. Const. art. X §3.5 (Referendum A, 2000).
- Levy limit: Colo. Const. art. X §20(7)(c); C.R.S. 29-1-1701 to 1703; C.R.S. 29-1-301.
- November ballot: Colo. Const. art. X §20(3)(a).
- Rate cap: Colo. Const. art. X §20(4)(a); C.R.S. 22-54-106; HB21-1164.
- Spending limit: Colo. Const. art. X §20 (TABOR, 1992).
- Statewide property tax: Colo. Const. art. X §20(8)(a).
- State subsidies: Colo. Const. art. X, § 3.5; C.R.S. §§ 39-3-119.5, 39-3-207, 39-3-210; HB21-1312; HB24B-1001; SB26-116; HB26-1171.

**Connecticut**

- Assessment cap: Conn. Gen. Stat. §12-62a (70% ratio); §12-62c (phase-in option, 1987).
- Credits and circuit breakers: Conn. Gen. Stat. §12-170aa; §12-704c; §12-170d.
- Homestead exemption: Conn. Gen. Stat. §12-81oo (2024); PA 26-68 (SB 1, 2026), §§224-225.
- Rate cap: Conn. Gen. Stat. §12-71e (as amended by PA 22-118).
- Spending limit: Conn. Gen. Stat. §4-66l(f) (PA 15-244 §207, 2015; amended by PA 17-2, June Special Session 2017); PA 25-3 (2025); PA 26-68 (SB 1, 2026), §175.
- State subsidies: CGS §§ 4-66l, 12-71e, 12-18b, 12-20a; OFA FY 26 and FY 27 Budget, Part V Municipal Aid; OFA FY 27 Connecticut Budget Revisions (PA 26-68).

**Delaware**

- Assessment cap: Del. Code tit. 9 ch. 83; HB 62 (2023).
- Credits and circuit breakers: Delaware Senior School Property Tax Credit program (Department of Finance).
- Homestead exemption: 14 Del. C. §1902 (exemption amounts updated after reassessment); HB 159 (2025).
- Levy limit: 9 Del. C. §8002(c)-(e); 14 Del. C. §1916(b) (as amended 2025-2026).
- Rate cap: 14 Del. C. §§602(e), 1902(b), 1903, 1914(b), 1916.
- State subsidies: 14 Del. C. § 1917; SB 335 (FY2027 Appropriations Act), § 1 (OMB 10-02-11) and § 69.
- Truth in taxation: 9 Del. C. §8002(e); 22 Del. C. §1105.

**Florida**

- Assessment cap: Fla. Const. art. VII §4(d) (Save Our Homes, approved 1992, effective 1995) and §4(g)-(h) (Amendment 1, 2008; made permanent by Amendment 2, 2018); Fla. Stat. §193.155.
- Homestead exemption: Fla. Const. art. VII §6; Fla. Stat. §196.031.
- Levy limit: Fla. Stat. §200.065(5); §200.185; SB 4-F (2026).
- November ballot: Fla. Stat. §1011.73(3); §200.091; §212.055(10); §97.021(17).
- Rate cap: Fla. Const. art. VII §9(b); Fla. Stat. §1011.71.
- Statewide property tax: Fla. Const. art. VII §1(a); Fla. Stat. §1011.62, 1011.71(1).
- State subsidies: ss. 218.12, 218.125, 218.136 and 218.67, F.S. (reenacted in part by ch. 2026-240, Laws of Fla.); EDR, Property Taxes: Fiscally Constrained Counties (Sept. 2025).
- Supermajority: Fla. Stat. §200.065(5); Fla. Const. art. VII §19.
- Truth in taxation: Fla. Stat. §§200.065, 200.069.

**Georgia**

- Assessment cap: HB 581 (2024), HB 92 (2025) and SB 33 (signed May 11, 2026); Georgia DOR Rule 560-11-2-.32 (CPI-U index); DOR Informational Bulletin 2025-01.
- Homestead exemption: O.C.G.A. §48-5-44; HB 581 (2024).
- Rate cap: Ga. Const. art. VIII §VI ¶I.
- Statewide property tax: HB 386 (2012).
- State subsidies: Ga. Const. art. VII, § II-A; HB 973 (AFY2026), Homeowner Tax Relief Grants; O.C.G.A. § 48-5-7.7 and ch. 48-5A; HB 974 (FY2027), Department of Revenue, Forestland Protection Grants.
- Truth in taxation: O.C.G.A. §48-5-32.1 (enacted 1999; amended by HB 581, 2024).

**Hawaii**

- Levy limit: Haw. Const. art. VIII §3.
- State subsidies: Haw. Const. art. VIII, §3; Act 1, SLH 2021 First Special Session (HRS ch. 237D).

**Idaho**

- Credits and circuit breakers: Idaho Code §63-701 et seq.
- Homestead exemption: Idaho Code §63-602G.
- Levy limit: Idaho Code §63-802 (1995 limit; tightened by HB 389, 2021; HB 959, Session Law ch. 316, signed April 10, 2026).
- November ballot: Idaho Code §34-106.
- Rate cap: Idaho Code §50-235 (cities); §63-805 (counties); §33-802 (schools).
- State subsidies: Idaho Code §§33-911, 63-724, 63-602KK, 63-602EE, 63-3638(11), (13), (15), (18); HB 292 (2023); HB 304 (2025, ch. 175); HB 636 (2026, ch. 32); State Tax Commission, Market Values and Property Taxes for 2025 (Dec. 22, 2025).
- Supermajority: Idaho Const. art. VIII §3; Idaho Code §63-802(1)(g)-(h).

**Illinois**

- Assessment cap: 35 ILCS 200/15-172 (senior freeze; P.A. 104-0452, 2025); 35 ILCS 200/15-177 (long-time occupant).
- Credits and circuit breakers: 35 ILCS 5/208.
- Homestead exemption: 35 ILCS 200/15-175, 15-170, 15-168, 15-180.
- Levy limit: 35 ILCS 200/18-185 to 18-245 (P.A. 87-17, 1991 collar counties; extended to Cook County 1994).
- November ballot: 10 ILCS 5/28-2.
- Rate cap: 35 ILCS 200/18-* and the enabling act of each district type; Ill. Const. art. VII §6.
- State subsidies: Ill. Const. art. IX, §5(c); 35 ILCS 5/201(c)-(d); 30 ILCS 115/12; 105 ILCS 5/2-3.170; P.A. 100-465 (2017); P.A. 104-0466.
- Supermajority: Ill. Const. art. VII §6(g).
- Truth in taxation: 35 ILCS 200/18-55 to 18-100 (1981).

**Indiana**

- Assessment cap: IC 6-1.1-20.6-8.5 (over-65 circuit breaker).
- Credits and circuit breakers: IC 6-1.1-20.6 (IC 6-1.1-20.6-7.7, homestead credit); IC 6-1.1-49 (county option credit, eff. July 1, 2023); SEA 1-2025; SEA 163-2026.
- Homestead exemption: IC 6-1.1-12-37 (standard deduction); IC 6-1.1-12-37.5 (supplemental); IC 6-1.1-12-47 (2% cap property); SEA 1-2025, sections 44, 45 and 52; HEA 1427-2025; HEA 1210-2026.
- Levy limit: IC 6-1.1-18.5-2 and -3 (civil units); IC 20-46-8 (school operations fund); HEA 1499-2023; SEA 1-2025 (P.L. 68-2025); State Budget Agency MLGQ memos (July 2025; July 2026).
- November ballot: IC 3-10-9-3; IC 6-1.1-20-3.1, -3.5, -3.6 (SEA 1-2025, sections 1 and 65-70).
- Rate cap: Ind. Const. art. 10 §1 (amended Nov. 2010); IC 6-1.1-20.6 (HEA 1001-2008, caps phased in 2009-2010).
- Spending limit: IC 6-1.1-17-16 (state certification).
- State subsidies: HEA 1001-2008; SEA 1-2025; IC 6-6-5.5-20.
- Supermajority: IC 6-1.1-20; IC 20-46-1.

**Iowa**

- Assessment cap: Iowa Code §441.21(4)–(5) (as amended 2013 SF 295 and 2026 SF 2472).
- Credits and circuit breakers: Iowa Code ch. 425, subch. II (§425.16–.40); ch. 425A.
- Homestead exemption: Iowa Code §425.1, §425.1A (SF 2472, 2026); HF 718 (2023) Div. V (65+); §426A.11 (military).
- Levy limit: Iowa Code §331.423 (counties), §384.1 (cities), §444.25 (rate-limited levies), as amended by SF 2472 (2026) and HF 718 (2023 Acts, ch. 71).
- November ballot: Iowa Code §75.1; §39.2(4).
- Rate cap: Iowa Code §384.1 (cities); §331.423 (counties); §257.3 (school foundation levy, as amended by SF 2472, 2026).
- Rollback: Iowa Code §441.21; §384.1; §331.423; §444.25.
- Spending limit: Iowa Code ch. 257 (school foundation formula); §24.35 (reserve limit, SF 2472, 2026).
- Statewide property tax: Iowa Code §257.3.
- State subsidies: Iowa Code §§257.16B, 425.1, 441.21(5)(e), chs. 425A and 426; SF 2472 (2026) Divs. V, XX and XXIV; LSA Fiscal Note on SF 2472 (final, July 15, 2026).
- Supermajority: Iowa Code §75.1 (60% for bonds); §384.15A (repealed).
- Truth in taxation: Iowa Code §24.2A (HF 718, 2023; amended by SF 2472, 2026); Iowa Code §384.15A (repealed 2023).
- Use restrictions: Iowa Code chs. 331, 384, 298; §444.26 (SF 2472, 2026).

**Kansas**

- Assessment cap: Kan. Const. art. 11 §1.
- Credits and circuit breakers: K.S.A. 79-4501 et seq. (Homestead Property Tax Refund Act).
- Homestead exemption: K.S.A. 79-201x.
- Levy limit: K.S.A. 79-2925c (tax lid, repealed by SB 13, 2021); K.S.A. 79-2988.
- Rate cap: K.S.A. 72-5142; K.S.A. 76-6b01, 76-6b04 (repealed for tax year 2026 by SB 35, 2025).
- Rollback: K.S.A. 79-2988.
- Spending limit: K.S.A. 72-5143 (LOB); K.S.A. 72-53,113 (capital outlay).
- Statewide property tax: K.S.A. 72-5142(c); K.S.A. 79-201x; SB 35 (2025).
- State subsidies: K.S.A. 79-2959 (LAVTRF); K.S.A. 79-4501 et seq. (homestead refund).
- Truth in taxation: K.S.A. 79-2988 (SB 13, 2021, as amended).
- Use restrictions: Kan. Const. art. 11 §5.

**Kentucky**

- Assessment cap: Ky. Const. §172 (fair cash value).
- Homestead exemption: Ky. Const. §170; KRS 132.810.
- Levy limit: KRS 132.010 (compensating rate), 132.017 (recall), 132.027 (cities, counties, special districts), 160.470 (school districts).
- November ballot: KRS 132.017.
- Rate cap: Ky. Const. §157; KRS 132.020; KRS 160.470(9).
- Rollback: KRS 132.010; 132.020; 132.027; 160.470.
- Schools covered: KRS 160.470; 157.440; 157.621; 160.613.
- Statewide property tax: KRS 132.020.
- State subsidies: KRS 157.440; KRS 157.621; KRS 141.408.
- Truth in taxation: KRS 132.027; KRS 160.470(7)-(8).
- Use restrictions: Ky. Const. §180.

**Louisiana**

- Assessment cap: La. Const. art. VII §18 (incl. §18(F) four-year reappraisal and §18(G) freeze).
- Credits and circuit breakers: La. R.S. 47:6006 (as amended 2024-2025).
- Homestead exemption: La. Const. art. VII §§20, 21.
- Levy limit: La. Const. art. VII §23; La. R.S. 47:1705.
- Rate cap: La. Const. art. VI §§26, 27, 39; art. VIII §13(C); La. R.S. 39:812.
- Rollback: La. Const. art. VII §23(B)-(C); La. R.S. 47:1705.
- Statewide property tax: La. Const. art. VII §19.
- State subsidies: La. Const. art. VII, §26; HB 314 (2026 R.S., Act 905); La. R.S. 47:6006.
- Supermajority: La. Const. art. VII §23(C); La. R.S. 47:1705(B)(1).
- Truth in taxation: La. R.S. 47:1705(B)(2)(c).
- Use restrictions: La. Const. art. VI §§26-27; art. VIII §13(C); La. R.S. 39:812.

**Maine**

- Credits and circuit breakers: 36 M.R.S. §5219-KK.
- Homestead exemption: 36 M.R.S. §§653, 654-A, 683, 685.
- Levy limit: former 30-A M.R.S. §5721-A (LD 1, P.L. 2005, ch. 2), repealed by P.L. 2023, ch. 603 (LD 2102, 2024).
- Spending limit: 30-A M.R.S. §706-A (counties); 20-A M.R.S. §15690 (school budgets above EPS); P.L. 2005, ch. 2 (LD 1).
- Statewide property tax: 36 M.R.S. §1601 et seq.
- State subsidies: 36 M.R.S. §§683, 685, 691-700-B; Maine Revenue Services, 2024 Municipal Valuation Return Statistical Summary.

**Maryland**

- Assessment cap: Md. Code, Tax-Prop. §9-105 (homestead credit); Tax-Prop. title 8 (three-year reassessment and phase-in); SDAT 2026-27 tax rate and homestead credit cap table.
- Credits and circuit breakers: Md. Code, Tax-Prop. §9-104 (homeowners), §9-102 (renters); SB 283 and HB 287 (2024); HB 1330 and HB 1096 (2026).
- Homestead exemption: Md. Code, Tax-Prop. §7-207 (blind; HB 910/SB 911, 2025); §7-208 (disabled veterans; SB 194, 2026); §9-265 (HB 1611, 2026); §9-105.
- Levy limit: county charters (e.g., Montgomery County Charter §305); SB 848 (2012, maintenance of effort).
- Rate cap: Prince George's County Charter (TRIM, 1978; rate limit, 1984); Montgomery County Charter §305; HB 2 (Ch. 277, 2024); SDAT 2026-27 tax rate table.
- Rollback: Md. Code, Tax-Prop. §§2-205, 6-308.
- Spending limit: Md. Code, Educ. §5-234 (maintenance of effort); Montgomery County Charter §305.
- Statewide property tax: State rate set annually by the Board of Public Works; SDAT 2026-27 tax rate table.
- State subsidies: Md. Code, Tax-Prop. §§9-102, 9-103, 9-104; Md. Code, State Fin. & Proc. §16-501; DLS, Analysis of the FY 2027 Maryland Executive Budget, E50C (SDAT).
- Supermajority: Montgomery County Charter §305.
- Truth in taxation: Md. Code, Tax-Prop. §2-205; §6-308 (SB 114, Ch. 531, 2023; HB 133/SB 183, Chs. 71-72, 2025).

**Massachusetts**

- Assessment cap: M.G.L. c. 40, §56 and c. 58, §1A (classification); c. 59, §5C (residential exemption).
- Credits and circuit breakers: M.G.L. c. 62, §6(k); St. 2023, c. 50, §17; DOR TIR 25-7 (Oct. 24, 2025).
- Homestead exemption: M.G.L. c. 59, §§5, 5C.
- Levy limit: M.G.L. c. 59, §21C(f), (g), (i½), (k), (n) (Chapter 580 of the Acts of 1980); M.G.L. c. 44B, §3 (CPA).
- November ballot: M.G.L. c. 59, §21C(i), (m).
- Rate cap: M.G.L. c. 59, §21C(b).
- Rollback: M.G.L. c. 59, §21C.
- State subsidies: G.L. c. 59, §5, cls. 17, 22-22F, 37, 37A, 41, 41B, 41C, 41C½ and 52; FY2027 General Appropriations Act, line item 1233-2000.
- Supermajority: M.G.L. c. 59, §21C(e), (g), (i½), (k).
- Use restrictions: M.G.L. c. 59, §21C; c. 44B.

**Michigan**

- Assessment cap: Mich. Const. art. IX §3; MCL 211.27a (last amended 2016 PA 375); State Tax Commission Bulletin 14 of 2025.
- Credits and circuit breakers: MCL 206.520, 206.522 (Income Tax Act, homestead property tax credit).
- Homestead exemption: MCL 211.7cc (principal residence); MCL 211.7b (disabled veterans); MCL 211.7u (poverty).
- Levy limit: Mich. Const. art. IX §31; MCL 211.34d (Headlee rollback; last amended 2022 PA 240); MCL 211.24e (truth in taxation); State Tax Commission Bulletin 14 of 2025.
- November ballot: MCL 168.641.
- Rate cap: Mich. Const. art. IX §§6, 31; art. IX §3; MCL 117.3.
- Rollback: MCL 211.34d; MCL 211.24e.
- Schools covered: MCL 380.1211; MCL 211.7cc.
- Spending limit: Mich. Const. art. IX §§26, 29.
- Statewide property tax: MCL 211.903 (State Education Tax Act).
- State subsidies: MCL 123.1341 et seq. (Local Community Stabilization Authority Act, 2014 PA 86), esp. MCL 123.1357; 2014 Proposal 1; Michigan Department of Treasury, LCSS revenue schedule.
- Supermajority: Mich. Const. art. IX §3.
- Truth in taxation: MCL 211.24e; MCL 141.412 and 141.436 (1995 PA 40-42).
- Use restrictions: MCL 211.24f (ballot language requirements).

**Minnesota**

- Credits and circuit breakers: Minn. Stat. ch. 290A (incl. §290A.04, subd. 2h); §290.0693 (Laws 2023, ch. 64); ch. 290B; Laws 2026, ch. 128.
- Homestead exemption: Minn. Stat. §273.13, subd. 35 (amended Laws 2023, ch. 64); §273.13, subd. 34.
- Levy limit: Minn. Stat. §§275.70-.74 (expired provisions); House Research Department, "Levy Limits" (December 2024).
- November ballot: Minn. Stat. §126C.17, subd. 11; §205.10, subd. 3a; §205A.05.
- Schools covered: Minn. Stat. §126C.17, subds. 9, 9b; §123B.595.
- Spending limit: Minn. Stat. ch. 126C (school revenue formulas; §126C.17, subd. 9, referendum revenue; subd. 9b, renewal by school board, 2023).
- Statewide property tax: Minn. Stat. §275.025.
- State subsidies: Minn. Stat. §§273.1387, 273.1384, 273.1398; Minn. Stat. §126C.17, subd. 7c, and Laws 2026, ch. 128, art. 4, secs. 2 and 12; Minnesota Management and Budget, End of Session Fund Balance Analysis (June 26, 2026).
- Truth in taxation: Minn. Stat. §275.065 (subd. 3c, a fiscal disparities display rule added in 2024, was repealed in 2025).

**Mississippi**

- Assessment cap: Miss. Const. §112; Miss. Code §27-33-75(2)(c) (as brought forward by HB 4044, 2026).
- Credits and circuit breakers: Miss. Code §27-33-1 et seq.; 2012 inventory tax credit law.
- Homestead exemption: Miss. Code §27-33-1 et seq.
- Levy limit: Miss. Code §§27-39-321, 27-39-323 (counties and municipalities); §§37-57-105, 37-57-107 (school districts).
- Rate cap: Miss. Code §37-57-105; HB 4130 (2024).
- Rollback: Miss. Code §27-39-323; §37-57-107(3).
- State subsidies: Miss. Code §§27-33-77, 27-33-79; §§27-51-101 to 27-51-107; §§37-61-35, 37-57-105; §27-65-75; SB 3090 (2026); Mississippi Department of Revenue, FY2025 Annual Report.
- Supermajority: Miss. Code §37-57-107.
- Truth in taxation: Miss. Code §§27-39-203, 27-39-205.

**Missouri**

- Assessment cap: Mo. Const. art. X §4(b); RSMo 137.115.
- Credits and circuit breakers: RSMo 135.010-135.035.
- Homestead exemption: RSMo 137.1050 (SB 190, 2023); RSMo 137.1055 (SB 3, 2025 special session, effective Sept. 9, 2025).
- Levy limit: Mo. Const. art. X §22(a); RSMo 137.073.
- November ballot: RSMo 115.123.
- Rate cap: Mo. Const. art. X §11(b)-(c).
- Rollback: RSMo 137.073; RSMo 164.013.
- Spending limit: Mo. Const. art. X §§18, 21.
- Statewide property tax: Mo. Const. art. III §38(b); RSMo 209.130.
- State subsidies: RSMo 164.013; RSMo 144.701; RSMo 163.087; HB 2002 (2026), §2.085.
- Supermajority: Mo. Const. art. X §11(c); art. VI §26(b).
- Truth in taxation: RSMo 67.110; RSMo 137.073.

**Montana**

- Assessment cap: Mont. Code Ann. §§15-7-111, 15-6-134; HB 231 (2025).
- Credits and circuit breakers: Mont. Code Ann. §§15-30-2337 to 15-30-2341; HB 222 (2023); HB 231 (2025).
- Homestead exemption: Mont. Code Ann. §§15-6-134, 15-6-405 (homestead rate), 15-6-305 (PTAP), 15-6-311 (disabled veterans).
- Levy limit: Mont. Code Ann. §§15-10-420 (as amended through 2025), 15-10-425.
- November ballot: Mont. Code Ann. §15-10-425(2); Title 13, ch. 1; Title 20, ch. 20.
- Rate cap: Mont. Code Ann. §15-6-134; HB 231 and SB 542 (2025).
- Rollback: Mont. Code Ann. §15-10-420.
- Schools covered: Mont. Code Ann. §§15-10-420(5), 20-9-308, 20-9-353, 20-9-428.
- Spending limit: Mont. Code Ann. §§20-9-308, 20-9-353.
- Statewide property tax: Mont. Code Ann. §§20-9-331, 20-9-333, 20-9-360, 15-10-109.
- State subsidies: MCA 15-1-121, 15-1-123, 15-1-124, 15-6-138; Ch. 411, L. 2011; Ch. 396, L. 2013; Ch. 506, L. 2021; Ch. 45, L. 2023; Ch. 767, L. 2025.
- Supermajority: Mont. Code Ann. §§20-9-428, 15-10-425.
- Use restrictions: Mont. Code Ann. §15-10-425(2).

**Nebraska**

- Assessment cap: Neb. Const. art. VIII §1; Neb. Rev. Stat. §§77-201, 77-1344.
- Credits and circuit breakers: Neb. Rev. Stat. §§77-7301 to 77-7305; 77-4209 to 77-4212; 77-4602; 77-6703.
- Homestead exemption: Neb. Rev. Stat. §§77-3501 to 77-3529 (exempt amounts at §77-3501.01; value limits at §77-3506.03).
- Levy limit: Neb. Rev. Stat. §§13-3401 to 13-3408 (amended by LB 647, 2025, and LB 803, 2026); 79-3401 to 79-3408.
- November ballot: Neb. Rev. Stat. §§77-3444, 79-3405, 13-3405.
- Rate cap: Neb. Rev. Stat. §§77-3442, 77-3443, 77-3444.
- Rollback: Neb. Rev. Stat. §77-1632.
- Schools covered: Neb. Rev. Stat. §§77-3442(2), 79-3402 to 79-3405, 79-1023, 77-7303.
- Spending limit: Neb. Rev. Stat. §§13-518, 13-519 (budget lid, LB 299, 1996); 79-1023, 79-1025 (school budget authority, LB 1059, 1990); 77-3446 (2.5% base limitation).
- Statewide property tax: Neb. Const. art. VIII §1A.
- State subsidies: Neb. Rev. Stat. §§77-4209 to 77-4212, 77-7305, 77-3523; LB 34 (2024, First Special Session); LB 243 (2023); Nebraska Department of Revenue, 2025 Annual Report, Table 3C.
- Supermajority: Neb. Rev. Stat. §§79-3405, 77-3444, 13-519(2), 13-3405; 77-1632 as amended by LB 803 (2026).
- Truth in taxation: Neb. Rev. Stat. §§77-1631 to 77-1633 (LB 644, 2021); 77-1632 as amended and LB 803 §18 (2026).
- Use restrictions: Neb. Rev. Stat. §77-3442; LB 834 (2026).

**Nevada**

- Assessment cap: NRS 361.4722 (general abatement, up to 8%), 361.4723 (owner-occupied single-family homes, 3%), 361.4724 (qualifying low-rent rentals); AB 489 (2005); AB 377 (2025).
- Homestead exemption: NRS 361.090, 361.091 (veterans).
- Levy limit: NRS 354.59811.
- Rate cap: NRS 361.453; Nev. Const. art. 10 §2.
- Schools covered: NRS 387.195.
- Statewide property tax: state rate set by the Legislature; NRS 387.195.
- State subsidies: NRS 361.4722-361.4728 (partial abatements); NRS 360.680-360.690 (consolidated tax distribution); NRS chapter 387 (Pupil-Centered Funding Plan).

**New Hampshire**

- Assessment cap: Part II, Art. 6 of the N.H. Constitution; RSA 75:8-a.
- Credits and circuit breakers: RSA 198:56-61.
- Homestead exemption: RSA 72:39-a, 72:39-b (elderly), 72:37-b (disabled), 72:28 (veterans).
- Levy limit: RSA 32:5-b; RSA 32:5-i (HB 1300, 2026); RSA 40:13 (default budget).
- November ballot: RSA 32:5-i (HB 1300, 2026).
- Schools covered: RSA 32:5-b; RSA 32:5-i (HB 1300, 2026).
- Spending limit: city charters; RSA 32:5-b and 32:5-c (local tax caps); RSA 32:5-i (HB 1300, 2026).
- Statewide property tax: RSA 76:3; RSA 198:39-58; RSA 83-F (utility property tax).
- State subsidies: RSA 198:38-198:42 (adequacy aid); RSA 76:3 (SWEPT); RSA 198:56-198:61 (low- and moderate-income relief).
- Supermajority: RSA 33:8; RSA 33:8-a (hearing); RSA 32:5-c; RSA 32:5-i (HB 1300, 2026).

**New Jersey**

- Credits and circuit breakers: FY2027 Appropriations Act (2026); Stay NJ law (2023).
- Homestead exemption: N.J.S.A. 54:4-8.40 et seq.; 54:4-3.30.
- Levy limit: N.J.S.A. 40A:4-45.45 (municipalities and counties); N.J.S.A. 18A:7F-38 (school districts); P.L. 2010, c. 44; A4161 (P.L.2024, c.13).
- November ballot: P.L. 2011, c. 202.
- Schools covered: N.J.S.A. 18A:7F-38; P.L. 2011, c. 202; P.L. 2023, c. 289; A4161 (P.L.2024, c.13).
- Spending limit: N.J.S.A. 40A:4-45.1 et seq.
- State subsidies: N.J. Const. art. VIII, §I, ¶3; N.J.S.A. 54:4-8.10 et seq.; N.J.S.A. 54:4-8.40 et seq.; N.J.S.A. 13:8C-29, -30; P.L.2004, c.120; FY2027 Appropriations Act (signed June 30, 2026).

**New Mexico**

- Assessment cap: NMSA 1978, §§7-36-21.2, 7-36-21.3; N.M. Const. art. VIII §1.
- Credits and circuit breakers: NMSA 1978, §§7-2-14.3, 7-2-14.4.
- Homestead exemption: NMSA 1978, §§7-37-4, 7-37-5, 7-37-5.1; N.M. Const. art. VIII §§5, 15.
- Levy limit: NMSA 1978, §7-37-7.1.
- November ballot: NMSA 1978, §1-22-1 et seq.
- Rate cap: N.M. Const. art. VIII §2; NMSA 1978, §7-37-7.
- Rollback: NMSA 1978, §7-37-7.1.
- Schools covered: NMSA 1978, §§7-37-7, 22-25-3, 22-26-3.
- State subsidies: NMSA 1978 §§7-37-5, 22-8-25.
- Use restrictions: NMSA 1978, §§7-37-7, 22-25-3, 22-26-3.

**New York**

- Assessment cap: N.Y. Real Prop. Tax Law §§1805, 1903.
- Credits and circuit breakers: N.Y. Tax Law §606(e), (eee).
- Homestead exemption: N.Y. Real Prop. Tax Law §§425, 467, 459-c, 458-a; N.Y. Tax Law §606(eee).
- Levy limit: N.Y. Gen. Mun. Law §3-c; N.Y. Educ. Law §2023-a; L. 2011, ch. 97.
- November ballot: N.Y. Educ. Law §2003.
- Rate cap: N.Y. Const. art. VIII §§10, 11.
- Schools covered: N.Y. Educ. Law §§2003, 2023-a, 2601-a.
- State subsidies: N.Y. Real Prop. Tax Law §§425, 1306-a; N.Y. Educ. Law §3609-e; N.Y. Tax Law §606(eee); NYSED, 2026-27 State Aid Handbook, Section S.
- Supermajority: N.Y. Educ. Law §2023-a(6); N.Y. Gen. Mun. Law §3-c(5).

**North Carolina**

- Assessment cap: N.C. Gen. Stat. §§105-286, 105-287, 105-277.4; S.L. 2026-8 (SB 889, 2026); S.L. 2026-47 (SB 474, 2026).
- Credits and circuit breakers: N.C. Gen. Stat. §105-277.1B; NCDOR income eligibility memo for 2026 (June 27, 2025).
- Homestead exemption: N.C. Gen. Stat. §§105-277.1, 105-277.1C; NCDOR income eligibility memo for 2026 (June 27, 2025).
- Levy limit: N.C. Const. art. V §2(5) as amended by S.L. 2026-5 (HB 1089, ratified May 21, 2026; approved Nov. 3 and certified Nov. 24, 2026).
- November ballot: N.C. Gen. Stat. §§163-287, 160A-209(e).
- Rate cap: N.C. Gen. Stat. §§153A-149, 160A-209, 153A-307, 160A-542, 69-25.4.
- Rollback: N.C. Gen. Stat. §§159-11(e), 105-287.
- Schools covered: N.C. Gen. Stat. §§153A-149(b)(7), 160A-209(c)(26b), 115C-429, 115C-431, 115C-501, 115C-511.
- State subsidies: N.C.G.S. §§105-277.1, 105-522, 105-523; S.L. 2016-5 §5.2; N.C. DPI, Highlights of the North Carolina Public School Budget (2026).
- Supermajority: N.C. Gen. Stat. §§159-17, 153A-149(d)-(e), 160A-209(e)-(f), 153A-307, 160A-542; N.C. Const. art. V §4(2).
- Truth in taxation: N.C. Gen. Stat. §§159-11(e) (S.L. 2003-264), 159-12, 159-17; S.L. 2026-47 §1.
- Use restrictions: N.C. Const. art. V §2(5); N.C. Gen. Stat. §§153A-149, 160A-209, 69-25.4, 153A-307, 160A-542, 115C-511.

**North Dakota**

- Assessment cap: N.D.C.C. §§57-02-01, 57-02-27, 57-02-27.1, 57-02-27.2, 57-02-53.
- Credits and circuit breakers: N.D.C.C. §§57-02-08.9, 57-02-08.10, 57-02-01.2, 57-02-08.1(2); HB 1158 (2023); HB 1176 (2025).
- Homestead exemption: N.D.C.C. §§57-02-08.1 (homestead credit), 57-02-08.8 (disabled veterans' credit, amended by HB 1176, 2025).
- Levy limit: N.D.C.C. §57-15-01.2 (HB 1176, 2025, §§22, 31); §57-15-12.
- November ballot: N.D.C.C. §§57-15-01.2(3), 57-15-08, 57-15-12, 57-15-14.
- Rate cap: N.D.C.C. §§57-15-01.1, 57-15-06, 57-15-06.7, 57-15-08, 57-15-10, 57-15-12, 57-15-14, 57-15-14.2, 57-15-16, 57-15-20, 40-05.1-06.
- Rollback: N.D.C.C. §§57-15-01, 57-15-02, 57-15-01.2, 57-15-02.2(1).
- Schools covered: N.D.C.C. §§57-15-01.2, 57-15-14, 57-15-14.2, 57-15-16, 15.1-27-04.1; HB 1176 (2025) §§23, 28.
- Spending limit: N.D.C.C. §§57-15-05, 57-15-07, 57-15-13.
- Statewide property tax: N.D. Const. art. X §10; N.D.C.C. §57-15-01.2(2)(d).
- State subsidies: HB 1176 (2025); N.D.C.C. §§57-02-08.1, 57-02-08.8, 57-02-08.9, 57-02-08.10.
- Supermajority: N.D.C.C. §§57-15-16, 57-15-14(1)(b), 57-15-06.7(3), 57-15-01.2(3).
- Truth in taxation: N.D.C.C. §§57-15-01, 57-15-02.2 (amended by HB 1176, 2025, §21), 57-02-53, 57-20-04.
- Use restrictions: N.D.C.C. §§57-15-06.7, 57-15-14.2, 57-15-16, 57-15-19.4, 57-15-28, 57-15-42, 57-15-48.

**Ohio**

- Assessment cap: R.C. 5715.01(B) (assessment percentage, referenced in R.C. 323.152(A)(1)(c)(ii)).
- Credits and circuit breakers: R.C. 319.302, 323.152(B), 319.303; HB 479 (2026).
- Homestead exemption: Ohio Const. art. XII §2; R.C. 323.152(A).
- Levy limit: Ohio Const. art. XII §§2, 2a; R.C. 319.301 (reduction factors and 20-mill floor); 319.303 (HB 186, 2025); 5705.316 (HB 335, 2025; amended by HB 479, 2026); 5705.32 (HB 309, 2025).
- November ballot: R.C. 3501.01(D), 3501.022, 5705.19, 5705.21, 5748.02.
- Rate cap: Ohio Const. art. XII §2; R.C. 5705.02; 319.301(E); 5705.316.
- Rollback: R.C. 319.301; 319.303; 5705.316; Ohio Const. art. XII §2a.
- Schools covered: R.C. 319.301, 319.303, 5705.21, 5705.194 (HB 129, 2025); R.C. Chapter 5748 (school district income tax).
- Spending limit: R.C. 5705.32 (as amended by HB 309, 2025).
- Statewide property tax: Ohio Const. art. XII §2.
- State subsidies: HB 96 §387.10 (2025); HB 186 §§4-5 (2025); HB 479 §19 (2026); R.C. 319.302, 323.152, 323.156.
- Supermajority: R.C. 5705.19, 5705.21; Ohio Const. art. XII §2.
- Use restrictions: R.C. 5705.10, 5705.19, 5705.21, 5705.194.

**Oklahoma**

- Assessment cap: Okla. Const. art. X §§8 (SQ 675, 1996), 8B (SQ 676, 1996; SQ 758, 2012), 8C; SJR 39 (2026).
- Credits and circuit breakers: Okla. Const. art. X §8C (SQ 677, 1996; SQ 714, 2004); 68 O.S. §§2890.1, 2906, 2907; SJR 39 (2026).
- Homestead exemption: 68 O.S. §§2888, 2889, 2890; Okla. Const. art. X §§8E (SQ 715, 2004; SQ 770, 2014), 8F (SQ 771, 2014); 62 O.S. §193.
- Levy limit: Okla. Const. art. X §§8B, 9, 26, 28.
- November ballot: 26 O.S. §3-101.
- Rate cap: Okla. Const. art. X §§9, 9A, 9B, 9C, 9D, 10, 10A, 26, 28, 35.
- Rollback: Okla. Const. art. X §§8B, 9, 26, 28.
- Schools covered: Okla. Const. art. X §§9(b)-(e), 10, 26; 70 O.S. §18-200.1.
- Spending limit: Okla. Const. art. X §26; 68 O.S. §§3002, 3007.
- Statewide property tax: Okla. Const. art. X §9(a), (b); 70 O.S. §18-200.1.
- State subsidies: Okla. Const. art. X §6B; 62 O.S. §193; 68 O.S. §§2352, 2902.
- Supermajority: Okla. Const. art. X §§9(c)-(d-2), 9A-9D, 10, 26.
- Use restrictions: Okla. Const. art. X §§9-10A, 19, 28, 35.

**Oregon**

- Assessment cap: Or. Const. art. XI §11(1); ORS 308.146, 308.153.
- Credits and circuit breakers: ORS 311.666 to 311.701 (eligibility at 311.668).
- Homestead exemption: ORS 307.250, 307.286.
- Levy limit: Or. Const. art. XI §11(3), (4) (Measure 50, H.J.R. 85, 1997); ORS 280.060.
- November ballot: ORS 203.085 (counties), 221.230 (cities), 255.345 (districts); Or. Const. art. XI §§11(8), 11k.
- Rate cap: Or. Const. art. XI §11b (Measure 5, 1990); §11(3), (5), (11); §11L (H.J.R. 13, 2009); ORS 310.150.
- Rollback: Or. Const. art. XI §11(1), (3).
- Schools covered: Or. Const. art. XI §§11(4), 11b; ORS 280.040 to 280.145, 327.011.
- Spending limit: ORS 294.414, 294.456 (Local Budget Law).
- Statewide property tax: Or. Const. art. XI §§11(9), 11b(5).
- State subsidies: Or. Const. art. XI §11(9); SB 5516 (2025); ORS 311.666 to 311.701, 327.339.
- Supermajority: Or. Const. art. XI §§11(8), 11k; art. IV §25(2).
- Use restrictions: Or. Const. art. XI §§11b(1), 11(15); ORS 280.040(2).

**Pennsylvania**

- Assessment cap: 53 Pa.C.S. Ch. 88 (Consolidated County Assessment Law), §8823(b).
- Credits and circuit breakers: Taxpayer Relief Act §§1303, 1304 (amended by Act 7 of 2023).
- Homestead exemption: Pa. Const. art. VIII §2(b)(vi), (c); 53 Pa.C.S. §§8583, 8586; Taxpayer Relief Act §§341-342, 505.
- Levy limit: Taxpayer Relief Act §§302, 311, 327, 333 (amended by Act 25 of 2011); Public School Code §2599.6(a.8); 53 Pa.C.S. §8823.
- November ballot: Taxpayer Relief Act §§332, 333(c).
- Rate cap: 16 Pa.C.S. §14970 (Act 14 of 2024); 11 Pa.C.S. §12531; 8 Pa.C.S. §1302; 73 Pa.C.S. §4908 (Act 7 of 2026); Second Class Township Code §3205; Public School Code §672; 53 Pa.C.S. §2962(b), (i).
- Rollback: 53 Pa.C.S. §§8801(b), 8823 (amended by Act 156 of 2016); Taxpayer Relief Act §327.; 16 P.S. §4980.2 (second class counties).
- Schools covered: Taxpayer Relief Act §§302, 311, 327, 333; Public School Code §672.
- Statewide property tax: Tax Reform Code of 1971, Article XI-A, §§1102-A, 1107-A.
- State subsidies: Taxpayer Relief Act (Act 1 of 2006, Special Session 1) §§324, 503-505; Budget Secretary certification of April 14, 2026.
- Supermajority: Taxpayer Relief Act §333(c); 53 Pa.C.S. §8823(c), (e).
- Truth in taxation: Taxpayer Relief Act §§311, 312, 333(j)(2); 8 Pa.C.S. §1302(a); 73 Pa.C.S. §4908; 53 Pa.C.S. §8823.
- Use restrictions: 8 Pa.C.S. §1302; 73 Pa.C.S. §4908; 16 Pa.C.S. §14970; Taxpayer Relief Act §§333(f), (g), 334, 505.

**Rhode Island**

- Assessment cap: R.I. Gen. Laws §§44-5-11.6, 44-5-11.8.
- Credits and circuit breakers: R.I. Gen. Laws §44-33-9.
- Homestead exemption: R.I. Gen. Laws §§44-3-4, 44-5-11.8, 44-5-11.18.
- Levy limit: R.I. Gen. Laws §44-5-2 (as amended by P.L. 2025, chs. 35, 36, 147, 148, 348, 349, 367 and 368).
- Statewide property tax: R.I. Gen. Laws ch. 44-72 (FY2026 budget, 2025); 280-RICR-20-75-1.
- State subsidies: R.I. Gen. Laws chs. 44-34, 44-34.1, §45-13-5.1; 2026-H 7127 Sub A (FY2027 appropriations act).
- Supermajority: R.I. Gen. Laws §44-5-2(e).
- Truth in taxation: R.I. Gen. Laws ch. 44-35.

**South Carolina**

- Assessment cap: S.C. Code §§12-37-3135, 12-37-3140, 12-43-217, 12-43-220; Act 388 of 2006.
- Homestead exemption: S.C. Code §§12-37-250, 12-37-220, 12-43-220(c).
- Levy limit: S.C. Code §§6-1-320, 12-37-251(E).
- Rate cap: S.C. Code §§6-1-300, 6-1-320.
- Rollback: S.C. Code §§12-37-251(E), 6-1-320(A)(1).
- Schools covered: S.C. Code §6-1-300(3) (school taxes covered by §6-1-320); Act 388 of 2006.
- State subsidies: Act 388 of 2006; S.C. Code §§11-11-150, 11-11-156, 12-37-220(B)(52), 12-37-250, 12-37-251; Act No. 122 of 2026.
- Supermajority: S.C. Code §6-1-320(B).
- Truth in taxation: S.C. Code §6-1-80 (1995).
- Use restrictions: S.C. Code §6-1-320(B).

**South Dakota**

- Assessment cap: S.D. Codified Laws ch. 10-6 (SB 216, 2025 §1); ch. 10-6A.
- Credits and circuit breakers: SB 96 (2026).
- Homestead exemption: S.D. Codified Laws ch. 10-6A.
- Levy limit: S.D. Codified Laws §§10-13-35, 10-13-36 (SB 216, 2025).
- Rate cap: S.D. Codified Laws §§10-12-2, 10-12-42 (HB 1051, 2026).
- Schools covered: S.D. Codified Laws §§10-12-43, 10-12-43.1 (school opt-outs); SB 245 (2026).
- State subsidies: SB 245 (2026), new sections of SDCL ch. 10-13; HB 1051 (2026); SDCL ch. 13-13.
- Supermajority: S.D. Codified Laws §10-13-36.
- Truth in taxation: S.D. Codified Laws §10-12-43; HB 1258 (2026).

**Tennessee**

- Assessment cap: Tenn. Const. art. II §28.
- Credits and circuit breakers: Tenn. Const. art. II §28; Property Tax Relief and Tax Freeze programs administered by the Comptroller.
- Rollback: Tenn. Code Ann. §67-5-1701.
- Statewide property tax: Tenn. Const. art. II §28; HJR 81 (113th General Assembly) and SJR 1 (114th General Assembly).
- State subsidies: Tenn. Const. art. II, § 28; Tenn. Code Ann. §§ 67-5-701 to 67-5-704.
- Truth in taxation: Tenn. Code Ann. §§67-5-1701, 67-5-1702.

**Texas**

- Assessment cap: Tex. Tax Code §§23.23, 23.231; SB 2 (2023, second special session).
- Homestead exemption: Tex. Const. art. VIII §1-b; Tex. Tax Code §§11.13, 11.131, 11.26.
- Levy limit: Tex. Tax Code §§26.04, 26.07; SB 2 (2019).
- November ballot: Tex. Tax Code §26.07.
- Rate cap: Tex. Const. art. VIII §9, art. XI §§4-5; Tex. Educ. Code ch. 48.
- Rollback: Tex. Tax Code §§26.04, 26.07.
- Schools covered: Tex. Educ. Code §§45.003, 48.2551; Tex. Tax Code §§11.26, 26.08.
- Statewide property tax: Tex. Const. art. VIII §1-e.
- State subsidies: Tex. Educ. Code §§ 46.071, 48.2543, 48.2551, 48.2552; Tex. Tax Code §§ 11.13, 11.145; Tex. Loc. Gov't Code § 140.011; General Appropriations Act 2026-27 (SB 1, 89th Leg.), Art. III TEA Rider 76 and Art. I Comptroller Fiscal Programs Rider 14.
- Supermajority: Tex. Tax Code §26.05(b); Tex. Educ. Code §44.004.
- Truth in taxation: Tex. Tax Code ch. 26, §26.05(b).

**Utah**

- Homestead exemption: Utah Code §§59-2-103, 59-2-103.5.
- Rate cap: Utah Code §59-2-908 (county maximum levy); other levy types have their own statutory maximums.
- Rollback: Utah Code §59-2-924.
- State subsidies: Utah Code §§ 59-2a-301 to 59-2a-305, 59-2a-901 to 59-2a-903; Legislative Fiscal Analyst fiscal note, 4th Sub. S.B. 78 (2026).
- Truth in taxation: Utah Code §59-2-919; SB 29 (2024); SB 202 (2025); SB 238 (2026); HB 236 (2026).
- Use restrictions: Utah Code §59-2-918.5.

**Vermont**

- Credits and circuit breakers: 32 V.S.A. ch. 154; Act 169 of 2026.
- Schools covered: 32 V.S.A. 5401(12); Act 73 of 2025; Act 170 of 2026.
- Spending limit: 32 V.S.A. 5401(12); Act 73 of 2025; Act 170 of 2026 (H.955).
- Statewide property tax: 32 V.S.A. ch. 135; Act 60 (1997); Act 68 (2003).
- State subsidies: 32 V.S.A. § 3760; 32 V.S.A. ch. 154; Act 169 of 2026 (H.949); FY2027 appropriations act; Joint Fiscal Office, Education Fund Outlook (May 2026).

**Virginia**

- Assessment cap: Va. Const. art. X §2.
- Homestead exemption: Va. Const. art. X §6-A; Va. Code §§58.1-3210, 58.1-3219.5.
- Rollback: Va. Code §58.1-3321(A).
- State subsidies: Va. Code §§ 58.1-3523 to 58.1-3536 (esp. § 58.1-3524); 2026 Appropriation Act (HB 30, Special Session I, Chapter 1), Item 258.
- Truth in taxation: Va. Code §58.1-3321.

**Washington**

- Homestead exemption: RCW 84.36.381, 84.36.383; ESSB 6162, chapter 163, Laws of 2026.
- Levy limit: RCW 84.55.010, 84.55.050.
- November ballot: RCW 29A.04.330.
- Rate cap: Wash. Const. art. VII §2; RCW 84.52.043.
- Schools covered: Wash. Const. art. VII §2(a); RCW 84.52.0531, ch. 28A.500; ESHB 2049, chapter 404, Laws of 2025.
- Statewide property tax: RCW 84.52.065; ESSB 6162, chapter 163, Laws of 2026.
- State subsidies: RCW 84.38.100 to 84.38.130; RCW ch. 84.37; RCW ch. 28A.500.
- Supermajority: Wash. Const. art. VII §2(a), art. VIII §6.
- Truth in taxation: RCW 84.55.120.
- Use restrictions: RCW 84.55.050, 28A.150.276.

**West Virginia**

- Credits and circuit breakers: West Virginia Tax Division, Income Tax Credits for Property Taxes Paid (2026).
- Homestead exemption: W. Va. Const. art. X §1b; W. Va. Code ch. 11, art. 6B.
- Levy limit: W. Va. Code §11-8-6e; SB 167 (2026).
- Rate cap: W. Va. Const. art. X §1.
- Rollback: W. Va. Code §§11-8-6e, 11-8-6f; SB 167 (2026).
- Schools covered: W. Va. Code §11-8-6f; W. Va. Const. art. X §10.
- State subsidies: W. Va. Code §§ 11-13MM-3 to 11-13MM-5 (2023 H.B. 2526); State Tax Department fiscal note, H.B. 2601.
- Supermajority: W. Va. Const. art. X §§1, 8, 10, 11.
- Truth in taxation: W. Va. Code §11-8-6e(c).

**Wisconsin**

- Credits and circuit breakers: Wis. Stat. §79.10; Wisconsin Department of Revenue, School Levy Tax Credit (2025).
- Levy limit: Wis. Stat. §66.0602.
- Rate cap: Wis. Stat. §59.605.
- Spending limit: Wis. Stat. §121.91.
- State subsidies: Wis. Stat. §§ 20.835(3)(b), 79.095, 79.096, 79.0965, 79.10; Wisconsin Department of Revenue, State School Levies Credit (Nov. 20, 2025).
- Supermajority: Wis. Stat. §66.0602.

**Wyoming**

- Assessment cap: W.S. 39-11-105(a)(xliii) and (xliv); HB 45 (2024); SF 69 (2025).
- Rate cap: Wyo. Const. art. 15.
- State subsidies: W.S. 39-13-102(k), 39-13-105; 2024 SEA 61 (SF 89); 2026 HEA 23 (HB 45); LSO fiscal notes, 2026 Budget Session.

## 6. Organizations named in the text

Organizations, publications and official bodies the state text names, usually as the source of a figure, finding or ruling. Found by scanning every text field for names ending in words such as Institute, Foundation, Center, Association, Bureau, Commission, Office, Court, Survey or Index. A name in this list is mentioned in the text; most also have a linked source in section 4. Funds, councils and boards that appear only as actors are left out. Full list with counts: `named_in_text.csv`.

- State Policy Network (77): /state/al/, /state/ar/, /state/az/, /state/co/, /state/ga/, /state/il/, /state/in/, /state/ky/, /state/la/, /state/ma/, /state/md/, /state/mi/, /state/mn/, /state/mo/, /state/ms/, /state/mt/, /state/nc/, /state/nd/, /state/nh/, /state/nm/, /state/nv/, /state/ny/, /state/oh/, /state/ok/, /state/or/, /state/pa/, /state/ri/, /state/sc/, /state/sd/, /state/tn/, /state/tx/, /state/ut/, /state/va/, /state/vt/, /state/wa/, /state/wi/, /research/ definitions
- Tax Foundation (68): /state/al/, /state/ar/, /state/az/, /state/ca/, /state/co/, /state/fl/, /state/ga/, /state/hi/, /state/ia/, /state/il/, /state/in/, /state/ks/, /state/ky/, /state/la/, /state/ma/, /state/md/, /state/mn/, /state/ms/, /state/nc/, /state/nd/, /state/nh/, /state/nj/, /state/nm/, /state/oh/, /state/ok/, /state/or/, /state/pa/, /state/ri/, /state/sc/, /state/sd/, /state/tn/, /state/tx/, /state/ut/, /state/vt/, /state/wv/, /state/wy/, /research/ definitions
- Americans for Prosperity (33): /state/ak/, /state/al/, /state/ar/, /state/az/, /state/ga/, /state/il/, /state/in/, /state/ks/, /state/md/, /state/mt/, /state/nd/, /state/ne/, /state/nh/, /state/oh/, /state/sd/, /state/tn/, /state/tx/, /state/vt/, /state/wi/, /state/wv/, /state/wy/, /research/ definitions
- Common Sense Institute (23): /state/az/, /state/co/, /state/ga/, /state/ia/, /state/in/, /state/ne/, /state/nj/, /state/oh/, /state/or/, /state/sd/, /state/tx/, /state/wy/, /research/ definitions
- State Tax Competitiveness Index (21): /state/ma/, /state/md/, /state/mi/, /state/mn/, /state/nc/, /state/nd/, /state/ne/, /state/nh/, /state/nj/, /state/oh/, /state/ri/, /state/sc/, /state/sd/, /state/tn/, /state/tx/, /state/ut/, /state/vt/
- Frontier Institute (11): /state/mt/
- Badger Institute (10): /state/wi/
- Kansas Policy Institute (10): /state/ks/
- Illinois Policy Institute (9): /state/il/
- Mackinac Center (9): /state/mi/
- Supreme Court (9): /state/ca/, /state/nh/, /state/or/, /state/wa/, /state/wi/
- Buckeye Institute (8): /state/oh/
- Census Bureau (8): /state/ak/, /state/ar/, /research/ definitions
- Arizona Free Enterprise Club (7): /state/az/
- Cascade Policy Institute (7): /state/or/
- Fiscal Alliance Foundation (7): /state/ma/, /state/vt/
- Josiah Bartlett Center for Public Policy (7): /state/nh/
- Palmetto Promise Institute (7): /state/sc/
- Pelican Institute (7): /state/la/
- Platte Institute (7): /state/ne/
- Alabama Policy Institute (6): /state/al/
- Beacon Center (6): /state/tn/
- ITR Foundation (6): /state/ia/
- John Locke Foundation (6): /state/nc/
- Mountain States Policy Center (6): /state/id/, /state/mt/, /state/wa/, /state/wy/
- Rio Grande Foundation (6): /state/nm/
- Show-Me Institute (6): /state/mo/
- American Community Survey (5): /state/co/, /state/ga/, /state/ks/, /research/ definitions
- Cole County Circuit Court (5): /state/mo/
- Empire Center for Public Policy (5): /state/ny/
- Grassroot Institute (5): /state/hi/
- Idaho Freedom Foundation (5): /state/id/
- Mackinac Center for Public Policy (5): /state/mi/
- Maine Policy Institute (5): /state/me/
- State Tax Commission (5): /state/id/, /state/mi/, /state/mo/
- Yankee Institute (5): /state/ct/
- California Taxpayers Association (4): /state/ca/
- Department of Finance and Administration (4): /state/nm/
- Freedom Foundation (4): /state/mn/, /state/wa/
- Goldwater Institute (4): /state/az/
- Howard Jarvis Taxpayers Association (4): /state/ca/
- Independent Fiscal Office (4): /state/pa/
- Local Community Stabilization Authority (4): /state/mi/
- Magnolia Tribune (4): /state/ms/
- Montana Supreme Court (4): /state/mt/
- N.H. Supreme Court (4): /state/nh/
- Oklahoma Council (4): /state/ok/
- Pioneer Institute (4): /state/ma/
- Pioneer New England Legal Foundation (4): /state/ma/
- Texas Public Policy Foundation (4): /state/tx/
- U.S. Department (4): /state/ok/, /state/or/
- Utah Taxpayers Association (4): /state/ut/
- Arkansas Supreme Court (3): /state/ar/, /ballot/
- California Policy Center (3): /state/ca/
- Cardinal Institute for West Virginia Policy (3): /state/wv/
- Chancery Court (3): /state/de/
- Fiscal Research (3): /state/nc/
- Georgia Municipal Association (3): /state/ga/
- Georgia Public Policy Foundation (3): /state/ga/
- James Madison Institute (3): /state/fl/
- Jefferson Forum (3): /state/va/
- Legislative Research Council (3): /state/sd/
- Massachusetts Fiscal Alliance (3): /state/ma/
- Nevada Policy (3): /state/nv/
- Office of Fiscal Analysis (3): /state/ct/
- Pacific Legal Foundation (3): /state/ca/, /state/or/
- Pacific Research Institute (3): /state/ca/
- Property Tax Oversight Commission (3): /state/az/
- Rockingham Superior Court (3): /state/nh/
- State Budget Agency (3): /state/in/
- State Tax Department (3): /state/wv/
- Washington Policy Center (3): /state/wa/
- Wisconsin Supreme Court (3): /state/wi/
- Alabama Historical Commission (2): /state/al/
- Alaska Municipal League (2): /state/ak/
- Alaska Policy Forum (2): /state/ak/
- Alaska's News (2): /state/ak/
- Alpha News (2): /state/mn/
- Annual Report (2): /state/ms/, /state/ne/
- Arizona Tax Research Association (2): /state/az/
- Caesar Rodney Institute (2): /state/de/
- Carolina Journal (2): /state/nc/
- Census Bureau American Community Survey (2): /research/ definitions
- Department of Administration (2): /state/ks/
- Department of Treasury (2): /state/mi/
- Ethan Allen Institute (2): /state/vt/
- Heartland Institute (2): /state/il/
- House Select Committee (2): /state/ms/
- Independence Institute (2): /state/co/
- Joint Legislative Budget Committee (2): /state/az/
- Josiah Bartlett Center (2): /state/nh/
- Las Vegas Metropolitan Police Department (2): /state/nv/
- Legislative Finance Committee (2): /state/nm/
- Legislative Service Commission (2): /state/oh/
- Libertas Institute (2): /state/ut/
- Local Finance Board (2): /state/nj/
- Maryland-National Capital Park and Planning Commission (2): /state/md/
- Metropolitan Council (2): /state/mn/
- New Mexico Supreme Court (2): /state/nm/
- Office of Policy (2): /state/ct/
- Oklahoma Tax Commission (2): /state/ok/
- Public Education Department (2): /state/nm/
- Reason Foundation (2): /state/ca/, /state/ct/
- Revenue Committee (2): /state/ne/, /state/nv/
- Revenue and Fiscal Affairs Office (2): /state/sc/
- Rhode Island Center for Freedom and Prosperity (2): /state/ri/
- Sioux Falls School Board (2): /state/sd/
- Star Tribune (2): /state/mn/
- State Canvassing Board (2): /state/nd/, /state/nm/
- State Education Department (2): /state/ny/
- State Tax Equalization Board (2): /state/pa/
- State Veterans' Commission (2): /state/pa/
- Superior Court (2): /state/ma/, /state/nh/
- Supreme Judicial Court (2): /state/ma/
- Tax Department (2): /state/nd/
- Taxing Times (2): /state/ca/, /state/sc/
- Tennessee House Republican Caucus (2): /state/tn/
- Thomas Jefferson Institute for Public Policy (2): /state/va/
- Wisconsin Department (2): /state/wi/
- Wisconsin Institute (2): /state/wi/
- Wisconsin Policy Forum (2): /state/wi/
- Wyoming Freedom Caucus (2): /state/wy/
- Wyoming Liberty Group (2): /state/wy/
- Wyoming Supreme Court (2): /state/wy/
- Wyoming Taxpayers Association (2): /state/wy/
- Wyoming Tribune (2): /state/wy/

189 further names mentioned once are in `named_in_text.csv`.

## 6a. Citations in the text without a linked document

Every text field of every state (rule explanations, loopholes, reforms, notes, ballot text) was scanned for court cases (a "v." pattern), bill and resolution numbers, session laws, statute citations and ballot-measure numbers, and for named sources such as Ballotpedia, ALEC, Cato, AARP, NCSL, ITEP, polls and newspapers. Each hit was tested against that state's linked titles and addresses and its recorded authorities (section 5). The full index, matched and unmatched, is `cited_in_text.csv`: 10 court cases (9 unmatched), 328 bill or resolutions (141 unmatched), 64 session laws (20 unmatched), 67 statutes (17 unmatched), 109 ballot measures (69 unmatched), 162 named sources (33 unmatched). "Unmatched" means the number or name appears nowhere in that state's linked sources; the claim may still rest on a linked document that describes it in other words (a bill summary that gives no bill number, a news story about a measure).

**Court cases named in the text**

- *Bolt v. City of Lansing*: /state/mi/ (Loopholes). No linked document names it; the case is cited from the text alone.
- *Brigham v. State*: /state/vt/ (Reforms). No linked document names it; the case is cited from the text alone.
- *Cal. Cannabis Coalition v. City of Upland*: /state/ca/ (rule row "Supermajority"). No linked document names it; the case is cited from the text alone.
- *LeMieux v. Evers*: /state/wi/ (rule row "Spending limit", Loopholes, Reforms). No linked document names it; the case is cited from the text alone.
- *Legislature v. Weber*: /state/ca/ (Reforms). No linked document names it; the case is cited from the text alone.
- *Rand v. State*: /state/nh/ (rule row "Statewide property tax"). A linked source names it.
- *Robinson v. Cahill*: /state/nj/ (Reforms). No linked document names it; the case is cited from the text alone.
- *Tyler v. Hennepin County*: /state/ca/ (What taxpayer groups say). No linked document names it; the case is cited from the text alone.
- *Tyler v. Hennepin County*: /state/il/ (Reforms). No linked document names it; the case is cited from the text alone.
- *Zhao v. Montoya*: /state/nm/ (rule row "Assessment cap"). No linked document names it; the case is cited from the text alone.

**Unmatched bills, laws, statutes and measures, by state** (the number as the text writes it)

- Alabama: Act 2025-257, §260, SB 271, HB 380, HB 511, SB 5, Act 2025-344
- Alaska: Proposition 8, HB 381, SB 2001, Prop 8, Measure 2, Measure 3, Measure 1, SB 77
- Arizona: §15-992, Prop 495, §18-19, HCR 2065, HB 2289, HB 2261, SB 1224, SB 1122, SB 1700, Prop 316, HCR 2021, Prop 141
- Arkansas: Act 139 of 2023, SB 131, Amendment 32, Act 503 of 2025, SB 263, Act 407, Act 877, Act 139, Act 503, SJR 15, HJR 1015
- California: AB 8, Prop 8, Prop 26, Prop 98, Proposition 98, Prop 1A, Prop 22, Prop 15, Prop 5, Prop 41, Prop 40, Prop 42, AB 736, AB 418
- Colorado: Initiative 50, Issue 2B, Amendment 87, Prop 136, Initiative 108
- Connecticut: PA 26-130, PA 26-76
- Delaware: HB 242, HB 462, HB 241, HB 461, SB 203, SB 204, HB 240, SCR 122, SB 228, HB 460, HB 73, HB 245, HB 246
- Florida: HB 1B, Amendment 5, Fla. Stat. §200.081, Fla. Stat. §197.3632, HB 1329, HJR 1-F
- Georgia: Amendment 1, HR 1022
- Hawaii: Act 31 of 2026
- Idaho: HB 521, HB 722, HB 886, HB 885, HJR 4, HJR 6, Proposition 1
- Illinois: SB 642, HB 910, HB 4537, HB 1323
- Iowa: SF 634, SF 619, Amendment 1, HB 1176, HF 1, Proposition 13
- Kansas: SB 270, SB 536, SCR 1611, HB 2396, SCR 1616, SCR 1603
- Kentucky: HB 44, Amendment 1
- Louisiana: Amendment 9, Act 274 of 2026, Amendment 1
- Maine: §507, LR 2740
- Maryland: Chapter 531 of 2023, HB 154, SB 286, HB 352, Ch. 604, HB 416, HB 842, HB 1224
- Massachusetts: Chapter 70, Question 2, Question 5, Question 6, Question 7
- Michigan: PA 150, SB 1084, HB 5874, HB 5879, SB 423
- Minnesota: HF 4906, HF 2438
- Mississippi: §27-39-320, HB 1677, HB 1378, HB 812, HB 1850, SB 2992, HB 830, SB 3162
- Missouri: HB 594, Amendment 2, SB 1066, HJR 169, Amendment 5, HJR 173, Amendment 7, SJR 95, Proposition 13
- Montana: HB 816, SB 204, SB 205
- Nebraska: LB 1114, LB 1107, Measure 301, LB 1256, LB 583, LB 818, LB 123, SF 2472, SB 1, SB24, LB 575
- Nevada: NRS 387.3288, NRS 450.760, §18, NRS 361.4726, Prop 13, SB 543, Question 6, Question 7, AB 362
- New Hampshire: SB 2, RSA 198:40, Proposition 2, SB 383
- New Jersey: N.J.S.A. 43:16
- New Mexico: Amendment 2
- North Dakota: §40-24-10, §40-05-19, Measure 1, HCR 3003, Measure 2, HB 1168, HB 1575
- Ohio: H.B. 920
- Oklahoma: SQ 588, SB 577, SB 688, SQ 843
- Oregon: Measure 47, ORS 308.159, Measure 56, HB 4084, Measure 1, H.J.R. 201
- Pennsylvania: Act 72 of 2004, HB 39, Act 93
- South Dakota: SB 154, HB 1193, HB 1264, HB 1253
- Tennessee: SB 2002, SB 198, SB 2064, HB 1873
- Texas: HB 3, HB 9, Proposition 1, Proposition 4
- Utah: SJR 2, SB 197, HB 425, HB 170, SB 25
- Vermont: Act 60 of 1997, Act 68 of 2003
- Washington: Initiative 747, Initiative 645, HB 1488, SB 5313, HB 2242, SB 5570
- West Virginia: §11-1C-8, SB 424, HJR 3
- Wisconsin: Question 1
- Wyoming: HB 279, SF 78
- ballot: Issue 3, SJR 15, Amendment 3, Amendment 2, Amendment 1, SB 3219, Amendment 6, Amendment 9, HB 1089, Question 847, SJR 39, SQ 844, SJR 2, Initiative 1
- related: Prop 43, Prop 316, Question 5, Measure 1

**Named sources with no linked document from the same organization**: poll (/state/ar/); poll (/state/fl/); ITEP (/state/la/); Joint Committee (/state/ma/); poll (/state/mt/); poll (/state/ne/); poll (/state/nh/); poll (/state/nc/); Auditor (/state/ri/); Wall Street Journal (/state/tn/); poll (/state/tn/); League of Cities (/state/ut/); AARP (/state/ut/); Department of Revenue (/state/wa/); Bloomberg (/state/wa/); Department of Revenue (/state/wy/); fiscal note (/state/ballot/); Tax Foundation (/state/defs/); ALEC (/state/defs/); Cato (/state/defs/). "Census" mentions are left out here because the Census series are listed in section 1. A "poll" entry means the text reports a poll result.

The home page, `/learn/`, `/ballot/` and `/compare/` were scanned the same way. They name Amendments 1 to 3, 6 and 9, Issue 3, Measure 1 and Questions 5 and 847, each a measure on a state page whose sources it matches, and the Arkansas Supreme Court (from the Arkansas page). `/research/` names the data series in section 1 and the groups in section 3.

## 7. Layout-lab sources

The lab pages (`/lab/…`, on the preview branch only) draw on the same data as the live site plus:

- **Florida Department of Revenue**, *Save Our Homes* (yearly assessment-cap percentages). Fetched 2026-12-28. Used in `/lab/fl-1/` (calculator). https://floridarevenue.com/property/Documents/SaveOurHomes.pdf
- **Florida's 10% yearly cap on non-homestead assessments**, as described in the Florida rule text (the site cites no statute number for it); used in `/lab/fl-1/`.
- **The guide's own Florida rule text and authorities** (sections 4 and 5), used in `/lab/fl-2/` to `/lab/fl-5/`, and the same for HI, NE, ME, AZ and IL.
- Home layouts `/lab/home-1/` to `/lab/home-5/` use the series in section 1 (Census finances, CPI-U, ACS medians, ACS five-year effective rates, 2022 Census of Governments counts). Layout H-4's note on Alaska, Hawaii, Maryland and North Carolina schools comes from those states' "Schools covered" rule text.

## 8. Design assets and services

| Asset | Author or publisher | Where |
|---|---|---|
| Zilla Slab 700 | The Mozilla Foundation, per the font file's name table (SIL Open Font License), from Google Fonts; fetched 2026-12-25 and self-hosted | Display headings, every page |
| Spectral 400, 400 italic, 500 | The Spectral Project Authors (github.com/productiontype/Spectral), per the font file's name table (SIL Open Font License), from Google Fonts; fetched 2026-12-25 and self-hosted | Body text, every page |
| Libre Franklin | The Libre Franklin Project Authors (github.com/googlefonts/Libre-Franklin), per the font file's name table (SIL Open Font License), from Google Fonts; fetched 2026-12-25 and self-hosted | Labels, tables and figures, every page |
| 50-state tile map (one square per state, positions in the site code) | Drawn by the site; no outside source | Home page map; lab home layouts |
| State outlines (`geo`, pre-projected SVG paths) | Carried over from the legacy single-page site; the source is not recorded in the repository. Not drawn by the current site | Legacy site only |
| atr.org styles and type (studied for the ATR edition) | Americans for Tax Reform; fetched 2026-12-24 for reference, nothing copied into the site | Header and colour choices |
| Astro, React, Playwright, axe-core | Open-source projects (Astro Technology Company; Meta; Microsoft; Deque) | Build, interaction and testing; not cited on the site |
| Hosting | Netlify | https://propertytaxes.netlify.app |

## 9. Sources off the site: consulted or removed

**Searched or read in this session and not cited.** Every address below appears in the session transcript and is not on the site. "Search result" means the address was returned by a web search; it was not opened unless marked "opened later in the session". "Read" means it was fetched or opened.

- 2026-12-13, read: Wyoming Legislature enrolled acts 2024 HB 45, 2025 SF 69 and 2026 HB 45 (wyoleg.gov/2024/Enroll/HB0045.pdf and the like), checked against the Wyoming text.
- 2026-12-13, search "Wyoming Initiative 1 property tax results November 2026 votes against": 14 results not cited:
  - Wyoming Homeowner%27s Primary Residence Property Tax Exemption Initiative (2026): <https://ballotpedia.org/Wyoming_Homeowner%27s_Primary_Residence_Property_Tax_Exemption_Initiative_(2026)>
  - List of Wyoming ballot measures: <https://ballotpedia.org/Wyoming_ballot_measures>
  - Prop. 1 Only Survived One County, Lincoln, And Niobrara Rejected It The Hardest: <https://cowboystatedaily.com/2026/11/04/prop-1-only-survived-one-county-lincoln-and-niobrara-rejected-it-the-hardest/>
  - no new property tax cut wyoming voters defeat proposition 1: <https://newsfromthestates.com/article/no-new-property-tax-cut-wyoming-voters-defeat-proposition-1>
  - SoS Release 2025 01 03: <https://sos.wyo.gov/Media/2025/SoS_Release_2025-01-03.pdf>
  - Wyoming Voters Reject Property Tax Relief After $2.1 Million Opposition Campaign: <https://www.cpapracticeadvisor.com/2026/11/04/wyoming-voters-reject-property-tax-relief-after-2-1-million-opposition-campaign/193211/>
  - Wyoming Voters Reject Property Tax Relief After $2.1 Million Opposition Campaign: <https://www.cpapracticeadvisor.com/?p=193211>
  - why wyoming voters rejected a major property tax cut: <https://www.governing.com/finance/why-wyoming-voters-rejected-a-major-property-tax-cut>
  - wyoming voters reject sweeping property tax cut: <https://www.governing.com/urban/wyoming-voters-reject-sweeping-property-tax-cut>
  - Wyoming Ballot Measures: <https://www.multistate.us/elections/ballot-measures-wyoming>
  - Ballot measures / Wyoming / 2026: <https://www.multistate.us/elections/ballot-measures/wyoming/2026-initiative-1-254>
  - <https://www.newsfromthestates.com/node/435253>
  - <https://www.newsfromthestates.com/node/436658>
  - 50% property tax exemption will go before voters in 2026; lawmakers may need to consider impacts: <https://www.yahoo.com/news/50-property-tax-exemption-voters-181600631.html>
- 2026-12-13, search "Wyoming 4% property tax cap lawsuit Board of Equalization ruling Hibben": 14 results not cited:
  - Gordon Halts Lawsuit Challenging Wyoming’s Cap On Property Tax Growth: <https://cowboystatedaily.com/2026/01/22/gordon-halts-lawsuit-challenging-wyomings-cap-on-property-tax-growth/>
  - Wyoming Board Of Equalization Asks Judge To End Property Tax Cap: <https://cowboystatedaily.com/2026/07/02/wyoming-board-of-equalization-asks-judge-to-end-property-tax-cap/>
  - Wyoming Board Of Equalization Agrees To Honor 4% Property Tax Cap For Now: <https://cowboystatedaily.com/2026/07/03/wyoming-board-of-equalization-agrees-to-honor-4-property-tax-cap-for-now/>
  - svinews.com: <https://svinews.com/?p=120423>
  - Wyoming local governments’ ability to collect property taxes in limbo due to uncertainty over 4% cap: <https://wtop.com/national/2026/06/wyoming-local-governments-ability-to-collect-property-taxes-in-limbo-due-to-uncertainty-over-4-cap/>
  - Wyoming governor sues Board of Equalization, asks court to enforce property tax cap: <https://wtop.com/news/2026/06/wyoming-governor-sues-board-of-equalization-asks-court-to-enforce-property-tax-cap/>
  - Colorado Politics: <https://www.coloradopolitics.com/2026/07/05/wyoming-governor-sues-state-board-asks-court-to-enforce-property-tax-cap-out-west-roundup/>
  - equalization board agrees apply tax cap while legal battle unfolds: <https://www.newsfromthestates.com/article/equalization-board-agrees-apply-tax-cap-while-legal-battle-unfolds>
  - <https://www.newsfromthestates.com/node/415283>
  - <https://www.thecooldown.com/?p=738145>
  - District judge grants restraining order on 4% cap on property taxes: <https://www.wyomingpublicmedia.org/politics-government/2026-06-19/district-judge-grants-restraining-order-on-4-cap-on-property-taxes>
  - Equalization Board agrees to apply tax cap while legal battle unfolds: <https://www.wyomingpublicmedia.org/wyoming-economy/2026-07-07/equalization-board-agrees-to-apply-tax-cap-while-legal-battle-unfolds>
  - equalization board counter sues governor over tax cap after judge orders certification of property tax values: <https://wyofile.com/equalization-board-counter-sues-governor-over-tax-cap-after-judge-orders-certification-of-property-tax-values/>
  - judge backs gordon on property tax cap question for now: <https://wyofile.com/judge-backs-gordon-on-property-tax-cap-question-for-now/>
- 2026-12-13, read:
  - <https://cslf.gsu.edu/files/2025/07/cslf2501v2.pdf>
  - <https://ptd.wyo.gov/ownerocc/pages/home>
  - <https://sos.wyo.gov/Elections/Docs/2024/Results/General/2024_General> (address shortened in the transcript; the full address was not recorded)
  - <https://sos.wyo.gov/Elections/Docs/2026/Results/General/2026_Wyoming> (address shortened in the transcript; the full address was not recorded)
  - <https://statutes.wyoleg.gov/NXT/gateway.dll/2025%20Wyoming%20Statute> (address shortened in the transcript; the full address was not recorded)
  - <https://statutes.wyoleg.gov/NXT/gateway.dll/2026%20Wyoming%20Statute> (address shortened in the transcript; the full address was not recorded)
  - <https://www.talbotcountymd.gov/press-releases/council-highlights-fy27-budget-introduction>
  - <https://www.talbotcountymd.gov/uploads/File/Council_2022/Resolutions/Res.%20359%20%28Res.%20to%20Amend%20Sec.%20614%20of%20Tal.%20Co.%20Charter%20-%20.01%20%29%20As%20Approved%20by%20Voters.pdf>
  - <https://www.wyoleg.gov/Legislation/2026/HB0124>
- 2026-12-24, read:
  - <https://www.atr.org/>
  - <https://atr.org/wp-content/cache/flying-press/70178b5f25c4.google-font.css>
  - <https://atr.org/wp-content/themes/atr/assets/css/styles.min.css>
- 2026-12-25, read:
  - <https://fonts.googleapis.com/css2?family=Zilla+Slab:wght@700&family=Spectral:ital,wght@0,400;0,500;1,400&family=Libre+Franklin:wght@400;500;600&display=swap>
  - <https://fonts.gstatic.com/s/librefranklin/v20/jizDREVItHgc8qDIbSTKq4XkRiUf2zcZiVbJ.woff2>
  - <https://fonts.gstatic.com/s/spectral/v15/rnCt-xNNww_2s0amA9M8onrmTNmnUHo.woff2>
  - <https://fonts.gstatic.com/s/spectral/v15/rnCr-xNNww_2s0amA9M5knjsS_ul.woff2>
  - <https://fonts.gstatic.com/s/spectral/v15/rnCs-xNNww_2s0amA9vKsW3BafaPWnII.woff2>
  - <https://fonts.gstatic.com/s/zillaslab/v12/dFa5ZfeM_74wlPZtksIFYoEf6HOpW3pwfa0.woff2>
- 2026-12-28, search "Florida Department of Revenue Save Our Homes cap history percentage by year table": 17 results not cited:
  - Report Assessment: <https://edr.state.fl.us/Content/special-research-projects/property-tax-study/Report-Assessment.pdf>
  - files.scpafl.org: <https://files.scpafl.org/files/Public/HISTORICALVALUES/SOHHistoryChart.pdf> (opened later in the session)
  - floridarevenue.com: <https://floridarevenue.com/PROPERTY/DOCUMENTS/jat.pdf>
  - assessment caps: <https://pbcpao.gov/assessment-caps.htm>
  - SAVE OUR HOMES: <https://scpafl.org/information/exemptions/save-our-homes>
  - Save Our Homes: <https://srcpa.gov/General/SaveOurHomes>
  - Protecting and Preserving the Save Our Homes Cap: <https://www.floridabar.org/DIVCOM/JN/JNJournal01.nsf/c0d731e03de9828d852574580042ae7a/f14cfa3a6b3a59cd85256dad0048cbdd!OpenDocument&Highlight=0,*>
  - 2012 207ft: <https://www.flsenate.gov/PublishedContent/Session/2012/InterimReports/2012-207ft.pdf>
  - fl january 2022 0: <https://www.lincolninst.edu/app/uploads/legacy-files/fl_january_2022_0.pdf>
  - fl july 2020 final: <https://www.lincolninst.edu/app/uploads/legacy-files/fl_july_2020_final.pdf>
  - fl feb 2018: <https://www.lincolninst.edu/sites/default/files/fl_feb_2018.pdf>
  - FL sourcedocweb ND Tax%20Valuation%20and%20Income%20Limitation%20Rates: <https://www.lincolninst.edu/sites/default/files/gwipp/upload/sources/Florida/FL_sourcedocweb_ND_Tax%20Valuation%20and%20Income%20Limitation%20Rates.pdf>
  - Save Our Homes: <https://www.miamidadepa.gov/pa/faq_save_our_home.asp>
  - You are here: <https://www.pcpao.gov/learn-about/save-our-homes>
  - You are here: <https://www.pcpao.gov/node/517>
  - Portability of Save Our Homes benefits: <https://www.sarasotapropertyappraiser.gov/exemptions/homestead/save-our-homesportability/>
  - Portability of Save Our Homes benefits: <https://www.sc-pa.com/exemptions/homestead/save-our-homesportability>
- 2026-12-28, read:
  - <https://floridarevenue.com/property/Documents/SaveOurHomes.pdf>
- 2026-12-29, read:
  - <https://floridataxwatch.org/Research/Full-Library/truth-in-property-taxation-can-be-hard-to-come-by-3>
  - <https://floridataxwatch.org/Research/Full-Library/truth-in-property-taxation-can-be-hard-to-come-by-5>
  - <https://dat.maryland.gov/SiteAssets/Pages/Tax-Rates/Tax%20Rates%202026-2027%20-%20Tax%20Table%20%26%20Homestead%20Credit%20Caps_July%202026_0926-A.pdf>
  - <https://floridataxwatch.org/Research/Full-Library/ArtMID/39591/ArticleID/18689/Truth-in-Property-Taxation-Can-be-Hard-to-Come-By>
  - <https://floridataxwatch.org/truth-in-property-taxation-can-be-hard-to-come-by>
  - <https://muni.org/Departments/Assembly/SiteAssets/Pages/FOCUS-Budget-and-Taxes/2026%20Property%20Taxes%20Fact%20Sheet.pdf>
  - <https://dat.maryland.gov/SiteAssets/Pages/Tax-Rates/Tax%20Rates%202026-2027%20-%20Tax%20Table%20&%20Homestead%20Credit%20Caps_July%202026_0926-A.pdf>
  - <https://dat.maryland.gov/Pages/Tax-Rates.aspx>
  - <https://apps.web.maine.gov/doe/sites/maine.gov.doe/files/inline-files/PL2005Chapter2_LD1.pdf>
- 2026-12-29, search "Florida TaxWatch "Truth in Property Taxation" can be hard to come by": 17 results not cited:
  - Truth in Property Taxation Can be Hard to Come By: <https://floridataxwatch.org/Research/Full-Library/truth-in-property-taxation-can-be-hard-to-come-by-5> (opened later in the session)
  - Truth in Property Taxation Can be Hard to Come By: <https://floridataxwatch.org/Research/Full-Library/ArtMID/39591/ArticleID/18689/Truth-in-Property-Taxation-Can-be-Hard-to-Come-By> (opened later in the session)
  - truth in property taxation can be hard to come by: <https://floridataxwatch.org/truth-in-property-taxation-can-be-hard-to-come-by> (opened later in the session)
  - Truth in Property Taxation Can be Hard to Come By: <https://floridataxwatch.org/Research/Full-Library/truth-in-property-taxation-can-be-hard-to-come-by-3> (opened later in the session)
  - Truth in Property Taxation Can be Hard to Come By: <https://floridataxwatch.org/Research/Full-Library/acat/1/date/13-3-2019>
  - The TaxWatch Research Blog: <https://floridataxwatch.org/Research/Blog/truth-in-property-taxation-often-hard-to-come-by>
  - Truth in Property Taxation Often Hard to Come By: <https://floridataxwatch.org/Research/Full-Library/ArtMID/39591/ArticleID/16371/Truth-in-Property-Taxation-Often-Hard-to-Come-By>
  - Report TRIM Taxation: <https://edr.state.fl.us/Content/special-research-projects/property-tax-study/Report-TRIM-Taxation.pdf>
  - floridataxwatch.org: <https://floridataxwatch.org/?p=4913>
  - Truth in Property Taxation Often Hard to Come By: <https://floridataxwatch.org/Research/Full-Library/truth-in-property-taxation-often-hard-to-come-by-5>
  - <https://www.floridataxwatch.org/ftw-document/5686/>
  - Property Tax Information for Taxpayers: <https://floridarevenue.com/property/pages/Taxpayers.aspx>
  - Press Releases: <https://floridataxwatch.org/?p=4914>
  - Truth in Millage (TRIM): <https://floridarevenue.com/property/Pages/TRIM.aspx>
  - floridarevenue.com: <https://floridarevenue.com/property/Documents/PTSDetail.pdf>
  - You are here: <https://www.pcpao.gov/node/803>
  - save our taxpayers property tax relief must be accomplished equitably: <https://floridataxwatch.org/Research/Full-Library/save-our-taxpayers-property-tax-relief-must-be-accomplished-equitably>
- 2026-12-29, search "SDAT Maryland "Tax Rates 2026-2027" tax table homestead credit": 18 results not cited:
  - dat.maryland.gov: <https://dat.maryland.gov/media/542>
  - Tax%20Rates%202026 2027%20 %20Tax%20Table%20%26%20Homestead%20Credit%20Caps July%202026 0926 A: <https://dat.maryland.gov/SiteAssets/Pages/Tax-Rates/Tax%20Rates%202026-2027%20-%20Tax%20Table%20%26%20Homestead%20Credit%20Caps_July%202026_0926-A.pdf> (opened later in the session)
  - Tax%20Rates%202026 2027%20 %20Tax%20Table%20%26%20Homestead%20Credit%20Caps July%202026 0726 A: <https://dat.maryland.gov/SiteAssets/Pages/Tax-Rates/Tax%20Rates%202026-2027%20-%20Tax%20Table%20%26%20Homestead%20Credit%20Caps_July%202026_0726-A.pdf>
  - dat.maryland.gov: <https://dat.maryland.gov/node/136>
  - dat.maryland.gov: <https://dat.maryland.gov/media/245>
  - TaxRates2025 2026: <https://dat.maryland.gov/Documents/statistics/TaxRates2025-2026.pdf>
  - 2027fy budget docs operating E50C State Department of Assessments and Taxation: <https://mgaleg.maryland.gov/pubs/budgetfiscal/2027fy-budget-docs-operating-E50C-State-Department-of-Assessments-and-Taxation.pdf>
  - January%201%2c%202026%20Press%20Release%20and%20Report 0326 A: <https://dat.maryland.gov/Documents/Accessible%20Documents/Real%20Property%20Reports/Reassessment%20Reports/January%201%2c%202026%20Press%20Release%20and%20Report_0326-A.pdf>
  - County Taxes - Tax Information: <https://montgomerycountymd.gov/Finance/taxes/info.html>
  - <https://www.princegeorgescountymd.gov/sites/default/files/media-document/Tax%20Facts%202027.pdf>
  - Press%20Release%20 %20SDAT%e2%80%99s%202026%20Reassessment%20Shows%20Property%20Value%20Growth%20at%20Slower%20Pace%2c%20Helping%20Housing%20Affordability 0426 A: <https://dat.maryland.gov/Documents/Press%20Releases%20-%20Accessible/Press%20Release%20-%20SDAT%e2%80%99s%202026%20Reassessment%20Shows%20Property%20Value%20Growth%20at%20Slower%20Pace%2c%20Helping%20Housing%20Affordability_0426-A.pdf>
  - dat.maryland.gov: <https://dat.maryland.gov/media/628>
  - dat.maryland.gov: <https://dat.maryland.gov/SiteAssets/Pages/Assessment-Reports/January%201%2c%202026%20Press%20Release%20and%20Report.pdf>
  - News%20Release SDAT%e2%80%99s%202026%20Reassessment%20Shows%20Property%20Value%20Growth%20at%20Slower%20Pace%2c%20Helping%20Housing%20Affordability: <https://dat.maryland.gov/newsroom/SiteAssets/Pages/default/News%20Release_SDAT%e2%80%99s%202026%20Reassessment%20Shows%20Property%20Value%20Growth%20at%20Slower%20Pace%2c%20Helping%20Housing%20Affordability.pdf>
  - TP2 202(10) 2025: <https://dlslibrary.state.md.us/publications/Exec/SDAT/TP2-202(10)_2025.pdf>
  - 2026fy budget docs operating E50C State Department of Assessments and Taxation.pdf: <https://mgaleg.maryland.gov/pubs/budgetfiscal/2026fy-budget-docs-operating-E50C-State-Department-of-Assessments-and-Taxation.pdf>
  - ​​​​​​​​​​​​​​When and How Do You Apply?: <https://dat.maryland.gov/homeowners/Pages/homestead-tax-credit.aspx>
  - homeowners property tax credit: <https://www.princegeorgescountymd.gov/departments-offices/finance/property-tax-credits/residential/homeowners-property-tax-credit>
- 2026-12-29, search "Shapiro administration announces $226 million property tax relief nearly 37 Pennsylvania revenue": 14 results not cited:
  - Shapiro Administration Makes More Than $1 Billion Available for Property Tax Relief for Homeowners Across Pennsylvania: <https://www.pa.gov/governor/newsroom/2025-press-releases/shapiro-admin-more-than--1b-for-property-tax-relief-across-penns.html>
  - Shapiro Administration Makes More Than $1 Billion Available for Property Tax Relief for Homeowners Across Pennsylvania: <https://www.pa.gov/governor/newsroom/2025-press-releases/shapiro-admin-more-than--1b-for-property-tax-relief-across-penns>
  - shapiro administration announces  226 million headed to nearly 376%2C000 pennsylvanians through expanded property tax rent rebate program  deadline to apply extended to december 31: <https://www.pa.gov/agencies/revenue/newsroom/shapiro-administration-announces--226-million-headed-to-nearly-376%2C000-pennsylvanians-through-expanded-property-tax-rent-rebate-program--deadline-to-apply-extended-to-december-31>
  - property tax rent rebate program delivers more than  1 1 billion under governor shapiros leadership: <https://www.pa.gov/agencies/revenue/newsroom/property-tax-rent-rebate-program-delivers-more-than--1-1-billion-under-governor-shapiros-leadership.>
  - property tax rent rebate program delivers more than  1 1 billion under governor shapiros leadership: <https://www.pa.gov/agencies/revenue/newsroom/property-tax-rent-rebate-program-delivers-more-than--1-1-billion-under-governor-shapiros-leadership>
  - under governor shapiro  ptrr delivers more than  1 1 billion in: <https://www.pa.gov/governor/newsroom/2026-press-releases/under-governor-shapiro--ptrr-delivers-more-than--1-1-billion-in->
  - <https://www.governor.pa.gov/?p=6415737>
  - shapiro administration makes record amount of state funding avai: <https://www.pa.gov/governor/newsroom/2024-press-releases/shapiro-administration-makes-record-amount-of-state-funding-avai>
  - gov shapiro announces opening of the property tax rent rebate ap: <https://www.pa.gov/governor/newsroom/2026-press-releases/gov-shapiro-announces-opening-of-the-property-tax-rent-rebate-ap>
  - gov shapiro announces opening 2025 property tax rent rebate appl: <https://www.pa.gov/governor/newsroom/2025-press-releases/gov-shapiro-announces-opening-2025-property-tax-rent-rebate-appl.html>
  - governor shapiro announces opening of the property tax rent rebate application for eligible older pennsylvanians, people with disabilities: <https://www.pa.gov/agencies/revenue/newsroom/governor-shapiro-announces-opening-of-the-property-tax-rent-rebate-application-for-eligible-older-pennsylvanians,-people-with-disabilities>
  - Lowering Costs for You: <https://www.pa.gov/en/governor/governor-shapiro-s-accomplishments/lowering-costs-for-families.html>
  - Property tax relief coming for millions of Pennsylvanians: <https://www.cbsnews.com/amp/pittsburgh/news/property-tax-relief-coming-for-millions-of-pennsylvanians>
  - governor shapiro and secretary browne announce  258 million headed to seniors and pennsylvanians with disabilities starting july 1st as 2024 property tax rent rebate checks go out: <https://www.pa.gov/agencies/revenue/newsroom/governor-shapiro-and-secretary-browne-announce--258-million-headed-to-seniors-and-pennsylvanians-with-disabilities-starting-july-1st-as-2024-property-tax-rent-rebate-checks-go-out>
- 2026-12-29, search "Metro affordable housing bond 2025 annual report oregonmetro.gov": 17 results not cited:
  - <https://www.portland.gov/phb/documents/2025-metro-housing-bond-progress-report-portland/download>
  - 2024 Metro Housing Bond Annual Report 1: <https://www.oregonmetro.gov/sites/default/files/2025/06/05/2024-Metro-Housing-Bond-Annual-Report_1.pdf>
  - rim.oregonmetro.gov: <https://rim.oregonmetro.gov/WebDrawer/Record/783944/File/document>
  - affordable housing bond oversight committee meeting packet 20250514: <https://www.oregonmetro.gov/sites/default/files/metro-events/affordable-housing-bond-oversight-committee-meeting-packet-20250514.pdf>
  - rim.oregonmetro.gov: <https://rim.oregonmetro.gov/WebDrawer/Record/781986/File/document>
  - rim.oregonmetro.gov: <https://rim.oregonmetro.gov/WebDrawer/Record/785321/File/document>
  - rim.oregonmetro.gov: <https://rim.oregonmetro.gov/WebDrawer/Record/781987/File/document>
  - <https://www.portland.gov/phb/documents/2024-metro-bond-annual-progress-report/download>
  - affordable housing bond oversight committee meeting packet 20250319: <https://oregonmetro.gov/sites/default/files/metro-events/affordable-housing-bond-oversight-committee-meeting-packet-20250319.pdf>
  - rim.oregonmetro.gov: <https://rim.oregonmetro.gov/WebDrawer/Record/781975/File/document>
  - <https://www.portland.gov/phb/documents/metro-housing-bond-portland-local-implementation-strategy-amended-march-2026/download>
  - FINAL 2025 Annual Report: <https://www.nashville-mdha.org/wp-content/uploads/2026/08/FINAL-2025-Annual-Report.pdf>
  - rim.oregonmetro.gov: <https://rim.oregonmetro.gov/WebDrawer/Record/781976/File/document>
  - affordable housing bond oversight committee meeting packet 20250204: <https://oregonmetro.gov/sites/default/files/metro-events/affordable-housing-bond-oversight-committee-meeting-packet-20250204.pdf>
  - <https://www.lrl.mn.gov/docs/2026/mandated/260058.pdf>
  - <https://www.lrl.mn.gov/docs/2026/mandated/261880.pdf>
  - 2023 Metro Housing Bond Annual Report: <https://oregonmetro.gov/sites/default/files/2024/06/25/2023-Metro-Housing-Bond-Annual-Report.pdf>
- 2026-12-29, search "Indiana DLGF memo legislation affecting deductions credits 2026 Cockerill": 15 results not cited:
  - 250612 Cockerill Memo Legislation Affecting Deductions, Exemptions, and Credits: <https://www.in.gov/dlgf/files/2025-memos/250612-Cockerill-Memo-Legislation-Affecting-Deductions,-Exemptions,-and-Credits.pdf>
  - 260617 Lucas Presentation 2026 Legislative Overview 2 pm Final: <https://www.in.gov/dlgf/files/2026-presentations/260617-Lucas-Presentation-2026-Legislative-Overview-2-pm-Final.pdf>
  - 260519 Lucas Culy Presentation Deductions and Credits: <https://www.in.gov/dlgf/files/2026-presentations/260519-Lucas-Culy-Presentation-Deductions-and-Credits.pdf>
  - 250618 Crisler Lucas Marusarz Presentation 2025 Legislative Overview 10 am: <https://www.in.gov/dlgf/files/2025-presentations/250618-Crisler-Lucas-Marusarz-Presentation-2025-Legislative-Overview-10-am.pdf>
  - Legislation Affecting School Funding Matters: <https://www.in.gov/dlgf/files/2026-memos/Legislation-Affecting-School-Funding-Matters.pdf>
  - legislative synopsis 2026: <https://www.in.gov/dor/files/legislative-synopsis-2026.pdf>
  - 250807 Cockerill Presentation Treasurer Conference: <https://www.in.gov/dlgf/files/2025-presentations/250807-Cockerill-Presentation-Treasurer-Conference.pdf>
  - 260429 Cockerill Memo Legislation Affecting Assessment Matters: <https://www.in.gov/dlgf/files/2026-memos/260429-Cockerill-Memo-Legislation-Affecting-Assessment-Matters.pdf>
  - 250618 FAQ Webinar Legislative Update: <https://www.in.gov/dlgf/files/2025-presentations/250618-FAQ-Webinar-Legislative-Update.pdf>
  - Archive: 2026 | 2025 | 2024 | 2023 | 2022: <https://www.in.gov/dlgf/memos-and-presentations/memos/2025-memos>
  - Jacoboski Memo 2025 Legislation Implementation Certified Software Vendors 2: <https://www.in.gov/dlgf/files/2025-memos/Jacoboski-Memo-2025-Legislation-Implementation-Certified-Software-Vendors-2.pdf>
  - 240618 Shackle Memo Legislation Affecting Deductions and Exemptions: <https://in.gov/dlgf/files/2024-memos/240618-Shackle-Memo-Legislation-Affecting-Deductions-and-Exemptions.pdf>
  - 260527 Jacoboski Memo Update to 50 IAC 26 Code Lists: <https://www.in.gov/dlgf/files/2026-memos/260527-Jacoboski-Memo-Update-to-50-IAC-26-Code-Lists.pdf>
  - 260603 Cockerill Memo Legislation Affecting Fire Protection and Emergency Medical Service Funding Matters: <https://www.in.gov/dlgf/files/2026-memos/260603-Cockerill-Memo-Legislation-Affecting-Fire-Protection-and-Emergency-Medical-Service-Funding-Matters.pdf>
  - legislative session 2026 news release: <https://www.in.gov/dor/files/legislative-session-2026-news-release.pdf>
- 2026-12-29, search "Anchorage Assembly 2026 property taxes fact sheet tax cap muni.org": 15 results not cited:
  - Joint%20Assembly%20School%20Board%20Meeting%20Presentation%20 %20Budget%20%26%20Funding%20History%20DISTRIBUTION: <https://www.muni.org/Departments/Assembly/Documents/Joint%20Assembly%20School%20Board%20Meeting%20Presentation%20-%20Budget%20%26%20Funding%20History%20DISTRIBUTION.pdf>
  - Web 2026%20Revised%20Book: <https://www.muni.org/Departments/budget/operatingBudget/2026%20GGOB/2026%20Revised/Web-2026%20Revised%20Book.pdf>
  - Web 00%20 %20GG%20Introduction%202026%201Q: <https://www.muni.org/Departments/budget/operatingBudget/2026%20GGOB/2026%20Revised/Web-00%20-%20GG%20Introduction%202026%201Q.pdf>
  - AO%202026 043%2c%20with%20Conforming%20Amendments: <https://www.muni.org/Departments/budget/operatingBudget/2026%20GGOB/AO%202026-043%2c%20with%20Conforming%20Amendments.pdf>
  - 2026 0122%20MOA%20Budget%20101%20Presentation BAC: <https://www.muni.org/Departments/budget/OperatingArchive/Documents/2026/2026-0122%20MOA%20Budget%20101%20Presentation_BAC.pdf>
  - <https://www.muni.org/Departments/Assembly/SiteAssets/Pages/FOCUS-Budget-and-Taxes/Budget%20Workshop%20Handout.pdf>
  - AO%202026 43%20 %20General%20Government%202025%20Tax%20Rate: <https://www.muni.org/Departments/budget/operatingBudget/2026%20GGOB/AO%202026-43%20-%20General%20Government%202025%20Tax%20Rate.pdf>
  - muni.org: <https://muni.org/Departments/Assembly/SiteAssets/Pages/FOCUS-Budget-and-Taxes/2024%20Property%20Taxes%20Fact%20Sheet.pdf>
  - Web%2002%20 %20Budget%20Overview: <https://www.muni.org/Departments/budget/operatingBudget/2026%20GGOB/2026%20Approved/Web%2002%20-%20Budget%20Overview.pdf>
  - Web 03%20 %20GG%20Taxes%202026%201Q: <https://www.muni.org/Departments/budget/operatingBudget/2026%20GGOB/2026%20Revised/Web-03%20-%20GG%20Taxes%202026%201Q.pdf>
  - Web 01%20 %20GG%20Assembly%20Documents%202026%201Q: <https://www.muni.org/Departments/budget/operatingBudget/2026%20GGOB/2026%20Revised/Web-01%20-%20GG%20Assembly%20Documents%202026%201Q.pdf>
  - muni.org: <https://muni.org/Departments/Assembly/Documents/2022%20MOA%20Property%20Taxes%20Fact%20Sheet.pdf>
  - 2026 0106%20MOA%20Budget%20101%20Presentation FINAL: <https://www.muni.org/Departments/Assembly/SiteAssets/Pages/FOCUS-Budget-and-Taxes/2026-0106%20MOA%20Budget%20101%20Presentation_FINAL.pdf>
  - 10.G.17.  AO%202026 44 2026%201Q%20ASD%20Tax%20Levy%20AO: <https://www.muni.org/Departments/Assembly/Documents/10.G.17.--AO%202026-44_2026%201Q%20ASD%20Tax%20Levy%20AO.pdf>
  - Web%202026%20 %20Appendix%20G: <https://www.muni.org/Departments/budget/operatingBudget/2026%20GGOB/2026%20Approved/Web%202026%20-%20Appendix%20G.pdf>
- 2026-12-29, search "Anchorage Assembly "AIM 8-2025" tax cap": 17 results not cited:
  - The Tax Cap: A Post-Unification Policy that Endures: <https://www.muni.org/50/PressReleases/Pages/The-Tax-Cap-Endures.aspx>
  - AO%202024 105%28SA%29 1 AO%20Project%20Anchorage%20Sales%20Tax DRAFT%20Feb2025.V2.1: <https://muni.org/Departments/Assembly/SiteAssets/Pages/Project-Anchorage-Sales-Tax-Proposal/AO%202024-105%28SA%29_1_AO%20Project%20Anchorage%20Sales%20Tax_DRAFT%20Feb2025.V2.1.pdf>
  - AR%202025 265%2c%20As%20Amended: <https://www.muni.org/Departments/Assembly/SiteAssets/Pages/FOCUS-Budget-and-Taxes/AR%202025-265%2c%20As%20Amended.pdf>
  - Joint%20Assembly%20School%20Board%20Meeting%20Presentation%20 %20Budget%20%26%20Funding%20History%20DISTRIBUTION: <https://www.muni.org/Departments/Assembly/Documents/Joint%20Assembly%20School%20Board%20Meeting%20Presentation%20-%20Budget%20%26%20Funding%20History%20DISTRIBUTION.pdf>
  - get documents: <https://www.akleg.gov/basis/get_documents.asp?docid=5262>
  - 10.G.11.  AO%202024 105%28S 2%29: <https://muni.org/Departments/Assembly/SiteAssets/Pages/Project-Anchorage-Sales-Tax-Proposal/10.G.11.--AO%202024-105%28S-2%29.pdf>
  - Web 00%20 %20General%20Government%20Introduction%202025%201Q: <https://www.muni.org/Departments/budget/operatingBudget/2025%20GGOB/2025%20Revised%20Final/Web-00%20-%20General%20Government%20Introduction%202025%201Q.pdf>
  - Web 2025%20Revised%20Book: <https://www.muni.org/Departments/budget/operatingBudget/2025%20GGOB/2025%20Revised%20Final/Web-2025%20Revised%20Book.pdf>
  - AO%202025 46%20 %20Anchorage%20School%20District%202025%20Tax%20Rate: <https://muni.org/Departments/budget/operatingBudget/2025%20GGOB/2025%20Revised/AO%202025-46%20-%20Anchorage%20School%20District%202025%20Tax%20Rate.pdf>
  - 10.G.10.  AO%202024 105: <https://muni.org/Departments/Assembly/Documents/10.G.10.--AO%202024-105.pdf>
  - ao 2024 105 1 ao project anchorage v43 clean for submissiondocx: <https://s3.documentcloud.org/documents/25282562/ao_2024-105_1_ao_project_anchorage_v43_clean_for_submissiondocx.pdf>
  - anchorage assembly rejects special election on proposed 3 sales tax: <https://www.adn.com/alaska-news/anchorage/2025/03/19/anchorage-assembly-rejects-special-election-on-proposed-3-sales-tax/>
  - 2025 0821%20BFC%20 %20AR%202025 XXX%20FY26%20Budget%20Priorities DRAFT%20(clean): <https://www.muni.org/Departments/Assembly/SiteAssets/Pages/BudgetandFinanceCommittee-of-the-Whole/2025-0821%20BFC%20-%20AR%202025-XXX%20FY26%20Budget%20Priorities_DRAFT%20(clean).pdf>
  - AO 2025 117 2 AM FOR AO 2025 XX BED TAX INCREASE BRAWLEY FINAL.DOCX: <https://www.muni.org/Departments/Assembly/SiteAssets/Pages/Tax-Reform-Proposals/AO_2025-117_2_AM_FOR_AO_2025-XX_BED_TAX_INCREASE_BRAWLEY_FINAL.DOCX.pdf>
  - Web 05%20 %20School%20Documents%20and%20Tax%202025%201Q: <https://www.muni.org/Departments/budget/operatingBudget/2025%20GGOB/2025%20Revised%20Final/Web-05%20-%20School%20Documents%20and%20Tax%202025%201Q.pdf>
  - AO%202025 97%20Worksession: <https://www.muni.org/Departments/Assembly/Documents/AO%202025-97%20Worksession.pdf>
  - anchorage assembly approves 657 million budget for 2026: <https://www.adn.com/alaska-news/anchorage/2025/11/19/anchorage-assembly-approves-657-million-budget-for-2026/>
- 2026-12-29, search "Maine Public Law 2005 chapter 2 LD 1 "An Act To Increase the State Share of Education Costs, Reduce Property Taxes" text": 14 results not cited:
  - 05 LD1 TextChapter2: <https://www.maine.gov/dafs/bablo/sites/maine.gov.dafs.economist/files/pub/05-LD1-TextChapter2.pdf>
  - PL2005Chapter2 LD1: <https://apps.web.maine.gov/doe/sites/maine.gov.doe/files/inline-files/PL2005Chapter2_LD1.pdf> (opened later in the session)
  - 122 LD 0001: <https://lldc.mainelegislature.org/Open/LDs/122/122-LD-0001.pdf>
  - PUBLIC2 1: <https://legislature.maine.gov/legis/bills/bills_122nd/chapters/PUBLIC2-1.asp>
  - LD000101 69: <https://legislature.maine.gov/legis/bills/bills_122nd/billtexts/LD000101-69.asp>
  - MAINE STATE LEGISLATURE: <https://lldc.mainelegislature.org/Open/Sums/122/sum122-LD-0001A.pdf>
  - PUBLIC2 1: <https://mainelegislature.org/legis/bills/bills_122nd/chapters/PUBLIC2-1.asp>
  - LD000101 21: <https://legislature.maine.gov/legis/bills/bills_122nd/billtexts/LD000101-21.asp>
  - LD000101 19: <https://legislature.maine.gov/legis/bills/bills_122nd/billtexts/LD000101-19.asp>
  - LD000101 1: <https://legislature.maine.gov/legis/bills/bills_122nd/billtexts/LD000101-1.asp>
  - Previous PageTable Of ContentsNext Page: <https://legislature.maine.gov/ros/LOM/LOM122nd/1Pub1-40/Pub1-40-01.htm>
  - MAINE STATE LEGISLATURE: <https://lldc.mainelegislature.org/Open/Laws/2003/2003_IB_c002.pdf>
  - LD046801 338: <https://legislature.maine.gov/legis/bills/bills_122nd/billtexts/LD046801-338.asp>
  - lh122 LD 0001: <https://lldc.mainelegislature.org/Open/Meta/LegHist/122/lh122-LD-0001.pdf>
- 2026-12-29, search "Census Bureau state and local government finances state-level estimates not available 2001 2003": 18 results not cited:
  - www2.census.gov: <https://www2.census.gov/govs/local/estimatetechdoc2003.pdf> (opened later in the session)
  - www2.census.gov: <https://www2.census.gov/govs/local/estimatetechdoc2005.pdf> (opened later in the session)
  - www2.census.gov: <https://www2.census.gov/govs/local/estimatetechdoc2004.pdf>
  - 2003 State & Local Government Finance Historical Datasets and Tables: <https://www.census.gov/data/datasets/2003/econ/local/public-use-datasets.html>
  - The U.S. Census Bureau: <https://webarchive.library.unt.edu/eot2008/20081105220150/http:/www.census.gov/govs/www/stateloctechdoc.html>
  - webarchive.library.unt.edu: <https://webarchive.library.unt.edu/web/20080916013559/http://www.census.gov/govs/estimate/03sl00us.html>
  - 2003 State & Local Government Finance Historical Tables: <https://www.census.gov/data/tables/2003/econ/gov-finances/summary-tables.html>
  - The U.S. Census Bureau: <https://webarchive.library.unt.edu/eot2008/20090822021927/http:/www.census.gov/govs/www/stateloctechdoc2003.html>
  - Table 1.  State and Local Government Finances by Level of Government and by State: 2003-04: <https://webarchive.library.unt.edu/eot2008/20090507031420/http://www.census.gov/govs/estimate/0400ussl_1.htm>
  - 2001 State & Local Government Finance Historical Tables: <https://www.census.gov/data/tables/2001/econ/gov-finances/summary-tables.html>
  - state local govt fin user notes: <https://www2.census.gov/govs/local/state-local_govt_fin_user_notes.pdf> (opened later in the session)
  - The United States Census Bureau conducts an Annual Survey of: <https://webarchive.library.unt.edu/web/20090822021227/http:/www.census.gov/govs/www/stateloctechdoc.html>
  - corpora.tika.apache.org: <https://corpora.tika.apache.org/base/docs/govdocs1/723/723937.pdf>
  - The U.S. Census Bureau: <https://webarchive.library.unt.edu/web/20090814114054/http:/www.census.gov/govs/www/estimate04.html>
  - 2001 State & Local Government Finance Historical Datasets and Tables: <https://www.census.gov/data/datasets/2001/econ/local/public-use-datasets.html>
  - Federal, State, and Local Governments State and Local Government Finances Technical Documentation |: <https://webarchive.library.unt.edu/eot2008/20080920060506/http:/www.census.gov/govs/www/04censustechdoc.html>
  - The U.S. Census Bureau: <https://webarchive.library.unt.edu/eot2008/20090506185355/http://www.census.gov/govs/www/estimate03.html>
  - <https://www.census.gov/content/dam/Census/library/publications/2003/econ/00allpub.pdf>
- 2026-12-30, read:
  - <https://www2.census.gov/govs/local/estimatetechdoc2005.pdf>
  - <https://www2.census.gov/govs/local/estimatetechdoc2003.pdf>
  - <https://www2.census.gov/govs/local/state-local_govt_fin_user_notes.pdf>
- The Georgia State University Center for State and Local Finance HB 581 analysis and the Talbot County FY27 budget release (both read on 2026-12-13, listed above) were proposed by the audit and dropped because they returned 404 at the final link check.

**In your original matrix or the audit files, removed from the site.** Titles and states come from the workbook's Sources sheet where it lists the address; for addresses that appear only inside a matrix cell, the state is that row and the title is the address. The audit integration (Dec. 13, 2026) replaced or dropped addresses that no longer worked and one miscited statute (Ohio R.C. 1313.36, a receivership section); where a patch file names the address exactly, it is given.

- Florida: *statutes index (App mode Display Statute)* (Constitution & statutes). Workbook: 50-state matrix, Sources. Patch: `deliverables/audit-integration/patches/FL.py`. <http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&URL=0200-0299/0200/Sections/0200.065.html>
- Idaho: *HB292-Synopsis-for-home-page-04-18.pdf* (Local government). Workbook: 50-state matrix, Sources. Patch: `deliverables/audit-integration/patches/ID.py`. <https://adacounty.id.gov/wp-content/uploads/2023/04/HB292-Synopsis-for-home-page-04-18.pdf>
- Colorado, Georgia, Indiana, Nebraska, New Jersey, Ohio, South Dakota, Texas, Wyoming: *Iowa Leads the Nation in Property Tax Relief: Ranking State Reforms of the Past Decade* (Free-market groups & GOP caucuses). Workbook: 50-state matrix, Analyses, Sources. No patch file names the address. <https://archive.commonsenseinstituteus.org/iowa/research/taxes-and-fees/iowa-leads-the-nation-in-property-tax-relief-ranking-state-reforms-of-the-past-decade>
- Georgia: *Georgia Property Owners Receive Tax Break* (Research & associations). Workbook: 50-state matrix, Sources. Patch: `deliverables/audit-integration/patches/GA.py`. <https://atlantarealtors.com/resources/news/detail/georgia-property-owners-receive-tax-break>
- Ohio: *Section 1313.36 - Ohio Revised Code* (Bills & legislative documents). Workbook: 50-state matrix, Sources. No patch file names the address. <https://codes.ohio.gov/ohio-revised-code/section-1313.36>
- Montana: *montana-supreme-court-sides-with-state-orders-counties-levy-full-statewide-school-mills* (News). Workbook: 50-state matrix, Sources. Patch: `deliverables/audit-integration/patches/MT.py`. <https://dailymontanan.com/2023/11/28/montana-supreme-court-sides-with-state-orders-counties-levy-full-statewide-school-mills/>
- Maryland: *Tax Rates 2026-2027 - Tax Table & Homestead Credit Caps* (State government). Workbook: 50-state matrix, Sources. No patch file names the address. <https://dat.maryland.gov/SiteAssets/Pages/Tax-Rates/Tax%20Rates%202026-2027%20-%20Tax%20Table%20%26%20Homestead%20Credit%20Caps_July%202026_0926-A.pdf>
- Florida: *truth-in-property-taxation-can-be-hard-to-come-by-3* (Free-market groups & GOP caucuses). Workbook: 50-state matrix, Analyses, Sources. No patch file names the address. <https://floridataxwatch.org/Research/Full-Library/truth-in-property-taxation-can-be-hard-to-come-by-3>
- Missouri: *Missouri House of Representatives FOR IMMEDIATE RELEASE:* (Bills & legislative documents). Workbook: 50-state matrix, Sources. Patch: `deliverables/audit-integration/patches/MO.py`. <https://house.mo.gov/PressRelease.aspx?prid=89>
- Florida: *2026 Florida Amendment Guide* (Free-market groups & GOP caucuses). Workbook: 50-state matrix, Analyses, Sources. Patch: `deliverables/audit-integration/patches/FL.py`. <https://jamesmadison.org/2026-florida-amendment-guide/>
- Kentucky: *section-132-017* (Courts & legal codes). Workbook: 50-state matrix, Sources. Patch: `deliverables/audit-integration/patches/KY.py`. <https://law.justia.com/codes/kentucky/chapter-132/section-132-017/>
- California: *codes displayText.xhtml* (Constitution & statutes). Workbook: 50-state matrix, Sources. Patch: `deliverables/audit-integration/patches/CA.py`. <https://leginfo.legislature.ca.gov/faces/codes_displayText.xhtml?lawCode=CONS&division=&title=&part=&chapter=&article=13A>
- Alabama: *text HB310 2026* (Courts & legal codes). Workbook: 50-state matrix, Sources. Patch: `deliverables/audit-integration/patches/AL.py`. <https://legiscan.com/AL/text/HB310/2026>
- Idaho: *STATEMENT OF PURPOSE RS32054C2 / H0074* (Bills & legislative documents). Workbook: 50-state matrix, Sources. Patch: `deliverables/audit-integration/patches/ID.py`. <https://legislature.idaho.gov/wp-content/uploads/sessioninfo/2025/legislation/H0074SOP.pdf>
- Maryland: *montgomery-county-ballot-questions-―-on-property-taxes-council-makeup-explained* (News). Workbook: 50-state matrix, Sources. No patch file names the address. <https://marylandmatters.org/2020/09/29/montgomery-county-ballot-questions-―-on-property-taxes-council-makeup-explained/>
- North Carolina: *S474-SMBA-141(sl)-v-8* (Bills & legislative documents). Workbook: 50-state matrix, Sources. No patch file names the address. <https://ncleg.gov/Legislation/SummariesPublication/Summary/2024/11/S474-SMBA-141(sl)-v-8/>
- Arkansas: *Arkansas SJR16 | AN AMENDMENT TO THE ARKANSAS CONSTI…* (Courts & legal codes). Workbook: 50-state matrix, Sources. Patch: `deliverables/audit-integration/patches/AR.py`. <https://policyrisk.com/state-bill/AR-SJR16-2025>
- Delaware: *New Castle County Budget Archives* (News). Workbook: 50-state matrix, Sources. Patch: `deliverables/audit-integration/patches/DE.py`. <https://townsquaredelaware.com/tag/new-castle-county-budget/>
- Alaska: *Anchorage Daily News* (News). Workbook: 50-state matrix, Sources. Patch: `deliverables/audit-integration/patches/AK.py`. <https://www.adn.com/article/20160405/anchorage-voters-support-tax-cap-initiative-and-marijuana-taxes>
- Indiana: *STATE OF INDIANA DEPARTMENT OF LOCAL GOVERNMENT FINANCE* (State government). Workbook: 50-state matrix, Sources. Patch: `deliverables/audit-integration/patches/IN.py`. <https://www.in.gov/dlgf/files/2026-memos/260527-Cockerill-Memo-Legislation-Affecting-Deductions,-Credits,-and-Exemptions.pdf>
- Maine, Massachusetts, Michigan, Minnesota, Mississippi, Missouri, Montana, Nevada, New Mexico, New York, Rhode Island, South Dakota, Washington, West Virginia, Wisconsin: *levy limits 2022.xlsx* (Research & associations). Workbook: 50-state matrix, Sources. Patch: `deliverables/audit-integration/patches/MS.py`. <https://www.lincolninst.edu/app/uploads/2024/12/levy_limits_2022.xlsx>
- Wisconsin: *revenue and expenditure limits 2022.xlsx* (Research & associations). Workbook: 50-state matrix, Sources. No patch file names the address. <https://www.lincolninst.edu/app/uploads/2024/12/revenue_and_expenditure_limits_2022.xlsx>
- Oklahoma, Wisconsin: *Understanding state property tax limits* (title taken from the address). Workbook: 50-state matrix. No patch file names the address. <https://www.lincolninst.edu/publications/policy-downloads/understanding-state-property-tax-limits/>
- Oklahoma, Wisconsin: *State requirements under truth in taxation laws property taxes* (title taken from the address). Workbook: 50-state matrix. No patch file names the address. <https://www.lincolninst.edu/publications/working-papers/state-requirements-under-truth-in-taxation-laws-property-taxes/>
- audit files only: *Pl2005chapter2 ld1.pdf* (title taken from the address). Workbook: not in the workbook. Patch: `deliverables/audit-integration/patches/ME.py`. <https://www.maine.gov/doe/sites/maine.gov.doe/files/inline-files/PL2005Chapter2_LD1.pdf>
- Maine: *2019mvrstats.pdf* (State government). Workbook: 50-state matrix, Sources. Patch: `deliverables/audit-integration/patches/ME.py`. <https://www.maine.gov/revenue/sites/maine.gov.revenue/files/inline-files/2019mvrstats.pdf>
- Maine: *Dear DEAR:* (State government). Workbook: 50-state matrix, Sources. Patch: `deliverables/audit-integration/patches/ME.py`. <https://www.maine.gov/revenue/sites/maine.gov.revenue/files/inline-files/2024%20Municipal%20Valuation%20Return%20Statistical%20Summary%20Report.pdf>
- Massachusetts: *Not allowed | Mass Gov (reporting-prop-2-12-election-results-and-related-fy2025-analysis)* (State government). Workbook: 50-state matrix, Sources. Patch: `deliverables/audit-integration/patches/MA.py`. <https://www.mass.gov/info-details/reporting-prop-2-12-election-results-and-related-fy2025-analysis>
- Nebraska: *Nebraska Legislature (search by number)* (Bills & legislative documents). Workbook: 50-state matrix, Sources. No patch file names the address. <https://www.nebraskalegislature.gov/bills/search_by_number.php?DocumentNumber=LR19CA&Legislature=109>
- New Mexico: *2026-CA-and-GOB-Questions.pdf* (Local government). Workbook: 50-state matrix, Sources. No patch file names the address. <https://www.rooseveltcounty.com/wp-content/uploads/2026/08/2026-CA-and-GOB-Questions.pdf>

## 10. Problems found while compiling

This section was first written before the code review (Part 4). It now records what the review did with each problem.

- Sources titled with a web-address slug: 0 remain. The five found earlier (one Maine, three Maryland, one Florida) now carry the headline each page shows; the Florida TaxWatch link moved to the page that holds the briefing.
- Titles with a site name after a vertical bar (" | ") now use a dash.
- The archived Common Sense Institute ranking (archive.commonsenseinstituteus.org), cited in nine states, returned 404. Every citation now points to the live copy already cited for Iowa.
- Replaced with live successors: the Indiana DLGF memo of May 27, 2026 (the address without commas), the Maryland SDAT 2026-27 tax table (the July revision; the September revision cited before is gone at both spellings, and the July file carries the figures the Maryland page cites: county homestead caps from 0% in Talbot and Worcester to 10%), and P.L. 2005, ch. 2 for Maine (the Legislature's copy).
- Address changes made by the review (old, then new):
  - <https://archive.commonsenseinstituteus.org/iowa/research/taxes-and-fees/iowa-leads-the-nation-in-property-tax-relief-ranking-state-reforms-of-the-past-decade> became <https://commonsenseinstituteus.org/iowa/research/iowa-leads-the-nation-in-property-tax-relief-ranking-state-reforms-of-the-past-decade/>
  - <https://www.in.gov/dlgf/files/2026-memos/260527-Cockerill-Memo-Legislation-Affecting-Deductions,-Credits,-and-Exemptions.pdf> became <https://www.in.gov/dlgf/files/2026-memos/260527-Cockerill-Memo-Legislation-Affecting-Deductions-Credits-and-Exemptions.pdf>
  - <https://dat.maryland.gov/SiteAssets/Pages/Tax-Rates/Tax%20Rates%202026-2027%20-%20Tax%20Table%20%26%20Homestead%20Credit%20Caps_July%202026_0926-A.pdf> became <https://dat.maryland.gov/SiteAssets/Pages/Tax-Rates/Tax%20Rates%202026-2027%20-%20Tax%20Table%20&%20Homestead%20Credit%20Caps_July%202026_0726-A.pdf>
  - <https://floridataxwatch.org/Research/Full-Library/truth-in-property-taxation-can-be-hard-to-come-by-3> became <https://floridataxwatch.org/truth-in-property-taxation-can-be-hard-to-come-by/>
  - <https://www.maine.gov/doe/sites/maine.gov.doe/files/inline-files/PL2005Chapter2_LD1.pdf> became <https://lldc.mainelegislature.org/Open/Laws/2005/2005_PL_c002.pdf>
- The per-person charts drew a straight line from FY2002 to FY2004 across a year with no data. Every state and the U.S. series lack FY2003 because, in the Census Bureau's words, the sample "was redesigned to provide only national by level/type of government estimates" for 2001 and 2003 (State and Local Government Finances, 2003 and 2005 Technical Documentation; Historical Aggregates user notes: "local government aggregates are not available at the state level"). The lines now break there, and the caption on every state page says why. Those documents are listed in section 9 as read; the site does not link them.
- Two earlier "404" results were faults in the first link check, which cut addresses at commas and parentheses: the Pennsylvania $226 million release returns 200, and the Ballotpedia Arizona measure page blocks scripts (403). The second check fed full addresses.
- The code review found data the rebuilt site had never shown: author names on 159 taxpayer-group statements, 23 items cited elsewhere in the research, 55 groups checked with nothing since 2021, truth-in-taxation outcomes for 10 states, and four Census source notes. All now appear on the state pages, and the build check covers them.
- Every address in the data now appears on a page.
- Still returning 404 on 2026-12-29, with no successor found (4); each stays cited, since the page records what the source said: 2026 Property Taxes Fact Sheet (AK, https://www.muni.org/Departments/Assembly/SiteAssets/Pages/FOCUS-Budget-and-Taxes/2026%20Property%20Taxes%20Fact%20Sheet.pdf); Anchorage AIM 8-2025, sales tax proposal crosswalk (AO 2024-105) (AK, https://muni.org/Departments/Assembly/Documents/AIM%208-2025.pdf); Draft Anchorage resolution on property tax escalation limits (Sulte, Feb. 25, 2025) (AK, https://muni.org/Departments/Assembly/Documents/DRAFT%20AR%20re%20Property%20Tax%20Excalation%20Limitations.pdf); Metro affordable housing bond 2025 annual report (OR, https://www.oregonmetro.gov/sites/default/files/2026-06/metro_affordable_housing_bond_2025_annual_report_05.01.2026.pdf).
- 37 more did not answer the script or returned a server error on 2026-12-29 (mostly state legislature sites that drop automated requests). They are marked in `sources.csv` and were not treated as dead.
