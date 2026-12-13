"""NV. Applied: SB 96 (2023) corrected from the bill's digest (flat 3% home cap; 3% floor under the other-property cap;
sponsored by the Senate Revenue committee for the interim committee; no required increases); Nevada Policy SB 96 card
gets a correction note; 6% cap described as allowed revenue with a floor at the prior allowed rate (current formula
since FY1989-90); general abatement has a zero floor and homes get the lesser of 3% and the general factor; 2 cents of
the 17-cent state levy sit outside the $3.64 cap and fund capital improvements and conservation; Nevada does not reset
on sale, so 'purchase date' removed from the unequal-bills text; local sales share 40% (40.47%); Clark County 8.375%
replaces 'among the highest in the West'; current charges 30.7% (27% U.S.); redevelopment/special assessments described
by mechanism; R098-26 approval noted on the Nevada Taxpayers Association card; ballot in past tense; dead Lincoln
Institute workbooks replaced by the state rate book and the approved regulation; resources retitled.
Not applied: national comparison; 'Partly' verdict; Las Vegas police levy text (audit confirms it)."""
from lib import *
A='NV'
fr(A,'levy',"may grow no more than 6% a year over its prior-year allowed revenue base, plus revenue from new property (1983).","may grow no more than 6% a year over its prior-year allowed revenue, plus revenue from new property (policy since 1983; current formula for fiscal years from July 1989).")
fr(A,'levy',"A government need not cut its rate below the prior year's rate even if that rate would raise more than 6%.","The computed maximum rate never falls below the government's prior-year allowed rate, even if that rate would raise more than 6%.")
fr(A,'assessment',"- All other property: the greater of the 10-year average growth in assessed value or twice the change in CPI, up to 8%.","- All other property: the greatest of zero, the county's 10-year average growth in assessed value or twice the prior-year change in CPI, up to 8%.\nHomes get the lower of 3% and the general factor.")
fr(A,'rate',"Cities are separately limited to 3% of assessed value (30 mills).","Cities are separately limited to 3% of assessed value (30 mills). Two cents of the state's 17-cent levy sit outside the $3.64 cap.")
S(A)['f']['statewide'].update(sum="The state levies its own 17 cents per $100: 15 cents for state debt service and 2 cents for capital improvements (1.18 cents) and natural resource conservation (0.82 cents), which sit outside the $3.64 cap.",
 syn="The state levies its own 17 cents per $100, mostly for debt service, and every county must levy 75 cents per $100 for public schools as part of state school funding.")
fr(A,'subsidies',"levies its own 17-cent rate","levies its own 17-cent rate (mostly debt service)")
r(A,'loop',"neighbors with identical homes can pay very different taxes depending on purchase and construction dates, and abated value accumulates over years.","neighbors with similar homes can pay very different taxes depending on when each was built or improved and whether it has held the 3% residential cap; the cap does not reset when a home sells.")
r(A,'loop',"local sales taxes supply 41% of local tax revenue (Census FY2022), and Clark County's combined rate is among the highest in the West. Fees and charges are 41% of local own-source revenue.","local sales taxes supply 40% of local tax revenue (Census FY2022), and Clark County's combined sales tax rate is 8.375%. Current charges are 30.7% of local own-source revenue (27% nationally).")
r(A,'loop',"Special districts: Redevelopment agencies and special improvement districts capture or add revenue outside the general limits.","Special districts: Redevelopment agencies receive tax increment from growth in value inside their areas, and special improvement districts levy assessments that fall outside the ad valorem limits.")
r(A,'worked',"Redevelopment agencies and special improvement districts capture or add revenue outside the limits.","Redevelopment agencies receive tax increment, and special improvement districts levy assessments outside the ad valorem limits.")
r(A,'reforms',"1983: 6% revenue limit.","1983: 6% revenue limit (current formula from FY1989-90).")
r(A,'reforms',"2023: SB 96 (Sen. Dina Neal), which would have repealed the 3% cap and required bills to rise at least 3% a year, died in committee without a vote.","2023: SB 96 (Senate Revenue and Economic Development Committee, for the interim Revenue Committee) would have set the home cap at a flat 3% and made 3% the minimum cap for other property; it required no bill to rise and died in committee.")
r(A,'reforms',"Nov. 3, 2026: the two statewide questions are Question 6 (abortion rights) and Question 7 (voter identification); neither concerns property tax. Local questions appear in","Nov. 3, 2026: the two statewide questions were Question 6 (abortion rights) and Question 7 (voter identification); neither concerned property tax. Local questions appeared in")
tt(A,"Real Property Claim to Partial Abatement",rep_post=("It says the change should cut repeat mailings and rebillings by county assessors and treasurers.","It says the change should cut repeat mailings and rebillings by county assessors and treasurers. (R098-26 was approved and filed Sept. 24, 2026.)"))
tt(A,"Bill to Sharply Increase",rep_post=("notes the bill died in committee.","notes the bill died in committee. (The bill's digest says otherwise: SB 96 would have set the home cap at a flat 3% and made 3% the minimum cap for other property, which caps increases and does not require them.)"))
res(A,old_t="levy limits 2022.xlsx",t="Nevada Department of Taxation: FY2026-27 tax rates levied (state rate book)",u="https://tax.nv.gov/wp-content/uploads/2026/06/FY-2026-2027-Tax-Levied-Revised-page-iii.pdf",ty="State government")
res(A,old_t="rate-limits-2022-4.xlsx",t="Regulation R098-26 (approved Sept. 24, 2026)",u="https://www.leg.state.nv.us/Register/2026Register/R098-26AP.pdf",ty="State government")
res(A,old_t="truth in taxation 2024.xlsx",t="Lincoln Institute: truth in taxation laws by state (2024)")
res(A,old_t="22slsstab1.xlsx",t="Census Bureau: state and local government finances, FY2022")
res(A,old_t="NRS: CHAPTER 354 - LOCAL FINANCIAL ADMINISTRATION",t="NRS chapter 354: local financial administration")
res(A,old_t="NRS: CHAPTER 361 - PROPERTY TAX",t="NRS chapter 361: property tax")
res(A,old_t="NRS: CHAPTER 387 - FINANCIAL SUPPORT OF SCHOOL SYSTEM",t="NRS chapter 387: financial support of school system")
res(A,url="https://www.leg.state.nv.us/Session/83rd2025/Bills/SB/SB451_EN.pdf",t="SB 451 (2025), enrolled")
res(A,url="https://www.leg.state.nv.us/Session/83rd2025/Bills/AB/AB377_EN.pdf",t="AB 377 (2025), enrolled")
addres(A,"Bills & legislative documents","SB 96 (2023), as introduced","https://archive.leg.state.nv.us/Session/82nd2023/Bills/SB/SB96.pdf")
addres(A,"State government","Nevada Secretary of State: 2026 election information","https://nvsos.gov/sos/elections/election-information/2026-election-information")
