"""MN. Applied: board renewal of a school referendum is limited to the original term and may continue approved inflation
indexing (not 'same amount'); the 2014 limit was 103% of the greater 2012/2013 levy-plus-aid base, not a flat 3%; SF 4756
(Kreun) distinct from SF 4608; TnT dates (Mosquito Control Sept. 15, schools may delay to Oct. 7, electronic notices);
deferral is a repayable lien, not a state-paid credit; special refund terms; seasonal aid $2.5m/$4.7m/$5.3m; aid share
7.2% of 2026 certified levies (8.3% had no consistent denominator); 'levies grow 6-8% a year' dated to recent years; TIF
authority does not by itself show capture size or higher bills; current charges 34.2% (27% U.S.); rentals do not pay
the state general levy; aid characterization neutralized; 44/70 includes capital questions; payable 2027 preliminary
$949m (6.5%), 26 of 63 referenda; card notes (final 2026 increase $873m; $4m covers paid leave and child welfare
together; Anoka 9.67%; Rochester $10m/yr for 10 years vs $19.4m); resources.
Not applied: national comparison (site-wide series); 'No' rollback/'Partial' TnT (audit agrees they follow the rubric)."""
from lib import *
A='MN'
fr(A,'spending',"Since 2023 a school board may renew an expiring referendum once by board action at the same per-pupil amount, with no election","Since 2023 a school board may renew an expiring referendum once by board resolution after public testimony, for no longer than the original term and at the approved per-pupil amount (including any approved inflation indexing), with no election")
fr(A,'levy',"(a flat 3% under a temporary, uncodified 2013 law)","(under a temporary, uncodified 2013 law, 103% of the greater of the 2012 or 2013 levy-plus-aid base, with adjustments)")
fr(A,'levy',"A 2026 bill to restore permanent inflation-based limits (SF 4608) saw no committee action.","2026 bills to restore permanent limits (SF 4608, inflation with unanimous-council overrides; SF 4756, inflation plus half of population growth with voter overrides) saw no committee action.")
fr(A,'tnt',"(Sept. 15 for the Metropolitan Council).","(Sept. 15 for the Metropolitan Council and the Metropolitan Mosquito Control District; school districts may agree with their county to certify by Oct. 7).")
fr(A,'tnt',"the county mails each owner a parcel-specific notice","the county mails each owner (or emails, on request) a parcel-specific notice")
fr(A,'schools',"On Nov. 4, 2025, 44 of 70 district referendums at least partly passed (Department of Revenue).","On Nov. 4, 2025, 44 of 70 districts with referendums, including capital project questions, passed at least one (Department of Revenue).")
fr(A,'credits',"All state-paid, through the Department of Revenue: Homestead Credit Refund","State-paid refunds through the Department of Revenue, plus a repayable deferral: Homestead Credit Refund")
fr(A,'credits',"pays 60% of the increase above 12% (and at least $100) in a homeowner's net tax on an unchanged home, up to $1,000, regardless of income.","pays 60% of the increase in a homeowner's net tax above the greater of 12% or $100, up to $1,000, regardless of income, for the same owner and home with improvements excluded.")
fr(A,'credits',"may defer part of their property tax.","may defer part of their property tax; the deferred tax and interest are a lien repaid on sale or death.")
fr(A,'subsidies',"$2.5 million one-time in FY2027, then about $4.7 million a year from FY2028.","$2.5 million in FY2027, $4.7 million in FY2028 and $5.3 million in FY2029 (fiscal estimates).")
S(A)['f']['subsidies']['syn']="The state pays credits on farm property tax bills (mainly the 70% school bond credit on farmland) and reimburses the local units. Local Government Aid and County Program Aid, about $986 million a year, are general aid and do not count."
r(A,'notes',"Certified local levies rose 20.8% from 2023 to 2026.","Certified local levies rose 20.8% from taxes payable 2023 to 2026.")
r(A,'loop',"and local levies now grow 6% to 8% a year.","and local levies have risen 6% to 8% a year recently.")
r(A,'loopSum',"and local levies now grow 6% to 8% a year.","and local levies have risen 6% to 8% a year recently.")
r(A,'loop',"and Mayor Frey's proposed 2027 budget would raise it 11.3%","and Mayor Frey's proposed 2027 budget would raise it up to 11.3% (a proposal, not a final levy)")
r(A,'loop',"Since 2023 school boards may renew an expiring operating referendum once without an election, and 44 of 70 district referendums at least partly passed on Nov. 4, 2025.","Since 2023 school boards may renew an expiring operating referendum once without an election, and 44 of 70 districts with referendums passed at least one question on Nov. 4, 2025.")
r(A,'loop',"Chaska and other cities, keeping captured value off the general tax base.","Chaska and other cities; how much value is captured depends on later development, and authority alone does not raise rates.")
r(A,'loop',"- Fees: fees and charges are 44% of local own-source revenue (Census FY2022), among the highest shares in the nation;","- Fees: current charges are 34.2% of local own-source revenue (Census FY2022; 27% nationally);")
r(A,'loop',"move tax from homes onto businesses, rentals and cabins, which also pay the state general levy.","move tax from homes onto businesses, rentals and cabins; businesses and cabins also pay the state general levy.")
r(A,'loop',"added about $125 million, shielding local budgets from the cost of their own levy decisions.","added about $125 million; aid finances local services and carries no requirement to offset levies dollar for dollar.")
r(A,'loop',"- History: when levy limits existed, special levies were exempt and the limits rose automatically when state aid was cut.","- History: when levy limits existed, special levies were generally exempt, and because aid was counted in the base, a cut in aid allowed a matching levy increase.")
r(A,'worked',"State aid of about $986 million a year to cities and counties, 8.3% of collections, bought part of the slower growth and counts against the state.","State aid of about $986 million a year to cities and counties, about 7.2% of 2026 certified levies, bought part of the slower growth and counts against the state.")
r(A,'worked',"Recent tax laws granted special TIF authority in cities including Brooklyn Park and St. Paul, keeping captured value off the general tax base.","Recent tax laws granted special TIF authority in cities including Brooklyn Park and St. Paul.")
r(A,'reforms',"2014: last year levy limits were imposed (a flat 3%, for taxes payable in 2014).","2014: last year levy limits were imposed (103% of a 2012/2013 levy-plus-aid base, for taxes payable in 2014).")
r(A,'reforms',"was introduced March 18, 2026 and saw no committee action.","was introduced March 18, 2026 and saw no committee action; Sen. Kreun's SF 4756 (inflation plus half of population growth, overrides by voters) also stalled.")
r(A,'reforms',"No Minnesota statewide property tax measure is on the Nov. 3, 2026 ballot.","No Minnesota statewide property tax measure was on the Nov. 3, 2026 ballot. In November 2026 the Department of Revenue reported preliminary levies for taxes payable 2027 up $949 million (6.5%), with 26 of 63 districts passing at least one referendum question; final levies are certified by Dec. 28, 2026.")
tt(A,"How the DFL trifecta",rep_post=("after a $1 billion ($164 per person) statewide increase in 2026;","after a $1 billion ($164 per person) statewide increase in 2026 (the preliminary figure; final levies rose $873 million);"))
tt(A,"How the DFL trifecta",rep_post=("a child welfare law that Dakota County says adds more than $4 million in costs,","a child welfare law (Dakota County's more than $4 million estimate covers paid leave and the child welfare law together),"))
tt(A,"Republican plan to restrain",rep_post=("9.4% in Anoka County,","9.4% in Anoka County (certified: 9.67%),"))
tt(A,"Rochester's Proposed Referendum",rep_post=("weighing a $19.4 million levy referendum months after voters rejected a $100 million one,","weighing a $19.4 million-a-year levy referendum months after voters rejected about $10 million a year for ten years ($100 million in total),"))
res(A,url="https://www.lincolninst.edu/app/uploads/2024/12/levy_limits_2022.xlsx",drop=True)
res(A,url="https://www.lincolninst.edu/app/uploads/2024/10/truth_in_taxation_2024.xlsx",t="Lincoln Institute, truth in taxation summary tables (2024)")
res(A,url="https://www2.census.gov/programs-surveys/gov-finances/tables/2022/22slsstab1.xlsx",t="Census Bureau, 2022 state and local government finances")
res(A,url="https://www.house.mn.gov/hrd/pubs/ss/sslvylmt.pdf",t="House Research Department, Levy Limits (December 2024)")
res(A,url="https://www.revisor.mn.gov/bills/94/2026/0/SF/4608",t="SF 4608 (2026) bill status",ty="Bills & legislative documents")
res(A,url="https://www.revenue.state.mn.us/sites/default/files/2026-02/2026-certified-levies-website.xlsx",t="Department of Revenue, certified levies workbook (payable 2026)")
res(A,url="https://www.revenue.state.mn.us/sites/default/files/2024-03/2024-certified-levies-website.xlsx",t="Department of Revenue, certified levies workbook (payable 2024)")
res(A,url="https://www.revenue.state.mn.us/sites/default/files/2025-07/2025-property-tax-law-summary.pdf",t="Department of Revenue, 2025 property tax law summary")
res(A,url="https://www.revenue.state.mn.us/sites/default/files/2026-07/2026-property-tax-law-summary_0.pdf",t="Department of Revenue, 2026 property tax law summary")
addres(A,"Bills & legislative documents","SF 4756 (2026), Kreun levy limit bill","https://www.revisor.mn.gov/bills/94/2026/0/SF/4756/versions/0/pdf/")
addres(A,"Bills & legislative documents","Laws 2026, chapter 128 (omnibus tax law)","https://www.revisor.mn.gov/laws/2026/0/Session%2BLaw/Chapter/128/2026-07-20%2015%3A30%3A31%2B00%3A00/pdf")
addres(A,"State government","Department of Revenue, preliminary property tax levies for 2027","https://www.revenue.state.mn.us/press-release/2026-11-12/preliminary-property-tax-levies-2027")
