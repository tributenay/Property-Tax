"""IA. Applied: new homestead exemption is 10% of taxable value ($5,500-$20,000), not a flat $15,000; transition payments
66.6%/33.3% in FY2028-29; school foundation buy-down per final fiscal note ($74.4m FY2029, $127.0m FY2030, $132.7m FY2031)
replaces '$175 million a year'; HF 718 tiers could allow revenue growth above 3% (adjusted-rate formula); emergency levy
consolidated by HF 718; §444.25 scope (no community college exclusion; hospital 4% and transit 3% rules; first-year exception
is for levies unused the prior year); budget statement used hypothetical examples through FY2027, parcel-specific from FY2028
with an online option; reserve cap 35% of budgeted general fund expenditure, schools and top-rated issuers exempt; elderly and
disabled credit maximum $1,000 -> $1,500; election-date shorthand narrowed; Des Moines components sit within the regular total;
Clarinda PPEL failed; AY2026 factors; Nov. 3 income tax supermajority amendment approved (~56%); charges 37.5%; resources.
Not applied: FY2013 chart residual; CSI/ITR projections left attributed."""
from lib import *
A='IA'
fr(A,'spending',"SF 2472 caps unrestricted general fund reserves for cities, counties and other taxing bodies (35% of spending, per legislative summaries) starting in FY2028, with compliance checked in each audit.",
   "SF 2472 caps proposed unassigned general fund reserves for cities, counties and other covered bodies at 35% of budgeted general fund expenditure starting in FY2028; school districts and governments with the highest bond rating are exempt, and the county auditor withholds certification until a compliant budget is filed.")
fr(A,'levy',"allowing 1% to 3% revenue growth by tier (counties had a parallel adjusted general basic levy).",
   "computing the new rate from the prior levy divided by 101%, 102% or 103% of the prior base by tier, which did not cap dollar growth at 3% (with 8% base growth and the top tier, revenue could rise about 4.85%); counties had a parallel adjusted general basic levy.")
fr(A,'levy',"Excluded from the 2% caps: school district levies (foundation levy, PPEL, bonds), community college levies, debt service, employee benefit and liability insurance levies, hospital levies, transit levies and self-supported improvement districts. A levy imposed for the first time, or a voter-approved rate increase, may start at its authorized rate.",
   "Excluded from §444.25: school foundation, PPEL and bond levies; the city and county general levies (covered by their own formula); county hospital levies (a separate 4% rule) and regional transit levies (3%); specified improvement districts. Levies with no fixed statutory rate, such as debt service, employee benefits and liability insurance, fall outside it. Community college and agricultural extension levies are covered. A levy unused in the prior year, or a newly voter-approved rate increase, may start at its authorized rate in its first year.")
fr(A,'assessment',"(54.65% for residential in 2022)","(54.65% for residential in 2022; 45.69% for residential and 61.25% for agricultural land in 2026)")
fr(A,'rate',"Many special levies carry their own fixed maximums (e.g., city emergency levy $0.27, county agricultural extension, assessor and hospital levies).","Many special levies carry their own fixed maximums (e.g., county agricultural extension, assessor and hospital levies); HF 718 folded the city emergency levy into the general levy.")
S(A)['f']['tnt'].update(sum="Each March the county auditor sends every owner a budget statement (marked \"not a tax bill\") identifying the taxing districts and the date of each body's hearing; through FY2027 it shows hypothetical examples ($100,000 vs $110,000 residential), and from FY2028 (SF 2472) it compares the parcel's own current and proposed city, county and school taxes and may be posted online instead of mailed.",
  syn="Each March owners get a budget statement with each body's hearing date; from FY2028 it compares current and proposed taxes on their own parcel. Each taxing body then holds its own hearing, after which its amount can only go down.")
S(A)['f']['november'].update(more="Other questions have prescribed dates that vary by type of unit and year, with statutory exceptions; for many, the options include dates in March and September as well as November.",
  syn="Since July 1, 2023, bond and debt elections must be held on the November general or regular city/school election date. Other tax questions have prescribed dates that vary by unit.")
fr(A,'use_restrictions',"from July 1, 2026, no taxing body may use bonds or other debt to pay for general operations such as salaries and benefits.","from July 1, 2026, taxing bodies may not use tax-backed debt to pay for general operations such as salaries and benefits (capital costs and capital leases excepted).")
fr(A,'credits',"amended by SF 2472 (2026).","SF 2472 (2026) raised the maximum from $1,000 to $1,500.")
S(A)['f']['subsidies']['more']="- Commercial and industrial replacement: $125 million a year reimburses local governments for taxes lost to the lower assessment limitation on the first $150,000 of commercial and industrial value (prorated: 81.2% of claims were paid in FY2025).\n- School property tax replacement payments: a per-pupil state payment that replaces part of the school additional levy ($136.7 million estimated for FY2026).\n- Agricultural land and family farm credits: a $39.1 million standing appropriation credited on farmland bills, including a $10 million transfer to the family farm fund.\nSF 2472 (2026) ends the commercial and industrial payments after FY2027 and replaces the homestead credit with an exemption of 10% of taxable value ($5,500 minimum, $20,000 maximum), with transition payments of 66.6% and 33.3% of the FY2027 amount in FY2028 and FY2029; it also cuts the school foundation levy to $5.10 in FY2029 and $4.90 from FY2030, with matching state aid estimated at $74.4 million (FY2029), $127.0 million (FY2030) and $132.7 million (FY2031). The 2021 transfer of county mental health costs to state appropriations is program funding and does not count."
S(A)['f']['subsidies']['a']="Iowa Code §§257.16B, 425.1, 441.21(5)(e), chs. 425A and 426; SF 2472 (2026) Divs. V, XX and XXIV; LSA Fiscal Note on SF 2472 (final, July 15, 2026)."
S(A)['f']['subsidies']['syn']="The state will replace school revenue lost as the foundation levy drops from $5.40 to $4.90 (about $127 million in FY2030), and pays $125 million a year to backfill the commercial and industrial assessment limit through FY2027."
fr(A,'statewide',"and backfills schools with state aid, an estimated $175 million a year of property tax relief.","and backfills schools with state aid, estimated at $74.4 million in FY2029, $127.0 million in FY2030 and $132.7 million in FY2031.")
r(A,'loop',"Property taxes rose more than 10% in the two years before the 2026 law, faster than inflation and incomes (Gov. Reynolds), which drove the 2026 law.",
  "Statewide levies rose 10.9% from FY2024 to FY2026 ($6.86 billion to $7.60 billion, Department of Management), which Gov. Reynolds compared with inflation and incomes in pressing for the 2026 law.")
r(A,'loop',"Local revenue mix (Census FY2022): property tax is 85% of local taxes, but charges and fees are 44% of local own-source revenue (about 34% nationally).",
  "Local revenue mix (Census FY2022): property tax is 85% of local taxes, and current charges are 37.5% of local own-source revenue (27% nationally).")
r(A,'loop',"so its regular property tax grows from $157.2 million to as much as $171.2 million (8.9%). The other employee benefits levy, which sits outside the general fund limit, rises 12.0% ($23.7 million to $26.6 million) and police and fire retirement 7.8% ($16.5 million to $17.8 million).",
  "so its regular property tax grows from $157.2 million to as much as $171.2 million (8.9%). Within that total, the employee benefits levy, which sits outside the general fund limit, rises 12.0% ($23.7 million to $26.6 million) and police and fire retirement 7.8% ($16.5 million to $17.8 million).")
r(A,'loop',"includes no increase in the city property tax rate (CBS2, Feb. 25, 2026).","includes no increase in the city property tax rate (CBS2, Feb. 25, 2026); budgeted spending rises about 7.1%, and an unchanged rate raises more dollars on a larger base.")
r(A,'loop',"At the Sept. 8, 2026 special election Clarinda sought a new $0.50 voter-approved PPEL (about $200,000 a year) after voters rejected bonds in 2023 and PPELs in 2024,",
  "At the Sept. 8, 2026 special election Clarinda's proposed $0.50 voter-approved PPEL (about $200,000 a year) failed, after voters rejected bonds in 2023 and PPELs in 2024,")
r(A,'loop',"Schools remain the largest piece of most bills and sit outside the new 2% cap.","Schools are the largest single recipient of property tax statewide (40% of FY2026 levies) and sit outside the new 2% cap.")
r(A,'worked',"State buy-downs count against Iowa: about $175 million a year for the school levy cut and $125 million for commercial backfill.",
  "State buy-downs count against Iowa: an estimated $127 million in FY2030 for the school levy cut and $125 million a year for commercial backfill through FY2027.")
r(A,'worked',"Its employee benefits levy, outside the general fund limit, rises 12.0%.","Within that, its employee benefits levy, outside the general fund limit, rises 12.0%.")
r(A,'reforms',"2026: SF 2472 (passed on the last day of session; signed May 2026):","2026: SF 2472 (passed on the last day of session; signed May 18, 2026):")
r(A,'reforms',"homestead exemption up to $20,000,","homestead exemption of 10% of taxable value ($5,500 to $20,000),")
r(A,'reforms',"Legislative Republicans project about $4.2 billion in property tax savings over six years.","Legislative Republicans project about $4.2 billion in property tax savings over six years against a baseline; the final fiscal note shows net local revenue reductions of $321 million to $442 million a year in FY2028-31.")
r(A,'reforms',"Nov. 3, 2026 ballot: Amendment 1 would require a 2/3 legislative vote for state income tax increases (state level, no direct effect on local property taxes).",
  "Nov. 3, 2026: voters approved Amendment 1 (about 56% yes), requiring a 2/3 legislative vote for state income tax increases (state level, no effect on local property tax votes).")
res(A,url="https://www.legis.iowa.gov/legislation/BillBook?ga=91&ba=SF2472",t="SF 2472 (2026), bill history")
res(A,url="https://www.legis.iowa.gov/docs/publications/LGE/91/SF2472.pdf",t="SF 2472 (2026), enrolled text")
res(A,url="https://iowacapitaldispatch.com/2026/05/18/gov-kim-reynolds-signs-property-tax-law-projected-to-save-4-2-billion-over-6-years/",t="Gov. Kim Reynolds signs property tax law projected to save $4.2 billion over 6 years (Iowa Capital Dispatch)")
res(A,url="https://iowaleague.org/resource/hf-718/",t="Iowa League of Cities, HF 718 with SF 2442 updates")
res(A,url="https://www.legis.iowa.gov/docs/code/2026/24.2A.pdf",t="Iowa Code §24.2A, budget statements to owners")
res(A,url="https://www.legis.iowa.gov/docs/code/2026/384.15A.pdf",t="Iowa Code §384.15A (repealed 2023)")
res(A,url="https://www.legis.iowa.gov/docs/code/2026/75.1.pdf",t="Iowa Code §75.1, bond elections")
res(A,url="https://www.legis.iowa.gov/docs/code/2026/39.2.pdf",t="Iowa Code §39.2, special elections")
res(A,url="https://www.legis.iowa.gov/docs/code/2026/364.2.pdf",t="Iowa Code §364.2, city powers and franchise fees")
res(A,url="https://www.legis.iowa.gov/docs/code/2024/441.html",t="Iowa Code ch. 441, assessment and valuation (2024)")
res(A,url="https://apps.lincolninst.edu/uploads/summary-tables/rate-limits-summary-tables/rate-limits-2022-4.xlsx",t="Lincoln Institute, rate limits summary tables (2022)")
res(A,url="https://www.lincolninst.edu/app/uploads/2024/10/truth_in_taxation_2024.xlsx",t="Lincoln Institute, truth in taxation summary tables (2024)")
res(A,url="https://www2.census.gov/programs-surveys/gov-finances/tables/2022/22slsstab1.xlsx",t="Census Bureau, 2022 state and local government finances")
res(A,url="https://www.legis.iowa.gov/docs/code/2026/441.21.pdf",t="Iowa Code §441.21, actual, assessed and taxable value")
res(A,url="https://councildocs.dsm.city/resolutions/20260323/3.pdf",t="Des Moines City Council, maximum property tax levy resolution (March 23, 2026)")
addres(A,"Bills & legislative documents","LSA, final fiscal note on SF 2472 (July 15, 2026)","https://www.legis.iowa.gov/docs/publications/FN/1615647.pdf")
addres(A,"State government","Iowa Dept. of Revenue, 2026 assessment limitation order","https://revenue.iowa.gov/media/102/download?inline=")
addres(A,"State government","Iowa Dept. of Revenue, homestead tax credit and exemption","https://revenue.iowa.gov/taxes/tax-guidance/property-tax/homestead-tax-credit-and-exemption")
addres(A,"Bills & legislative documents","LSA, statewide property tax levy series (Department of Management data)","https://www.legis.iowa.gov/docs/publications/FCTA/1529551.pdf")
addres(A,"News","2026 Iowa constitutional amendment election results (Iowa Public Radio)","https://www.iowapublicradio.org/political-news/2026-11-03/2026-iowa-constitutional-amendment-election-results")
