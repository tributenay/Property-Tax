# Proposals not applied: audit's case vs. reason kept

## Recurring (all states)
**Chart residuals (FY2013 per-capita and similar cells).**
- Audit's case: independent replication of the Census series differs from a few displayed chart values (typically under 1%; IN FY2013 $928.59 vs $971.20 is larger), so those cells should show the corrected value.
- Why kept: the chart series come from one Census vintage processed the same way for all 50 states. Patching single cells from the audit's replication would mix vintages within a series. The right fix is a site-wide rebuild of the series from one vintage, which is a methods task outside this audit pass. IN's 4.6% gap is flagged for that rebuild.

**U.S. comparison series (+25.9% FY2002-24; -1.1% FY2019-24).**
- Audit's case (MD, MA): an independent national series gives +25.99% and -0.52%.
- Why kept for now: the U.S. figure appears in all 50 profiles, so changing it in one state would make the profiles disagree. The -1.1 vs -0.52 gap is large enough to be a real discrepancy in the site's U.S. CPI adjustment. **Open item:** recompute the U.S. series once and apply it everywhere.

**Verdict labels (Worked / Partly / Failed).**
- Audit's case: the labels follow the site's scoring rule and cannot show causation.
- Why kept: the audit confirms each label reproduces the rule. The site's methods text already presents the labels as descriptive. Wording that implied causation was fixed state by state where it appeared.

## AL
- **Property Tax Relief Fund note.** Audit: the fund should count toward "subsidies." Kept No: the fund is state money, and the audit does not show how it buys down local levies.
- **Verdict causation note.** Audit: add a caveat. Kept: the AL text already treats the limits descriptively.

## AK
- No status changes were proposed.

## AZ
- **Prop 106 two-election note.** Audit: explain it. Skipped: the site does not cite Prop 106.
- **eff2024 0.4291 provenance.** Audit: document the source. Skipped: this is a methods-level detail, and the value does not appear in AZ text.
- **2025 pamphlet veto bill number.** Skipped: the audit names no bill number.

## AR
- **Policy Foundation card date** (June 10 vs. June 19 signing). Audit: the date conflicts with the signing. Kept: I could not reconcile the two dates without reading the page.
- **Encyclopedia of Arkansas and Extension sources.** Audit: secondary sources. Kept: they are accurate background, and primary statutes are listed beside them.

## CA
- **Statewide status No → Partial/Yes.** Audit: the Private Railroad Car Tax is a state property tax. Kept No: it is a tiny in-lieu tax on one asset class. The site codes general state levies, and the tax is now mentioned in the text.
- **Community-college districts.** Audit: note them. Skipped: the site does not add them to the Census total, so the note would describe something the numbers don't use.

## CO
- **CSI/Independence card wording.** Audit: qualify the claims. Kept: the cards already present them as the groups' findings.

## CT
- **OFA fund-balance sentence.** Audit: date-sensitive. Kept: it is already attributed to OFA and dated May 1.

## DE
- **CRI GDP growth card** (0.34% vs BEA 0.53%). Audit: the figure is wrong. Kept as the group's claim. Advocacy cards quote what the group said; where a figure is wrong, the site's practice is a parenthetical correction. *Open question for you: add the parenthetical "(BEA: 0.53%)"?*
- **Tyler 55% card.** Kept: it is attributed testimony.

## FL
- **TaxWatch $20bn/$10bn.** Audit: these are estimates. Kept as the group's attributed estimates.

## GA
- **GPPF $6.5bn reserve.** Kept as the group's figure; the audited $5.2bn now appears alongside it.

## HI
- **Status recodes for assessment and use restrictions** (local 3% caps in Hawaii County and Kauai). Audit's case: counties cap assessments. Kept No: the site codes state law, and county measures are described in the text.

## IA
- **CSI/ITR projections.** Kept as the groups' attributed projections.

## ID
- **MSPC replacement-rate scenarios.** Kept as the group's static model, attributed.

## IL
- **Status codes.** Audit discussed them but showed no direct counterexample, so I left them unchanged.

## IN
- **Index rank.** Audit: the rank is edition-specific. Kept both ranks, each labelled with its edition year.

## KS
- **KPI/AFP figures.** Kept as attributed claims.

## KY
- **Bluegrass Institute examples.** Kept as the group's claims.

## LA
- Only chart residuals (see Recurring).

## ME
- **Haggan's four 2024 city increases** (Portland 6%, Lewiston and Gorham 9%, Westbrook 13%). Audit's case: no common certified base; budget projections, final rates and typical bills differ. Kept: the site attributes them to his radio address, which the audit confirms he said. Removing them would drop the only post-repeal local data the site has. *Alternative: add "(figures not on a common basis)".*

## MD
- **National comparison** (see Recurring).

## MA
- **"Failed" verdict.** Audit: it follows the scoring rule but measures no household savings. Kept: the rule is applied the same way in every state.
- **National comparison** (see Recurring).

## MI
- **Rank labels.** Audit: the 27th (per resident) and 19th (share of income) ranks mix years. On a 49-state, same-year FY2024 basis they become 26/18, because Maine lacks FY2024. Kept: the site computes ranks the same way in every state, using Maine's FY2023 record. Relabeling ranks is part of the site-wide rebuild (see Recurring).
- **Mackinac claims** ("routinely turned to bonding"; special assessment districts "designed to avoid Headlee"). Audit: these need issuance-level or district-level evidence. Kept as direct, attributed quotations in the "how localities get around it" text. *Alternative: add "(the center's characterization; no statewide issuance data cited)".*
- **National comparison** (see Recurring).

## MN
- **Rollback "No" and truth-in-taxation "Partial."** Audit: the hearing does not equal a vote to exceed a rollback rate, and both ratings follow the rubric. Kept; the audit agrees with the codes.
- **Mar. 27, 2025 American Experiment card** ("share up 6% since 2020"). Audit: unclear whether this means 6 percent or 6 percentage points. Kept verbatim: that is the group's own wording, and the source series to decide between the two isn't available.
- **National comparison** (see Recurring).

## MS
- **Rollback and TnT statuses after finding §27-39-203(7).** Audit's case: the site denied a revenue-neutral calculation that the statute requires in reappraisal years. Applied in the text; both statuses stay Partial. The rate only has to be published in qualifying reappraisal years, adopting it is never required, and the audit itself calls Partial "defensible."
- **"Failed" verdict and national comparison** (see Recurring).

## MO
- **"Failed" verdict and national comparison** (see Recurring).
- **Prop C counts as a partial subsidy.** Audit agrees ("reasonably counts a buy-down only where the rollback operates"), so no change.
- **HJR 78 URL.** The listed House press release returned 403, so I replaced it with the House bill page, *which I built from the standard URL pattern and have not loaded*. Flagged for the link check before deploy.

## MT
- **Frontier's $127 million (5%) increase.** Audit: the share is 4.9% or 5.4% depending on whether special assessments are counted, and the article predates fall bills. Kept as the group's figure, with a note dating it before fall 2026 bills. Replacing it would mean choosing a denominator the group didn't use.
- **"Failed" verdict and national comparison** (see Recurring).

## NE
- **Platte Institute's "taxes grow faster than incomes" (Jan. 2026 report).** Audit: the claim needs a stated period and denominator. Kept as the group's attributed claim on its card; the site's own data (gross levies +48% 2015-2025, per-person real growth) let readers test it. Supplying a period the group did not state would put words in its mouth.
- **Douglas County postcard example (15.2% on one home).** Audit: one proposed notice cannot stand for a typical final bill. The card already says "one Omaha home's bill was set to rise," which states both limits, so no change.
- **Fire-district rate detail.** Audit: the 10.5-cent fire rate has county-rate and denied-allocation tests. The site's "in some counties" is accurate at summary level; listing the tests would add statute detail without changing any status.
- **"Failed" verdict and national comparison** (see Recurring).

## NV
- **"Partly" verdict and national comparison** (see Recurring). Audit agrees the verdict follows the site's rule.
- **Las Vegas police levy (SB 451).** Audit confirms the text, so no change.
- **TnT "Partial" coding.** Audit calls it reasonable, so no change.
- **Audit's caution on causal claims (abatement savings).** The site makes no causal savings claim, so nothing to fix.

## NH
- **Verdict and national comparison** (see Recurring).
- **Chart residuals** (FY2013 $2,648.90 vs $2,954.37 per resident and 5.239% vs 5.843% of income; eight rounding-boundary cells). Audit: correct the cells. Kept: see Recurring; FY2013 NH is a material gap to flag for the site-wide rebuild.
- **NHFPI SWEPT double counting.** Audit: Census FY2022 counts locally retained SWEPT in both state and local property taxes, so NH's first-place ranks should be labeled by source and vintage. Kept: the audit itself reproduces the site's Census basis and offers no adjusted series; relabeling one state's ranks would make it inconsistent with the other 49. Open item for the methods note.
- **"most towns and school districts have none today" (levy).** Audit: no statewide adoption census supports "most". Kept: the claim is plausible and the audit gives no counterexample, but the site cites no count. Owner may want to check DRA's tax-cap list (revenue.nh.gov/about-dra/municipal-and-property-division/tax-caps) or soften the wording.
- **Subsidies status (No).** Audit: the categorical denial is too broad given forest-land and flood-control payments in lieu of taxes. Applied in part: text now notes these narrow payments; status kept No because they compensate for specific exempt land and do not buy down general local rates (no direct statutory counterexample to the field's definition).
- **HB 1300 growth definition and dates** (improvements, redevelopment, conversion to taxable status; first budgets FY2028-29; law expires Jan. 1, 2032). Audit: describe in full. Kept "inflation and new construction": a fair summary at tooltip length; the statute is now linked.
- **Bartlett Massachusetts card** ($24,613 is a hypothetical bill at a fixed historical rate; "even high caps work" is the author's inference). Kept: the card already says "at pre-cap rates" and attributes the quote.
- **Bartlett Volinsky card** (Delaware 1%/19.8% endpoints not pinned to historical schedules). Kept: attributed claim; audit does not show it wrong.
- **AFP card** ("rein in" is a prediction). Kept: quoted and attributed.
- **Bartlett SB 383 card** (Chapter 353 later added a per-pupil option). Kept: the card describes the bill as endorsed in May 2024; later changes are covered in the fields.
- **Silent SPN groups** (absence of an indexed result does not prove no publication). Kept: the notes already say "no report ... was found".

## NJ
- **Verdict and national comparison** (see Recurring). The "Failed" label is kept by owner decision; the audit calls it internally defensible.
- **Chart residuals** (see Recurring). Audit: 9 of 112 chart values differ, e.g. FY2013 per-resident $3,009.5 vs $3,012.56 and income share 5.454% vs 5.460%. Kept: these are rounding or vintage differences and the site does not patch single cells.
- **Six municipal excluded-cost percentages** (Hoboken 45.7%, Edison 39.0%, Jersey City 37.1%, Paterson 35.8%, Newark 34.7%, Trenton 33.6%). Applied in part. Audit's case: a plain reading of DCA's user-friendly budget fields does not reproduce them (Hoboken comes to about 37%, and Edison's health field is incomplete), and the site gives no field map, so the values should be marked unverified. Why kept: the audit's own rebuild uses one reading of a workbook with several competing totals, so it shows the method is not documented. It does not show the figures are wrong. The text now calls them cost categories and says only growth above 2% in pension and health costs is excluded. *Open question for you: publish the field map (which budget lines make up each share), or drop the six figures?*
- **"$250 deduction" vs. "credit".** Audit's case: the $250 senior/disabled and veteran amounts work as credits against tax. Why kept: the statutes the site cites (N.J.S.A. 54:4-8.10 et seq. and 54:4-8.40 et seq.) call them deductions from the tax bill, and the site uses that statutory term (I did not reload the statute text in this pass). The effect the audit describes, a $250 cut in tax, is what the text already says.
- **School vote counts (538 districts in 2011, 25 in 2014).** Audit's case: plausible, but they should be labeled by year and district universe. Why kept: the text already gives each count's year and describes them as districts holding April budget votes.
- **"No voter approves a within-cap school budget."** Audit's case: the profile should not imply that no New Jersey voter decides any school tax question. Why kept: the sentence is limited to budgets within the cap, and the same paragraph says spending above that amount goes to voters as a separate question.
- **P.L.2024, c.8 (county debt service).** Audit's case: this later amendment changed how county debt service is treated. Why not added: the audit does not say what the change was, and I did not check the chapter law. It can be added once someone reads it.
- **Advocacy cards: GSI 2022 ($67bn and $31.4bn figures mix fiscal years), GSI 2023 (causal claim about the arbitration cap expiring), CSI ("no net savings" is a fiscal-incidence convention), Jersey 1st (rebates vs. rising bills).** Audit's case: these are the groups' syntheses or judgments and should be qualified. Why kept: each card already attributes the claim to the group, and the audit finds no factual error that needs a parenthetical. The NJPI card did get one, because its "one-year suspension of the 2% cap" overstates what A4161 did.
- **1977 cap one-year Local Finance Board exclusions (garbage, liability and workers' compensation insurance).** Audit's case: LFN 2025-14 lists these temporary exceptions. Why not added: they were one-year 2025 exclusions that LFN 2025-14 folds into the 2026 cap base, and the field already says the list of exclusions is long.

## NM
- **Verdict and national comparison** (see Recurring). Audit agrees "Failed" follows the site's growth rule and asks that low absolute burden be stated alongside it; the notes already say New Mexico's taxes are among the lowest in the nation.
- **Chart residuals** (see Recurring). Audit: FY2013 per-capita $668.9 vs $667.42, income share 1.915% vs 1.9108%, and eff2024 0.6345 vs 0.6266. Kept pending the site-wide rebuild.
- **Valuation-freeze income threshold ($42,900 in 2025).** Audit: state the indexed figure. Kept: the site already says the limit is inflation-indexed, and the audit gives no source for the number; a dated dollar figure would go stale each year.
- **Yield-control formula.** Audit: restate it as prior effort times the growth-control factor over current net taxable value, computed separately for residential and nonresidential property. Kept the plain-language summary, which the audit calls useful; the site already says rates are computed separately by class, and now adds that the computed rate cannot exceed the imposed rate.
- **Rollback: voter-approved rates.** Audit: yield control does not roll back debt-service or special voter-approved rates. Kept: the levy field already excludes debt service, and the HB 47 fiscal report shows some voter-approved levies are yield-controlled and others are not, so a blanket statement would be wrong.
- **APS card: enrollment endpoints and "$35,000 per pupil."** Audit: the endpoints depend on charter and membership-date choices, and the per-pupil figure "appears to" use a broad spending total. Kept as the group's attributed claim; the audit does not establish a different figure. The card now notes APS's existing-rate statement.
- **Downtown "as much as 100%" card and 2022 "almost never voted down" card.** Audit: the first needs parcel-level evidence and the second is rhetoric without a defined election series. Kept: both are quoted and attributed, and the first already says "in some cases."
- **GRT vs. sales tax.** Audit: "sales" is Census shorthand for the broader gross receipts tax. Kept: the site text already says "gross receipts taxes"; only the cross-state mix chart uses the Census "sales" label.
- **Amendment 2 vote count (426,932 to 231,712).** Applied the outcome (passed) but not the count: the SOS release confirms certification on Nov. 24 but lists no per-question totals, so the count is unverified.

## NY
- **Verdict and national comparison** (see Recurring). Audit also asks the "Failed" explanation to give equal weight to the post-2019 decline and to pre-cap versus post-cap periods. Kept: verdict and U.S. figures are open site-wide items; the worked text already reports the FY2019-24 decline (-8.4%).
- **Chart residuals.** Audit: seven of 112 chart checks are rounding or vintage flags, and its statewide owner effective rate is 1.2959% against the record's 1.4544 (the displayed 1.3 matches). Kept: numeric residuals are not patched one cell at a time (see Recurring).
- **STAR counted against the state.** Audit: STAR lowers recipients' net bills and shifts financing to state revenue; whether that counts against the score is the site's normative rule, not an empirical error. Kept: the site's incidence rule is unchanged; only the dollar figure was corrected.
- **County route above 1.5% (applied in part).** Audit: OSC describes a two-thirds county legislative resolution or a majority vote with mandatory referendum. Applied: the text now says the county legislature adopts the higher limit by the method state law sets (Const. art. VIII §10, verified). Kept out: the specific two-thirds/referendum route, which I could not confirm in a statute.
- **"A Tale of Two Levies" (Empire Center, 2023).** Audit: the claim that state aid "rarely translated" into lower taxes is an incidence inference that needs a counterfactual. Kept: the claim is quoted and attributed to the group, and the card adds no site judgment.
- **Evening Sun redistricting opinion (resource 12).** Audit: unrelated to property-tax limits. Kept: it is the source for the reforms line on the redistricting amendment's first passage.
- **PILOT adjustments and school capital net of aid.** Audit: the formula also adjusts for PILOTs and the school capital exclusion is net of state aid. Kept: the levy text summarizes the main terms; these details do not change the field's meaning.

## NC
- **Verdict and national comparison** (see Recurring).
- **Chart residuals.** Audit: 106 of 112 chart checks reproduce; six are rounding or source-vintage flags, and it gives the aggregate owner effective rate as 0.6630% (the record's eff2024 is 0.6138). Kept: numeric chart cells are left for the site-wide rebuild from one vintage.
- **Present-use value wording.** Audit: say explicitly that present-use valuation is a classification and not a general assessment cap. Kept: the text already describes it as a separate program for farm and forest land with deferred taxes, and the field is coded Partial on reappraisal rules, so the reader is not told it caps assessments.
- **November election field.** Audit: the field should not imply a general "November-only" protection. Kept: the text lists the allowed dates (any general election, an even-year primary, other countywide elections, city elections) and says most rate increases need no referendum.
- **Guilford revenue attribution.** Audit: do not attribute all revenue growth to existing property without separating new construction, personal property and collections. Kept: the site reports only the rate change (73.05 to 78.95 cents, up 8%) and makes no revenue-growth claim for Guilford.
- **Census 174 dependent school systems.** Audit: this count should not be added to the 965 governments. Kept: the site gives it as a parenthetical and does not add it to the total.
- **Advocacy cards (JLF model legislation, Tax Foundation, JLF Feb. 4 and Jan. 15).** Audit: the design principles, rankings and scenarios are advocacy or hypotheticals. Kept: each card already attributes them to the group. Parentheticals were added only to the poll card (certified result) and the $2.6 billion card (benchmark gap).
- **HB 1042 "completed session".** Audit: say it was not enacted in the completed 2025-26 session. Applied in part: moved to "Not enacted" with "no further action" after Senate Rules referral (bill page checked). The phrase "completed session" was left out because I did not verify that the General Assembly adjourned sine die.

## ND
- **Verdict and national comparison** (see Recurring).
- **Chart residuals.** Audit: seven of 112 chart checks are rounding or source-vintage flags, including FY2013 per person (site 1,137.7 vs. reconstructed 1,136.29), and the ACS 2024 aggregate effective rate is 0.9223% while the record holds 0.9583. Kept: chart series come from one vintage for all states; patching cells would mix vintages (see Recurring). The displayed tax-facts rate already reads 0.92.
- **"How localities get around it" for Fargo and Bismarck.** Audit: calling Fargo's package a "workaround" is normative; it is more exact to say the city financed services through revenue outside the levy limit. Kept the heading: it is the site-wide label used in every profile, and the ND text under it states only the revenue moves (sales tax into the general fund, fee increases, sales tax for the police station) with no claim about motive. *Alternative: rename the heading site-wide to "Revenue outside the limit".*
- **Primary residence credit transition rules (applied in part: no text change).** Audit: the enrolled act has transition provisions for mobile homes and certification timing; the site's April 1 date is the ordinary application date. Kept: the audit says the April 1 shorthand is correct for the ordinary case, and the transition details apply to a single year.
- **Election vote counts (applied, unverified).** Audit gives Measure 1 failing 101,798-132,169 and Measure 2 failing 116,263-119,152. The Secretary of State's Nov. 18 certification notice loads and confirms certification, but it does not list measure totals and the results portal did not render for curl. Owner may want to confirm the counts on the portal.

## OH
- **Verdict and national comparison** (see Recurring). Audit calls "Worked" defensible under the site's rule.
- **Chart residuals.** Audit: 5 of 112 chart checks are rounding or vintage flags (e.g. real per-person growth 3.74% vs. the site's 3.76%; ACS effective rate 1.36% vs. `eff2024` 1.2248). Not applied per policy; the audit says none changes a ranking or the verdict.
- **Buckeye Institute "biggest property tax reform in half a century" (Dec. 19, 2025 card).** Audit: the phrase is advocacy. It is quoted and attributed to Greg Lawson on the card, and the audit says the "limits automatic tax increases" part is accurate, so no correction note.
- **Buckeye July 2025 recommendations, AFP July 21, 2025 override account, Buckeye Feb. 2024 HB 344 testimony.** Audit: proposals, historical advocacy and older vintages should not be read as enacted law or current findings. Each card is dated and describes the item as recommendations, a backing statement or testimony, and the reforms text records what was enacted, so no change.
- **CSI ranking (partly applied).** Audit: a model result that excludes state relief, with household averages that hide eligibility differences. Added the modeled-estimate note; the card already says state-funded relief is excluded. The eligibility point is a general caveat about averages and was not added.
- **AFP Oct. 22, 2025 (partly applied).** Audit: "eliminating unvoted inside millage" overstates HB 335. Added a note on the enacted rule and on the floor-only scope of HB 186. The audit's point that the release came before final enactment is already clear from the card's title and date.
- **Tax Foundation card.** Audit: the index is a structural composite, and the appended Fleeter millage figures should stay separately attributed. The loop already says the index "scores how taxes are structured", and the Fleeter line carries its own citation. Owner question: the card's `post` ends with a copy of the loop's "New levies" bullet, which looks like a stray paste; I left it.
- **School levy passage rates.** Audit: May 2024, 2025 and 2026 figures mix issue types and do not measure dollars. The site labels each by election and splits new levies from renewals for 2026, so no change.
- **409 floor districts.** Audit: a 2023 figure from 2024 testimony, not a current count. The site already says "in 2023" and cites Fleeter, so no change.
- **$24 billion OBM figure vs. Census series.** Audit: keep them distinct. The loop attributes the $24 billion to OBM (February 2026) and does not mix it with the charts, so no change.
- **Homestead mechanism.** Audit: the reduction is the tax on an indexed amount of market value, not a subtraction from taxable value. The site already says "the taxes on $25,000 of market value are exempt", so only the tax year 2026 amounts were added.
- **"Silent organization" notes.** Audit: search results, not proof of absence. Both say "no property tax report since 2021 was found", which already reads as a search result.
- **Cincinnati levy collection start (2027).** Audit says collection begins in 2027. The official canvass gives only the vote, so the start year was not added.

## OK
- **Debt-vote exceptions (art. X §§26-27, municipal utilities).** Audit: the 60% debt rule has exceptions the site states categorically. Kept: the field already says the rule covers debt above the year's revenue, and the utility exception does not change the Partial status. Adding it would mean citing §27's terms, which I did not check.
- **DCP Midstream 81% card.** Audit: one company's appeals do not establish a statewide overassessment rate. The card already limits the figure to that company's appeals, so no note added.
- **Vote totals for SQ 844 and SQ 847** were applied from the audit's citation of State Election Board returns. They agree with the site's earlier partial counts (74% no; 46% yes), but I did not load the results page.
- **"Failed" verdict and national comparison** (see Recurring).

## OR
- **Chart residuals** (FY2013 per-capita $1,284.1 vs $1,287.27; income share). Not patched (see Recurring).
- **"Higher school taxes reduce the state share."** Audit: a dollar-for-dollar reading overstates the formula. The site does not claim dollar-for-dollar, and the sentence describes the formula's direction correctly, so kept.
- **Local option plus bonds as 33% of K-12 taxes.** Audit computes 32.3% and warns about mixing universes. The site's 33% matches DOR's rounded figure, so kept.
- **Measure 50 17% cut.** Audit: a statewide benchmark against prior law. The site already says "17% below what prior law would have produced," so kept.
- **Foreclosure card (nine states).** Audit: the count is the advocate's classification. The card attributes it to Cascade, so no note added.
- **"Failed" verdict and national comparison** (see Recurring).

## PA
- **Philadelphia and Allegheny under "How localities get around it."** Audit: these are effects of statutory design and do not establish evasion. Kept: the sentences state what happened (34.9% revenue growth during reassessment; a 36% rate increase) without assigning motive. The heading itself is the open site-wide question raised under ND.
- **Fink's "5,000 lose their homes" and $3,800 bill; Ryan's $2 billion.** Audit: no statewide series supports the foreclosure figure, and the savings estimate lacks a model. Kept as the legislators' attributed statements on their cards.
- **Exception dollars ($23.1 million) as approved amounts.** Audit: actual levies may be lower. The site already says "approved" and separates approved from used for 2025-26, so no change.
- **Chart residuals** (FY2013 per-capita $1,363.80 vs $1,368.78). Not patched (see Recurring).
- **"Partly" verdict and national comparison** (see Recurring).

## RI
- **Advocacy cards (CFP 26-37% income growth; "collective bargaining" cause; Chippendale's 7x; Republican City Committee busing figures).** Audit: causal claims lack controls and figures need matching periods. Kept as the groups' attributed claims; the site makes none of these claims in its own voice.
- **Bond results** were applied from the audit's citation of state returns; I did not load the results page.
- **Chart residuals** (FY2013 $2,270.50 vs $2,272.06). Not patched (see Recurring).
- **"Partly" verdict and national comparison** (see Recurring).

## SC
- **Status recode applied: truth in taxation No -> Partial.** Shown here because it changes a status. The audit argued §6-1-80 requires a published budget-hearing notice with current and proposed millage. I loaded the statute and confirmed it. Other states with notice-only rules are coded Partial, so coding SC No was inconsistent.
- **Renter and business multiples (Palmetto Promise "up to 3 times", "quadruple", industrial 3.5x-7x).** Audit: scenario-dependent and not universal limits. Kept as the institute's attributed claims.
- **Richland County and Columbia under "How localities get around it."** Audit: no evidence the 5-mill increase bypassed the cap or that fees substituted for taxes. I rewrote the Columbia line to state the figures without implying substitution. The Richland line stays as a fact; whether it used banked authority is unknown.
- **Chart residuals** (FY2013 $1,050.20 vs $1,052.06). Not patched (see Recurring).
- **"Partly" verdict and national comparison** (see Recurring).

## SD
- **Truth in taxation status.** Audit: the empty field should describe the opt-out notice and HB 1258 website rule. Applied the text but kept status No: neither is a rate-based or parcel-level notice of an increase over a baseline. Other states with only a publication rule for one levy type are also coded No.
- **Sioux Falls "How localities get around it."** Audit: petition procedures are statutory exceptions, not evasion. Kept: the line states the opt-out and the failed petition count without imputing motive. The heading remains the open site-wide question.
- **Sioux Falls 2026 notice (7.13 to 5.36 mills).** Audit adds a district projection. Not added: it is a single district's forecast, I did not load it, and the profile already covers the statewide HB 1051 levy cut.
- **79 opt-outs / $43 million dated "early 2026".** Audit: the LRC briefing is July 2025. Not changed because the site's source is the 2026 count reported in session coverage; flagged as an open dating question.
- **2026 school maxima (1.125/2.518/5.211).** Not added; I confirmed only the 2027 HB 1051 values in the enrolled bill.
- **Chart residuals** (FY2013 $1,234.70 vs $1,233.22). Not patched (see Recurring).
- **"Partly" verdict and national comparison** (see Recurring).

## TN
- **Beacon city percentages (Mt. Juliet 164%, South Pittsburg 138%, Red Bank 14%, Chattanooga 24.5%).** Audit: the baselines are unstated or conflict with Comptroller schedules (Red Bank $0.98). Kept as Beacon's attributed figures, dated Aug. 14, 2026. I corrected only the "400% proposal" wording, which is arithmetically wrong in any reading ($0.11 to $0.44 is a 300% increase).
- **Nashville "26% increase" and "60% over five years"; $1.62 billion.** Audit: the 26% is measured against the certified baseline, and the 2025 rate was 13.5% below the prior nominal rate. Both are true at once. The site attributes the 26% to Beacon and the profile states the $2.814 rate, so no change. The $1.62 billion matches Metro's FY2025 schedule ($1.621 billion) and stays labeled as Beacon's.
- **Shelby County "no reduction in government revenue or spending."** Audit: a certified rate is designed to be revenue-neutral, so this is a description, not a finding. Kept: the sentence is Beacon's attributed characterization.
- **AFP's 40,000 / 100,000 migration figures.** Audit: needs definitions and doesn't establish causation. Kept on AFP's attributed card; the site draws no causal claim.
- **"How localities get around it" (Nashville).** States two rate actions without motive. Kept.
- **Chart residuals** (FY2002-24 -11.35% displayed as -11.3%). Not patched (see Recurring).
- **"Worked" verdict and national comparison** (see Recurring).

## TX
- **Statewide levy growth (6.6%, $5.4 billion; county 10.4% etc.).** Audit: component files don't sum exactly, and a levy comparison is not a no-relief counterfactual. Kept: the figures reproduce at rounding, and the site attributes them to Texas Policy Research's compilation of Comptroller data.
- **"Shields school spending from voters."** Audit: LBB's estimate alone doesn't show voters lack control. Kept as the site's description of a design feature: state compression money replaces local tax effort without a local vote. VATREs remain, and the profile says so under Schools.
- **Five-city budget growth (78% vs 40% inflation, 8% population).** Audit: mixed fund scopes and stages. Kept as The Texan's attributed comparison; I added Fort Worth's adopted rate.
- **TPPF 36%/48%/92%.** Audit: selected, proposed, typical-home figures. The site already calls them "proposed" and attributes them to TPPF's survey of notices, so no change.
- **CSI's exclusion of Texas.** Audit: exclusion doesn't mean zero relief. The site already states the reason (backfilled), so no change.
- **"How localities get around it" (Austin, Houston).** Both are stated as facts; I reworded Houston's Proposition H to describe an allowance.
- **Chart residuals.** Not patched (see Recurring).
- **"Partly" verdict and national comparison** (see Recurring).

## UT
- **"How localities get around it" (Salt Lake City and Granite repeat hearings; HB 425 fee).** Audit: holding a lawful hearing implements the statutory design, and calling it circumvention implies evasion. Kept: the lines state the requests and hearing counts without asserting evasion. Whether the heading should be renamed site-wide is the open question raised under ND.
- **Association's school-collections claim ($1.37bn to $2.86bn vs 4.5% enrollment).** Audit: mixed tax-year and fiscal-year quantities. Kept on the association's attributed card.
- **ALEC 24th-to-36th and 132% vs 86%.** Audit: different study period, not causal. Kept as ALEC's attributed figures; the site labels them "(ALEC 2019)."
- **NTU "seventh-lowest in 2021."** Audit: missing denominator. Kept on NTU's attributed card.
- **Statewide levy authority (.00048, §59-2-901).** Not added; not loaded. I added only the remittance qualification.
- **Chart residuals** (34.07% vs 34.05%). Not patched (see Recurring).
- **"Failed" verdict and national comparison** (see Recurring).

## VT
- **Status of truth in taxation and rate (empty/No).** Audit agrees there is no general certified-rate notice or rate ceiling; I added no text because the December 1 tax-rate letter is a state forecast, not a local notice.
- **"Shared pool" sentence.** Audit: a fixed share of each dollar can't be read from the $1.643 rate. The site claims no fixed share; it says the added spending is paid "partly" statewide, which holds. Kept.
- **"How localities get around it" (budgets pass by simple majority; revotes).** Audit: revotes are part of the adopted structure. Kept the facts; I relabeled the $115 million as a forecast. The heading is the site-wide question.
- **Republican leaders' 3.4:1 staffing ratio and "diminishing returns"; Fiscal Alliance "30% faster"; poll results.** Audit: definitions missing or judgments. Kept on the attributed cards.
- **Fiscal Alliance Proposal 3 cost ($140-$352).** Audit: the arithmetic reproduces but rests on assumptions. Kept as the foundation's attributed estimate.
- **Chart residuals.** Not patched (see Recurring).
- **"Failed" verdict and national comparison** (see Recurring).

## VA
- **"Keep the whole reassessment windfall" (worked, loop).** Audit: passing a lawful rate after the advertised hearing is what the framework authorizes. Kept: the sentence describes what the statute allows (any rate after the hearing) and makes no claim of evasion.
- **Richmond/Chesterfield sales tax as a "revenue shift."** Audit: substitution needs adopted budgets and a counterfactual. Kept the label because Chesterfield paired its referendum with a proposed property tax offset and the sales tax sits outside §58.1-3321; I removed the early "rejected" call and added that each body must still adopt a levy ordinance.
- **Jefferson Forum $5,800 and $2 billion; Haner's revenue claim; House GOP $1.2 billion surplus; TJI 4.05% and $1,011.** Audit: counterfactual or advocacy estimates. Kept on the attributed cards.
- **Car-tax example and state gross/net vehicle tax rates.** Audit offers illustrative arithmetic. Not added; the profile makes no numeric claim it would correct.
- **Chart residuals** (25.49% charges share displayed as 26%). Superseded by the current-charges replacement (20.3%).
- **"Failed" verdict and national comparison** (see Recurring).

## WA
- **Status recode applied: truth in taxation No -> Partial.** Shown here because it changes a status. The audit argued that RCW 84.55.120 requires a public hearing on possible property tax increases and a separate ordinance stating any increase in dollars and percent. I loaded the statute and confirmed both. South Carolina's budget-notice rule was coded Partial on the same reasoning.
- **"How localities get around it" (Seattle voted levies).** Audit: voter-approved levies are part of the law. Kept: the line reports voter approvals and amounts, and the heading is the site-wide question.
- **Seattle $133m to $570m (2014-2026).** Audit: the 2026 value is a budget estimate. The site already says "expected," so no change.
- **Center Square $200 million shift.** Audit: a hearing estimate, not realized. The site attributes it to the House Finance hearing coverage, so no change.
- **Caucus cards (55% levy authority; $131.2bn; $5.755bn; "McCleary 2.0").** Audit: modeled or judgment figures. Kept on attributed cards.
- **Chart residuals** (FY2013 $1,343.90 vs $1,345.33). Not patched (see Recurring).
- **"Failed" verdict and national comparison** (see Recurring).

## WV
- **"How localities get around it" (42 counties with school excess levies; Kanawha since 1937).** Audit: voter-approved levies are lawful. Kept: the lines report voter-approved levies; the heading is the site-wide question.
- **Senate's "does not interfere"; 98% small-business claim; Cardinal Hope Scholarship dollar ranges; Tax Foundation "lack the constitutional authority."** Audit: these are framing, shares of firms or formula shorthand. Kept on attributed cards; the Tax Foundation quote is accurate as quoted, and the audit's reframing (inability to enact exemptions under the classification provisions) is the same point.
- **Kanawha $64 million.** Audit: the authorized annual levy scale cited by officials. The site already says "officials said," so no change.
- **Chart residuals.** Not patched (see Recurring).
- **"Failed" verdict and national comparison** (see Recurring).

## WI
- **Technical college 1.5-mill cap "stale" (audit: replaced by a net-new-construction levy limit under 2013 Act 20).** Argument for: if true, the Rate field states an outdated limit. Argument against changing now: I could not load Wis. Stat. §38.16 (the Legislature's site failed on every attempt), and my understanding is that Act 20 added a levy limit alongside the mill authority rather than repealing it. Left unchanged; open item.
- **Five-year unused-capacity carryforward capped at 5% (audit).** Same verification failure on §66.0602(3)(f). The site's "up to 1.5%" is accurate for the one-year carryforward. Left unchanged; open item.
- **TIF mechanism.** Audit: "can increase" is supportable, a universal increase is not. The site says "can rise" and I attributed the worked-section line to the Badger Institute.
- **Advocacy figures (WILL 300%, Badger $864 and city ranking, Felzkowski $246, IRG $16.8bn, AFP 72%).** Kept on attributed cards.
- **"How localities get around it" (MPS referendum).** States a voter approval. Kept; heading question is site-wide.
- **Chart residuals.** Not patched (see Recurring).
- **"Worked" verdict and national comparison** (see Recurring).

## WY
- **HB 124 (2% growth allowance) failed introduction 31-29.** For: concrete example of the two-thirds introduction rule. Against: not checked against the official bill history, and the reforms line already reports 7 of 16 property tax bills failing introduction, citing SJ 3 and SF 78.
- **State "separate mill under §9-4-302".** For: completeness on state mill authority. Against: the profile's rate field already covers the state ceilings that matter to homeowners, and I did not open the statute.
- **FY2013 chart residual ($2,194.50 vs $2,141.69).** For: a visible discrepancy. Against: standing rule; chart vintages are rebuilt as a whole or not at all.
- **MSPC "84% of local government revenue."** For: Census puts property tax at 82% of local tax revenue. Against deleting it: MSPC uses a different denominator, and attributed advocacy figures stay as written. The Census comparison was added in parentheses.
- **"Resets at sale, locking people into their homes" (workedSyn).** For softening: the statute exempts transfers between spouses, under court order, to a trust and to owner-held entities. Against a rewrite: the main sale reset is accurate. The field syntheses were updated to mention new construction, and the exceptions were added to the loop text.
