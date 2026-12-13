"""GA. Applied: 2026 grant uses the same $18,000 assessed-value reduction as 2023 (site said smaller); HB 92 described as
rescission and repeat-procedure paths (not a reopened window); SB 33 2026 base and first application in 2027; 83% = population
of counties containing an opting-out authority; Atlanta TAD extension commits only city increments (Fulton 4-1 out; APS needs
its own consent), council 13-2 June 15; SB 33 election-date windows and 15%->25% school reserve ceiling; special-session
two-thirds claim limited to that session; school 15-mill average removed (no year or weighting); HR 32 result 53.85%
(Nov. 24 tally); subsidies syn contradiction; CSI card wording; resources (dead Atlanta Realtors link replaced by DOR grant page).
Not applied: FY2013 chart residual (numeric); GPPF $6.5bn reserve kept as the group's figure with the audited $5.2bn alongside."""
from lib import *
A='GA'
fr(A,'assessment',"jurisdictions that were opted out in 2026 come under it for 2027 tax bills.",
   "jurisdictions that were opted out in 2026 come under it for 2027 tax bills, using 2026 values as the base.")
fr(A,'rate',"(with some exceptions by local law or referendum); the statewide school average is about 15 mills.","(with some exceptions by local law or referendum); debt levies are separate.")
S(A)['f']['november'].update(more="SB 33 limits special elections on revenue questions to March or November in odd-numbered years and to the general primary or November general election in even-numbered years. Property tax millage itself is set by governing bodies; it does not go to a vote.")
fr(A,'use_restrictions',"FLOST/LHOST for property tax relief).","FLOST/LHOST for property tax relief; an LHOST exemption needs a local act and a referendum).")
S(A)['f']['credits'].update(sum="Homeowner Tax Relief Grant (HTRG): a state-funded credit on homestead tax bills, paid in 1999-2008 and revived in 2023 ($950 million) and 2026 ($850 million), each equal to the tax on $18,000 of assessed value.",
  more="No permanent circuit breaker. Actual relief depends on eligibility, the applicable millage and the tax owed.",
  syn="A state-funded credit on homestead tax bills ran from 1999-2008 and returned for 2023 and 2026, each time covering the tax on $18,000 of assessed value. Georgia has no permanent circuit breaker.")
fr(A,'subsidies',"(the 2023 grant covered the tax on $18,000 of assessed value; the 2026 reduction is somewhat smaller)","(the tax on $18,000 of assessed value, the same reduction as the 2023 grant; the smaller total reflects the appropriation, not a smaller per-home credit)")
S(A)['f']['subsidies']['syn']="When funded, a state appropriation pays local governments on homeowners' behalf, most recently for 2026 ($850 million). The state also reimburses local revenue lost to preferential forestland assessment."
S(A)['f']['schools']['more']="About two-thirds of school systems (123 of 180) had opted out of HB 581 when it was optional. SB 33 also raised the cap on school district reserves from 15% to 25% of revenue."
r(A,'loop',"together covering counties with 83% of the population (Tax Foundation).","in counties holding 83% of the population, though residents of those counties face separate county, city and school decisions (Tax Foundation).")
r(A,'loop',"The plan the City Council approved drops the Beltline and Perry-Bolton districts and extends six (Campbellton Road, Eastside, Hollowell/MLK, Metropolitan Parkway, Stadium Area and Westside), keeping growth in their tax base away from the general levies of the city, county and schools for three more decades; Fulton County commissioners voted 4-1 on July 15, 2026 to keep the county out of the extension (AJC, July 2026).",
  "The plan the City Council approved 13-2 on June 15, 2026 drops the Beltline and Perry-Bolton districts and extends six (Campbellton Road, Eastside, Hollowell/MLK, Metropolitan Parkway, Stadium Area and Westside). The city vote commits only city increments: Fulton County commissioners voted 4-1 on July 15, 2026 to keep the county out (AJC, July 2026), and Atlanta Public Schools must consent separately. The $5.5 billion is a projected plan.")
r(A,'worked',"Atlanta's council approved extending six tax allocation districts to 2055 to steer $5.5 billion to the mayor's Neighborhood Reinvestment Initiative.",
  "Atlanta's council approved extending six tax allocation districts to 2055 for a projected $5.5 billion Neighborhood Reinvestment Initiative; Fulton County declined to take part.")
r(A,'reforms',"2025: HB 92 reopened the opt-out window and added incentives for school systems to opt back in.",
  "2025: HB 92 let governments that had opted out rescind the opt-out (by April 30 for 2025, or by March 1 for 2026-29) and let some repeat the opt-out procedure by March 1, 2027.")
r(A,'reforms',"mandatory floating exemption, LHOST, FLOST eligibility for all, new limits on special election dates.",
  "mandatory floating exemption, LHOST, FLOST eligibility for all, new limits on special election dates and a school reserve cap raised from 15% to 25%. A one-time $850 million Homeowner Tax Relief Grant (tax on $18,000 of assessed value) was funded for 2026.")
r(A,'reforms',"none won the two-thirds vote local acts need in a special session, so no LHOST question will be on the 2026 ballot (Georgia Municipal Association).",
  "none passed, which GMA attributed to the two-thirds vote required for local acts in that session, so no LHOST question was on the 2026 ballot (Georgia Municipal Association).")
r(A,'reforms',"is the only property tax question, and it led with 53% yes in partial unofficial returns (about 75% of votes counted);",
  "is the only property tax question; it passed with 53.85% yes (2,163,712 to 1,854,433, Nov. 24 tally). It is distinct from the 2024 Amendment 1 that created the floating exemption.")
r(A,'reforms',"Amendments 2 (nonpartisan probate judge elections) and 3 (Next Generation 9-1-1 fund) do not concern property tax.","Amendments 2 (nonpartisan probate judge elections) and 3 (Next Generation 9-1-1 fund) do not concern property tax.")
ballot(A,"Amendment 1",rep_note=("Partial unofficial result, Nov. 4 (about 75% of votes counted): leading, 53% yes.","Approved, 53.85% yes (2,163,712 to 1,854,433; Nov. 24 tally)."))
tt(A,"Iowa Leads the Nation",rep_post=("ninth nationally by net taxpayer savings per household","ninth nationally by its modeled net taxpayer savings per household"))
tt(A,"What the 2025 legislative session",rep_post=("because those districts hold about $6.5 billion in reserves; reviews HB 92's reopening of the opt-out window and the path to rescind it.",
   "because those districts hold about $6.5 billion in reserves (the state's February 2026 audit reports about $5.2 billion of unassigned FY2024 school fund balances statewide); reviews HB 92's opt-out changes and the path to rescind an opt-out."))
res(A,url="https://capitol-beat.org/2026/05/kemp-signs-legislation-to-cut-income-taxes-and-reduce-homeowner-property-tax-increases/",t="Kemp signs legislation to cut income taxes and reduce homeowner property tax increases (Capitol Beat)")
res(A,url="https://capitol-beat.org/2026/04/georgia-republicans-push-through-last-minute-income-and-property-tax-cuts/",t="Georgia Republicans push through last-minute income and property tax cuts (Capitol Beat)")
res(A,url="https://georgiarecorder.com/2026/05/11/kemp-approves-property-tax-relief-for-georgia-homeowners-amid-concerns-over-local-revenues-process/",t="Kemp approves property tax relief for Georgia homeowners amid concerns over local revenues, process (Georgia Recorder)")
res(A,url="https://dor.georgia.gov/media/35186/download",t="Georgia DOR, informational bulletin on the HB 581 floating homestead exemption")
res(A,url="https://atlantarealtors.com/resources/news/detail/georgia-property-owners-receive-tax-break",t="Georgia DOR, 2026 Property Tax Relief Grant",u="https://dor.georgia.gov/2026-property-tax-relief-grant",ty="State government")
res(A,url="https://www.lincolninst.edu/app/uploads/2024/10/truth_in_taxation_2024.xlsx",t="Lincoln Institute, truth in taxation summary tables (2024)")
res(A,url="https://law.justia.com/codes/georgia/title-48/chapter-5/article-2/part-1/section-48-5-44-2/",t="O.C.G.A. §48-5-44.2 (floating homestead exemption, 2025 text)")
addres(A,"Bills & legislative documents","SB 33 (2026), as signed","https://gov.georgia.gov/document/2026-signed-legislation/sb-33/download")
addres(A,"State government","Georgia Secretary of State, 2026 constitutional amendment summaries","https://sos.ga.gov/sites/default/files/2026-09/2026%20Constitutional%20Summaries%20booklet%20FINAL.pdf")
addres(A,"State government","Georgia Dept. of Audits, school district fund balances (Feb. 2026)","https://www.audits.ga.gov/ReportSearch/download/33685")
# dropped: CSLF HB 581 PDF URL returned 404 at final link check
addres(A,"Local government","Atlanta City Council, June 15, 2026 meeting","https://atlanta.opengeorgia.org/meetings/2026-06-15-atlanta-city-council-regular-meeting-june-15-2026-d97f4ad2-ea17-4459-a063-f4be6eb2f550")
