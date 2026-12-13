"""OR. Applied: Metro SHS income tax thresholds indexed from tax year 2026 ($128,000/$205,000; $132,000/$211,000 for
2027; checked on Portland Revenue Division page); Preschool for All thresholds stay $125,000/$200,000; HB 4084 described as
a temporary suspension of new data-center authorizations (to 90 days after the 2027 session), per the audit citing the
Business Oregon temporary rule; lot line adjustments redistribute existing MAV (ORS 308.159, checked); disabled veteran
exemption amounts for 2026 ($27,092/$32,512, DOR form per audit); Portland parks levy final 56.01% yes (95,653-75,136,
city auditor per audit); subsidies tooltip no longer treats the whole State School Fund as Measure 50 replacement;
card notes (Metro $700/sq ft is derived, Metro reports $494; Jefferson budget steps; SB 712 'billion' vs DOR $0.53bn
FY2025-26 increase; Metro parks acreage share undocumented); ballot tense; current charges 27.2% (27% U.S.); resources.
Not applied: national comparison; 'Failed' verdict; chart residuals (FY2013); compression/local-option share framing
(site text already accurate); Measure 50 17% (already stated as a counterfactual)."""
from lib import *
A='OR'
fr(A,'assessment',"- lot line adjustments.","- lot line adjustments, which redistribute the existing MAV of the affected parcels (ORS 308.159).")
fr(A,'homestead',"Each amount is 103% of the prior year's, so current amounts are higher.","Each amount is 103% of the prior year's: $27,092 and $32,512 for 2026.")
S(A)['f']['homestead']['syn']="No general or senior exemption. Disabled veterans and their surviving spouses get an assessed value exemption ($27,092 or $32,512 in 2026), and long-deployed Guard and reserve members up to $60,000 base; all rise yearly."
S(A)['f']['subsidies']['syn']="The constitution requires the state to replace school revenue lost to Measure 50 at no less than the 1997-98 amount. The State School Fund meets this within the broader school formula: $11.4 billion of state money for 2025-27, combined with about $5.6 billion of local revenue."
r(A,'loop',"raising about $84 million in its first year (55% yes in election-night returns, OPB).","projected to raise about $84 million in its first year (56.0% yes, official Portland results).")
r(A,'loop',"levies 1% on income above $125,000 for single filers or $200,000 for joint filers","levies 1% on income above $125,000 for single filers or $200,000 for joint filers through 2025, indexed from 2026 ($128,000 and $205,000; $132,000 and $211,000 for 2027),")
r(A,'loop',"- Abatements: HB 4084 (2026) widened enterprise zone property tax abatements and allowed longer ones; data centers no longer qualify.","- Abatements: HB 4084 (2026) widened enterprise zone property tax abatements and allowed longer ones, and suspended new data-center authorizations from June 5, 2026 until 90 days after the 2027 regular session; earlier authorizations stand.")
r(A,'loop',"and charges are 35.1% of local own-source revenue.","and current charges are 27.2% of local own-source revenue (27% nationally).")
r(A,'reforms',"2026: HB 4084 expanded the reach and possible length of enterprise zone property tax abatements and made data centers ineligible (Oregon Realtors 2026 session report).","2026: HB 4084 expanded the reach and possible length of enterprise zone property tax abatements and suspended new data-center authorizations until 90 days after the 2027 regular session.")
r(A,'reforms',"Portland voters renewed the city parks local option levy on Nov. 4, 2025 at $1.40","Portland voters renewed the city parks local option levy on Nov. 4, 2025 (56.0% yes) at $1.40")
r(A,'reforms',"No statewide property tax measure is on the Nov. 3, 2026 ballot (Ballotpedia list checked Oct. 12, 2026).","No statewide property tax measure was on the Nov. 3, 2026 ballot.")
tt(A,"Can't Afford Metro",rep_post=("makes the rest of the region's housing less affordable.","makes the rest of the region's housing less affordable. (The $700 divides $490,000 by an assumed 700 square feet; Metro's 2025 bond report gives $471,407 per unit and $494 per square foot.)"))
tt(A,"Too Big and Too Vague",rep_post=("at $491 million with nothing built.","at $491 million with nothing built. (District tables show $366 million for the 2022 plan, $490.75 million for the 2023 plan and $465.58 million for the 2025 revision.)"))
tt(A,"No on SB 712",rep_post=("mostly benefit private businesses.","mostly benefit private businesses. (DOR reports taxes imposed rose about $0.53 billion in FY2025-26.)"))
tt(A,"Measure 26-225",rep_post=("are closed to the public.","are closed to the public. (Metro's oversight reports do not give a closed-acreage share.)"))
names={'Bills and Laws OrConst':'Oregon Constitution','Oregon Revised Statutes (ors308)':'ORS chapter 308 (assessment)','Oregon Revised Statutes (ors310)':'ORS chapter 310 (tax levies, Measure 5 and 50)','Oregon Revised Statutes (ors280)':'ORS chapter 280 (local option taxes)','Oregon Revised Statutes (ors294)':'ORS chapter 294 (Local Budget Law)','Oregon Revised Statutes (ors255)':'ORS chapter 255 (special district elections)','Oregon Revised Statutes (ors221)':'ORS chapter 221 (cities)','Oregon Revised Statutes (ors203)':'ORS chapter 203 (counties)','Oregon Revised Statutes (ors457)':'ORS chapter 457 (urban renewal)','Oregon Revised Statutes (ors311)':'ORS chapter 311 (collection; senior deferral)','Oregon Revised Statutes (ors307)':'ORS chapter 307 (exemptions)','bills laws ors ors327':'ORS chapter 327 (State School Fund)',
 '83rd Oregon Legislative Assembly':'HB 2321 (2025) staff measure summary','HB2321 2025 Regular Session':'HB 2321 (2025) bill history','Downloads MeasureDocument SJR3':'SJR 3 (2025), text','SJR3 2025 Regular Session':'SJR 3 (2025) bill history','JOINT COMMITTEE ON WAYS AND MEANS':'Joint Ways and Means: State School Fund budget document (2025)','SB5516 2025 Regular Session':'SB 5516 (2025) bill history','2026-Legislative-Report-3.16.2026-FINAL.pdf':'Oregon Realtors: 2026 legislative report',
 'truth in taxation 2024.xlsx':'Lincoln Institute: truth in taxation laws by state (2024)','22slsstab1.xlsx':'Census Bureau: state and local government finances, FY2022','Oregon – Common Sense Institute':'Common Sense Institute Oregon: research index'}
for o,n in names.items(): res(A,old_t=o,t=n)
for o,n in [('Oregon Active Duty Military Service Member•s Exemption Claim, 150-303-084',"Oregon DOR: Active Duty Military Service Member's Exemption Claim (150-303-084)")]:
    for x in S(A)['res']:
        if x['t'].startswith('Oregon Active Duty Military'): x['t']=n
addres(A,"Local government","Portland Revenue Division: SHS and PFA personal income tax thresholds","https://www.portland.gov/revenue/personal-tax")
addres(A,"State government","Business Oregon: enterprise zone temporary rule (2026)","https://www.oregon.gov/biz/Publications/StatutesAndRules/TemporaryRules/123_EZ_Temp2026.pdf")
addres(A,"Local government","Portland City Auditor: Nov. 4, 2025 special election results","https://www.portland.gov/auditor/elections/2025-november-special-election-results")
addres(A,"Local government","Metro affordable housing bond 2025 annual report","https://www.oregonmetro.gov/sites/default/files/2026-06/metro_affordable_housing_bond_2025_annual_report_05.01.2026.pdf")
