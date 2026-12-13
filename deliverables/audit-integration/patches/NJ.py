"""NJ. Applied: 1977 Cap Law limits municipal appropriations but the county tax levy, with a 2% COLA for CY2026 (verified,
DCA LFN 2025-14); health exclusion described as each employer's own increase above 2%, up to 34.2 points for CY2026
(LFN 2025-14: 36.2% SHBP increase; 32.2 points under the 1977 cap) instead of 'every participating town'; A4161 described
from P.L.2024, c.13 (verified: 2024-2025 only, increase no more than aid lost since 2020-21 and no more than 9.9% of the
prior levy, SDA districts excluded, signed May 14, 2024) in levy, schools, loop, reforms and on the NJPI card; $4.1 billion
kept as the governor's total, with ANCHOR, Senior Freeze and Stay NJ given as $3.29 billion where the text named only those
three (verified, governor's June 30, 2026 release); municipal cost-share list reframed as cost categories, noting only growth
above 2% in pension and health costs is excluded; 42.4% vs 31.9% levy comparison qualified (adjusted-levy base, exclusions,
banked room, referendums); 'first or second' rank tied to Census per-resident collections; OLS Stay NJ estimate tied to the
2023 design; Jersey City audit limited to some agreements; resources retitled; P.L.2024, c.13 and the Stay NJ Treasury page
added (both loaded).
Not applied: national comparison; 'Failed' verdict (owner decision); chart residuals; six municipal percentages left in
place pending a field map (owner question); $250 'deduction' kept (statutory term); 538/25 school vote counts; card
qualifications for GSI, CSI and Jersey 1st (attributed); P.L.2024, c.8 county debt-service change (no detail given)."""
from lib import *
A='NJ'
# spending: counties are capped on the levy, not appropriations; CY2026 COLA 2%
fr(A,'spending',"Local Government Cap Law (1976): county and municipal appropriations may grow no more than the lesser of 2.5% or an inflation index (the cost-of-living adjustment).",
   "Local Government Cap Law (1976): municipal appropriations and county tax levies may grow no more than the lesser of 2.5% or an inflation index (the cost-of-living adjustment, 2% for 2026).")
fr(A,'spending',"Counties and municipalities may raise appropriations by the lesser of 2.5% or an inflation index, or up to 3.5% by ordinance.",
   "Municipalities may raise appropriations, and counties their tax levy, by the lesser of 2.5% or an inflation index (2% for 2026), or up to 3.5% by ordinance or resolution.")
# A4161
fr(A,'levy',"A4161 (signed May 2024) let school districts facing state aid reductions in 2024-2025 request levy increases above the 2% cap, alongside a $44.7 million Stabilized School Budget Aid Grant Program.",
   "A4161 (P.L.2024, c.13, signed May 14, 2024) let school districts that had lost state aid since 2020-2021 raise their 2024-2025 levy above the 2% cap without a vote, by no more than the aid lost and no more than 9.9% of the prior levy (SDA districts excluded), alongside a $44.7 million Stabilized School Budget Aid Grant Program.")
auth(A,'levy',"A4161 (2024).","A4161 (P.L.2024, c.13).")
fr(A,'schools',"A4161 (2024) let districts losing state aid in 2024-2025 under the school funding formula's phase-in request levy increases above the cap.",
   "A4161 (2024) let districts losing state aid under the school funding formula's phase-in raise their 2024-2025 levy above the cap, for that year only and by no more than the aid lost or 9.9% of the prior levy.")
auth(A,'schools',"A4161 (2024).","A4161 (P.L.2024, c.13).")
# relief totals: $4.1bn is the governor's figure; the three named programs total $3.287bn
fr(A,'credits',"The FY2027 Appropriations Act (signed June 30, 2026) budgets over $4.1 billion for property tax relief, including.",
   "The FY2027 Appropriations Act (signed June 30, 2026) budgets what the governor counts as over $4.1 billion in property tax relief. Three programs make up $3.29 billion of it:")
S(A)['f']['credits']['syn']="The FY2027 budget counts over $4.1 billion as property tax relief, including $3.29 billion for ANCHOR, Senior Freeze and Stay NJ. ANCHOR pays up to $1,500, and Stay NJ pays homeowners 65 and older half their bill, up to $6,500."
fr(A,'subsidies',"ANCHOR, Senior Freeze and Stay NJ, over $4.1 billion in FY2027, are checks","ANCHOR, Senior Freeze and Stay NJ, $3.29 billion in FY2027, are checks")
r(A,'notes',"(totaling over $4.1 billion in FY2027)","(over $4.1 billion in FY2027 by the governor's count)")
r(A,'loop',"the FY2027 budget puts over $4.1 billion into ANCHOR, Senior Freeze and Stay NJ,","the FY2027 budget puts $3.29 billion into ANCHOR, Senior Freeze and Stay NJ (part of the more than $4.1 billion the governor counts as property tax relief),")
# exclusions and levy growth
r(A,'loop',"In the latest municipal budgets these costs take 34% to 46% of the general budget",
  "In the latest municipal budgets these cost categories take 34% to 46% of the general budget")
r(A,'loop',"The statewide municipal levy rose 42.4% from 2011 to 2025, against 31.9% for 2% a year.",
  "The statewide municipal levy rose 42.4% from 2011 to 2025, against 31.9% for 2% a year; each government's cap applies to its adjusted levy, which can also grow through exclusions, banked room and voter-approved increases.")
r(A,'loop',"A4161 (May 2024) let school districts facing state aid cuts request levy increases above the cap for 2024-2025.",
  "A4161 (May 2024) let school districts facing state aid cuts raise their levy above the cap for 2024-2025 only, by no more than the aid lost or 9.9% of the prior levy.")
r(A,'loop',"to inaccurate payments under its abatement agreements","to inaccurate payments under some of its abatement agreements")
# worked
r(A,'worked',"it ranked first or second among the states in every year of the record,","it ranked first or second among the states in Census property tax per resident in every year of the record,")
r(A,'worked',"the cap let every participating town levy 34.2 points of that increase outside the 2% limit.",
  "the levy cap let each participating employer exclude its own health cost increase above 2%, up to 34.2 points (32.2 points under the 1977 appropriations cap).")
r(A,'workedSyn',"New Jersey ranked first or second in the nation every year","New Jersey ranked first or second in the nation per person every year")
# reforms
r(A,'reforms',"about doubling in four years, and each year's excess passed outside the cap.",
  "about doubling in four years. Each employer's own increase above 2%, up to that year's average, could pass outside the cap.")
r(A,'reforms',"How large the excluded costs are, in the latest municipal budgets (",
  "Pension and health costs fall outside the cap only to the extent they grow faster than 2%; debt service is excluded in full. How large these cost categories are in the latest municipal budgets (")
r(A,'reforms',"The result: the statewide municipal levy rose 42.4% from 2011 to 2025, 2.6% a year, against 31.9% for 2% compounded,",
  "Levy growth: the statewide municipal levy rose 42.4% from 2011 to 2025, 2.6% a year, against 31.9% for 2% compounded (each government's cap applies to its adjusted levy, which can also grow through exclusions, banked room and voter-approved increases),")
r(A,'reforms',"The Office of Legislative Services estimated the first-year cost at","The Office of Legislative Services estimated the first-year cost of the 2023 design at")
r(A,'reforms',"2024: A4161 (passed the Assembly 52-20 on April 15, 2024; signed May 2024) let school districts facing state aid reductions request levy increases above the 2% cap for 2024-2025 and created a $44.7 million aid grant program.",
  "2024: A4161 (passed the Assembly 52-20 on April 15, 2024; signed May 14, 2024 as P.L.2024, c.13) let school districts that had lost state aid since 2020-2021 raise their 2024-2025 levy above the 2% cap without a vote, by no more than the aid lost and no more than 9.9% of the prior levy, and created a $44.7 million aid grant program. SDA districts were excluded.")
# cards
tt(A,"School Funding Crisis",rep_post=("He calls for replacing the formula with a system modeled on peer states.",
   "He calls for replacing the formula with a system modeled on peer states. (A4161, P.L.2024, c.13, covered 2024-2025 only and limited each district's increase to its aid loss since 2020-2021 and to 9.9% of its prior levy; SDA districts were excluded.)"))
# resources
res(A,old_t="22slsstab1.xlsx",t="Census Bureau: state and local government finances, FY2022")
res(A,old_t="NJ Department of Community Affairs",t="NJ DCA: Division of Local Government Services")
res(A,old_t="NJ DOS - Division of Elections",t="NJ Division of Elections: 2026 election information")
addres(A,"Other","P.L.2024, c.13 (A4161, school aid reductions)","https://pub.njleg.gov/bills/2024/PL24/13_.PDF")
addres(A,"State government","NJ Division of Taxation: Stay NJ","https://www.nj.gov/treasury/taxation/staynj/")
