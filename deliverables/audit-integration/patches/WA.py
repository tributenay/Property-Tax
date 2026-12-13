"""WA. Applied (RCW 84.55.050, 84.55.120 and 84.36.381 read on app.leg.wa.gov): STATUS RECODE tnt No -> Partial:
RCW 84.55.120 requires every taxing district collecting regular levies to hold a public hearing on revenue sources
that considers possible property tax increases, and to authorize any increase by a separate ordinance or resolution
stating it in dollars and percent (the SC-type notice/hearing rule coded Partial elsewhere). Multi-year lid lifts now
run up to 10 years (2026 c 221) and must be voted at a primary or general election; the 40% turnout rule is a
validation alternative (yes votes equal to 60% of 40% of the last general election turnout); veteran rating threshold
falls to 40% (or a total disability rating) for 2027 taxes; library levy about $0.23 per $1,000 and 71.7% yes (audit,
official ballot and county canvass); Initiative 645 failed (58% no, unofficial); current charges 35.9%; resources
retitled, dead Lincoln workbooks dropped.
Not applied: national comparison; 'Failed' verdict; chart residuals; caucus figures (55%, $131.2bn, $5.755bn) kept
attributed; HB 1488 card wording (attributed)."""
from lib import *
A='WA'
S(A)['f']['tnt'].update(s='Partial',sum="No rollback-rate notice. Each taxing district that collects regular levies must hold a public hearing on revenue sources for the next year's budget, including possible increases in property tax revenue, and may raise property tax revenue only by a separate ordinance or resolution stating the increase in dollars and as a percentage of the prior year's levy.",more="New construction, improvements and state-assessed property increases are exempt from the separate-ordinance rule.",a="RCW 84.55.120.",syn="Each district must hold a public hearing on possible property tax increases and adopt any increase by a separate ordinance stating it in dollars and percent. There is no rollback-rate notice.")
fr(A,'levy',"for one year, for up to six years with a stated limit factor, or permanently.","for one or two years, for up to 10 years for stated purposes with a set limit factor (voted at a primary or general election), or permanently.")
fr(A,'supermajority',"need 60% voter approval with turnout of at least 40% of the voters in the last general election; general obligation bonds need the same.","need 60% voter approval, and either turnout of at least 40% of the last general election's voters or yes votes equal to at least 60% of that 40%; general obligation bonds need the same.")
fr(A,'supermajority',"need 60% voter approval with turnout of at least 40% of the last general election's voters;","need 60% voter approval plus a turnout validation test;")
fr(A,'november',"Levy lid lifts and excess levies may be held at special elections on set dates in February, April and August as well as at the November general election.","One- and two-year lid lifts and excess levies may be held at special elections on set dates in February, April and August as well as at the November general election; multi-year lid lifts must be voted at a primary or general election.")
fr(A,'november',"Lid lifts and excess levies may go to voters at elections in February, April, August or November.","Short lid lifts and excess levies may go to voters in February, April, August or November; multi-year lid lifts only at a primary or general election.")
fr(A,'homestead',"and veterans with a service-connected disability rating of at least 80% (or paid at the 100% rate),","and veterans with a service-connected disability rating of at least 80% (40% from the 2027 tax year) or a total disability rating,")
fr(A,'homestead',"including veterans rated 80% or more,","including veterans rated 80% or more (40% from 2027),")
r(A,'loop',"Seattle voters renewed the library levy on Aug. 4, 2026 at $480 million over seven years, about 19 cents per $1,000 in the first year, which KOMO reported doubles the amount sought from taxpayers. It drew about 72% yes in early returns (KNKX).","Seattle voters renewed the library levy on Aug. 4, 2026 at $479.8 million over seven years, about 23 cents per $1,000 beginning in 2027 (official ballot), which KOMO reported doubles the amount sought from taxpayers. It passed with 71.7% yes.")
r(A,'loop',"Lid lifts need only a simple majority and can be permanent.","Lid lifts need only a simple majority, can run up to 10 years for stated purposes and can be permanent.")
r(A,'loop',"fees and charges are 42% of local own-source revenue.","current charges are 35.9% of local own-source revenue (27% nationally).")
r(A,'reforms',"Nov. 3, 2026: no property tax measure is on the statewide ballot. Initiative 645 would repeal the tax on household income over $1 million and bar state and local taxes on individual income.","Nov. 3, 2026: no property tax measure was on the statewide ballot. Voters rejected Initiative 645, which would have repealed the tax on household income over $1 million and barred state and local taxes on individual income (58% no, unofficial).")
for o in ["rate-limits-2022-4.xlsx","levy limits 2022.xlsx"]: res(A,old_t=o,drop=True)
names={'washington-democrats-abandon-property-tax-hike':'Washington Democrats abandon property tax hike (Washington State Standard, April 21, 2025)','voters-in-seven-states-to-decide-13-property-tax-measures-in-2026':'Ballotpedia: voters in seven states to decide 13 property tax measures (Aug. 2026)','22slsstab1.xlsx':'Census Bureau: state and local government finances, FY2022','HB 2049 Washington State Legislature':'HB 2049 (2025) bill history','2049-S.E HBR FBR 25':'ESHB 2049 final bill report (2025)','SB 6162 Washington State Legislature':'SB 6162 (2026) bill history','6162-S.E SBR FBR 26':'ESSB 6162 final bill report (2026)'}
for o,n in names.items(): res(A,old_t=o,t=n)
addres(A,"Constitution & statutes","RCW 84.55.120 (revenue hearing; increase ordinance)","https://app.leg.wa.gov/rcw/default.aspx?cite=84.55.120")
addres(A,"Constitution & statutes","RCW 84.55.050 (levy lid lifts)","https://app.leg.wa.gov/rcw/default.aspx?cite=84.55.050")
addres(A,"Constitution & statutes","RCW 84.36.381 (senior, disabled and veteran exemption)","https://app.leg.wa.gov/RCW/default.aspx?cite=84.36.381")
