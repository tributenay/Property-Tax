"""SC. Applied (statutes checked on scstatehouse.gov): STATUS RECODE tnt No -> Partial: §6-1-80 (1995) requires every
county, municipality, special purpose district and school district to advertise its budget hearing at least 15 days
ahead with current and proposed revenues, expenditures, percentage change and current and estimated millage, the same
kind of notice coded Partial elsewhere; disabled veteran exemption covers the house and the lot classified with it as a
legal residence (§12-37-220(B)(1), 'house' defined by §12-43-220(c), up to five acres), not one acre (one acre is the
paraplegic exemption); ATI 25% exemption (§12-37-3135) qualifies the sale reset; rollback base also excludes
improvements and ATI increases; Tier III FY2026 figure is an estimate ($1.115bn); trust fund projection predates Act 122;
manufacturing card corrected (42.857% exempt, 57.143% taxable); garbled May 2026 Palmetto card rewritten; Charleston
2024 question totaled $5.4bn ($4.968bn transportation), 61.44% against; Columbia text no longer implies substitution;
current charges 42.0% (27% U.S.); resources (dead Lincoln rate workbook dropped).
Not applied: national comparison; 'Partly' verdict; chart residuals; 3x/4x renter multiples (attributed)."""
from lib import *
A='SC'
S(A)['f']['tnt'].update(s='Partial',sum="Budget notice: every county, municipality, special purpose or public service district and school district must advertise its budget hearing in a newspaper at least 15 days ahead, listing current and proposed revenues and expenditures, the percentage change, the current millage and the estimated millage for the next year.",
 more="There is no rollback-rate notice or parcel-level mailing; the reassessment-year rollback (see Rollback) does the limiting.",a="S.C. Code §6-1-80 (1995).",
 syn="Budget notice only: local governments and school districts must advertise budget hearings 15 days ahead with current and proposed revenue, spending and millage. There is no parcel-level notice.")
fr(A,'assessment',"Value resets to market on an \"assessable transfer of interest\" (a sale or similar transfer), and improvements and additions are added at full value.","Value resets to market on an \"assessable transfer of interest\" (a sale or similar transfer), though property assessed at 6% may apply for an exemption that limits the increase to 25% (§12-37-3135); improvements and additions are added at full value.")
S(A)['f']['assessment']['a']=S(A)['f']['assessment']['a'].replace("12-37-3140,","12-37-3135, 12-37-3140,")
fr(A,'rollback',"adjusted for new property;","adjusted for new property, improvements and value added at transfers;")
fr(A,'homestead',"- Veterans with a 100% permanent service-connected disability: full exemption of the home and up to one acre.","- Veterans who are permanently and totally disabled from a service-connected disability: full exemption of the home and the lot classified with it as a legal residence (up to five acres).")
fr(A,'subsidies',"- It paid $1.11 billion for FY2025-26, and the Revenue and Fiscal Affairs Office estimates $1.165 billion for FY2026-27;","- The Revenue and Fiscal Affairs Office estimated $1.115 billion for FY2025-26 and $1.165 billion for FY2026-27 (November 2025);")
fr(A,'subsidies',"- Trust Fund for Tax Relief: projected at $824.6 million for FY2026-27,","- Trust Fund for Tax Relief: projected at $824.6 million for FY2026-27 before Act No. 122,")
fr(A,'subsidies',"$254.9 million for the $50,000 senior and disabled exemption (Tier II),","$254.9 million for Tier II (mainly the $50,000 senior and disabled exemption),")
r(A,'loop',"Fees and charges are 48% of local own-source revenue statewide (Census FY2022), among the highest shares in the nation.","Current charges are 42.0% of local own-source revenue statewide (Census FY2022), against 27% nationally.")
r(A,'loop',"Charleston County voters rejected a new half-cent transportation sales tax on Nov. 5, 2024 that was expected to raise $4.9 billion.","Charleston County voters rejected a new half-cent sales tax on Nov. 5, 2024 (61.4% no) that would have raised up to $5.4 billion, $4.97 billion of it for transportation.")
r(A,'worked',"How localities get around it: Richland County raised its millage 5 mills for FY2026 after holding it flat from 2019. Columbia's FY2026-27 budget raises water and sewer rates 5%.","How localities get around it: Richland County raised its millage 5 mills for FY2026 after holding it flat from 2019. Columbia's FY2026-27 budget raises property tax revenue 4.6% with no millage increase, and water and sewer rates 5%.")
tt(A,"Hidden Tax",rep_post=("under which manufacturers pay 42.857% of their calculated tax","under which 42.857% of manufacturing value is exempt"))
for x in S(A)['ttx']:
    if x['ti'].startswith('The Legislative Session is (Mostly) Over'):
        x['post']="Session review: Act No. 122 of 2026 raises the state's reimbursement of the manufacturing property tax exemption to $300 million a year, and the institute says industrial taxpayers \"saw a property tax cut that will be a boon to jobs and economic development.\" The temporary $25,000 senior exemption came later, in the FY2026-27 budget."
res(A,old_t="rate-limits-2022-4.xlsx",drop=True)
names={'Code of Laws - Title 6 - Chapter 1- - LOCAL GOVERNMENT—PROVISIONS APPLICABLE TO SPECIAL PURPOSE DISTRICTS AND OTHER POLITICAL SUBDIVISIONS':'S.C. Code Title 6, Chapter 1 (millage cap; budget notice)','Code of Laws - Title 12 - Chapter 37-':'S.C. Code Title 12, Chapter 37 (property tax; exemptions; rollback)','assessment limits 2022-3.xlsx':'Lincoln Institute: assessment limits by state (2022)','22slsstab1.xlsx':'Census Bureau: state and local government finances, FY2022','SOUTH CAROLINA REVENUE AND FISCAL AFFAIRS OFFICE STATEMENT OF ESTIMATED FISCAL IMPACT':'RFA fiscal impact statement, S.768 (Feb. 19, 2026)','HOMESTEAD EXEMPTION FUND (TIER III) Revenues and Expenditures':'RFA: Homestead Exemption Fund (Tier III) revenues and expenditures','Trust Fund for Property Tax Relief $100,000 Residential':'RFA: Trust Fund for Tax Relief projections','PowerPoint Presentation (FY 26-27 Approved-Budget-Final.pdf)':'Columbia FY2026-27 approved budget','August 14, 2026 | MASC':'Municipal Association of South Carolina: budget update (Aug. 14, 2026)'}
for o,n in names.items(): res(A,old_t=o,t=n)
addres(A,"Local government","Charleston County: Nov. 5, 2024 official election results","https://www.charlestoncounty.gov/departments/bevr/files/10110524-ElectionResults.pdf")
addres(A,"State government","SCDOR: 2026 legislative update (IL 26-23)","https://www.dor.sc.gov/sites/dor/files/policies/IL26-23.pdf")
addres(A,"State government","SCDOR: property tax exemptions","https://www.dor.sc.gov/property/property-tax-exemptions")
