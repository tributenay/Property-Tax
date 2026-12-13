"""NM. Applied: subsidies text no longer says exemptions simply cut local revenue (HB 47 fiscal impact report, verified:
LFC estimates about 60% of the cost of the 2025 veteran exemptions shifts to other taxpayers through yield control;
special levies outside yield control lose revenue); levy notes the computed rate cannot exceed the imposed rate;
assessment notes statutory transfer exceptions and Zhao v. Montoya (2014); November field notes Constitutional
Amendment 2 (passed Nov. 3, 2026); statewide and reforms ballot text in past tense with outcomes (three bond questions
and Amendment 2 passed; certification Nov. 24, 2026 verified on the SOS release; individual outcomes are the audit's,
UNVERIFIED); UNM Hospital 10% dated; Project Jupiter bond figure qualified (loop and card); APS card notes the existing
rate; current charges 20.3% (27% U.S.); resources retitled; dead Roosevelt County ballot PDF (404) replaced by the SOS
certification release; dead Lincoln levy workbook (404) replaced by the HB 47 fiscal impact report (loaded); dead
Lincoln rate workbook (503) dropped; APS bond result page added (UNVERIFIED: returns 403 to curl).
Not applied: verdict and national comparison; eff2024/2013 chart residuals; valuation-freeze $42,900 threshold;
APS enrollment and per-pupil caveats; Downtown '100%' and 2022 'almost never voted down' card caveats; GRT-vs-sales
shorthand note; yield-control formula restatement."""
from lib import *
A='NM'
fr(A,'levy',"Debt service levies are outside yield control.","Debt service levies are outside yield control. The computed rate can never exceed the rate the governing body imposed.")
fr(A,'assessment',"the property returns to full value in the tax year after a change of ownership or a change of use or zoning.","the property returns to full value in the tax year after a change of ownership (the statute lists transfers that do not count) or a change of use or zoning. The New Mexico Supreme Court upheld this reset in Zhao v. Montoya (2014).")
fr(A,'november',"Special elections held apart from it remain allowed and must be conducted by mailed ballot.","Special elections held apart from it remain allowed and must be conducted by mailed ballot. Constitutional Amendment 2, approved Nov. 3, 2026, removed the requirement that school elections be held separately from partisan elections.")
fr(A,'subsidies',"Veterans' and other exemptions reduce local revenue with no state backfill.","The state does not backfill veterans' and other exemptions. Yield control lets operating rates rise on the remaining property: the Legislative Finance Committee estimated that about 60% of the cost of the 2025 veteran exemption increases would shift to other taxpayers this way, while special levies outside yield control lose revenue.")
fr(A,'statewide',"(three questions totaling $393.1 million are on the Nov. 3, 2026 ballot)","(three questions totaling $393.1 million were on the Nov. 3, 2026 ballot, and all three passed)")
r(A,'loop',"it supplies about 10% of the hospital's revenue.","it supplied about 10% of the hospital's revenue at the time.")
r(A,'loop',"and up to $165 billion in industrial revenue bonds.","and up to $165 billion in industrial revenue bonds. The bond figure is financing authorized for the project; the tax cost depends on the exemption and any payments in lieu of taxes in the county's agreements.")
r(A,'loop',"Fees and charges are 28% of local own-source revenue.","Current charges are 20.3% of local own-source revenue (27% nationally).")
r(A,'reforms',"Constitutional Amendments 1-4 deal with pocket vetoes, separate school elections (Amendment 2 would remove the requirement that school elections be held separately from partisan elections)","Constitutional Amendments 1-4 dealt with pocket vetoes, separate school elections (Amendment 2, which passed, removed the requirement that school elections be held separately from partisan elections)")
r(A,'reforms',"Three state general obligation bond questions total $393.1 million ($21.6 million for senior facilities, $19.3 million for libraries and $352.2 million for higher education, special and tribal schools), repaid through the statewide property tax levy.","Three state general obligation bond questions totaled $393.1 million ($21.6 million for senior facilities, $19.3 million for libraries and $352.2 million for higher education, special and tribal schools); all three passed and are repaid through the statewide property tax levy. The State Canvassing Board certified the results on Nov. 24, 2026.")
tt(A,"Data centers are coming",rep_post=("up to $165 billion in industrial revenue bonds.\"","up to $165 billion in industrial revenue bonds.\" (The bond figure is financing authorized for the project; the tax cost depends on the exemption and any payments in lieu of taxes in the county's agreements.)"))
tt(A,"skeptical of $350 million bond",rep_post=("Voters approved the bond on Nov. 4, 2025.","Voters approved the bond on Nov. 4, 2025. (APS said the bond would be repaid at its existing tax rate.)"))
res(A,old_t="HB0047.pdf",t="HB 47 (2025), final version")
res(A,old_t="NEW MEXICO SCHOOL BOARDS ASSOCIATION HOUSE BILL 98- LOCAL ELECTION ACT",t="New Mexico School Boards Association: HB 98 Local Election Act briefing")
res(A,old_t="2026-CA-and-GOB-Questions.pdf",t="New Mexico Secretary of State: State Canvassing Board certifies 2026 general election results",u="https://www.sos.nm.gov/2026/11/24/state-canvassing-board-certifies-2026-general-election-results/",ty="State government")
res(A,old_t="new-mexico-election-2026-constitutional-amendments-1-3",t="Source NM: 2026 constitutional amendments 1-3 (Sept. 17, 2026)")
res(A,old_t="levy limits 2022.xlsx",t="Legislative Finance Committee: HB 47 (2025) fiscal impact report",u="https://www.nmlegis.gov/Sessions/25%20Regular/firs/HB0047.PDF",ty="Bills & legislative documents")
res(A,old_t="rate-limits-2022-4.xlsx",drop=True)
res(A,old_t="truth in taxation 2024.xlsx",t="Lincoln Institute: truth in taxation laws by state (2024)")
res(A,old_t="22slsstab1.xlsx",t="Census Bureau: state and local government finances, FY2022")
res(A,url="https://www.nmlegis.gov/Legislation/Legislation?chamber=H&legType=B&legNo=103&year=26",t="HB 103 (2026): legislative history")
res(A,old_t="bills house HB0103",t="HB 103 (2026), bill text")
res(A,url="https://www.nmlegis.gov/Legislation/Legislation?chamber=S&legType=JR&legNo=5&year=26",t="SJR 5 (2026): legislative history")
res(A,old_t="bills house HB0377",t="HB 377 (2013), bill text")
addres(A,"Local government","Albuquerque Public Schools: voters approve $350M bond (Nov. 2025)","https://www.aps.edu/news/news-from-2025-2026/aps-voters-approve-350m-bond-elect-four-to-board-of-education-1")
