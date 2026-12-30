# Layout lab notes
Baseline /state/fl/: see words above.
## FL-1 Follow one bill
- Idea: page = formula (assessed value − exemptions × rate); calculator: same house, three owners (2026 roll, DOR SOH caps).
- First-screen words: desk 175, phone 71. Control below fold.
- Serves: homeowners best; legislators get rule→step mapping but no verdict up top.
- Authoring: high (step text + state-specific calculator; no calculator possible for states without assessment cap).
- Carry forward: verdict + leak on first screen; ≤1 control; ~100 words; zero-authoring.
- New source: FDOR Save Our Homes Annual Increase (rev. Jan 2026) https://floridarevenue.com/property/Documents/SaveOurHomes.pdf
Baseline /state/fl/: desk 282 words, phone 99.
## FL-2 Questions
- Idea: verdict + one-line answer up top; six generic questions as vertical tabs; each answer = one-sentence headline, then details, then the law.
- Words: desk 217 (incl. nav/masthead), phone 58. Zero authoring: generic questions, fields only; renders for Hawaii (0 limits).
- Carry forward: verdict line works; leak headline from tntOut; tabs hide content (risk: find-in-page; all content in DOM).
(Counter fixed: excludes masthead, closed <details>, [hidden]; includes the 12-word lab dateline.) Baseline /state/fl/: desk 239, phone 99. FL-1: 175/71. FL-2 (revised): 131/85.
## FL-3 Two readers
- Idea: one switch, "Read as a homeowner / a lawmaker". Homeowner: median bill ($2,993, ACS) + what protects the bill + what still raises it + bill chart vs inflation. Lawmaker: per-person change FY2019–24, levers table with legal authority (f.*.a), what localities do, latest action, per-person chart.
- Words: desk 149, phone 84. Zero authoring; renders for Hawaii. labcheck 0 missing.
- Carry forward: the median bill is the homeowner's number; the authority column is what a legislator scans for.
## FL-4 Guess, then see
- Idea: one slider guess (after-inflation change FY2002–24), then five Next/Back steps that reveal one line at a time on the per-person chart: FY2002 level and inflation, the state, the U.S., FY2019 on (shaded), then why (leak + measured + S/L/A/R status). Verdict appears at the end.
- Words: desk 81, phone 64. Zero authoring; Hawaii renders. labcheck 0 missing.
- Teaches by prediction; serves the general reader best; legislators get the record but statutes only in the rules below.
## FL-5 The path of a tax increase
- Idea: system diagram: Home value → Exemptions → Tax rate → Total levy → Budget → Your bill; each rule is a gate (icon + status word, not colour alone). One control: three scenarios (value jumps / county wants more / school district asks), which outline the gates on that path and print a computed result line.
- Words: desk 127, phone 79. Zero authoring (result lines are generic rules over statuses); tested on HI (all open), AZ (Worked), IL (partials). labcheck 0 missing on all four.
- Data bug found: loopSum for IL and NJ is stored cut off with "…" (not used on live pages).
- Revision after advisor: two rows (your home; your local governments) meeting at the bill; Schools and Statewide gates placed; chip wording generic; school chip hidden where no districts levy (AK, HI, MD, NC); result lines composed from statuses and printed for all 50; revenue result appends the measured result; "No statewide rule" wording where the state has none.
- Cross-layout fix: the verdict tag (the FY2002-24 record) contradicted the lead (does the law hold?) in about 15 states (OH Worked + "Partly."; MA Failed + "Partly."). Layouts 2-5 now print the tag on its own line, "The record since FY2002".

## Part 1 summary (first-screen words, desk/phone; baseline /state/fl/ 239/99)
| # | Idea | Best reader | Words | Interaction | 50-state cost |
|---|---|---|---|---|---|
| 1 | Follow one bill: value − exemptions × rate, then a same-house calculator | Florida homeowner | 175/71 | Teaches (calculator) | High: calculator needs each state's cap/exemption rules hand-coded |
| 2 | A page of questions (tabs) | Either; scanners | 135/89 | Navigates | None |
| 3 | Read as homeowner / lawmaker | Both, by self-selection | 197/96 | Navigates (persona switch) | None |
| 4 | Guess, then see (5 steps on the per-person chart, constant dollars) | General reader | 82/65 | Teaches (prediction) | None |
| 5 | The path of a tax increase (gates, scenarios) | Lawmaker; curious owner | 120/79 | Teaches (scenario lights the rules) | Low: result logic is authored once over the 14 statuses; checked for 50 |

Recommendation: combine. Header = question + one-line answer + "The record since FY2002" tag (2-5). Optional opener = layout 4's guess (one row, skippable). Rules index = layout 5's two-row path. Depth = layout 2's question chapters with layout 3's authority column in the levers table. Layout 1's calculator stays a Florida-only extra.

# Home page lab (Part 2)
Assumptions: "zero inspiration from the first" read both ways: no mechanic from the five state layouts and no lead element from the current home (dek + search, map, four-limit cards, verdict lists, ballot table). Kept by decision: the torch alone with no headline (user's call), placed beside each layout's opening question; the map section at the foot of each layout, unchanged, because its heading and caption are the user's wording (scripts/protected.json).
## H-1 Does the kind of limit matter?
- Question + computed answer + one control (pick a limit) on the first screen. Strip plot: each state a dot by status of that limit, y = change in per-person tax after inflation FY2002-24, accent median per group, dashed U.S. line. Table of all 50 below.
- Finding it surfaces: levy limits in force median +21.4% vs +30.8% without; rate caps make no difference (+25.5% vs +24.5%).
- Words desk 96, phone 56.
- Revision after advisor: no display question (it echoed the headline the user removed and the state-layout header); the control and a computed dek-size sentence lead. Groups of five or fewer name their states instead of a median (spending: AZ, NJ, CO, CA). "In force today" plus a caveat that statuses are current, Georgia/Iowa/Maine timing, Maine FY2023 and six sample estimates. Extreme dot in each group labelled; 22px hit circles; phone text ~11px.
## H-2 The ledger
- All 50 ranked by dollars per resident above the inflation-only path (FY2024 per-person tax minus the base year's level grown with CPI). One control: since FY2002 / since FY2019. Sentence computed per period (45 of 50 and +$439 U.S.; since FY2019, 25 states and −$24 U.S.). Maine marked "to FY2023"; sample-estimate rows marked.
- Words desk 106, phone 69. No chart library: rows with bars on a shared zero.
## H-3 Fifty bills
- Different structure: a sticky left rail (torch, one sentence, sort control, key, source) beside a wall of 50 small charts. Measure switched to the median homeowner bill (ACS one-year, 2010-2024), each line the change since 2010 after inflation on one shared scale, dashed U.S. line in every tile, 2024 bill and change in text. Sort: A to Z (find your state), fastest rise, largest bill; sorting moves the DOM so tab order follows.
- Words desk 161 (rail + first tiles), phone 98.

## Deferred to the code review (Part 4): outcome
- State lab 4: focus moves to Back at the last step and back to the guess slider when Back leaves step 1 (tested). Verdict shows without scripts. The hover readout stays off through step 2 so it cannot show the U.S. value early. "Grew slower than" no longer describes states that fell; they read "fell after inflation while the country rose". A restored slider shows its own value.
- State lab 5: off-path gates stay links; their dashed border now uses the muted ink (6.6:1 on paper, was 1.51:1); text 6.6:1. The restored scenario is honoured after Back or reload.
- axe (all details open) on all 18 lab routes, 50 states and the deep pages at 1280 and 390: no violations, no overflow.
- Announcements: home 1 limit text, home 2 period text, home 3 order and the fl-1 result sentence are polite live regions (fl-1 no longer re-reads all nine figures on every slider step).
- Without scripts: home 1 shows all four charts, each captioned with its limit; home 2 shows both periods under their own headings; state 4 lists every step. Scripted pages resync on pageshow, since the browser restores form controls after scripts run.
- Palette validator on the chart colours (accent #c21725, U.S. ink-2 #26394f dashed, inflation muted #4c5969 dotted, surface #fffdfa): contrast passes for all three; it flags the two greys as low-chroma and 12.1 apart (normal vision). They are context lines, told apart by dash pattern and end labels, so the live colours stay as they are.
- Home 3 line breaks at 2020; sampling-error clause added. The shared LineChart now breaks at any missing year too (FY2003 on every per-person chart, 2020 on the layout 3 bill chart), live and lab.
- Home 1 shows each limit's definition under the chips.
- Florida calculator (layout 1): a sale now resets the assessment to market value the following January (Fla. Stat. 193.155(3)), so the cap starts a year later than before; the comparison neighbour bought in 2025.
- Questions and TwoReaders: per-person labels follow the series end year (Maine FY2023) and show the state's chart note. Short verdict leads ("Only in part.") take the summary's first sentence.
- Each lab home drops search, four-limit cards, verdict lists and ballot table: listed in the write-up (they stay on the live home unless chosen otherwise).
## H-4 Who sends the bill
- Almanac structure: a short explanation (a bill is several taxes; 90,835 local governments in the 2022 Census; a limit works only if it reaches each levying one) above a sortable table of all 50 (all local governments, counties, cities and towns, school districts, special districts, median bill 2024). Sort buttons in headers set aria-sort and announce the order.
- Words desk 177, phone 105 (lede plus table head).
- H-4 revisions: "in the 50 states"; school clause from the four states' schools rule text; counts-track-size note (no population field in the data); bill column dropped (no stated link to counts); visible heading hidden like the others; sticky first column on phone.
## H-5 Then and now
- A bill is rate times value. 3 x 2 grid of state names (effective rate fell 5%+ / held / rose 5%+, by median bill up or down after inflation, 2010-2024), each with rate 2010 to 2024 and bill change. Key cell: rate fell, bill rose (14 states). Effective rate = Tax Foundation series (tf.ser; its 2024 value is the rate the live state page shows). No control: the grid is the lead.
- Words desk 224 (lede + first cell), phone 106.

## Part 2 summary (first-screen words desk/phone; live home for comparison is the torch + dek + search)
| # | Idea | Measure | Lead element | Control | Words |
|---|---|---|---|---|---|
| H-1 | Does the kind of limit matter | Per-person tax, after inflation, FY2002-24 | Computed sentence + dot chart by limit status | Pick a limit | 96/56 |
| H-2 | The ledger | Dollars per resident above the inflation path | Ranked rows of 50 | Since FY2002 / FY2019 | 106/69 |
| H-3 | Fifty bills | Median homeowner bill, 2010-2024 | Wall of 50 small charts, sticky rail | Sort A-Z / rise / bill | 161/98 |
| H-4 | Who sends the bill | Local governments, 2022 Census | Almanac table | Sortable columns | 177/105 |
| H-5 | Then and now | Effective rate vs bill, 2010-2024 | 3x2 grid of state names | None | 224/106 |
Every layout keeps the torch with no headline and ends with the live map (protected strings present in all five). None carries the live home's search, four-limit cards, verdict lists or ballot table; those stay on the live home unless a layout replaces it.
