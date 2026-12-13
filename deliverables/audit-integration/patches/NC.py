"""NC. Applied: levy amendment result updated from the Nov. 4 unofficial count to the State Board of Elections
certified canvass of Nov. 24, 2026 (2,503,666 for, 1,640,183 against, 60.4%; verified in the canvass PDF) in the
levy field, tooltip and authority line, reforms, notes, tax-mix paragraph, ballot entry and the JLF poll card; income
tax amendment result likewise (2,571,379 to 1,580,816, 61.9%; same PDF); no implementing levy-limit law as of
Nov. 30, 2026; HB 1042 moved from "pending" to not enacted (bill page checked: no action after referral to Senate
Rules May 22, 2026); school current-expense impasse formula now names the per-pupil base, the Employment Cost Index
for school workers and current enrollment (G.S. 115C-431(b1)-(b2), checked); Wake's $62 million labeled a budget
estimate and Wake/Mecklenburg fiscal years written as FY2025-26 style; current charges 42.1% (27% U.S.); JLF $2.6
billion card notes the figure is a gap from the author's benchmark; resources retitled, the dead S474 summary (404,
checked) dropped since S.L. 2026-47 is already listed, and the certified canvass and the Board's certification
release added (both loaded).
Not applied: national comparison; 'Partly' verdict; status changes (audit confirms all); chart residuals and the
0.6630% effective-rate figure; present-use 'classification' wording; November-election and Guilford caveats (site
text already says this); other advocacy cards (already attributed); 'completed session' wording for HB 1042
(adjournment not verified)."""
from lib import *
A='NC'
CERT="certified by the State Board of Elections on Nov. 24, 2026"
fr(A,'levy',"Approved Nov. 3, 2026 (unofficial: 59.5% yes with 69% of precincts reporting, State Board of Elections): S.L. 2026-5 (HB 1089) adds to the Constitution:",
   "Approved Nov. 3, 2026 by 2,503,666 to 1,640,183 (60.4% yes) and "+CERT+": S.L. 2026-5 (HB 1089) adds to the Constitution:")
fr(A,'levy',"the limit and its exceptions would come in later legislation. The Fiscal Research Division found no fiscal impact for that reason.",
   "the limit and its exceptions are left to later legislation. The Fiscal Research Division found no fiscal impact for that reason. No implementing law had been enacted as of Nov. 30, 2026.")
fr(A,'levy',"An amendment approved on Nov. 3, 2026 (59.5% yes, unofficial) requires a future levy limit by law, with no formula set.",
   "An amendment approved on Nov. 3, 2026 (60.4% yes, certified Nov. 24) requires a future levy limit by law, with no formula set.")
auth(A,'levy',"as proposed by S.L. 2026-5 (HB 1089, ratified May 21, 2026).",
     "as amended by S.L. 2026-5 (HB 1089, ratified May 21, 2026; approved Nov. 3 and certified Nov. 24, 2026).")
fr(A,'schools',"If mediation fails on current expense, the appropriation is set by a per-pupil formula based on the prior year's amount.",
   "If mediation fails on current expense, the appropriation is set by formula: the prior year's appropriation per pupil, increased by the change in the Employment Cost Index for school workers (by 3% more after two formula years in a row), times the current year's enrollment.")
r(A,'notes',"and sent voters a Nov. 3 amendment requiring a future statutory levy limit.",
  "and voters approved a Nov. 3 amendment requiring a future statutory levy limit.")
r(A,'loop',"Mecklenburg County (2023 revaluation) set 47.31 cents per $100 for FY2024","Mecklenburg County (2023 revaluation) set 47.31 cents per $100 for FY2023-24")
r(A,'loop',"raised it to 51.71 cents for FY2026, then added 2 cents for FY2027, to 53.71 cents, to raise $62 million.",
  "raised it to 51.71 cents for FY2025-26, then added 2 cents for FY2026-27, to 53.71 cents, which the adopted budget estimated would raise $62 million.")
r(A,'loop',"and charges and fees are 48.5% of local own-source revenue. The Nov. 3, 2026 amendment would require a levy limit and leaves its size to a future law.",
  "and current charges are 42.1% of local own-source revenue (27% nationally). The amendment approved Nov. 3, 2026 requires a levy limit and leaves its size to a future law.")
r(A,'reforms',"and takes effect on certification. Unofficial returns on Nov. 4 showed 59.5% yes with 69% of precincts reporting.",
  "and took effect on certification. Voters approved it 2,503,666 to 1,640,183 (60.4% yes), and the State Board of Elections certified the result on Nov. 24, 2026. No implementing law had been enacted as of Nov. 30, 2026.")
r(A,'reforms',"a separate amendment on the same ballot lowers the constitutional income tax rate cap from 7% to 3.5%; it drew 61% yes in unofficial returns on Nov. 4.",
  "a separate amendment on the same ballot lowered the constitutional income tax rate cap from 7% to 3.5%; it passed 2,571,379 to 1,580,816 (61.9% yes, certified Nov. 24).")
r(A,'reforms',"Pending in the Senate: HB 1042 (passed the House 119-0; referred to Senate Rules May 22, 2026) would narrow",
  "Not enacted: HB 1042 (passed the House 119-0; referred to Senate Rules May 22, 2026, with no further action) would have narrowed")
ballot(A,'Amendment requiring',rep_what=("the limit would come in later legislation.","the limit is left to later legislation."),
       note="S.L. 2026-5 (HB 1089). Approved 2,503,666 to 1,640,183 (60.4% yes); certified by the State Board of Elections Nov. 24, 2026.")
tt(A,"Is a tax revolt brewing",rep_post=("56% unsatisfied with how local governments prioritize spending of property tax dollars.",
   "56% unsatisfied with how local governments prioritize spending of property tax dollars. (In the certified Nov. 3 result, voters approved the amendment with 60.4% yes.)"))
tt(A,"How much is too much",rep_post=("while Cumberland stayed $28.4 million under it.",
   "while Cumberland stayed $28.4 million under it. (The $2.6 billion is the gap between collections and the author's inflation-plus-population benchmark; the approved amendment sets no formula.)"))
res(A,old_t="NC Constitution - Article 5",t="N.C. Const. art. V")
res(A,url="https://ncleg.gov/Sessions/2025/FiscalNotes/House/PDF/HFN1089v1.pdf",t="Fiscal Research Division: HB 1089 fiscal note")
res(A,url="https://www.ncleg.gov/Sessions/2025/FiscalNotes/Senate/PDF/SFN889v1.pdf",t="Fiscal Research Division: SB 889 fiscal note")
res(A,old_t="S474-SMBA-141(sl)-v-8",drop=True)
res(A,old_t="Elegant Letter",t="NCDOR: 2026 homestead income eligibility limits (memo posted by Yadkin County)")
res(A,old_t="NORTH CAROLINA COUNTY PROPERTY TAX RATES FOR THE LAST FIVE YEARS",t="NCDOR: county property tax rates for the last five years (2025-26)")
res(A,old_t="2025-2026taxratesxlsx open",t="NCDOR: 2025-26 county, municipal and special district tax rates (workbook)")
res(A,old_t="Highlights North Carolina",t="NC DPI: Highlights of the North Carolina Public School Budget (2026)")
res(A,old_t="truth in taxation 2024.xlsx",t="Lincoln Institute: truth in taxation laws by state (2024)")
res(A,old_t="22slsstab1.xlsx",t="Census Bureau: state and local government finances, FY2022")
res(A,old_t="Voters Favor Property Tax Limits in NC",t="John Locke Foundation: Is a tax revolt brewing? (Oct. 2, 2026)")
res(A,old_t="FAQ---Understanding-Durham-Countys-Tax-Reappraisal-Process.6.20.26-final.pdf",t="Durham County: Understanding the tax reappraisal process (FAQ, June 20, 2026)")
addres(A,"State government","NC State Board of Elections: certified 2026 statewide canvass (Nov. 24, 2026)",
       "https://s3.amazonaws.com/dl.ncsbe.gov/State_Board_Meeting_Docs/2026-11-24/Canvass/State_Composite_Abstract_Report-Contest-redacted_NCH62_DA21_w.pdf")
addres(A,"State government","NC State Board of Elections: State Board unanimously certifies midterm elections (Nov. 24, 2026)",
       "https://www.ncsbe.gov/news/press-releases/2026/11/24/state-board-unanimously-certifies-midterm-elections")
