"""NH. Applied: bonds and notes need a 3/5 ballot vote at annual or special meetings, traditional or official ballot
(RSA 33:8, verified; tax anticipation notes by majority; RSA 49-B charter towns follow their charters); the $100,000
figure moved to the RSA 33:8-a public hearing; RSA 32:5-b tax caps take 3/5 to adopt or rescind and are open to any
subdivision that appropriates at an annual meeting, traditional or official ballot (RSA 32:5-c, verified), fixed in
spending, supermajority, notes and their tooltips; RSA 32:5-i SAU central-office cap described as a separate vote counted
across the SAU's electorate; default budget described as adjusted for obligations less one-time costs; elderly exemption
mandatory in every municipality with local amounts at or above statutory minimums, disability exemption optional (RSA
72:39-a/b); school share of local property taxes restated as about 60% (DRA 2025 rate book) wherever the site stated it
on its own, Bartlett card keeps its 70% with a note; Nov. 3 results (Concord School District 52.51%; Nov. 5 compilation
of 94 district and 61 SAU caps at or above 60%, pre-recount; register-of-probate amendment ~65%, short of 2/3); Rand
injunction vacated; ConVal holding limited to RSA 198:40-a, II(a), plaintiffs Manchester and Nashua (Concord not a
party); charter-cap overrides described by record (Manchester and Rochester) without the 'used in tight years' claim;
subsidies text notes narrow in-lieu payments for forest and flood-control land (from the DRA equalization manual as the audit reports it; not checked here; status stays No); 'almost all local revenue' -> 98% of local tax revenue;
card notes (House GOP per-pupil rank; Bartlett ConVal count; Bartlett administrator count); Concord Monitor and Census
resources retitled; statutes, opinions, DRA rate data and result sources added.
Not applied: national comparison; 'Failed' verdict; chart residuals; NHFPI SWEPT double-count relabel; 'most towns have
none' (kept); Massachusetts and Volinsky card nuances; SPN silent-group notes; HB 1300 growth-definition detail."""
from lib import *
A='NH'

# spending
fr(A,'spending',"…towns and school districts that use the official ballot (\"SB 2\") form of town meeting may adopt a tax cap by voter approval.",
   "…any town or school district that adopts its budget at an annual meeting, traditional or official ballot (\"SB 2\"), may adopt an RSA 32:5-b tax cap by a three-fifths vote.")
fr(A,'spending',"Under RSA 32:5-i (HB 1300, 2026), a school district that adopts the new two-year cap also limits central office (SAU) spending to 6% of total school district appropriations.",
   "Under RSA 32:5-i (HB 1300, 2026), voters may also cap a school administrative unit's (SAU) central office spending at 6% of its member districts' appropriations, in a separate question counted across the SAU's whole electorate.")
auth(A,'spending',"RSA 32:5-b (official ballot tax caps)","RSA 32:5-b and 32:5-c (local tax caps)")
S(A)['f']['spending']['syn']="No statewide limit. Several cities have charter tax or spending caps that councils can override by supermajority. Towns and school districts that adopt budgets at an annual meeting may adopt a tax cap by a three-fifths vote."

# levy
fr(A,'levy',"If three-fifths of voters approve, for two years the local school property tax levy may not grow beyond the prior year's amount adjusted for inflation and new construction, central office (SAU) spending may not exceed 6% of total school district appropriations, and bonded capital costs are excluded from both limits.",
   "If three-fifths of a district's voters approve, for two years its local school property tax levy may not grow beyond the prior year's amount adjusted for inflation and new construction. A separate question, counted across each school administrative unit (SAU), caps central office spending at 6% of member districts' appropriations. Bonded capital costs are excluded from both limits.")
fr(A,'levy',"a \"default budget\" (the prior year's budget plus contractual and legally required increases) takes effect",
   "a \"default budget\" (the prior year's budget adjusted for contracts and legal obligations, less one-time expenditures) takes effect")
fr(A,'levy',"which takes three-fifths of a district's voters; Concord's failed with about 52%.",
   "which takes three-fifths of a district's voters; Concord's failed with 52.5%, and a Nov. 5 compilation found 94 district caps at or above the threshold.")

# supermajority
setf(A,'supermajority',
  sum="Bond and note issues require a three-fifths ballot vote at an annual or special town or school district meeting, whether traditional or official ballot; tax anticipation notes need a majority, and charter towns follow their charters.",
  more="Bond issues over $100,000 also require a public hearing. Overrides of charter tax caps require supermajorities of city councils. Adopting or rescinding an RSA 32:5-b tax cap takes three-fifths of those voting, and the RSA 32:5-i school district cap needs three-fifths of voters to adopt and three-fifths to override. Operating budgets pass by simple majority.")
auth(A,'supermajority',"RSA 33:8;","RSA 33:8; RSA 33:8-a (hearing); RSA 32:5-c;")
S(A)['f']['supermajority']['syn']="Bonds and notes need three-fifths of the ballot vote at town and school district meetings. Local tax caps and the new school levy cap also take three-fifths. Operating budgets pass by simple majority."

# schools
fr(A,'schools',"In Concord the question drew about 52% yes and failed (Concord Monitor, Nov. 3, 2026); statewide results were incomplete on Nov. 4.",
   "In Concord the question drew about 52% yes and failed (Concord Monitor, Nov. 3, 2026); statewide results were incomplete on Nov. 4. The city's ward returns put the Concord School District at 52.51%, short of 60%. A compilation from Nov. 5 returns, before recounts, found 94 district caps and 61 SAU caps at or above the threshold.")

# homestead
setf(A,'homestead',
  sum="No general homestead exemption. Every municipality must offer an elderly exemption, with amounts and income and asset limits set locally at or above statutory minimums; the disability exemption is a local option, and a veterans' tax credit (standard credit, with towns allowed to raise it) applies.",
  more="")
auth(A,'homestead',"RSA 72:39-a (elderly)","RSA 72:39-a, 72:39-b (elderly)")
S(A)['f']['homestead']['syn']="No general homestead exemption. Every town must offer an elderly exemption at or above statutory minimums, towns may offer a disability exemption, and veterans get a tax credit that towns may raise."

# subsidies (status unchanged)
fr(A,'subsidies',"No state program reimburses municipalities or school districts for lost property tax revenue or pays them to lower local rates.",
   "No general state program reimburses municipalities or school districts for lost property tax revenue or pays them to lower local rates. Narrow payments in lieu of taxes reach towns with state or federal forest land and flood-control land.")

# statewide
fr(A,'statewide',"but held the negative rates unconstitutional and sent that part back to the trial court.",
   "but held the negative rates unconstitutional, vacated the trial court's injunction and remanded.")
fr(A,'statewide',"in the ConVal case (joined by Manchester, Nashua and Concord school districts), the court held 3-2 that the state's education funding system is facially unconstitutional",
   "in the ConVal case (18 school districts, among them Manchester and Nashua), the court held 3-2 that the base adequacy aid statute (RSA 198:40-a, II(a)) is facially unconstitutional")

# top-level text
r(A,'notes',"limits exist in some city charters and official ballot towns,","limits exist in some city charters and in towns and school districts that adopted RSA 32:5-b tax caps,")
r(A,'notes',"the property tax carries almost all local revenue.","the property tax supplies 98% of local tax revenue.")
r(A,'loop',"a two-year local option school levy cap arrives Nov. 3, 2026, and only where three-fifths of voters adopt it.",
  "on Nov. 3, 2026 voters decided on a two-year local option school levy cap, which binds only where three-fifths of a district's voters adopted it.")
r(A,'loop',"carry override provisions that councils and boards of aldermen use in tight years.",
  "carry override provisions for councils and boards of aldermen; Manchester and Rochester budget records show overrides used or considered.")
r(A,'loop',"school districts account for more than 70% of local property taxes (Josiah Bartlett Center, Sept. 18, 2026), and none faced",
  "local school taxes are about 60% of local property tax commitments (DRA 2025 rate book), and no school district faced")
r(A,'worked',"School districts levy more than 70% of local property taxes and faced","Local school taxes are about 60% of local property taxes (DRA 2025 rate book), and school districts faced")
r(A,'worked',"whose override provisions councils and boards of aldermen use in tight years.","whose override provisions councils and boards of aldermen can invoke; Manchester and Rochester budget records show overrides used or considered.")
r(A,'worked',"still get a default budget that rises for contracts and legal obligations.","still get a default budget adjusted for contracts and legal obligations.")
r(A,'workedSyn',"and school districts, which levy over 70% of local property taxes, had no restraint before 2026.",
  "and school districts, which levy about 60% of local property taxes (DRA 2025 rate book), had no restraint before 2026.")
r(A,'reforms',"2023: Superior Court ruled excess SWEPT retention unconstitutional (Rand); reversed by the N.H. Supreme Court in June 2025.",
  "2023: Superior Court ruled excess SWEPT retention unconstitutional (Rand); reversed by the N.H. Supreme Court in June 2025, which held negative local rates unconstitutional and vacated the injunction.")
r(A,'reforms',"held the school funding system facially unconstitutional","held the base adequacy aid statute (RSA 198:40-a, II(a)) facially unconstitutional")
r(A,'reforms',"Nov. 3, 2026: local school tax cap questions on every town and ward ballot under RSA 32:5-i. The only statewide measure certified is a constitutional amendment eliminating the register of probate; a proposed amendment",
  "Nov. 3, 2026: local school tax cap questions appeared on every town and ward ballot under RSA 32:5-i. A compilation from Nov. 5 returns, before recounts, found 94 district caps and 61 SAU caps at or above the 60% threshold; Concord's district cap failed with 52.51%. The only statewide measure was a constitutional amendment eliminating the register of probate, which drew about 65% yes and fell short of the two-thirds required; a proposed amendment")

# advocacy cards
tt(A,"first statewide chance",rep_post=("on SAU spending growth.\"","on SAU spending growth.\" (DRA's 2025 rate book puts local school taxes at about 60% of local property tax commitments; the 70% figure often cited is the share of school costs paid by property taxes.)"))
tt(A,"APPLUAD",rep_post=("by more than 20 points.","by more than 20 points. (Census FY2024 current spending per pupil places New York, Vermont, New Jersey and Connecticut above New Hampshire, so the state ranks no higher than fifth.)"))
tt(A,"How both sides lost",rep_post=("faults the ruling for leaving the Claremont interpretation intact.","faults the ruling for leaving the Claremont interpretation intact. (The Center's count includes aid categories beyond statutory base aid; the court's ruling concerns base aid.)"))
tt(A,"Per-pupil spending",rep_post=("administrator positions grew 78% while average teacher salaries rose 8% after inflation.","administrator positions grew 78% while average teacher salaries rose 8% after inflation. (The administrator count covers all public schools, charters and academies included, and includes instructional coordinators.)"))

# resources
res(A,old_t="429 Too Many Requests (new-hampshire-supreme-court-ruling-rand-v-nh-education-funding-61692049)",t="Concord Monitor: N.H. Supreme Court ruling in Rand v. State (June 10, 2025)")
res(A,old_t="22slsstab1.xlsx",t="Census Bureau: state and local government finances, FY2022")
addres(A,"Constitution & statutes","RSA 33:8: bond and note votes","https://gc.nh.gov/rsa/html/III/33/33-8.htm")
addres(A,"Constitution & statutes","RSA 33:8-a: bond hearings","https://www.gc.nh.gov/rsa/html/III/33/33-8-a.htm")
addres(A,"Constitution & statutes","RSA 32:5-b: local tax caps","https://gc.nh.gov/rsa/html/III/32/32-5-b.htm")
addres(A,"Constitution & statutes","RSA 32:5-c: adoption of tax caps","https://gc.nh.gov/rsa/html/III/32/32-5-c.htm")
addres(A,"Constitution & statutes","RSA 32:5-i: school district and SAU caps (HB 1300, 2026)","https://gc.nh.gov/rsa/html/III/32/32-5-i.htm")
addres(A,"Constitution & statutes","RSA 40:13: official ballot and default budgets","https://gc.nh.gov/rsa/html/III/40/40-13.htm")
addres(A,"State government","NH Department of Revenue Administration: property tax rates and related data","https://www.revenue.nh.gov/property-tax-rates-related-data")
addres(A,"State government","NH Department of Revenue Administration: exemptions and tax credits","https://www.revenue.nh.gov/sites/g/files/ehbemt736/files/inline-documents/sonh/exemptions-and-tax-credits-info-sheet.pdf")
addres(A,"Courts & legal codes","Rand v. State, N.H. Supreme Court opinion (June 10, 2025)","https://www.courthousenews.com/wp-content/uploads/2025/06/new-hampshire-property-tax-not-unconstitutional.pdf")
addres(A,"Courts & legal codes","ConVal v. State, N.H. Supreme Court opinion (July 1, 2025)","https://edlawcenter.org/wp-content/uploads/2025/07/ConVal-v.-State-Supreme-Court-Opinion-2025.pdf")
addres(A,"Ballot information","NH Secretary of State: 2026 general election results","https://www.sos.nh.gov/2026-general-election-results")
addres(A,"Local government","City of Concord: Nov. 3, 2026 ward returns","https://www.concordnh.gov/ArchiveCenter/ViewFile/Item/9722")
addres(A,"Ballot information","School district Question 2 results by district and SAU (Nov. 2026 compilation)","https://sdganh.org/wp-content/uploads/2026/11/HB1300-Tax-Cap-Question-2-by-School-District-and-SAU.pdf")
