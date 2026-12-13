"""OH. Applied: Cincinnati Public Schools' 7-mill levy passed Nov. 3, 2026, 76,812 to 48,701 (61.2%), checked against the
Hamilton County official canvass PDF (loop, worked, reforms; ballot sentences in past tense); HB 186 Inflation Cap Credit
limited to growth in the voted millage at the 20-mill floor, with the inside mills in the floor left to HB 335, checked
against LSC's H.B. 186 final analysis worked example (levy, credits); HB 479 Property Tax Relief Fund described as a
$350 million transfer (LSC H.B. 479 final analysis lists $350 million to the fund; whether the FY2026 surplus fully funded it
is per the audit, unverified); homestead amounts for tax year 2026 ($29,700 standard, $59,400 veterans) from the Ashtabula
County Auditor notice; current charges 21.7% (27% U.S.); Franklin County abatement cost called an estimate; card notes
(CSI modeled estimate; AFP's 'eliminating inside millage' and 'school district' cap compared with the enacted bills);
R.C. 1313.36 resource (miscited, receivership) dropped; resources retitled; Hamilton County canvass added.
Not applied: national comparison; 'Worked' verdict; chart residuals; Buckeye 'half a century' and other attributed card
claims; school levy passage-rate framing (already labeled by election); 409 floor districts (already dated 2023);
'silent organization' notes (already qualified as search results)."""
from lib import *
import re
A='OH'
# HB 186 credit scope (LSC final analysis example: inside mills grow, voted mills held to inflation)
fr(A,'levy','owners in floor districts receive an "Inflation Cap Credit" that holds the district\'s floor revenue growth in each reappraisal or update year to the three-year change in the GDP deflator.',
   'owners in floor districts receive an "Inflation Cap Credit" that holds growth in revenue from the voted millage at the floor in each reappraisal or update year to the three-year change in the GDP deflator. The inside mills counted toward the floor are limited separately by HB 335.')
fr(A,'credits',"owners in school districts on the 20-mill floor receive a credit that limits the district's floor revenue growth in reappraisal years to inflation.",
   "owners in school districts on the 20-mill floor receive a credit that limits growth in revenue from the district's voted floor millage in reappraisal and update years to inflation (inside millage is limited separately by HB 335).")
# HB 479 fund
fr(A,'credits',"and receives up to $350 million.","and receives $350 million, less up to $500,000 for administration.")
fr(A,'subsidies',"and pays up to $350 million for a one-time 2026 homestead reduction.","and pays $350 million for a one-time 2026 homestead reduction.")
r(A,'reforms',"one-time homestead reduction for tax year 2026 from a fund of up to $350 million,","one-time homestead reduction for tax year 2026 from a $350 million fund,")
# Homestead TY2026 amounts
fr(A,'homestead',"…for tax year 2025 bills paid in 2026).","…for tax year 2025 bills paid in 2026 and $29,700 for tax year 2026).")
fr(A,'homestead',"indexed ($58,000 per county auditors)","indexed ($58,000 for tax year 2025 and $59,400 for 2026, per county auditors)")
fr(A,'homestead',"indexed ($29,000 for tax year 2025)","indexed ($29,700 for tax year 2026)")
# Fees
r(A,'loop',"and charges are 31% of local own-source revenue.","and current charges are 21.7% of local own-source revenue (27% nationally).")
# Abatements as estimates
r(A,'loop',"costing $192 million a year in diverted or forgone revenue,","an estimated $192 million a year in diverted or forgone revenue,")
r(A,'worked',"costing $192 million a year and shifting the load onto others;","an estimated $192 million a year in diverted or forgone revenue, which shifts the load onto others;")
# Cincinnati result
r(A,'loop',"put a 7-mill levy costing $245 a year per $100,000 of value on the Nov. 3, 2026 ballot after rescinding a planned earned income tax levy (WCPO, Aug. 4, 2026).",
  "put a 7-mill levy costing $245 a year per $100,000 of value on the Nov. 3, 2026 ballot after rescinding a planned earned income tax levy (WCPO, Aug. 4, 2026). Voters approved it, 76,812 to 48,701 (61.2%).")
r(A,'worked',"Cincinnati Public Schools put a 7-mill levy on the Nov. 3, 2026 ballot.","Cincinnati voters approved a new 7-mill school levy on Nov. 3, 2026, with 61.2% of the vote.")
r(A,'reforms',"No statewide Ohio property tax measure is on the Nov. 3, 2026 ballot. Locally, Cincinnati Public Schools placed a 7-mill levy on that ballot.",
  "No statewide Ohio property tax measure was on the Nov. 3, 2026 ballot. Locally, Cincinnati voters approved a 7-mill Cincinnati Public Schools levy, 76,812 to 48,701 (61.2%, Hamilton County official canvass).")
# Cards
tt(A,"Iowa Leads the Nation",rep_post=("(sixth through tenth places, each below the fifth-place $952).","(sixth through tenth places, each below the fifth-place $952). (A modeled estimate against CSI's baseline; the six years had not yet elapsed.)"))
tt(A,"AFP-OH Statement on House Passage",rep_post=("AFP-OH placed a Key Vote Alert on both bills.","AFP-OH placed a Key Vote Alert on both bills. (As enacted, HB 335 limits inside millage growth in reappraisal and update years to inflation, and a budget commission may restore lost revenue on request. HB 186's credit applies to districts on the 20-mill floor.)"))
# Resources
for x in S(A)['res']:
    m=re.match(r"Section ([\d.]+) - Ohio Revised Code$",x['t'])
    if m: x['t']=f"R.C. {m.group(1)}"; x['ty']="Constitution & statutes"
res(A,old_t="R.C. 1313.36",drop=True)
res(A,old_t="Article XII, Section 2 - Ohio Constitution",t="Ohio Const. art. XII §2")
res(A,old_t="hb186 07 EN html",t="H.B. 186 (2025), enrolled")
res(A,old_t="hb96 07 EN html",t="H.B. 96 (2025), enrolled")
res(A,url="https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/hb186/07_EN/attachments/analysis",t="LSC final analysis: H.B. 186 (2025)")
res(A,url="https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/hb335/05_EN/attachments/analysis",t="LSC final analysis: H.B. 335 (2025)")
res(A,url="https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/hb309/05_EN/attachments/analysis",t="LSC final analysis: H.B. 309 (2025)")
res(A,url="https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/hb129/05_EN/attachments/analysis",t="LSC final analysis: H.B. 129 (2025)")
res(A,old_t="H.B. 479 analysis",t="LSC final analysis: H.B. 479 (2026)")
res(A,old_t="Fleeter Joint Property Tax Committee Testimony 5-8-24 Final",t="Howard Fleeter: testimony to the Joint Committee on Property Tax Review and Reform (May 8, 2024)")
res(A,old_t="Ohio School Boards Association 8050 North High Street, Suite 100",t="Ohio School Boards Association: May 2025 primary election results")
res(A,url="https://wysu.org/ohio-news/2025-10-01/ohio-senate-overrides-veto-eliminating-some-kinds-of-tax-levies",t="WYSU: Ohio Senate overrides veto, eliminating some kinds of tax levies (Oct. 1, 2025)")
res(A,url="https://www.statenews.org/government-politics/2025-10-01/ohio-senate-overrides-veto-eliminating-some-kinds-of-tax-levies",t="Statehouse News Bureau: Ohio Senate overrides veto, eliminating some kinds of tax levies (Oct. 1, 2025)")
res(A,old_t="constitutional-amendment-to-eliminate-property-taxes-in-ohio-will-not-appear-on-november-ballot",t="Ohio Capital Journal: Constitutional amendment to eliminate property taxes will not appear on November ballot (June 9, 2026)")
res(A,old_t="Homestead Savings and Income Update for 2026",t="Ashtabula County Auditor: homestead savings and income update (tax year 2026)")
res(A,old_t="Home - County Auditor Website, Lorain County, Ohio",t="Lorain County Auditor: homestead exemption")
res(A,old_t="truth in taxation 2024.xlsx",t="Lincoln Institute: truth in taxation laws by state (2024)")
res(A,old_t="22slsstab1.xlsx",t="Census Bureau: state and local government finances, FY2022")
addres(A,"Local government","Hamilton County Board of Elections: Nov. 3, 2026 official canvass","https://votehamiltoncountyohio.gov/wp-content/uploads/2026/11/Cumulative-Final.pdf")
