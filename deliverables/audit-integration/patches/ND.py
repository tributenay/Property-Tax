"""ND. Applied: Nov. 3, 2026 results in past tense (Constitutional Measure 1, the 60% rule for constitutional amendments,
failed 101,798 to 132,169, so initiated amendments still pass by simple majority; Measure 2 on school meals failed
116,263 to 119,152; certification Nov. 18, 2026 confirmed on the Secretary of State's page, vote counts taken from the
audit and UNVERIFIED because the results portal did not render for curl); November field no longer calls Nov. 3, 2026
the next statewide general election; current charges 17.6% (27% U.S.) replaces 'charges are 42.5%'; Bismarck's $80
million described as the planned police station's estimated cost; Tax Foundation 2024 card notes the Tax Department's
later $1.575 billion estimate; AFP card notes that enacted HB 1176 uses a 3% formula without an inflation hearing
trigger; resources retitled (Century Code chapters, constitution, Census, Lincoln Institute, Bismarck testimony,
measure guide); certification notice and results portal added.
Not applied: national comparison; 'Partly' verdict; chart residuals (2013 per-capita, effective-rate vintage);
'How localities get around it' heading (site-wide label; text describes revenue sources without imputing motive)."""
from lib import *
A='ND'
fr(A,'november',"at a statewide general election (the next is Nov. 3, 2026), except in townships","at a statewide general election (held in November of even-numbered years), except in townships")
r(A,'reforms',"No North Dakota property tax measure is on the Nov. 3, 2026 ballot. Constitutional Measure 1 (HCR 3003) would require 60% voter approval for constitutional amendments, which would raise the bar for initiated measures like the 2024 property tax amendment; Measure 2 would have the state fund school meals.",
 "No North Dakota property tax measure was on the Nov. 3, 2026 ballot. Constitutional Measure 1 (HCR 3003), which would have required 60% voter approval for constitutional amendments, failed 101,798 to 132,169 (56.5% no), so initiated amendments such as the 2024 property tax measure still pass by simple majority. Measure 2, which would have had the state fund school meals, failed 116,263 to 119,152. The State Canvassing Board certified the results on Nov. 18, 2026.")
r(A,'loop',"and charges are 42.5% of local own-source revenue.","and current charges are 17.6% of local own-source revenue (27% nationally).")
r(A,'loop',"is paying for an $80 million police station with part of the half-cent sales tax","is paying for a planned police station, estimated at $80 million, with part of the half-cent sales tax")
r(A,'worked',"Bismarck is funding an $80 million police station partly from a voter-approved sales tax.","Bismarck is funding a planned police station, estimated at $80 million, partly from a voter-approved sales tax.")
tt(A,"Considers Eliminating",rep_post=('to be replaced with more harmful taxes.','to be replaced with more harmful taxes. (The Tax Department later estimated $1.575 billion a year; both figures are projections.)'))
tt(A,"Pathway to Prosperity",rep_post=('above the rate of inflation.','above the rate of inflation. (HB 1176 as enacted limits levy growth to 3% under a formula, with overrides at a statewide general election, and has no inflation-based hearing trigger.)'))
for old,new in [("North Dakota Century Code t57c15","N.D.C.C. chapter 57-15: tax levies and limitations"),
                ("North Dakota Century Code t57c02","N.D.C.C. chapter 57-02: general property assessment"),
                ("North Dakota Century Code t15.1c27","N.D.C.C. chapter 15.1-27: school finance"),
                ("North Dakota Century Code t40c05.1","N.D.C.C. chapter 40-05.1: home rule in cities"),
                ("constit a10.pdf","N.D. Const. art. X: finance and public debt"),
                ("HB 1176 - Overview | North Dakota Legislative Branch","HB 1176 (2025), bill overview"),
                ("Enrolled House Bill No. 1176 - Sixty-ninth Legislative Assembly of North Dakota","HB 1176 (2025), enrolled"),
                ("HB 1158 - Overview | North Dakota Legislative Branch","HB 1158 (2023), bill overview"),
                ("Tax Reform and Relief Advisory Committee - Interim Meeting Minutes - 06-23-2026","Tax Reform and Relief Advisory Committee: minutes, June 23, 2026"),
                ("Author: Mathiak, Adam","Legislative Council memorandum 25.9276.02000 (levy limit)"),
                ("Property Tax Statistical Report 2025","Tax Commissioner: Property Tax Statistical Report 2025"),
                ("North Dakota Ballot Measure Information","Secretary of State: 2026 general election measure guide"),
                ("News | Secretary of State","Secretary of State: news"),
                ("truth in taxation 2024.xlsx","Lincoln Institute: truth in taxation laws by state (2024)"),
                ("22slsstab1.xlsx","Census Bureau: state and local government finances, FY2022"),
                ("PowerPoint Presentation (preliminary budget presentation.pdf)","City of Fargo: 2026 preliminary budget presentation"),
                ("Author: Morrissette, Joe R.","City of Bismarck: HB 1176 submission to OMB (Aug. 2025)")]:
    res(A,old_t=old,t=new)
res(A,url="https://northdakotamonitor.com/?p=17847",t="North Dakota Monitor (legislative and local reaction)")
res(A,url="https://northdakotamonitor.com/?p=7039",t="North Dakota Monitor (Measure 4)")
addres(A,"State government","Secretary of State: State Canvassing Board certifies 2026 general election results (Nov. 18, 2026)","https://www.sos.nd.gov/news/state-canvassing-board-certifies-2026-general-election-results")
addres(A,"State government","Secretary of State: election results","https://www.sos.nd.gov/elections/election-results")
