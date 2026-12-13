"""NY. Applied: Buffalo, Rochester, Syracuse and Yonkers school levies are inside their cities' levy caps (verified in OSC's
school tax levy limit summary: the Big 4 dependent districts 'are covered under the cities tax levy limit'); only New York
City is outside the statutory cap (levy field, tooltip, loop, worked, workedSyn, schools); pension exclusion tied to
system average contribution rates; county move from 1.5% to 2% described as adopted under a method state law sets
(Const. art. VIII §10 verified; the two-thirds/referendum route OSC describes is not stated, unverified); override
figures described as plans, often precautionary, with no measure of levies above the limit; STAR amounts split: $1.295bn
STAR aid for 2026-27 versus over $2 billion in 2026 benefits counting credits (Governor's June 2026 release, verified),
replacing 'about $2.3 billion in FY2027'; Enhanced STAR 2026 income limit $110,750 (Tax Department page, verified); NYC
proposal described as a 9.5% rate increase; card notes (Empire Center: above core inflation can be within a district's
cap; City Journal: later gap-closing actions; pied-a-terre: site's FY2024 $3,537.71, third; revotes: an override budget
can fail with majority support); Nov. 3 ballot statement in past tense; resources: dead Lincoln levy workbook replaced
by OSC school tax levy limit summary, workbooks retitled, Smith Moses tracker retitled and retyped, Governor's STAR
release, NYC Comptroller FY2027 executive budget review and State Board ballot certification index added (those two
URLs taken from the audit, not loaded: UNVERIFIED).
Not applied: national comparison; 'Failed' verdict; chart residuals (effective rate 1.2959 vs record 1.4544, seven
rounding flags); STAR incidence rule; 'Tale of Two Levies' causal claim (attributed); evesun redistricting opinion kept."""
from lib import *
A='NY'
# Big Four: inside the cities' caps
fr(A,'levy',"New York City and the Buffalo, Rochester, Syracuse and Yonkers school districts are not covered.","New York City is not covered. The Buffalo, Rochester, Syracuse and Yonkers school districts calculate no cap of their own and hold no budget votes; their cities levy the school tax, and it counts under each city's cap.")
fr(A,'levy',"increases in pension contributions when system rates rise more than 2 percentage points","pension cost increases caused by a rise of more than 2 percentage points in the system's average contribution rate")
S(A)['f']['levy']['syn']="Most local levies may grow by no more than the lesser of 2% or inflation, plus new-construction growth and carryover. New York City is exempt; school taxes in Buffalo, Rochester, Syracuse and Yonkers fall under their cities' caps. A 60% vote overrides the cap."
fr(A,'schools',"Voter-approved capital and debt costs are excluded from the cap.","Voter-approved capital and debt costs are excluded from the cap. In Buffalo, Rochester, Syracuse and Yonkers the city sets the school levy in its budget, under the city's cap.")
r(A,'loop',"The Buffalo, Rochester, Syracuse and Yonkers school districts are also outside the cap and hold no budget votes.","The Buffalo, Rochester, Syracuse and Yonkers school districts hold no budget votes; their cities levy the school tax under the city cap.")
r(A,'worked',"The 2% levy cap (2011) leaves out New York City and the Buffalo, Rochester, Syracuse and Yonkers school districts.","The 2% levy cap (2011) leaves out New York City.")
r(A,'workedSyn',"The 2% levy cap leaves out New York City and four big-city school districts, so","The 2% levy cap leaves out New York City, so")
# Rate: county 2%
fr(A,'rate',"counties 1.5% (up to 2% if the county chooses)","counties 1.5% (up to 2% if the county legislature adopts the higher limit by the method state law sets)")
fr(A,'rate',"counties face 1.5%, or 2% by choice.","counties face 1.5%, or 2% if the county legislature adopts it.")
# Overrides: plans
r(A,'loop',"and overrides and exclusions let a growing share of governments raise levies faster than 2%.","and exclusions let levies rise faster than 2% while a growing share of governments plan overrides.")
r(A,'loop',"told the State Comptroller they planned to override, up from 13.1% of cities and 3.5% of counties in 2022.","told the State Comptroller they planned to override, up from 13.1% of cities and 3.5% of counties in 2022. Many overrides are passed before final budget figures are known, and the reports do not show how many levies ended above the limit.")
# STAR amounts
r(A,'loop',"STAR (about $2.3 billion in FY2027)","STAR (over $2 billion in 2026 benefits, counting exemptions and credits)")
r(A,'worked',"STAR (about $2.3 billion in FY2027)","STAR (over $2 billion in 2026 benefits)")
S(A)['f']['subsidies']['syn']="The state reimburses school districts for school taxes lost to STAR exemptions, an estimated $1.295 billion in STAR aid for 2026-27. It also pays school aid, proposed at $39.3 billion for 2026-27."
fr(A,'homestead',"Enhanced STAR gives a larger benefit to owners 65 and older below an inflation-indexed income limit.","Enhanced STAR gives a larger benefit to owners 65 and older below an inflation-indexed income limit ($110,750 for 2026 benefits).")
# NYC proposal
r(A,'loop',"proposed a $3.7 billion property tax increase as a fallback","proposed a 9.5% property tax rate increase ($3.7 billion) as a fallback")
# Ballot tense
r(A,'reforms',"No statewide property tax measure was found for the Nov. 3, 2026 ballot.","No statewide property tax measure was on the Nov. 3, 2026 ballot.")
# Cards
tt(A,"Plan To Spend Over $37K",rep_post=("led by Randolph (37% above cap) and Plattsburgh (32%).","led by Randolph (37% above cap) and Plattsburgh (32%). (These are planned budgets; a levy increase above core inflation can still be within a district's calculated cap.)"))
tt(A,"Mamdani Closes",rep_post=("the Council received it coldly and the mayor dropped it in May.","the Council received it coldly and the mayor dropped it in May. (The proposal was a 9.5% rate increase. Later budget balancing also relied on pension re-amortization and state actions, and gaps remain in later years of the financial plan.)"))
tt(A,"Pied-à-Terre",rep_post=("second to New Jersey.","second to New Jersey. (Census FY2024 data used on this site put New York at $3,537.71 per resident, third highest.)"))
tt(A,"Budget Revotes",rep_post=("Proposed per-pupil spending averaged $35,012.","Proposed per-pupil spending averaged $35,012. (An override budget can win a majority and still fail the 60% requirement.)"))
# Resources
res(A,old_t="levy limits 2022.xlsx",t="Office of the State Comptroller: school tax levy limit summary",u="https://www.osc.ny.gov/files/local-government/publications/pdf/schooltaxlevylimits.pdf",ty="State government")
res(A,old_t="assessment limits 2022-3.xlsx",t="Lincoln Institute: assessment limits by state (2022)")
res(A,old_t="truth in taxation 2024.xlsx",t="Lincoln Institute: truth in taxation laws by state (2024)")
res(A,old_t="22slsstab1.xlsx",t="Census Bureau: state and local government finances, FY2022")
res(A,url="https://www.smithmoses.com/2026/budget/agency/star",t="Smith Moses budget tracker: STAR property tax relief, FY2027",ty="Research & associations")
addres(A,"State government","Governor Hochul: nearly 3 million New Yorkers receive over $2 billion in STAR relief (June 2026)","https://www.governor.ny.gov/news/governor-hochul-announces-nearly-3-million-new-yorkers-receive-over-2-billion-tax-relief")
addres(A,"Local government","New York City Comptroller: comments on the FY2027 executive budget","https://comptroller.nyc.gov/reports/comments-on-new-york-citys-executive-budget-for-fiscal-year-2027-and-financial-plan-for-fiscal-years-2026-2030/")
addres(A,"Ballot information","New York State Board of Elections: ballot certification index","https://elections.ny.gov/node/306")
