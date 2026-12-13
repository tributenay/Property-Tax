"""KY. Applied: recall petition window 45 days, or 50 in counties of 300,000+ (KRS 132.017 as amended July 15, 2026);
rejected rate falls to the 4% rate by statute ('shall be levied'); school special election 50-60 days after validation;
regular elections are in November (May is the primary); hearing exceptions including the school 4% rate; facility 'nickels'
are not exempt from recall as a class (recallable facilities nickels exist); 30-cent minimum is an equivalent rate; inventory
tax credit added to Credits (status stays No: no homeowner circuit breaker); Fayette adopted 79.7 cents real / 81.1 personal;
Louisville 2026 rate 70.3 cents; SB 41 scope and fallback; SB 51 described accurately; Nov. 3 pardon amendment approved;
Census sales share; charges 25.9%; resources (Justia 2025 copy replaced by the current official statute).
Not applied: FY2013 residual; Bluegrass Institute examples left as the group's claims."""
from lib import *
A='KY'
fr(A,'levy',"(for school districts, the lesser of 5,000 voters or 10%) within 45 days, the question goes to the voters. If the voters reject it, the body may still levy the 4% rate \"without further approval.\"",
   "(for school districts, the lesser of 5,000 voters or 10%) within 45 days (50 days in counties of 300,000 or more), the question goes to the voters unless the body reconsiders. If the voters reject it, the 4% rate \"shall be levied\" without further approval.")
fr(A,'levy',"within 45 days. New property is outside it.","within 45 days (50 in the largest counties). New property is outside it.")
fr(A,'levy',"School districts face one more ceiling:","School districts compute the compensating rate under a regulation that takes the higher of two calculations (one counting personal property). They also face one more ceiling:")
fr(A,'rate',"counties $0.50 (with voter-approved additions for roads and some other purposes).","counties and taxing districts $0.50 (with other constitutional authority, such as for roads, on its own conditions).")
fr(A,'rate',"3) School districts must levy at least a 30-cent equivalent rate (a floor, since 1990).","3) School districts must levy at least a 30-cent equivalent rate (a floor since 1990, measured against total local school revenue, so not necessarily a separate 30-cent charge).")
fr(A,'tnt',"and hold a public hearing before adopting it.","and, with statutory exceptions (including a school district taking only its 4% rate), hold a public hearing before adopting it.")
S(A)['f']['november'].update(sum="A recall question on a city, county or special district rate goes on the next regular (November) election ballot.",
  more="A school board may instead call a special election 50 to 60 days after the county clerk validates the petition (changed from 35 to 45 days in 2026).",
  syn="Recall questions go on the next regular November ballot, and a school board may call a special election 50 to 60 days after a petition is validated.")
S(A)['f']['schools']['more']="Exceptions sit outside the recall: the \"Tier I\" equalization levy, some facility \"nickel\" levies (others, such as recallable facilities nickels, are subject to it), all partly matched by state equalization aid, and the 30-cent minimum equivalent rate. School districts can also tax utility bills through a utility gross receipts license tax of up to 3%, which is outside the property tax rules."
S(A)['f']['credits'].update(more="Relief comes through the senior/disability homestead exemption. Businesses may claim a nonrefundable state income tax credit equal to 100% of local and state inventory property tax timely paid, limited to their tax liability with no carryforward; local districts still receive the full tax.",
  syn="No homeowner circuit breaker or rebate; relief comes through the senior and disability homestead exemption. Businesses get a state income tax credit for inventory property tax.")
fr(A,'subsidies',"The state income tax credit for local property tax paid on inventory is nonrefundable and has no carryforward, so it does not cover the tax on that class of property and appears under Credits.",
   "The state income tax credit for property tax paid on inventory goes to taxpayers and is described under Credits; districts receive the tax either way.")
fr(A,'assessment',"A 2026 proposal (SB 51) for a constitutional amendment freezing taxable value for homeowners 65+ did not reach the ballot.","A 2026 proposal (SB 51) for a constitutional amendment exempting assessment increases after age 65 (or after purchase, if later) did not reach the ballot.")
r(A,'loop',"Recall requires signatures equal to 10% of presidential-year turnout within 45 days, a high bar, and a failed levy still falls back to the 4% rate. A 2026 bill (SB 41) would have sent every rate above the 4% level straight to the ballot with no petition; it passed the Senate 26-9 and died in the House.",
  "Recall requires signatures equal to 10% of presidential-year turnout within 45 days (50 in the largest counties), a high bar, and a rejected levy falls back to the 4% rate by law. A 2026 bill (SB 41) would have sent most rates above the 4% level straight to the ballot, with the compensating rate as the fallback; it passed the Senate 26-9 and the House did not act.")
r(A,'loop',"School districts can carry forward unused rate capacity and add Tier I and facility levies outside the recall, with state matching aid.","School districts can carry forward unused rate capacity and add Tier I and some facility levies outside the recall, with state matching aid.")
r(A,'loop',"so the board could cut its rate and still take 4% more on existing property (the compensating rate alone raises about $348.4 million) (WKYT, Aug. 14, 2026).",
  "so the board could cut its rate and still take 4% more on existing property (WKYT, Aug. 14, 2026). The board then adopted 79.7 cents on real property and 81.1 cents (from 83.0) on personal property; the district forecast about $21.9 million in added revenue, more than 4% of the roughly $348.4 million compensating-rate estimate because it includes other property.")
r(A,'loop',"a change that with higher assessments brings in $36.5 million more a year (WAVE, Aug. 20, 2025).","a change forecast at adoption to bring in $36.5 million more with higher assessments (WAVE, Aug. 20, 2025); the 2026 county schedule lists 70.3 cents.")
r(A,'loop',"local income taxes (occupational license taxes on wages and net profits) supply 30% and other taxes most of the rest, including school utility gross receipts taxes of up to 3% on utility bills and local insurance premium taxes. Fees and charges are 31% of local own-source revenue.",
  "local income taxes (occupational license taxes on wages and net profits) supply 30% and sales taxes, including selective taxes such as school utility gross receipts taxes of up to 3% and local insurance premium taxes, 12.7%. Current charges are 25.9% of local own-source revenue (27% nationally).")
r(A,'worked',"Schools carry forward unused rate capacity and add Tier I and facility levies outside the recall, partly matched by state aid.","Schools carry forward unused rate capacity and add Tier I and some facility levies outside the recall, partly matched by state aid.")
r(A,'worked',"Lexington's Fayette County school staff recommended the \"4 percent increase tax rate\" for 2026, the most allowed without a recall vote.","Lexington's Fayette County schools adopted a rounded 4% rate for 2026 (79.7 cents against a 76.7-cent compensating rate), the most allowed without a recall vote.")
r(A,'worked',"and still brings in $36.5 million more a year.","and forecast $36.5 million more a year.")
r(A,'reforms',"2026: SB 41 (automatic vote on any rate above the 4% level) passed the Senate 26-9 on March 9 and died in the House. SB 51 (constitutional amendment freezing taxable value for homeowners 65+) did not reach the ballot.",
  "2026: SB 41 (automatic vote on most rates above the 4% level, with the compensating rate as fallback) passed the Senate 26-9 on March 9 and stalled in the House. SB 51 (constitutional amendment exempting assessment increases after age 65 or purchase) did not reach the ballot. Amendments to KRS 132.017 effective July 15, 2026 lengthened the petition period in the largest counties and moved the school special-election window to 50-60 days.")
r(A,'reforms',"No Kentucky property tax measure is on the Nov. 3, 2026 ballot; the only statewide question, Amendment 1, limits the governor's pardon power near elections.",
  "No Kentucky property tax measure was on the Nov. 3, 2026 ballot; the only statewide question, Amendment 1, limiting the governor's pardon power near elections, passed with about 71%.")
res(A,url="https://apps.legislature.ky.gov/law/Statutes/statute.aspx?id=57653",t="KRS 160.470, school tax rate limits and recall")
res(A,url="https://law.justia.com/codes/kentucky/chapter-132/section-132-017/",t="KRS 132.017, recall of tax rates (effective July 15, 2026)",u="https://apps.legislature.ky.gov/law/Statutes/statute.aspx?id=57903",ty="Constitution & statutes")
res(A,url="https://apps.legislature.ky.gov/record/26rs/sb41.html",t="SB 41 (2026), bill record")
res(A,url="https://apps.legislature.ky.gov/recorddocuments/note/26RS/sb41/LM.pdf",t="SB 41 (2026), local mandate fiscal impact statement")
res(A,url="https://apps.legislature.ky.gov/recorddocuments/note/26RS/sb51/FN.pdf",t="SB 51 (2026), fiscal note")
res(A,url="https://apps.lincolninst.edu/uploads/summary-tables/rate-limits-summary-tables/rate-limits-2022-4.xlsx",t="Lincoln Institute, rate limits summary tables (2022)")
res(A,url="https://www.lincolninst.edu/app/uploads/2024/10/truth_in_taxation_2024.xlsx",t="Lincoln Institute, truth in taxation summary tables (2024)")
res(A,url="https://www2.census.gov/programs-surveys/gov-finances/tables/2022/22slsstab1.xlsx",t="Census Bureau, 2022 state and local government finances")
res(A,url="https://kysenaterepublicans.com/press-releases/2026/4/8/boswell-bill-strengthening-taxpayer-protections-passes-senate",t="Boswell bill strengthening taxpayer protections passes Senate",ty="Legislators & officials")
res(A,url="https://apps.legislature.ky.gov/record/26rs/hb233.html",t="HB 233 (2026), bill record")
addres(A,"Constitution & statutes","702 KAR 3:275, school compensating and 4% rate calculation","https://apps.legislature.ky.gov/law/kar/titles/702/003/275/")
addres(A,"State government","Kentucky Dept. of Revenue, inventory tax credit","https://revenue.ky.gov/Business/pages/inventory-tax-credit.aspx")
addres(A,"State government","Finance and Administration Cabinet, 2026 state real property tax rate","https://www.kentucky.gov/Pages/Activity-stream.aspx?n=FinanceandAdministrationCabinet&prId=386")
addres(A,"Local government","Fayette County Public Schools, 2026-27 tax rate adoption","https://www.fcps.net/post-details/~board/fayette-county-public-schools-news/post/board-buzz-leadership-plan-for-2026-27")
addres(A,"Local government","Jefferson County PVA, 2026 tax rates","https://jeffersonpva.ky.gov/wp-content/uploads/2026/10/2026-Tax-Rates.pdf")
addres(A,"State government","Kentucky State Board of Elections, 2026 results","https://elect.ky.gov/results/2020-2029/Pages/2026.aspx")
