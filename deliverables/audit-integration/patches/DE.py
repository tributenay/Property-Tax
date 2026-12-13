"""DE. Applied: 'stayed low mostly because counties did not reassess' removed (stale values redistribute; rates adjust); 433% = 5.33x
old assessed values, not bill change; §1914(b) reserve test (>10% disqualifies) and no use in reset year; municipal TnT (22 Del. C.
§1105) and 'only state with no hearing' removed; HB 462 grandfathered ratios up to 1.85x; HB 241 three installments; $676,000
ceiling; 60%/31% school shares removed (no fiscal year/denominator); 11-2 'reported'; $102 = county portion; November bills due
Dec. 31; gross receipts tax; resource titles, county budget address replaces topic archive.
Not applied: CRI GDP growth card (0.34% vs BEA 0.53%) left as the group's claim; Tyler 55% card is attributed testimony."""
from lib import *
A='DE'
fr(A,'assessment',"(base years 1974 in Sussex and 1980s in Kent and New Castle)","(base years 1974 in Sussex, 1983 in New Castle and the 1980s in Kent)")
fr(A,'assessment',"Average New Castle County residential assessments rose about 433% when values were updated.","Average New Castle County residential assessments rose about 433% (to 5.33 times the old values) on the July 1, 2024 valuation date; that is not the change in tax bills, since rates were reset.")
fr(A,'rate',"(if reserves are under 10% of revenue), starting in FY2031 or after the district's next post-reassessment reset.","(unless reserves exceed 10% of annual revenue), starting in FY2031 or after the district's next post-reassessment reset, but not in a reset year.")
S(A)['f']['tnt'].update(more="Municipalities must likewise compute a revenue-neutral rate and publish the percentage above it (22 Del. C. §1105). Delaware law requires no dedicated public hearing on the levy, and owners are mailed new valuations, not a comparison of proposed and revenue-neutral taxes.\nCoded Yes because Delaware meets two of the three key truth-in-taxation requirements (a rollback rate calculation and a governing-body vote to exceed it) but lacks mailed parcel-specific notices.")
S(A)['f']['tnt']['a']="9 Del. C. §8002(e); 22 Del. C. §1105."
fr(A,'schools',"1.85x under HB 462, which became law without the governor's signature in August 2026).","under HB 462, which became law without the governor's signature in August 2026, districts that adopted split rates may keep them at no more than their earlier ratio, up to 1.85x).")
fr(A,'homestead',"(New Castle County raised its value limit from $32,000 to $173,000 and income limits to $50,000 single / $65,000 couple after reassessment;","(New Castle County raised its assessed-value deduction from $32,000 to $173,000, with income limits of $50,000 single / $65,000 couple and a $676,000 home-value ceiling, after reassessment;")
fr(A,'credits',"HB 241 (2025) requires counties to offer installment plans when a primary-residence school tax bill rises $300 or more.","HB 241 (2025) requires counties to let owners pay in at least three equal installments when a primary-residence tax bill rises $300 or more in the first year after reassessment.")
S(A)['f']['statewide'].update(more="The state funds most school operating costs through its unit-based formula.",syn="Delaware levies no state property tax; the state funds most school operating costs through its unit formula.")
r(A,'loopSum',"Through FY2024 the tax stayed low, mostly because counties did not reassess for decades; the 2025 reassessment bills fall after the data used here.","Through FY2024 the tax stayed low; the 2025 reassessment bills fall after the data used here.")
r(A,'loop',"Through FY2024 the tax stayed low, mostly because counties did not reassess for decades; the 2025 reassessment bills fall after the data used here.","Through FY2024 the tax stayed low; the 2025 reassessment bills fall after the data used here.")
r(A,'loop',"Delaware avoided property tax increases for decades by never reassessing, which a court declared unconstitutional in 2020.","Delaware went decades without reassessing, which a court declared unconstitutional in 2020; stale values shifted the burden among owners while officials set rates to meet budgets.")
r(A,'loop',"proposed a 17.2% increase in the county property tax for FY2027 ($102 for the median household) to close a $42 million structural deficit, and County Council adopted it 11-2 on May 26, 2026 (Town Square Delaware);","proposed a 17.2% increase in the county property tax for FY2027 ($102 on the county portion of the median bill) to close a $42 million structural deficit, and County Council adopted it on May 26, 2026, by a reported 11-2 (Town Square Delaware); the new bills went out in November, due Dec. 31, 2026;")
r(A,'loop',"Overall burden: Delaware has no sales tax and low property taxes","Overall burden: Delaware has no general retail sales tax (it taxes gross receipts) and low property taxes")
tt(A,"Legislative Probe",rep_post=("and Tyler Technologies reported inconsistencies in 55% of 11,500 informal appeals.","and Tyler Technologies reported inconsistencies in 55% of the cases it reviewed among 11,500 informal appeals."))
for x in S(A)['ttx']:
    if 'title from URL' in x['ti']: x['ti']='Delaware 2025 special session: what you need to know'
res(A,url="https://www.nfib.com/news/news/delaware-2025-special-session-what-you-need-to-know/",t="Delaware 2025 special session: what you need to know (NFIB)")
res(A,url="https://delcode.delaware.gov/title14/c019/index.html",t="14 Del. C. ch. 19, school taxes")
res(A,url="https://www.lincolninst.edu/app/uploads/2024/10/truth_in_taxation_2024.xlsx",t="Lincoln Institute, truth in taxation summary tables (2024)")
res(A,url="https://www.lincolninst.edu/app/uploads/2025/01/levy_limits_2022.xlsx",t="Lincoln Institute, levy limits summary tables (2022)")
res(A,url="https://www.wilmingtoncitycouncil.com/wp-content/uploads/2026/04/0224-A-Resolution-Urging-the-New-Castle-County-Council-to-Oppose-the-Proposed-17.2-Tax-Increase-for-FY2027-cj.pdf",t="Wilmington City Council Resolution 0224 (April 16, 2026)")
res(A,url="https://townsquaredelaware.com/tag/new-castle-county-budget/",t="New Castle County Executive, FY2027 budget address",u="https://www.newcastlede.gov/DocumentCenter/View/63280/FY2027-NCC-Budget-Address",ty="Local government")
addres(A,"State government","State Auditor, Appoquinimink School District inquiry (Sept. 3, 2025)","https://auditor.delaware.gov/2025/09/03/appoquinimink-school-district/")
addres(A,"Local government","New Castle County tax bills and forms","https://www.newcastlede.gov/232/Tax-Information-Forms")
