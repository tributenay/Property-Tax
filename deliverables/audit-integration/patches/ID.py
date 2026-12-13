"""ID. Applied: HB 304 = $100m a year from FY2025 ($50m schools, $50m homeowners), not one-time plus ongoing (the one-time
feature belonged to H 74); HB 959 ends new fire/ambulance forgone balances starting with tax year 2026; new construction enters
at 90% of value; forgone recovery limits apply to the recovery base; 0.4% city level is a voter-approved level, not a floor;
school levies: emergency and indefinite supplemental levies exist (no blanket 'every two years' or 'all need approval');
facilities money may fund facilities where no eligible debt exists; HB 292 first-year reductions ($97.7m school, $191.8m
homeowner, $24.6m additional; 13.7% of FY2024 collections) replace the $115m funding figure; personal property threshold is
value; circuit breaker income is adjusted 2026 income with value/occupancy tests; Boise figures describe base budget growth;
ACHD levy and recovery not added together; charges 44.9%; resources (H 74 SOP replaced by HB 304 SOP; denied Ada synopsis
replaced by the Tax Commission's 2025 report).
Not applied: FY2013 chart residual; MSPC replacement-rate scenarios left as the group's static model."""
from lib import *
A='ID'
S(A)['f']['levy'].update(sum="Each non-school taxing district (counties, cities, highway, fire, library, cemetery and other districts) may certify property taxes no greater than the highest amount certified in any of the prior three years, plus up to 3%, plus the levy rate times…",
  more="…90% of the value of new construction and 90% of annexed value. The total increase is capped at 8% (15% for fire and ambulance districts), with statutory exceptions. Districts that take less than the full 3% may bank the \"forgone\" amount after notice and a hearing, and may recover it at no more than 1% of the base per year for operations (3% for capital, which does not become a permanent operating base).\nOverrides: voters may exceed the limit for up to two years by majority vote, or permanently by 66 2/3%; eligible cities levying under 0.4% may rise to that level with 60% voter approval. Elections only on the May or November dates.\nExcluded: school district levies; voter-approved bonds, overrides and supplemental levies; plant facilities levies; judgments.\nHB 959 (2026) lets fire protection and ambulance districts grow total property tax budgets up to 15% (from 8%) at their boards' discretion, stops them from creating new forgone balances starting with tax year 2026 (existing balances can still be recovered), and lets their voters raise or lower district budgets by initiative.")
fr(A,'levy',"plus new construction and 90% of annexed value, capped at 8%","plus 90% of new construction and annexed value, capped at 8%")
S(A)['f']['rate']['more']="Most school levies other than bonds need voter approval: supplemental levies (up to two years, or indefinite where qualifying) by majority; plant facilities levies by 55%, 60% or 2/3 depending on the existing rate. Statutory exceptions, such as emergency levies, do not go to voters."
fr(A,'rate',"School levies other than bonds need voter approval, from a majority up to 2/3.","Most school levies other than bonds need voter approval, from a majority up to 2/3.")
fr(A,'supermajority',"60% for cities rising to the 0.4% levy floor.","60% for eligible cities rising to a 0.4% levy rate; 55%, 60% or 2/3 for school plant facilities levies.")
fr(A,'supermajority',"(55% for some school plant facilities levies); ","")
S(A)['f']['use_restrictions']['more']="School facilities fund money must first reduce qualifying bond and levy collections; a district with no eligible obligations may spend it on qualifying facilities. Supplemental levies are limited to the purposes on the ballot."
S(A)['f']['schools'].update(sum="School districts are exempt from the 3% budget cap. Since 2006 their general maintenance-and-operations levy is gone (replaced by state funding and a higher sales tax), so school property taxes now consist mostly of voter-approved supplemental levies, plant facilities levies and…",
  more="…bonds, plus statutory exceptions such as emergency levies. State money from the School District Facilities Fund must first be used to pay down qualifying levies and bonds.")
S(A)['f']['credits'].update(sum="Property Tax Reduction (\"circuit breaker\"): $250 to $1,500 off the home's tax bill for owners 65+, widowed, blind, disabled, former POWs or hostages, and certain orphans, with 2026 income (after medical expenses) of $40,030 or less for the 2027 program; home value, occupancy and application rules apply; state-funded.",
  syn="A state-funded circuit breaker takes $250 to $1,500 off the home's tax bill for owners 65+, widowed, blind, disabled and certain others with 2026 income of $40,030 or less.")
fr(A,'subsidies',"(up to $250,000 of cost per taxpayer per county)","(up to $250,000 of eligible value per taxpayer per county)")
fr(A,'subsidies',"$7.5 million was paid in the first four months of FY2026.","about $7.5 million was reported paid in the first four months of FY2026.")
fr(A,'subsidies',"$2.8 million was paid in the first four months of FY2026.","about $2.8 million was reported paid in the first four months of FY2026.")
S(A)['f']['subsidies']['syn']="State sales tax money buys down local property taxes. It replaced the school operations levy in 2006, and since 2023 pays down school bonds and levies and homeowner bills ($215.2 million and $112.8 million in 2025)."
r(A,'loop',"State money: HB 292 (2023) put about $115 million into the School District Facilities Fund and about $192 million into homeowner reductions in its first year, together roughly 14% of FY2024 property tax collections.",
  "State money: in HB 292's first year (2023) bills fell $97.7 million from school levy reductions, $191.8 million from homeowner reductions and $24.6 million from additional relief; the school and homeowner reductions equal about 13.7% of FY2024 collections (a tax-year figure set against fiscal-year receipts). HB 304 (2025) adds $100 million a year.")
r(A,'loop',"Boise raised its levy 4% in FY2025 and FY2026 (3% plus 1% of forgone) and adopted 2.7% for FY2027; voters also approved a third open-space levy ($11 million).",
  "Boise raised its base budget on existing property 4% in FY2025 and FY2026 (3% plus 1% of forgone) and adopted 2.7% on the base for FY2027, before new construction; its estimated rate fell to about 0.00384 from 0.00392. Voters separately approved a third open-space levy ($11 million).")
r(A,'loop',"the county says it has left $33 million of allowed property tax uncollected since 2021,","the county says it has left $33 million of allowed property tax capacity unused since 2021,")
r(A,'loop',"The Ada County Highway District certified a levy of about $58.5 million for FY2027 and, in a separate unanimous vote, recovered $2.27 million of forgone revenue from prior years (CBS2, Aug. 26, 2026).",
  "The Ada County Highway District, a separate taxing body, voted 5-0 on Aug. 26, 2026 to adopt a $261 million FY2027 budget with a levy of about $58.5 million and to recover $2.27 million of forgone revenue from prior years (ACHD; CBS2).")
r(A,'loop',"Schools: outside the cap, schools depend on supplemental levies that must pass every two years; the state now pays down those levies with sales tax.",
  "Schools: outside the cap, schools depend on voter-approved supplemental levies (most for up to two years) and bonds; the state now pays down those levies with sales tax.")
r(A,'loop',"Fire and ambulance districts: allowed up to 15% growth.","Fire and ambulance districts: allowed up to 15% growth if their boards choose.")
r(A,'loop',"Fees: charges are 53% of local own-source revenue (U.S.: 34%), much of it from public hospitals and utilities; local sales taxes are limited to resort cities (average 0.03%).",
  "Fees: current charges are 44.9% of local own-source revenue (27% nationally), much of it from public hospitals and utilities; local option sales taxes are limited mainly to resort cities (average 0.03%), plus auditorium district lodging taxes.")
r(A,'worked',"HB 292 (2023) relief equaled roughly 14% of FY2024 collections.","HB 292 (2023) school and homeowner reductions equaled about 13.7% of FY2024 collections.")
r(A,'worked',"Boise raised its levy 4% in FY2025 and FY2026 by adding 1% of forgone to the 3%. The Ada County Highway District recovered $2.27 million of forgone revenue for FY2027.",
  "Boise raised its base budget 4% in FY2025 and FY2026 by adding 1% of forgone to the 3%. The Ada County Highway District recovered $2.27 million of forgone revenue for FY2027.")
r(A,'reforms',"HB 304 (signed March 26, 2025) added $50 million of one-time and $50 million of ongoing property tax relief.",
  "HB 304 (signed March 26, 2025) transfers $100 million a year from FY2025: $50 million to the School District Facilities Fund and $50 million to the Homeowner Property Tax Relief Account.")
r(A,'reforms',"2026: HB 959 enacted (fire and ambulance district budget limits and initiatives, see Levy limit).","2026: HB 959 enacted (fire and ambulance district budget limits, no new forgone balances from tax year 2026, initiatives; see Levy limit).")
tt(A,"House Bill 959",rep_post=("reports $133.3 million in statewide forgone balances.","reports $133.3 million in statewide forgone balances (an attributed estimate, not reconciled district by district)."))
res(A,url="https://legislature.idaho.gov/statutesrules/idstat/Title63/T63CH8/SECT63-802/",t="Idaho Code §63-802, budget limitation")
res(A,url="https://tax.idaho.gov/taxes/property/homeowners/exemption/",t="Idaho State Tax Commission, homeowner's exemption")
res(A,url="https://tax.idaho.gov/taxes/property/homeowners/reduction/",t="Idaho State Tax Commission, property tax reduction (circuit breaker)")
res(A,url="https://adacounty.id.gov/wp-content/uploads/2023/04/HB292-Synopsis-for-home-page-04-18.pdf",t="Idaho State Tax Commission, Market Values and Property Taxes for 2025 (Dec. 22, 2025)",u="https://tax.idaho.gov/wp-content/uploads/reports/EPB00132/EPB00132_12-22-2025.pdf",ty="State government")
res(A,url="https://legislature.idaho.gov/wp-content/uploads/sessioninfo/2025/legislation/H0074SOP.pdf",t="HB 304 (2025), statement of purpose and fiscal note",u="https://legislature.idaho.gov/wp-content/uploads/sessioninfo/2025/legislation/H0304SOP.pdf")
res(A,url="https://cdapress.com/news/2023/nov/22/idaho-homeowners-to-receive-192m-in-property-tax-reductions/",t="Idaho homeowners to receive $192M in property tax reductions (Coeur d'Alene Press)")
res(A,url="https://legislature.idaho.gov/sessioninfo/2006extra1/legislation/H0001",t="H 1 (2006 extraordinary session), Property Tax Relief Act")
res(A,url="https://apps.lincolninst.edu/uploads/summary-tables/rate-limits-summary-tables/rate-limits-2022-4.xlsx",t="Lincoln Institute, rate limits summary tables (2022)")
for n,u in [("959","2026"),("329","2025"),("842","2026"),("670","2026"),("843","2026"),("369","2025")]:
    res(A,url=f"https://legislature.idaho.gov/sessioninfo/{u}/legislation/H0{n}/",t=f"HB {n} ({u})")
res(A,url="https://www.mountainstatespolicy.org/post/new-study-what-it-would-take-to-eliminate-idaho-s-local-property-taxes",t="New Study: What it would take to eliminate Idaho's local property taxes")
addres(A,"Local government","Ada County Highway District, FY2027 budget adoption","https://www.achdidaho.org/Home/Components/News/News/893/15")
addres(A,"Bills & legislative documents","HB 304 (2025)","https://legislature.idaho.gov/sessioninfo/2025/legislation/H0304/")
