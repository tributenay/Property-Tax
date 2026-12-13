"""MD. Applied: Talbot's charter cap is 2% (plus a voter-approved extra cent per $100 in each of 12 years from FY2022 and a
school supplement), not 'lesser of 2% or CPI'; Prince George's 1978 TRIM capped total collections, and the $0.96 rate cap
comes from a 1984 $2.40 limit restated at full value in FY2002; constant yield dates to 1977; the 'five repeals' count is
attributed to one researcher; phase-in covers real property (business personal property is reported annually); disabled
veteran exemption requires 100% service-connected permanent disability; credit income and net-worth limits; enterprise zone
schedule; school MOE wording and 'largest part of every county budget' softened; school rate receipts are dedicated
(no diversion shown); the $102m is the net of the credit removal and income tax changes combined; Montgomery's charter
caps apply to all taxable property (only the homestead credit is owner-only); 155 of 157 municipalities levy property tax,
Baltimore City is one of the 157; drainage districts relabeled; charter tax measures do reach voters; Bill 47-26 (Nov. 17);
cards: 44% vs ~41.6% budget-to-budget, Tax Foundation's 2.66% is collections/AGI, Renew Baltimore court reasoning and
signature count attributed; MPPI 2023 release replaces 'none found'; resources.
Not applied: national comparison +25.99%/-0.52% (site-wide U.S. series kept); chart residuals (numeric)."""
from lib import *
A='MD'
fr(A,'levy',"Talbot and Wicomico (lesser of 2% or CPI), Prince George's (general rate capped at $0.96…","Wicomico (lesser of 2% or CPI), Talbot (2% on the existing base, plus a voter-approved extra cent per $100 in each of 12 years from FY2022), Prince George's (general rate capped at $0.96…")
fr(A,'levy',"…per $100, the 1978 \"TRIM\" limit; special taxing districts","…per $100: voters' 1978 \"TRIM\" amendment froze total collections at the FY1979 level, and a 1984 amendment replaced it with a $2.40 rate limit on the then 40% assessment basis, restated as $0.96 at full value in FY2002; special taxing districts")
fr(A,'levy',"so revenue now rises with assessments with no vote at all.","so revenue can rise with assessments without an override vote (the ordinary budget and rate resolutions are still adopted each year).")
fr(A,'levy',"Montgomery adopted a 4.7-cent rate increase for FY2024 on a 7-4 vote,","Talbot first used it in FY2013, Prince George's in FY2016, Anne Arundel in FY2020 and Montgomery in FY2024, when Resolution 20-193 set a 4.7-cent school rate on a 7-4 vote,")
fr(A,'assessment',"Assessment phase-in (all property): every property is reassessed once every three years,","Assessment phase-in (real property, including rental and commercial; business personal property is reported annually): real property is reassessed once every three years,")
fr(A,'rate',"Prince George's County's charter caps its general rate at $0.96 per $100; the county levies $1.00 (2026-27) under the state's school-funding exception.","Prince George's County's charter caps its general rate at $0.96 per $100 (the 1984 limit restated at full value); the county has levied $1.00 since FY2016, the extra 4 cents dedicated to schools under the state's school-funding exception.")
S(A)['f']['rate']['a']=S(A)['f']['rate']['a'].replace("Prince George's County Charter (TRIM, 1978);","Prince George's County Charter (TRIM, 1978; rate limit, 1984);")
fr(A,'tnt',"The 1979 constant yield tax rate law required","The constant yield tax rate law (1977) required")
fr(A,'tnt',"The notice goes in a newspaper and on the government's website;","The notice goes in a newspaper and on the government's website (or a public physical location if it has none);")
fr(A,'tnt',"Maryland is one of five states that have repealed truth in taxation.","one comparative study counts Maryland among five states that repealed truth in taxation from 1995 to 2023 (Um, 2024).")
fr(A,'november',"Counties set property tax rates by ordinance; there are no local property tax referenda.","Counties set property tax rates through annual budget proceedings, with no referendum on the rate itself.")
fr(A,'november',"Charter amendments, including tax limits, go on general election ballots.","Charter amendments, including tax limits, go on general election ballots (Montgomery's 2020 Question A passed with 299,720 votes, 62.5%).")
fr(A,'schools',"The 2012 law exempts school funding from every charter limit, and the maintenance-of-effort rule requires counties to keep raising school funding as enrollment grows.","The 2012 law lets a county exceed a charter limit for its approved school budget, with the added revenue dedicated to schools. Maintenance of effort and the Blueprint's required local share set a floor based on the prior year's per-pupil funding and enrollment, with waivers and penalties.")
fr(A,'homestead',"Disabled veterans and their surviving spouses are fully exempt (Space Force members added in 2026).","Veterans with a 100% service-connected permanent disability rating, and qualifying surviving spouses, are fully exempt on their dwelling (Space Force members added in 2026).")
fr(A,'homestead',"disabled veterans and their surviving spouses are fully exempt,","veterans rated 100% service-connected disabled and their surviving spouses are fully exempt,")
fr(A,'credits',"with income and net-worth limits; counties may add supplements.","with limits of $60,000 income and $200,000 net worth (excluding the home and qualifying retirement assets) in 2026; counties may add supplements.")
fr(A,'credits',"Renters' Tax Credit: a state-funded refund for low-income renters (60+, disabled or with dependents);","Renters' Tax Credit: a state-funded refund of up to $1,000 for low-income renters (60+, disabled or with dependents);")
fr(A,'subsidies',"the state reimburses local governments for 50% of a 10-year credit on qualifying real property improvements inside designated enterprise zones;","the state reimburses local governments for 50% of a 10-year credit (80% of the tax on the assessment increase for five years, then 70% down to 30%) on qualifying real property improvements inside designated enterprise zones;")
r(A,'notes',"Five counties have charter limits, which state law voids for school spending;","Five counties have charter limits, which state law lets them exceed for school budgets;")
r(A,'juris',"157 municipalities, which levy their own rates on top of county taxes;","157 municipal governments, Baltimore City among them; 155 report property tax revenue, levied on top of county taxes (Baltimore City has no surrounding county);")
r(A,'juris',"(104 public drainage associations, most funded by benefit assessments)","(104 drainage and flood-control districts, generally funded by benefit assessments)")
r(A,'jnote',"Municipalities levy their own rates on top of county taxes.","Most municipalities levy their own rates on top of county taxes.")
r(A,'loopSum',"Partly, and only for owner-occupied homes.","Partly; the strongest protection, the homestead credit, covers only owner-occupied homes.")
r(A,'loop',"Only for owner-occupied homes. The homestead credit binds","The homestead credit protects only owner-occupied homes and binds")
r(A,'loop',"if the money goes to schools, the largest part of every county budget;","if the money goes to schools, often the largest county function;")
r(A,'loop',"Montgomery's council adopted a 4.7-cent increase for FY2024 by 7-4 despite a charter rule requiring a unanimous vote, and county departments outside the schools received large increases the same year.","Montgomery's council adopted a 4.7-cent school rate for FY2024 by 7-4 despite a charter rule requiring a unanimous vote; other departments also received larger appropriations that year, though the school-rate receipts were dedicated to schools.")
r(A,'loop',"Talbot: the county with the tightest rules (a 2%-or-CPI revenue cap and a 0% homestead cap) raised its rate every year from $0.7434 per $100 in 2023-24 to $0.8180 in 2026-27 (SDAT).","Talbot: the county with the tightest rules (a 2% revenue cap and a 0% homestead cap) raised its rate every year from $0.7434 per $100 in 2023-24 to $0.8180 in 2026-27 (SDAT), using the 2% allowance, the voter-approved extra cent and a school supplement.")
r(A,'loop',"for FY2027 Montgomery repealed the $692 Income Tax Offset Credit received by about three-quarters of county homeowners (more than 190,000 households), a net $102 million homeowner tax increase ($140 million gross).","for FY2027 Montgomery set the $692 Income Tax Offset Credit to $0 (Resolution 20-1143), a credit received by about three-quarters of county homeowners (more than 190,000 households), worth about $140 million gross; a commentator's $102 million figure is the net of that change and the new progressive income tax brackets combined.")
r(A,'loop',"One resident reported a 25% rise in his 2026 bill,","One commentator reported a 25% rise in his own 2026 bill,")
r(A,'loop',"Truth in taxation repealed: until 2023","Truth in taxation narrowed: until 2023")
r(A,'worked',"For FY2027 Montgomery repealed its $692 Income Tax Offset Credit, a net $102 million homeowner tax increase that left the rate unchanged and so skipped the unanimity rule.","For FY2027 Montgomery set its $692 Income Tax Offset Credit to $0, about $140 million gross, which left the rate unchanged and so skipped the unanimity rule.")
r(A,'reforms',"1978: Prince George's TRIM charter amendment capped the county rate.","1977: constant yield tax rate law enacted. 1978: Prince George's TRIM charter amendment froze county property tax collections; a 1984 amendment replaced it with a rate limit.")
r(A,'reforms',"Montgomery repealed its $692 Income Tax Offset Credit for FY2027 (net $102 million homeowner increase).","Montgomery set its $692 Income Tax Offset Credit to $0 for FY2027 (about $140 million gross).")
r(A,'reforms',"No statewide Maryland property tax measure is on the Nov. 3, 2026 ballot.","No statewide Maryland property tax measure was on the Nov. 3, 2026 ballot. On Nov. 17, 2026 Montgomery enacted Bill 47-26, revising its separate means-tested county supplement (income cutoff $106,800, net worth $255,400) from July 1, 2027; it does not restore the $692 credit.")
tt(A,"Stop the Spend Initiative Submits",rep_post=("\"County spending rose over 44% in the past 8 years.\"","\"County spending rose over 44% in the past 8 years.\" (The committee gave no endpoints; approved all-funds operating budgets rose about 41.6%, from $5.581 billion in FY2019 to about $7.9 billion in FY2027.)"))
tt(A,"Two Virginia Income Tax Proposals",rep_post=("notes that Maryland adds local income taxes averaging 2.66% to the state rate (Kentucky 1.39%),","notes that Maryland's local income tax collections equal 2.66% of AGI (Kentucky 1.39%), an average effective rate the author adds to the state rate, not a statutory marginal rate;"))
tt(A,"no baby bonus",rep_post=("from 2.248% to 1.2% over seven years. The Maryland Supreme Court upheld lower-court rulings that the measure conflicts with state law,","from $2.248 to $1.20 per $100 over seven years. The Maryland Supreme Court upheld its removal, holding that a charter provision compelling successive rate cuts conflicts with the city council's annual rate-setting duty,"))
tt(A,"no baby bonus",rep_post=("who signed a petition.\"","who signed a petition\" (the committee's count, not a certified valid total)."))
for x in S(A)['ttSilent']:
    if x['t'].startswith('Maryland Public Policy Institute'):
        x['t']="Maryland Public Policy Institute (free-market think tank): no dedicated property tax study since 2021 was found; its June 2023 poll release discusses Montgomery property tax increases and education costs."
        x['u']="https://www.mdpolicy.org/library/doclib/2023/06/Poll-Results-Kirwan-Tax-June-2023.pdf"
res(A,url="https://mgaleg.maryland.gov/2012rs/fnotes/bil_0000/sb0740.pdf",t="SB 740 (2012) fiscal note")
res(A,url="https://mgaleg.maryland.gov/2012rs/fnotes/bil_0008/sb0848.pdf",t="SB 848 (2012) fiscal note, school exception to charter limits")
res(A,old_t="montgomery-county-ballot-questions-―-on-property-taxes-council-makeup-explained",t="Montgomery County 2020 ballot question results (official)",u="https://elections.maryland.gov/elections/archive/2020/results/General/gen_qresults_2020_4_16_1.html",ty="State government")
res(A,url="https://dls.maryland.gov/pubs/prod/NoPblTabPDF/2026HomesteadPropertyTaxCredit.pdf",t="DLS, homestead property tax credit tables (FY2025-27)")
res(A,url="https://www.lincolninst.edu/app/uploads/2024/12/assessment_limits_2022-3.xlsx",t="Lincoln Institute, assessment limits summary tables (2022)")
res(A,url="https://www2.census.gov/programs-surveys/gov-finances/tables/2022/22slsstab1.xlsx",t="Census Bureau, 2022 state and local government finances")
res(A,url="https://mgaleg.maryland.gov/mgawebsite/Laws/StatuteText?article=gtp&section=6-308&enactments=false",t="Md. Code, Tax-Prop. §6-308, rate increase notice and hearing")
res(A,url="https://mgaleg.maryland.gov/mgawebsite/Laws/StatuteText?article=gtp&section=2-205&enactments=false",t="Md. Code, Tax-Prop. §2-205, constant yield rate")
res(A,url="https://mgaleg.maryland.gov/2023RS/fnotes/bil_0004/sb0114.pdf",t="SB 114 (2023) fiscal note")
res(A,url="https://mgaleg.maryland.gov/2025RS/fnotes/bil_0003/hb0133.pdf",t="HB 133 (2025) fiscal note")
res(A,url="https://storage.pardot.com/153411/1721770738w2cOfbLK/Um_WP24YU1.pdf",t="Um, truth-in-taxation working paper (Lincoln Institute, 2024)")
res(A,url="https://www.lincolninst.edu/app/uploads/2024/10/truth_in_taxation_2024.xlsx",t="Lincoln Institute, truth in taxation summary tables (2024)")
res(A,old_t="2025-2026 TAX RATES & HOMESTEAD CREDIT CAPS",t="SDAT tax rates and homestead credit caps, 2025-26")
res(A,old_t="Tax Rates 2023-2024 - Tax Table July 2023",t="SDAT tax rates, 2023-24")
res(A,url="https://www.elections.maryland.gov/elections/2026/general_ballots/Cecil.pdf",t="Maryland State Board of Elections, 2026 general election sample ballot (Cecil)")
# dropped: Talbot County URL returned 404 at final link check
# dropped: Talbot County URL returned 404 at final link check
addres(A,"Local government","Prince George's County, FY2025 approved operating budget (revenue history)","https://www.princegeorgescountymd.gov/sites/default/files/media-document/FY%20%202025%20Approved%20Operating%20Budget.pdf")
addres(A,"Local government","Montgomery County Resolution 20-1143 (Income Tax Offset Credit, FY2027)","https://apps.montgomerycountymd.gov/ccllims/DownloadFilePage?FileName=12830_1_26811_Resolution_20-1143_Adopted_20260521.pdf")
addres(A,"Local government","Montgomery County Bill 47-26 (enacted Nov. 17, 2026)","https://apps.montgomerycountymd.gov/ccllims/DownloadFilePage?FileName=2934_1_27143_Bill_47-26_Enacted_20261117.pdf")
addres(A,"Local government","Montgomery County Council minutes, May 25, 2023","https://www.montgomerycountymd.gov/COUNCIL/Resources/Files/agenda/col/2023/20230525/minutes-05252023.pdf")
addres(A,"Constitution & statutes","Md. Code, Educ. §5-235, local school funding","https://mgaleg.maryland.gov/2026RS/Statute_Web/ged/5-235.pdf")
addres(A,"Bills & legislative documents","SB 204 (2025), Chapter 230","https://mgaleg.maryland.gov/2025rs/Chapters_noln/CH_230_sb0204t.pdf")
addres(A,"State government","Board of Public Works, FY2027 state property tax rate","https://bpw.maryland.gov/Documents/State%20Tax%20Rate/2027%20-%20State%20Tax%20Rate.pdf")
addres(A,"Courts","Maryland Supreme Court opinion, Renew Baltimore charter amendment (2025)","https://www.mdcourts.gov/data/opinions/coa/2025/35a23.pdf")
