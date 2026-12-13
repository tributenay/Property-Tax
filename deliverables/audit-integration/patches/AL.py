"""AL review (audit reviewed Nov. 24). Applied: HB 155/Act 2026-598; supermajority No->Partial (§269 3/5); sales-tax max removed,
grocery 2%; charges -> current charges (global); Tuscaloosa 51.5 mills = combined; current-use removed from workarounds; 3 cities
wording; TnT 'no notice' narrowed; use restrictions context; 10-mill floor counts county/municipal school levies; RAISE Act;
Limestone HB 310 ratified Nov. 3; statewide 1-mill allocations; county $1.8M as association estimate; HB 167 died; 2027 as plan;
ballot approved; special districts 'report no receipts' (2022); resource titles; dated TF edition; enrolled HB 310.
Not applied: Property Tax Relief Fund note (state money only, cannot confirm mechanics; 'No' stands); verdict causation note (text
already treats limits descriptively)."""
from lib import *
A='AL'
# supermajority
st(A,'supermajority','Partial')
setf(A,'supermajority',sum="A special county school tax of up to 1 mill under §269 needs three-fifths of those voting; other millage above constitutional limits needs a simple majority of local voters, after a public hearing and a legislative act.",
     more="The 3-mill county school tax under §269.01 and the §217(f) procedure for millage above the limits need only a majority. No supermajority of a governing body is required.",
     syn="A special county school tax of up to 1 mill needs three-fifths of voters; other increases above the limits need a simple majority.")
S(A)['f']['supermajority']['a']="Ala. Const. §269 (three-fifths); §269.01; §217(f)."
# rate: three cities, distributional claim
fr(A,'rate',"Mountain Brook, Vestavia Hills and Huntsville are exempt from this ceiling.","Separate local constitutional provisions govern Mountain Brook, Vestavia Hills and Huntsville where they provide otherwise.")
fr(A,'rate',"Combined millage in most places sits well below the 100-mill equivalent of the 1% Class III ceiling, so the act-plus-referendum requirement is the working check.","Where combined millage sits below the 100-mill equivalent of the 1% Class III ceiling, the act-plus-referendum requirement is the working check.")
# use restrictions
fr(A,'use_restrictions',"Dedicated levies may fund only their stated purpose.","Dedicated levies may fund only their stated purpose; county general-purpose millage and the state General Fund share may fund any public purpose.")
# schools
fr(A,'schools',"The Constitution also sets a 10-mill minimum school levy in every district,","The Constitution also requires at least 10 mills for the schools of every district, counting county, district and municipal school taxes,")
fr(A,'schools',"so school taxes have a floor as well as a ceiling.","so school taxes have a floor as well as a ceiling. The RAISE Act (Act 2025-257) begins moving the Foundation Program to student-weighted funding in FY2026.")
# homestead
fr(A,'homestead',"Many counties add their own senior exemptions through local constitutional amendments (e.g., Limestone County, HB 310 of 2026).",
   "Act 2026-598 (HB 155), effective Oct. 1, 2026, ends annual re-verification for veterans the VA rates permanently and totally disabled. Many counties add their own senior exemptions through local constitutional amendments; Limestone County voters approved an assessment freeze for owners 65+ (HB 310) on Nov. 3, 2026.")
# statewide earmark
fr(A,'statewide',"and 1 mill to old-age assistance (DHR share capped at $20.77 million) with the remainder to the Alabama Veterans' Assistance Fund.",
   "and 1 mill to old-age assistance (DHR share capped at $20.77 million) and other statutory allocations, including 1% of gross proceeds to the Alabama Historical Commission, with the remainder to the Alabama Veterans' Assistance Fund.")
# loop
r(A,'loop',"requires a legislative act plus a referendum for every millage increase","requires a legislative act plus a referendum for any millage above the constitutional limits")
r(A,'loop',"Revenue shift: local governments moved to other taxes.","Revenue shift: local governments lean on other taxes.")
r(A,'loop',"Fees and charges are 52.5% of local own-source revenue (34% nationally).","Current charges are 45.6% of local own-source revenue (27% nationally).")
r(A,'loop',"5th-highest in the U.S., with local rates up to 11%, and groceries remain taxable.","5th-highest in the U.S., and groceries are still taxed at a reduced 2% state rate.")
r(A,'loop',"three cities are exempt from the Lid Bill ceiling; TIF-district property is excluded from the 7% cap; current-use valuation keeps timber and farmland taxes very low.",
  "separate local provisions govern three cities under the Lid Bill ceiling; TIF-district property is excluded from the 7% cap.")
r(A,'loop',"Sept. 24, 2024, 5,704 to 4,999, with 16.5% turnout (Alabama Political Reporter).","Sept. 24, 2024, 5,704 to 4,999 in the reported count, with turnout just above 16.5% (Alabama Political Reporter).")
r(A,'loop',"Big cities: Tuscaloosa's city rate was already 51.5 mills before that vote, against a 42-mill statewide average (Alabama Political Reporter);",
  "Big cities: Tuscaloosa property already carried 51.5 mills of combined local tax (15.5 for city schools) before that vote, against a reported 42-mill statewide figure (Alabama Political Reporter);")
r(A,'loop',"citing lost revenue (Randolph County: $1.8 million over two years).","citing lost revenue (the association estimates $1.8 million forgone in Randolph County over two years).")
# worked
r(A,'worked',"so these increases reach bills with no notice or hearing.","so these increases reach bills with no revenue-neutral rate notice or hearing.")
r(A,'worked',"Huntsville is one of three cities exempt from the Lid Bill ceiling.","Huntsville is one of three cities whose local constitutional provisions modify the Lid Bill ceiling.")
# reforms
r(A,'reforms',"2026 session: no statewide property tax change. HB 167 (Rep. Kiel) would have replaced the 7% cap with the CPI-U increase; it was referred to House Ways and Means General Fund on Jan. 13, 2026, had not moved by the Alabama State Bar's March 20 tracker and was not enacted. Counties kept adding senior exemptions by local amendment (e.g., Limestone County, HB 310; Colbert and Franklin counties, Acts 2026-28 and 2026-29).",
  "2026 session: the 7% cap was left unchanged. Act 2026-598 (HB 155), effective Oct. 1, ended annual homestead re-verification for veterans rated permanently and totally disabled. HB 167 (Rep. Kiel) would have replaced the 7% cap with the CPI-U increase; it was referred to House Ways and Means General Fund on Jan. 13, 2026 and died in committee. Counties kept adding senior exemptions by local amendment: Limestone County (HB 310) was approved Nov. 3, 32,469 to 4,735 in the reported count, and Colbert and Franklin counties' measures (Acts 2026-28 and 2026-29) also won majorities.")
r(A,'reforms',"2027 session: extension or tightening of the cap expected to be debated; county commissions oppose extension.","2027 session: Sen. Sessions plans to seek an extension of the cap; county commissions oppose it.")
r(A,'reforms',"None concerns property tax (Fox10, Sept. 14, 2026).","None concerns property tax (Fox10, Sept. 14, 2026); all four were reported approved.")
# districts
r(A,'juris',"Census of Governments 2022: 1,208 local governments, including 541 special districts; most of those special districts are housing, water and soil-conservation authorities that levy no property tax.",
  "Census of Governments 2022: 1,208 local governments, including 541 special districts; most of those special districts, mainly housing, water and soil-conservation authorities, reported no property tax revenue in the 2022 Census finance data.")
r(A,'jnote',"most levy no property tax.","most reported no property tax revenue in the 2022 Census finance data.")
# resources
res(A,url="https://www.revenue.alabama.gov/wp-content/uploads/2025/03/HB73.pdf",t="HB 73, Act 2024-344 (enrolled)")
res(A,url="https://law.justia.com/constitution/alabama/CA-888542.html",t="Ala. Const. §217 (Amendment 373, Lid Bill), Justia")
res(A,url="https://www.lincolninst.edu/app/uploads/legacy-files/gwipp/upload/sources/Alabama/2021/al_ad_valorem_tax_guide.pdf",t="Alabama Legislature, Ad Valorem Tax Guide (2021; Lincoln Institute copy)")
res(A,url="https://legiscan.com/AL/text/HB310/2026",t="HB 310 (2026), Limestone County senior freeze, enrolled",u="https://alison.legislature.state.al.us/files/pdf/SearchableInstruments/2026RS/HB310-enr.pdf",ty="Bills & legislative documents")
res(A,url="https://apps.lincolninst.edu/uploads/summary-tables/rate-limits-summary-tables/rate-limits-2022-4.xlsx",t="Lincoln Institute, property tax rate limits summary tables (2022)")
res(A,url="https://www2.census.gov/programs-surveys/gov-finances/tables/2022/22slsstab1.xlsx",t="Census Bureau, State and Local Government Finances, FY2022 (Table 1)")
res(A,url="https://taxfoundation.org/data/all/state/sales-tax-rates/",t="Tax Foundation, State and Local Sales Tax Rates, Midyear 2026",u="https://taxfoundation.org/data/all/state/2026-sales-tax-rates-midyear/")
res(A,url="https://alison.legislature.state.al.us/files/pdf/SearchableInstruments/2026RS/HB167-int.pdf",t="HB 167 (2026), as introduced")
res(A,url="https://www.alabar.org/assets/2026/03/Tax-3.20.26.pdf",t="Alabama State Bar, 2026 tax legislation tracker (March 20)")
res(A,url="https://www.tuscco.com/wp-content/uploads/2026/05/Insert-for-2026-Valuation-Notices-CAP-Doc-3-1.pdf",t="Tuscaloosa County, 2026 valuation notice FAQ")
addres(A,"Bills & legislative documents","HB 155, Act 2026-598 (enrolled)","https://alison.legislature.state.al.us/files/pdf/SearchableInstruments/2026RS/HB155-enr.pdf")
addres(A,"Bills & legislative documents","HB 167 (2026), final bill history","https://legiscan.com/AL/bill/HB167/2026")
addres(A,"Courts & legal codes","Ala. Const. §269, special county school tax","https://alison.legislature.state.al.us/constitution?section=269")
