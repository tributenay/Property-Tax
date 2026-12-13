"""HI. Applied: Hawaii County and Kauai 3% local assessment limits for qualifying homeowners (status stays No: no state limit;
'nothing to evade' rewritten); Maui owner tier 1 was already $1.65 (bracket widened to $1.5m, top owner rate 5.75->5.00),
ag/apartment/hotel unchanged and long-term rental 2.95->2.90, adopted May 15, 2026 (not June); rates set by resolution; occupancy
tests differ by county (Hawaii County 200 days); Honolulu class is 'Residential'; Honolulu charter dedications noted under use
restrictions; Census classifies Honolulu as municipal; effective rate 0.27% (one-year medians) vs chart 0.29% (five-year
aggregates); Ordinance 5909 dates and uncertain reclassification; RISE passed (242,255-117,758), Act 31 companion, $666.9m
planning estimate; Food Security Fund passed; Honolulu Residential A threshold to $1.3m in July 2027; TAT allocation ended
(subsidies syn); Tax Foundation of Hawaii is a state group; Maui $116m vs mayor's $63.9m comparison; resources.
Not applied: status recodes for assessment/use restrictions (the site codes state law; local measures go in text)."""
from lib import *
A='HI'
fr(A,'levy',"Since 1978 the Constitution has given the four counties exclusive authority over the real property tax,","A 1978 constitutional amendment (effective July 1, 1981) gave the four counties exclusive authority over the real property tax,")
S(A)['f']['assessment'].update(sum="No state assessment growth cap.",
  more="Property is assessed at market value annually by each county. Two counties cap taxable value growth locally: Hawaii County limits qualifying homeowner-class assessments to 3% a year, and Kauai has a 3% limit for qualifying classes including owner-occupied homes.",
  syn="No state assessment cap. Counties assess at market value every year, though Hawaii County and Kauai cap qualifying homeowners' taxable value growth at 3% a year.")
fr(A,'rate',"by ordinance each year.","by resolution each year.")
S(A)['f']['use_restrictions'].update(sum="County property tax revenue is mostly general-fund revenue, but Honolulu's charter dedicates set shares (generally 0.5% of estimated real property tax revenue each) to funds such as affordable housing and clean water, binding the council beyond its annual appropriation.",
  more="Honolulu voters added a Food Security Fund on the same terms on Nov. 3, 2026 (171,975 to 62,271).")
fr(A,'schools',"there are no local school property taxes.","there are no local school district property taxes.")
S(A)['f']['homestead'].update(sum="County home exemptions for owner-occupants, each with its own occupancy test: Honolulu: $120,000 ($160,000 if 65+), rising to $140,000/$180,000 on July 1, 2027; exempt homes are taxed in the lower Residential class.",
  more="Maui: $300,000 (occupied more than 270 days a year), with homes taxed in the owner-occupied class.\nKauai: $220,000 ($240,000 at 60-69; $260,000 at 70+; principal residence more than 270 days), plus an extra $120,000 for owners at or under 80% of county median income.\nHawaii County: $50,000 under 60, rising by age to $125,000 at 80+ (principal home more than 200 days), plus 20% of assessed value up to $100,000.")
S(A)['f']['credits'].update(sum="County circuit breakers: Honolulu credits property tax above 3% of income for homeowners with income up to $80,000; Maui credits tax above 2% of income (up to $8,200; income up to $126,000; phased out by building value); Kauai offers a very-low-income credit and a home preservation limit.",
  more="All are county-funded, with differing income, ownership, occupancy and application rules.")
S(A)['f']['subsidies']['syn']="The state does not pay counties to lower property taxes. It funds schools directly; since 2021 counties levy their own transient accommodations tax instead of receiving a state allocation, and all four add a 0.5% general excise surcharge."
r(A,'juris',"No municipalities, school districts or special districts levy property tax.","There is no separate municipal, school district or special district levy.")
r(A,'loop',"There is nothing to evade: Hawaii has no state limits at all, and collections have grown faster than in any other state.",
  "Hawaii has no state limits at all, and collections per person have grown faster than in any other state since FY2002; the only limits are county choices, such as the 3% homeowner assessment caps in Hawaii County and Kauai.")
S(A)['loopSum']="Hawaii has no state limits at all, and collections per person have grown faster than in any other state since FY2002; the only limits are county choices."
r(A,'loop',"Hawaii is the only state that funds public schools without property tax, so the entire amount goes to the four counties.",
  "Hawaii's single statewide school system has no local school property tax, so the entire amount goes to the four counties.")
r(A,'loop',"(effective rate 0.27% in 2024, lowest in the country)","(effective rate 0.27% in 2024 by median bill and median value, or 0.29% by five-year aggregates; lowest in the country either way)")
r(A,'loop',"\"Residential A\" in Honolulu, with higher tiers above $1 million","\"Residential A\" in Honolulu, with a higher tier above $1 million")
r(A,'loop',"which pay the highest class rates. That classification system is itself the main policy lever, and counties have widened the gaps since 2020.",
  "which pay among the highest class rates. That classification system is itself the main policy lever, and some differentials have widened since 2020 (Honolulu's upper Residential A rate rose from $10.50 in FY2021 to $11.40).")
r(A,'loop',"and on transient accommodations tax revenue.","and on their own transient accommodations taxes (up to 3%).")
r(A,'loop',"Maui: for FY2027 (July 1, 2026) the council cut owner-occupied rates (tier 1 from $1.80 to $1.65 per $1,000) and raised them on everyone else: non-owner-occupied tier 1 from $5.87 to $6.25 and tier 2 from $8.60 to $9.00, with the $17.00 top tier now starting at $2.5 million (down from $3 million); short-term rental tiers rose to $13.00, $15.00 and $17.00 (from $12.50, $14.00 and $15.55).",
  "Maui: for FY2027 (adopted May 15, 2026, effective July 1) the council kept the owner-occupied tier 1 rate at $1.65 per $1,000 but widened it to $1.5 million (from $1.3 million) and cut the top owner rate from $5.75 to $5.00; it raised non-owner-occupied tier 1 from $5.87 to $6.25 and tier 2 from $8.60 to $9.00, with the $17.00 top tier now starting at $2.5 million (down from $3 million), and short-term rental tiers to $13.00, $15.00 and $17.00 (from $12.50, $14.00 and $15.55). Agricultural, apartment and hotel rates were unchanged and the lowest long-term rental rate fell from $2.90 to $2.95.")
r(A,'loop',"the lowest long-term rental rate fell from $2.90 to $2.95.","the lowest long-term rental rate fell from $2.95 to $2.90.")
r(A,'loop',"against $3.50 for homeowners (Honolulu Real Property Assessment Division, July 2026).",
  "against $3.50 for the Residential class (Honolulu Real Property Assessment Division, July 2026). From July 1, 2027 the Residential A threshold rises to $1.3 million and a third tier begins.")
r(A,'loop',"TIF: the Nov. 3, 2026 ballot asks voters to let counties issue \"RISE\" (tax increment) bonds repaid from the growth in property tax inside a redevelopment district (SB 3219, 2026). One example is Honolulu's Iwilei district on the rail line, where a 2023 report put the cost of infrastructure for new housing at $670 million (Hawaii Public Radio, Oct. 9, 2026). Approval would divert future property tax growth from county general funds to bondholders and give counties a borrowing route outside general obligation debt.",
  "TIF: voters on Nov. 3, 2026 approved letting the Legislature authorize counties to issue \"RISE\" (tax increment) bonds repaid solely from property tax growth inside a designated district and excluded from county debt limits (SB 3219; implementing Act 31 of 2026). One candidate is Honolulu's Iwilei-Kapalama area on the rail line, where a 2023 state study counted 87 projects costing $666.9 million (Hawaii Public Radio, Oct. 9, 2026). Ratification creates no district or debt by itself; once used, the bonds would divert future increments from county general funds to bondholders.")
r(A,'worked',"With nothing to evade, counties load the burden onto non-owners. Maui's FY2027 rates cut owner-occupied tier 1 to $1.65 per $1,000 and raised non-owner-occupied tier 1 to $6.25. A Nov. 3, 2026 ballot measure would let counties issue \"RISE\" tax increment bonds that divert property tax growth to bondholders (SB 3219).",
  "With no state limit to evade, counties load the burden onto non-owners. Maui's FY2027 rates widened the $1.65 owner-occupied tier and raised non-owner-occupied tier 1 to $6.25. Voters on Nov. 3, 2026 approved \"RISE\" tax increment bonds that can divert property tax growth to bondholders (SB 3219).")
r(A,'reforms',"Dec. 2025: Maui enacted Bill 9, phasing out thousands of short-term rentals in apartment districts after the Lahaina fire, which will move those units out of the highest-taxed vacation rental class.",
  "Dec. 15, 2025: Maui enacted Bill 9 (Ordinance 5909), phasing out transient vacation rental use in apartment districts after the Lahaina fire, by the end of 2028 in West Maui and 2030 elsewhere. It is a land-use law; how many units leave the short-term rental tax class depends on later use and zoning.")
r(A,'reforms',"June 2026: Maui's FY2027 rate resolution lowered owner-occupied rates and raised non-owner-occupied and short-term rental rates, lowering the entry point of the top non-owner-occupied tier to $2.5 million.",
  "May 15, 2026: Maui's FY2027 rate resolution (9-0) widened the lowest owner-occupied tier, cut the top owner rate and raised non-owner-occupied and short-term rental rates, lowering the entry point of the top non-owner-occupied tier to $2.5 million.")
r(A,'reforms',"Nov. 3, 2026 ballot: a legislatively referred constitutional amendment (SB 3219, 2026) would let the Legislature authorize counties to issue \"RISE\" housing infrastructure growth bonds, a form of tax increment financing repaid from increased property tax revenue in a district. The other statewide question concerns Senate action on judicial appointments.",
  "Nov. 3, 2026: voters approved a constitutional amendment (SB 3219, 2026) letting the Legislature authorize county \"RISE\" housing infrastructure growth bonds, 242,255 to 117,758 (61.7% of all ballots cast); implementing Act 31 (SB 3218) was enacted contingent on ratification. The judicial appointments question also passed, and Honolulu voters added a charter Food Security Fund earmark.")
ballot(A,"RISE",rep_note=("SB 3219 (2026).","SB 3219 (2026). Approved, 242,255 to 117,758 (certified)."))
for x in S(A)['tt']:
    if x['o']=='Tax Foundation of Hawaii': x['lv']='State group'
tt(A,"No, we don't have low property taxes",rep_post=("(Maui's mayor sought a $116 million increase for 2026)","(Maui's mayor sought a $116 million increase for 2026; the mayor's own budget comparison shows a $63.9 million, 10.9% rise in property tax revenue over FY2025)"))
res(A,url="https://www.realpropertyhonolulu.com/state-reports/2025",t="Honolulu RPAD, statewide reports (2025)")
res(A,url="https://www.realpropertyhonolulu.com/media/ugxijaid/residential-a-information-rev-june-2025.pdf",t="Honolulu RPAD, Residential A information (June 2025)")
res(A,url="https://www.khon2.com/maui-county-news/bill-9-officially-passes-maui-county-council-phasing-out-thousands-of-short-term-rentals/amp/",t="'One piece of solution': Maui's Bill 9 signed into law (KHON2)")
res(A,url="https://realproperty.honolulu.gov/media/b3pcwo2o/state-report-fy27-final_tax-rates.pdf",t="Honolulu RPAD, FY2027 tax rates for all four counties")
res(A,url="https://files.amlegal.com/pdffiles/Honolulu/ORD25-042.pdf",t="Honolulu Ordinance 25-042 (senior home exemption)")
res(A,url="https://data.capitol.hawaii.gov/sessions/session2026/bills/SB3219_HD2_.pdf",t="SB 3219, HD2 (2026), RISE bonds amendment")
addres(A,"State government","Hawaii Office of Elections, certified statewide results (Nov. 3, 2026)","https://elections.hawaii.gov/wp-content/results/2026%20General/histatewide.pdf")
addres(A,"Bills & legislative documents","SB 3218, HD1 (2026), RISE implementing act (Act 31)","https://data.capitol.hawaii.gov/sessions/session2026/bills/SB3218_HD1_.PDF")
addres(A,"Local government","Honolulu RPAD, FY2026 tax rates for all four counties","https://realproperty.honolulu.gov/media/htpdybum/state-report-fy26-final-tax-rates.pdf")
addres(A,"Local government","Hawaii County, Homeowner Program (3% assessment cap)","https://hawaiipropertytax.com/wp-content/uploads/sites/114/2025/05/Homeowner-Program.pdf")
addres(A,"State government","Hawaii Dept. of Taxation, county surcharge on general excise tax","https://tax.hawaii.gov/geninfo/countysurcharge/")
