"""NE. Applied: LB 34 base is the prior request net of last year's excluded amounts (no double count of public safety);
homestead exempt amount cannot exceed the home's taxable value; 2026 nonagricultural Property Tax Credit $118.87 per
$100,000; $1.40bn described as credits plus homestead reimbursements; subsidies tooltip no longer counts foundation aid;
current charges 33.5% (27% U.S.); Omaha Nov. 3 bonds approved ($155m public facilities, $30m parks); Omaha public-safety
hiring described without imputing motive; ballot text in past tense; card notes (CSI six-year projection; Grand Island
council record; LB 575 not enacted, LB 803 enacted; AFP: final bill left sales taxes unchanged; Lincoln figure covers all
tax funds over several years); statute resources retitled; LR19CA search link (503) dropped in favor of the SOS listing.
Not applied: national comparison; 'Failed' verdict; Platte 'taxes grow faster than incomes' (attributed claim);
Douglas County postcard example (already labeled one home); fire-district rate test detail."""
from lib import *
import re
A='NE'
fr(A,'levy',"the property tax request may grow from the prior year's request by the growth percentage","the property tax request may grow from the prior year's request (net of the amounts excluded last year, so exclusions are not counted twice) by the growth percentage")
fr(A,'homestead',"The state reimburses local governments for the lost tax.","The exempt amount can never exceed the home's taxable value. The state reimburses local governments for the lost tax.")
fr(A,'credits',"then growing with statewide valuation (LB 243, 2023).","then growing with statewide valuation (LB 243, 2023). For 2026 the Department of Revenue certified $118.87 per $100,000 of nonagricultural value.")
S(A)['f']['subsidies']['syn']="State credits and homestead reimbursement paid $1.40 billion for tax year 2025 and $1.244 billion in credits is appropriated for FY2025-26; the state also replaced community college operating levies with direct payments."
r(A,'loop',"more than $1.4 billion a year in state credits","more than $1.4 billion a year in state credits and homestead reimbursements")
r(A,'loop',"fees and charges are 40% of local own-source revenue.","current charges are 33.5% of local own-source revenue (27% nationally).")
r(A,'loop',"Omaha voters decide on Nov. 3, 2026 whether to issue bonds for a youth sports complex and a joint police and fire headquarters priced at more than $150 million.","On Nov. 3, 2026 Omaha voters approved up to $155 million in public facilities bonds (including a joint police and fire headquarters and a youth sports complex) and $30 million in parks bonds.")
r(A,'loop',"adds firefighters and police officers, whose property tax funding the LB 34 cap excludes;","adds firefighters and police officers, whose property tax funding falls outside the LB 34 cap;")
r(A,'worked',"Omaha's 2027 budget adds police officers and firefighters, funded outside the cap. Omaha voters decide Nov. 3, 2026 on over $150 million in bonds, which sit outside every limit.","Omaha's 2027 budget adds police officers and firefighters, whose property tax funding the cap excludes. On Nov. 3, 2026 Omaha voters approved up to $185 million in bonds, which sit outside every limit.")
r(A,'reforms',"No Nebraska property tax measure is on the Nov. 3, 2026 ballot. The Secretary of State lists","No Nebraska property tax measure was on the Nov. 3, 2026 ballot. The Secretary of State listed")
tt(A,"Iowa Leads the Nation",rep_post=("behind Iowa's SF 2472, Indiana's SB 1 and Colorado's SB24-233.","behind Iowa's SF 2472, Indiana's SB 1 and Colorado's SB24-233. (A modeled estimate against CSI's baseline; the six years had not yet elapsed.)"))
tt(A,"How Lincoln Raised",rep_post=("to hold collections near $12.8 million.","to hold collections near $12.8 million. (The $284 million to $335 million figure covers all tax-funded spending over several fiscal years; Grand Island's September 2026 council record shows $12.94 million at the prior rate against about $12.09 million the year before.)"))
tt(A,"Lessons from Utah",rep_post=("Platte backs LB 575 (Sen. Robert Hallstrom) to fix both.","Platte backs LB 575 (Sen. Robert Hallstrom) to fix both. (LB 575 did not pass; LB 803 (2026) moves the postcard and hearings to June and July from 2027.)"))
tt(A,"AFP-Nebraska Response",rep_post=("AFP-NE had run two polls and a six-figure campaign against it.","AFP-NE had run two polls and a six-figure campaign against it. (The final LB 34 left sales taxes unchanged.)"))
for x in S(A)['res']:
    m=re.match(r"Nebraska Legislature \(statutes \(statute ([\d.\-]+)\)\)",x['t'])
    if m: x['t']=f"Neb. Rev. Stat. §{m.group(1)}"
res(A,old_t="Nebraska Legislature (articles)",t="Neb. Const. art. VIII §1A")
res(A,url="https://www.NebraskaLegislature.gov/FloorDocs/108/PDF/Final/LB243.pdf",t="LB 243 (2023), final reading copy")
res(A,old_t="LEGISLATIVE BILL 803 Approved by the Governor April 16, 2026",t="LB 803 (2026), slip law")
res(A,url="https://auditors.nebraska.gov/Budget_Info/B2025-2026/2025_Budget_Updates_Slides.pdf",t="Auditor of Public Accounts: 2025 budget updates (LB 34 compliance)")
res(A,old_t="truth in taxation 2024.xlsx",t="Lincoln Institute: truth in taxation laws by state (2024)")
res(A,old_t="22slsstab1.xlsx",t="Census Bureau: state and local government finances, FY2022")
res(A,old_t="absolute-minimum-property-tax-relief-plan-advances-in-nebraska-legislature-with-few-changes",t="Nebraska Examiner: 'Absolute minimum' property tax relief plan advances (Aug. 16, 2024)")
res(A,old_t="pillen-vetoes-bill-defining-snow-ice-removal-flood-management-as-emergency-management-duties",t="Nebraska Examiner: Pillen vetoes snow, ice and flood emergency bill (Apr. 16, 2026)")
res(A,old_t="petition-effort-seeks-to-halve-nebraska-property-taxes-cap-valuations",t="Nebraska Examiner: Petition seeks to halve property taxes (Aug. 25, 2025)")
res(A,old_t="advocates-end-nebraska-property-tax-winner-take-all-hand-count-ballots-petition-effort",t="Nebraska Examiner: Advocates end property tax petition effort (June 10, 2026)")
res(A,old_t="Nebraska Legislature (search by number)",drop=True)
