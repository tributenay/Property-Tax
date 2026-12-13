"""FL. Applied: $1.44bn above rollback is all covered governments (counties alone $766.7m); TRIM notice shows last year's taxes,
not taxes at last year's rate; portability test is homestead in one of the three preceding tax years; school levies are outside
the 10% cap (agricultural and other classified use values still apply); 'most' referenda claim replaced by the specific statutes;
Amendment 3 use list is open-ended (debt, pensions, administration, other approved uses); RLE millage differs by district;
second homestead exemption $26,411 above $50,000 for 2026; subsidy total vs $72.09m Amendment 1 component; non-ad valorem
assessments generally appear on the TRIM notice; Broward FY2027 rate 5.6628 (amended Sept. 22), about 5% above rollback;
FGA hotel card corrected (project ~$556.9m, opened Dec. 18, 2025); REC loss path by year; 2025 'House passed' corrected;
official Nov. 3 results (Am. 3 61.98%, Am. 2 58.21%); charges 31.3%; resources.
Not applied: FY2013 chart precision flags (numeric, under 1%); TaxWatch $20bn/$10bn left as the group's attributed estimates."""
from lib import *
A='FL'
# TnT / rollback attribution
fr(A,'tnt',"the property appraiser mails every owner a parcel-specific notice showing taxes at last year's rate, at the rolled-back rate and at each taxing authority's proposed rate, with hearing dates.",
   "the property appraiser mails every owner a parcel-specific notice showing last year's taxes and this year's taxes at the rolled-back rate and at each taxing authority's proposed rate, with hearing dates.")
fr(A,'tnt',"statewide, local operating levies rose 7.9% over 2024 and came in $1.44 billion (4.9%) above what rolled-back rates would have raised (Florida Dept. of Revenue).",
   "statewide, operating levies of counties, cities and independent districts rose 7.9% over 2024 and came in $1.44 billion (4.9%) above what rolled-back rates would have raised; counties alone accounted for $766.7 million (Florida Dept. of Revenue). Schools are excluded from the comparison.")
S(A)['tntOut'][0]="2025: 58 of 67 counties adopted operating millage above the rolled-back rate. Operating levies of counties, cities and independent districts subject to the maximum millage law came in $1.44 billion (4.9%) above rolled-back rates and 7.9% above 2024; counties alone accounted for $766.7 million."
r(A,'loop',"in 2025, 58 of 67 counties adopted rates above the rolled-back rate ($1.44 billion statewide above rollback), each after the required TRIM notices and public hearings.",
  "in 2025, 58 of 67 counties adopted rates above the rolled-back rate, each after the required TRIM notices and public hearings. Counties levied $766.7 million above rollback; with cities and independent districts the total was $1.44 billion.")
r(A,'worked',"yet 58 of 67 counties adopted rates above the rolled-back rate in 2025, raising $1.44 billion above rollback.",
  "yet 58 of 67 counties adopted rates above the rolled-back rate in 2025. Counties raised $766.7 million above rollback, and all covered local governments together $1.44 billion.")
# assessment
fr(A,'assessment',"up to $500,000 of accumulated savings is \"portable\" to a new homestead purchased within three years.",
   "up to $500,000 of accumulated savings is \"portable\" to a new homestead if the owner had a homestead exemption in any of the three preceding tax years (reduced proportionally when downsizing).")
fr(A,'assessment',"increases capped at 10% a year for non-school levies; school taxes use full just value.",
   "increases capped at 10% a year for non-school levies; school levies are outside that cap. Classified uses such as agriculture are assessed at use value.")
fr(A,'assessment',"with up to $500,000 of savings portable.","with up to $500,000 of savings portable to a new homestead.")
# november
S(A)['f']['november'].update(sum="School millage referenda, county millage above the 10-mill cap and local sales surtaxes must go to the November general election in even-numbered years.",
  syn="School millage, county levies above the 10-mill cap and sales surtax votes must be held at the even-year November general election; city levies above the 10-mill cap have no set date.")
fr(A,'november',"Not covered by these sections: municipal voted levies above the 10-mill municipal cap (Fla. Stat. §200.081 sets no election date).",
   "Not covered by these sections: municipal voted levies above the 10-mill municipal cap (Fla. Stat. §200.081 sets no election date). These statutes do not establish what share of all local tax elections fall in November.")
# use restrictions
S(A)['f']['use_restrictions'].update(sum="The general levy is unrestricted, though municipal service taxing units, special districts and voted millage are tied to their purposes, school capital millage (1.5 mills) is restricted to capital uses, and special assessments must confer a special benefit.",
  more="Amendment 3 (approved Nov. 3, 2026) directs county and municipal property tax revenue to public safety, education, infrastructure and natural resources, but its authorized uses also include debt service, retirement obligations, administration and other expenditures the governing body approves unless general law prohibits them, so it is an open list.",
  syn="The general levy is unrestricted; dedicated levies are tied to their purposes. Amendment 3 lists core services but also allows debt, pensions, administration and other approved spending.")
# schools
S(A)['f']['schools'].update(sum="School districts are outside the maximum-millage levy limit and the 10% non-homestead cap, but are bound by Save Our Homes on homesteads, the 10-mill constitutional cap and state-set millage: the Legislature sets the statewide Required Local Effort amount, and the Commissioner of Education calculates each district's required millage, so rates differ by district.",
  more="Amendment 3's larger homestead exemption and 5% cap apply to non-school levies only; the $25,000 school homestead exemption is unchanged.",
  syn="School levies are outside the maximum-millage limit and the 10% cap but bound by Save Our Homes, the 10-mill cap and state-calculated required millage that differs by district.")
# homestead
S(A)['f']['homestead'].update(sum="$25,000 of a homestead's assessed value is exempt from all taxes, and a second exemption on assessed value above $50,000 ($26,411 for 2026, indexed to inflation since 2025 under Amendment 5 of 2024) is exempt from non-school taxes.",
  more="Local options: an additional exemption of up to $50,000 for low-income seniors, and a full exemption for long-time low-income seniors with homes under a value limit; statewide exemptions for qualifying disabled veterans, first responders and others.\nAmendment 3 (approved Nov. 3, 2026) raises the total non-school homestead exemption to up to $150,000 in 2027 and $250,000 in 2028, indexed afterward; owners who were not permanent residents on Dec. 31, 2026 qualify for the larger amount from their fifth exemption year. Full local exemption requires a procedure set by the Legislature and local action.",
  syn="$25,000 of homestead value is exempt from all taxes and a second, indexed exemption ($26,411 in 2026) from non-school taxes. Amendment 3 raises the non-school total to $150,000 in 2027 and $250,000 in 2028.")
# subsidies
fr(A,'subsidies',"The 2026-27 budget provides about $75.2 million for these offsets.",
   "The 2026-27 budget provides about $75.2 million across these offset categories, of which about $72.1 million is the Amendment 1 (2008) offset.")
fr(A,'subsidies',"Local governments in the other 38 counties receive no reimbursement.",
   "Local governments in the other 38 counties receive no reimbursement under these programs, and county distributions do not cover every district in the county.")
S(A)['f']['subsidies']['syn']="The state partly reimburses 29 fiscally constrained counties (about $75 million in 2026-27) for revenue lost to exemptions and assessment caps; other counties get nothing from these programs."
# statewide
S(A)['f']['statewide'].update(more="The Legislature does set the statewide Required Local Effort that every district must levy to receive state formula funds; the resulting millage differs by district, so it is a state-directed local levy, which is why this is coded Partial.",
  syn="The constitution bars a state property tax, yet the Legislature sets a required local school effort, levied at district-specific rates, that every district must meet to receive state formula funds.")
# loop: assessments, charges, Broward, REC
r(A,'loop',"fire, stormwater, solid waste and similar assessments appear on the tax bill but sit outside millage caps and TRIM; CDDs add assessments on new subdivisions.",
  "fire, stormwater, solid waste and similar assessments appear on the tax bill and sit outside millage caps; proposed assessments usually appear on the TRIM notice or in a separate notice (Fla. Stat. §197.3632). CDDs add assessments on new subdivisions and may levy ad valorem taxes with voter approval.")
r(A,'loop',"charges and fees make up 44% of local own-source revenue (U.S.: 34%), and counties add local option sales surtaxes (average 0.98%).",
  "current charges are 31.3% of local own-source revenue (27% nationally), and counties add local option sales surtaxes (weighted average about 0.98%).")
r(A,'loop',"Broward County adopted a $9.2 billion FY2026-27 budget with a countywide general millage of 5.6658, presented as a modest rate cut (Caribbean National Weekly, Sept. 23, 2026); under TRIM a lower rate is still a tax increase whenever it exceeds the rolled-back rate.",
  "Broward County adopted a $9.2 billion FY2026-27 budget at its Sept. 22, 2026 final hearing, amending the countywide general millage to 5.6628 from 5.6658, about 5% above the rolled-back rate; under TRIM that 0.003-mill cut is still advertised as a tax increase.")
r(A,'loop',"and Amendment 3, which the state's Revenue Estimating Conference says would cut local revenue about $12 billion a year.",
  "and Amendment 3, which the Revenue Estimating Conference projected would cut local revenue about $4.9 billion in FY2027-28, $8.7 billion in FY2028-29 and $11.8 billion by FY2031-32 at assumed rates.")
r(A,'worked',"Non-ad valorem assessments for fire and stormwater escape millage caps and TRIM.","Non-ad valorem assessments for fire and stormwater escape millage caps.")
# notes / reforms / results
r(A,'notes',"Amendment 3, approved by 62% of voters on Nov. 3, 2026 (unofficial), is the largest homestead tax cut in the country; it takes effect Jan. 1, 2027.",
  "Amendment 3, approved by 61.98% of voters on Nov. 3, 2026 (official results), is the largest homestead tax cut in the country; it first applies to the 2027 tax roll.")
r(A,'reforms',"the House passed several joint resolutions;","House members filed several joint resolutions for the 2026 session;")
r(A,'reforms',"Unofficial results on Nov. 4 (97% of precincts): approved, 62% yes (4,871,275 to 2,985,223); it takes effect Jan. 1, 2027. Also on the ballot: Amendment 2 (exempt agricultural tangible personal property), which drew 58% yes in unofficial returns, short of the 60% needed.",
  "Official results: approved, 61.98% yes (4,922,977 to 3,020,085); it first applies to the 2027 roll. Also on the ballot: Amendment 2 (exempt agricultural tangible personal property), 58.21% yes (4,547,646 to 3,264,960), short of the 60% needed.")
ballot(A,"Amendment 3",rep_note=("Unofficial result, Nov. 4 (97% of precincts): approved, 62% yes.","Official result: approved, 61.98% yes (4,922,977 to 3,020,085)."))
ballot(A,"Amendment 3",rep_what=("Homeowners who arrive after 2026 start with the current exemption and get the larger one after four years.","Owners who were not permanent residents on Dec. 31, 2026 get the larger exemption from their fifth exemption year."))
ballot(A,"Amendment 2",rep_note=("Unofficial result, Nov. 4 (97% of precincts): 58% yes, short of the 60% needed.","Official result: 58.21% yes, short of the 60% needed."))
# tt cards
tt(A,"Out-of-Control Spending",rep_post=("and Broward County is building a $140 million, 29-story hotel the county will own.",
   "and Broward County is building a $140 million, 29-story hotel the county will own. (The county's FY2022 capital plan put the hotel project at about $557 million, $140 million of it from one transfer; the 801-room hotel opened Dec. 18, 2025.)"))
tt(A,"Real November Ballot Question",rep_post=("legislative fiscal analysis estimates Amendment 3 would cut local revenue by $4.6 billion in the first year and $8.4 billion in the second",
   "early legislative staff estimates put Amendment 3's local revenue loss at $4.6 billion in the first year and $8.4 billion in the second (the later conference estimate: $4.9 billion and $8.7 billion)"))
for x in S(A)['tt']:
    if x['u']=="https://jamesmadison.org/2026-florida-amendment-guide/":
        x['u']="https://jamesmadison.org/the-james-madison-institute-releases-2026-florida-amendment-guide/"
for x in S(A)['ttx']:
    if 'title from URL' in x['ti']: x['ti']='Truth in property taxation can be hard to come by'
# resources
res(A,url="http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&URL=0200-0299/0200/Sections/0200.065.html",t="Fla. Stat. §200.065, method of fixing millage",u="https://www.flsenate.gov/Laws/Statutes/2026/200.065")
res(A,url="http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&URL=1000-1099/1011/Sections/1011.71.html",t="Fla. Stat. §1011.71, district school tax")
res(A,url="https://www.flsenate.gov/Laws/Statutes/2025/200.065",t="Fla. Stat. §200.065 (2025 version, before SB 4-F)")
res(A,url="https://jamesmadison.org/2026-florida-amendment-guide/",t="James Madison Institute releases 2026 Florida Amendment Guide",u="https://jamesmadison.org/the-james-madison-institute-releases-2026-florida-amendment-guide/")
res(A,url="https://www.flcities.com/wp-content/uploads/2026/06/Property-Tax-Legislative-Bill-Summaries-6.4.26.pdf",t="Florida League of Cities, property tax legislative bill summaries (June 4, 2026)")
res(A,url="https://www.caribbeannationalweekly.com/posts/broward-commissioners-approve-92-billion-budget-with-modest-millage-reduction",t="Broward commissioners approve $9.2 billion budget with modest millage reduction (Caribbean National Weekly)")
addres(A,"State government","Florida Division of Elections, official results for constitutional amendments (Nov. 3, 2026)","https://floridaelectionwatch.gov/Amendments")
addres(A,"State government","Florida Dept. of Revenue, Bulletin PTO 26-21 (Amendment 3 implementation)","https://floridarevenue.com/property/Documents/PTO_BUL_26-21.pdf")
addres(A,"State government","Florida Dept. of Revenue, indexed homestead exemption amounts","https://floridarevenue.com/property/Documents/cpi_homestead_exemption.pdf")
addres(A,"State government","Florida Senate, SB 4-F bill summary (2026 Special Session F)","https://www.flsenate.gov/Committees/BillSummaries/2026F/html/4")
addres(A,"Constitution & statutes","2026 constitutional amendments voter booklet (Florida Dept. of State)","https://files.floridados.gov/media/711355/eng-2026-booklet-constitutional-amendpub-updated-20260821.pdf")
addres(A,"Constitution & statutes","Fla. Stat. §190.021, community development district taxes and assessments","https://www.flsenate.gov/Laws/Statutes/2026/190.021")
addres(A,"Local government","Broward County, FY2027 budget announcement","https://webapps.broward.org/NewsRelease/View.aspx?intMessageID=16269")
addres(A,"Local government","Broward County Convention Center expansion and hotel","https://www.broward.org/CCExpansion")
