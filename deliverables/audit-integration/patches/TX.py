"""TX. Applied (Tax Code ch. 26 PDF read for §26.075): de minimis wording corrected. A unit whose de minimis rate
(no-new-revenue M&O rate + the rate raising $500,000 + debt rate) exceeds its voter-approval rate may adopt up to
the de minimis rate without an automatic election, and voters may then force one by a 3% petition within 90 days
when the rate is above the 8%-equivalent rate; the site had the petition above the de minimis rate. Water districts
use Water Code rules; the 20% circuit-breaker threshold is $5.32m for 2026 (Comptroller, via audit); local-option
20% exemption also open to school districts; disabled-veteran exemption covers individual unemployability; $25.5bn
labeled as the annual average of a biennial estimate; Austin Prop Q 63.5% no (city canvass, via audit) and 'highest
rate allowed' clarified; Houston Prop H described as an allowance; Fort Worth adopted $0.70565 (audit); TPPF debt
card and Bettencourt $484 notes; charges 24.9%; ballot tense; resources retitled.
Not applied: national comparison; 'Partly' verdict; chart residuals; levy growth figures (kept, attributed to
Texas Policy Research); TPPF 36/48/92% notices (attributed and labeled proposed); TEA 2026 MCR $0.6254 (not loaded)."""
from lib import *
A='TX'
fr(A,'levy',"Small units may use a \"de minimis rate\" instead, above which voters may petition for an election, and a disaster exception allows temporary increases.","Smaller units (other than school districts, special taxing units and cities of 30,000 or more) whose \"de minimis rate\" (the rate that raises $500,000 more than last year's operating revenue, plus debt) exceeds the voter-approval rate may adopt up to that rate with no automatic election; voters may then force an election by petition of 3% of registered voters within 90 days. A disaster exception allows temporary increases. Water districts follow separate Water Code formulas.")
fr(A,'assessment',"Other real property worth $5 million or less (the threshold is indexed to inflation after 2024)","Other real property worth $5 million or less (indexed: $5.16 million in 2025 and $5.32 million in 2026)")
fr(A,'assessment',"Other real property worth $5 million or less has a 20% cap through 2026","Other real property worth about $5.3 million or less has a 20% cap through 2026")
fr(A,'november',"Bond elections may be held on the May or November uniform election dates.","Petition elections under the de minimis rule follow a separate calendar. Bond elections may be held on the May or November uniform election dates.")
fr(A,'homestead',"- Local option: cities, counties and special districts may exempt up to 20% of a homestead's value and add senior and disabled exemptions and tax ceilings.","- Local option: any taxing unit, including school districts, may exempt up to 20% of a homestead's value, and units may add senior and disabled exemptions and tax ceilings.")
fr(A,'homestead',"- Disabled veterans: a 100% disabled veteran's homestead is fully exempt.","- Disabled veterans: the homestead of a veteran rated 100% disabled or individually unemployable is fully exempt.")
fr(A,'subsidies',"about $25.5 billion a year to compress","an estimated $25.5 billion a year (half the 2026-27 biennial figure) to compress")
r(A,'notes',"uses about $25.5 billion a year of state money","uses an estimated $25.5 billion a year of state money (2026-27 average)")
r(A,'loop',"In August 2026 Austin set its rate at $0.579948, which The Texan called \"the highest rate allowed under state law.\"","In August 2026 Austin set its rate at $0.579948, 10.7% above 2025, which The Texan called \"the highest rate allowed under state law\" (the most it could adopt without an election).")
r(A,'loop',"voters rejected it as Proposition Q on Nov. 4, 2025,","voters rejected it as Proposition Q on Nov. 4, 2025 (63.5% against),")
r(A,'loop',"and Fort Worth's draft would raise its rate from $0.67 to $0.702 per $100 (The Texan, Aug. 25, 2026).","and Fort Worth's draft would raise its rate from $0.67 to $0.702 per $100 (The Texan, Aug. 25, 2026); Fort Worth later adopted $0.70565.")
r(A,'loop',"but Proposition H (2006) adds $90 million to the base for public safety","but Proposition H (2006) allows up to $90 million more for public safety above the cap")
r(A,'loop',"small units have the de minimis rate;","small units may use the de minimis rate, subject to a petition election;")
r(A,'loop',"State money: about $25.5 billion a year of state money","State money: an estimated $25.5 billion a year of state money (2026-27 average)")
r(A,'loop',"and fees and charges are 30% of local own-source revenue.","and current charges are 24.9% of local own-source revenue (27% nationally).")
r(A,'worked',"a drop that leans on about $25.5 billion a year","a drop that leans on an estimated $25.5 billion a year")
r(A,'worked',"Houston's Proposition H (2006) adds $90 million to the base of its charter revenue cap for public safety.","Houston's Proposition H (2006) allows up to $90 million above its charter revenue cap for public safety.")
r(A,'reforms',"No Texas property tax measure is on the Nov. 3, 2026 ballot; the Legislature next meets in January 2027.","No Texas property tax measure was on the Nov. 3, 2026 ballot. The 20% circuit breaker expires Dec. 31, 2026 with no extension enacted; the Legislature next meets in January 2027.")
tt(A,"Stop the Steal",rep_post=("(local debt outstanding neared $500 billion in FY 2024)","(local debt outstanding neared $500 billion in FY 2024, a figure that counts future interest; the Bond Review Board puts principal at $333 billion)"))
tt(A,"Bettencourt",rep_post=("(about $484 a year for 5.7 million homesteads)","(about $484 a year for 5.7 million homesteads, a Senate estimate that includes rate compression)"))
names={'Truth-in-Taxation: Tax Rate Adoption':'Comptroller: truth-in-taxation tax rate adoption','Truth-in-Taxation Basics':'Comptroller: truth-in-taxation basics (98-1080)','89(2) History for SB 10':'SB 10 (89th Leg., 2nd C.S.) bill history','Election Day Update: Texas Voters Approve All 17 Constitutional Amendments | Insights':'Greenberg Traurig: Texas voters approve all 17 constitutional amendments (Nov. 2025)','voters-in-seven-states-to-decide-13-property-tax-measures-in-2026':'Ballotpedia: voters in seven states to decide 13 property tax measures (Aug. 2026)','truth in taxation 2024.xlsx':'Lincoln Institute: truth-in-taxation laws by state (2024)','22slsstab1.xlsx':'Census Bureau: state and local government finances, FY2022','Slide 1':'City of Houston Finance: revenue cap presentation (Oct. 7, 2025)','Foundation School Program (FSP) and Property Taxes':'LBB: Foundation School Program and property taxes'}
for o,n in names.items(): res(A,old_t=o,t=n)
addres(A,"Courts & legal codes","Texas Tax Code chapter 26 (official)","https://tcss.legis.texas.gov/resources/tx/pdf/tx.26.pdf")
addres(A,"Local government","City of Austin: Nov. 4, 2025 election canvass","https://services.austintexas.gov/edims/document.cfm?id=463101")
addres(A,"State government","Bond Review Board: FY2024 local government annual report","https://www.brb.texas.gov/wp-content/uploads/2025/01/2024LocalARFinal.pdf")
