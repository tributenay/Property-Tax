"""OK. Applied: the taxpayer-receipt qualification for school local-support levy votes (art. X §9) is unenforceable
(1972 Attorney General opinion, equal protection; consistent with Kramer v. Union Free School District, 1969), so all
qualified district electors vote; SQ 847 failed Nov. 3, 2026 (493,467 yes, 585,734 no; 45.7% yes) and SQ 844 failed
Aug. 25 (138,814 yes, 389,886 no; 73.7% no), totals from the audit citing State Election Board returns, consistent with the
site's earlier partial counts but not loaded by me; SQ 843 order dated Oct. 5 (reported Oct. 8); Tulsa bond described as a
voter-approved package without workaround framing; OCPA school-finance card note (no formula aid; categorical aid still
flows); current charges 30.2% (27% U.S.); statute file titles; election results added.
Not applied: national comparison; 'Failed' verdict; §27 utility-debt exception detail; contractor-card sample caveat
(already limited to one company)."""
from lib import *
A='OK'
fr(A,'supermajority',"Only voters who show an ad valorem tax receipt for the prior year, or sign an affidavit of payment, may vote on a school local support levy.","Art. X §9 still says only voters with a prior-year ad valorem tax receipt may vote on a school local support levy, but the Attorney General held in 1972 that this violates equal protection, and all qualified district electors vote.")
fr(A,'assessment',"On the Nov. 3, 2026 ballot: SQ 847 would lower the caps to 1.75% for homesteads and farmland and 4% for other real property from tax year 2027. In partial unofficial returns (about 60% of votes counted) it trailed, 46% yes and 54% no.","On Nov. 3, 2026 voters rejected SQ 847, which would have lowered the caps to 1.75% for homesteads and farmland and 4% for other real property from tax year 2027 (493,467 yes, 585,734 no).")
fr(A,'credits',"Pending: SQ 847 keeps the full freeze for senior owners at or below 100% of median income and adds annual caps","Rejected Nov. 3, 2026: SQ 847 would have kept the full freeze for senior owners at or below 100% of median income and added annual caps")
fr(A,'subsidies',"was rejected on Aug. 25, 2026, with about 74% voting no (unofficial results).","was rejected on Aug. 25, 2026 (138,814 yes, 389,886 no).")
r(A,'notes',"SQ 847 on the Nov. 3, 2026 ballot would tighten the caps from 2027.","Voters rejected SQ 847, which would have tightened the caps, on Nov. 3, 2026.")
r(A,'loop',"Tulsa Public Schools voters approved all four propositions of a $609 million bond package on April 7, 2026, which KJRH reported \"will not increase property taxes\"; packages sold that way keep sinking fund levies from falling as older debt is paid off. OK Policy warns that if SQ 847 lowers the caps, bond millage may rise to keep up payments.","Tulsa Public Schools voters approved all four propositions of a $609 million bond package on April 7, 2026, which KJRH reported \"will not increase property taxes\"; a package priced to hold the current debt millage keeps sinking fund levies from falling as older debt is paid off.")
r(A,'loop',"and charges are 37% of local own-source revenue.","and current charges are 30.2% of local own-source revenue (27% nationally).")
r(A,'worked',"How localities get around it: Tulsa Public Schools won a $609 million bond package on April 7, 2026, sold as no property tax increase, which keeps sinking fund levies from falling as older debt is paid off.","How localities get around it: voter-approved bond packages priced to hold the current debt millage, such as Tulsa Public Schools' $609 million package (April 7, 2026), keep sinking fund levies from falling as older debt is paid off.")
r(A,'reforms',"In a 5-4 decision reported Oct. 8, 2026, the court held","In a 5-4 order dated Oct. 5, 2026, the court held")
r(A,'reforms',"where voters rejected it (about 74% no, unofficial). SJR 39 placed SQ 847 on the Nov. 3, 2026 ballot (trailing 46% to 54% in partial unofficial returns on Nov. 4): caps of","where voters rejected it (138,814 yes, 389,886 no). SJR 39 placed SQ 847 on the Nov. 3, 2026 ballot, where voters rejected it (493,467 yes, 585,734 no): it would have set caps of")
ballot(A,"847",note="SJR 39. Failed Nov. 3, 2026: 493,467 yes (45.7%), 585,734 no. Voters also rejected SQ 844 on Aug. 25, 2026.")
tt(A,"sky-high per-student",rep_post=("with much of the increase placed in carryover funds.","with much of the increase placed in carryover funds. (The 41 districts receive no formula aid; categorical state funds still reach them, and part of carryover is restricted.)"))
names={'oc10.rtf':'Oklahoma Constitution, article X','os68.rtf':'Oklahoma Statutes, Title 68 (revenue and taxation)','os62.rtf':'Oklahoma Statutes, Title 62 (public finance)','os70.rtf':'Oklahoma Statutes, Title 70 (schools)','os26.rtf':'Oklahoma Statutes, Title 26 (elections)','os31.rtf':'Oklahoma Statutes, Title 31 (homestead)',
 'Resolution ENROLLED SENATE':'SJR 39 (2026), enrolled','Resolution ENROLLED HOUSE':'HJR 1087 (2026), enrolled','Bill Information (BillInfo (Bill SJR39))':'SJR 39 bill history','Bill Information (BillInfo (Bill HJR1087))':'HJR 1087 bill history',
 'questions':'Secretary of State: state question docket','truth in taxation 2024.xlsx':'Lincoln Institute: truth in taxation laws by state (2024)','22slsstab1.xlsx':'Census Bureau: state and local government finances, FY2022',
 'measure-heading-to-august-ballot-could-cost-counties-oklahoma-schools-millions':'Oklahoma Voice: Measure heading to August ballot could cost counties, schools millions (Apr. 13, 2026)',
 'oklahoma-high-court-hears-challenge-property-tax-initiative-petition':'States Newsroom: Oklahoma high court hears challenge to property tax initiative petition',
 'state-questions-sq-833s-public-infrastructure-districts-rejected-while-sq-834-passes':'NonDoc: SQ 833 rejected (Nov. 5, 2024)','GOVERNOR STITT SIGNS 2 BILLS INTO LAW':'Governor Stitt signs SB 227 (Apr. 13, 2026)',
 'Bill Information (BillInfo (Bill SB2000))':'SB 2000 bill history','Bill Information (BillInfo (Bill SB1993))':'SB 1993 bill history'}
for o,n in names.items(): res(A,old_t=o,t=n)
addres(A,"State government","Oklahoma State Election Board: Nov. 3, 2026 general election results","https://oklahoma.gov/elections/elections-results/election-results/2026-election-results/november-general-election.html")
addres(A,"Constitution & statutes","OSSBA School Law Book 2023 (art. X §9 annotation on voter qualification)","https://www.ossba.org/wp-content/uploads/2023/11/OSSBA-School-Law-Book-2023.pdf")
