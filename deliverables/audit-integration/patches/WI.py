"""WI. Applied: Question 1 passed Nov. 3, 2026 (50.8% yes, unofficial; does not reach the 2023 veto, which LeMieux
upheld); veterans credit includes individual unemployability (audit, consistent with DOR); stray-paste ttx card
(Badger 'Failure of tax-and-schools deal') rewritten from the profile's own description of that deal; TIF claim in the
'get around it' line attributed to the Badger Institute; current charges 23.4%; resources retitled, dead Lincoln
workbooks dropped.
Not applied (could not verify; docs.legis.wisconsin.gov returned 503 / closed connections on every attempt):
technical college 1.5-mill cap claimed stale since 2013 Act 20; five-year 5% carryforward of unused levy capacity.
Not applied: national comparison; 'Worked' verdict; chart residuals; advocacy figures (WILL 300%, Badger $864,
Felzkowski $246, IRG $16.8bn) kept attributed."""
from lib import *
A='WI'
fr(A,'credits',"- Veterans and surviving spouses property tax credit for veterans with a 100% service-connected disability.","- Veterans and surviving spouses property tax credit for veterans with a 100% service-connected disability rating or individual unemployability.")
r(A,'loop',"fees and charges are 31% of local own-source revenue.","current charges are 23.4% of local own-source revenue (27% nationally).")
r(A,'worked',"Tax incremental districts raise municipal levy limits while their added value stays off the tax base.","Tax incremental districts raise municipal levy limits while their added value stays off the tax base, which the Badger Institute says can raise other owners' rates.")
r(A,'reforms',"Nov. 3, 2026 ballot: Question 1, a constitutional amendment referred by the Legislature on February 19, 2026, would bar the governor from using the partial veto to create or increase any tax or fee (Ballotpedia, as of October 11, 2026). No measure on property tax limits is on the ballot.","Nov. 3, 2026: voters approved Question 1 (50.8% yes, unofficial), a constitutional amendment barring the governor from using the partial veto to create or increase any tax or fee; it does not undo the 2023 veto. No measure on property tax limits was on the ballot.")
for x in S(A)['ttx']:
    if x['ti'].startswith('Failure of tax-and-schools deal'):
        x['post']="Reviews the $1.8 billion tax-and-spending deal between Gov. Evers and the Legislature (about $870 million in one-time rebates and about $315 million more in special education aid), which passed the Assembly and failed 15-18 in the Senate, and argues its failure is a chance to pursue relief that constrains property tax growth."
for o in ["levy limits 2022.xlsx","revenue and expenditure limits 2022.xlsx"]: res(A,old_t=o,drop=True)
names={'Wisconsin Legislature: 66.0602':'Wis. Stat. §66.0602 (municipal and county levy limits)','State School Levies Credit':'Department of Revenue: state school levies credit (2025)','voters-in-seven-states-to-decide-13-property-tax-measures-in-2026':'Ballotpedia: voters in seven states to decide 13 property tax measures (Aug. 2026)','22slsstab1.xlsx':'Census Bureau: state and local government finances, FY2022','Wisconsin Supreme Court Upholds Governor’s “400-Year Veto” and Affirms Expansive Partial-Veto Power | Wisconsin Attorneys':'Stafford Rosenbaum: Supreme Court upholds the 400-year veto'}
for o,n in names.items(): res(A,old_t=o,t=n)
addres(A,"News","Wisconsin voters pass two of three constitutional amendments (Nov. 4, 2026)","https://wisconsinexaminer.com/2026/11/04/wisconsin-voters-pass-two-of-three-constitutional-amendments/")
addres(A,"State government","Department of Revenue: levy limit FAQs","https://www.revenue.wi.gov/Pages/FAQS/slf-levy.aspx")
