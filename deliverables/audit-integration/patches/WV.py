"""WV. Applied (W. Va. Code §§11-8-6f, 11-8-16 and 11-8-17 read on code.wvlegislature.gov): school regular levy
rates roll back statewide to 102% of the prior year's projected aggregate revenue (not the local 101% rule); excess
levy elections must be held at a regularly scheduled primary or general election (a special election only to
synchronize a renewal), so 'special elections' removed; county/municipal excess levies may raise the levying body's
allocated maximum by up to 50%; 'can double school rates' limited to the maximum regular school rate; $140m labeled
a 2023 full-year projection, with the January 2026 tax expenditure estimate of about $158m (audit); Monongalia renewal
79.1% yes (audit); Kanawha 1937 attributed to officials; current charges 32.6%; ballot tense; resources retitled,
dead Lincoln workbooks dropped.
Not applied: national comparison; 'Failed' verdict; chart residuals; Cardinal $7,000-$9,000 school figures and
Senate '98%' (attributed); 42-of-55 count (already attributed to WVPB/WVCBP)."""
from lib import *
A='WV'
fr(A,'rollback',"Regular school levy rates also roll back after appraisal unless the Legislature raises them by act.","Regular school levy rates also roll back after appraisal, statewide, to hold projected school levy revenue to 102% of the prior year's unless the Legislature raises them by act after a hearing.")
fr(A,'rollback',"regular school rates also roll back unless the Legislature raises them.","regular school rates roll back statewide to 102% unless the Legislature raises them.")
fr(A,'schools',"When an appraisal raises revenue, the regular school levy rate is reduced unless the Legislature, after a public hearing, raises it by act.","When an appraisal raises revenue, the regular school levy rate is reduced uniformly statewide to hold revenue to 102% of the prior year's unless the Legislature, after a public hearing, raises it by act.")
fr(A,'supermajority',"may run up to five years and may not exceed the constitutional maximum rates by more than 50%;","may run up to five years and may raise the levying body's maximum regular rate by up to 50%;")
fr(A,'november',"Excess levy and bond elections may be held at primary, general or special elections.","Excess levy elections must be held at a regularly scheduled primary or general election (a special election may only decide whether to move a renewal to one); bond elections follow their own statutes.")
fr(A,'november',"Excess levy and bond elections may also be held at primaries and special elections.","Excess levy elections are held at a regular primary or general election, so many fall in May.")
fr(A,'subsidies',"it allocated $140 million for a full year, about 6.3% of FY2024 collections.","a 2023 projection put the full-year cost at $140 million (about 6.3% of FY2024 collections), and the January 2026 tax expenditure report estimated about $158 million.")
r(A,'notes',"The state repays vehicle property taxes through the income tax, budgeted at about $140 million for a full year.","The state repays vehicle property taxes through the income tax, projected at about $140 million a year in 2023 and estimated at about $158 million in 2026.")
r(A,'loop',"but simple-majority school excess levies can double school rates,","but simple-majority school excess levies can double the maximum regular school rate,")
r(A,'loop',"and it has been in place since 1937.","and officials said it has been in place since 1937.")
r(A,'loop',"Monongalia County (Morgantown) put its school excess levy renewal on the May 12, 2026 ballot.","Monongalia County (Morgantown) voters renewed its school excess levy on May 12, 2026 with 79% in favor.")
r(A,'loop',"the state allocated $140 million for a full year (MetroNews, July 25, 2023),","the state projected $140 million for a full year (MetroNews, July 25, 2023),")
r(A,'loop',"fees and charges are 40% of local own-source revenue.","current charges are 32.6% of local own-source revenue (27% nationally).")
r(A,'worked',"A refundable state credit that repays vehicle property taxes ($140 million for a full year) also counts against West Virginia.","A refundable state credit that repays vehicle property taxes (projected at $140 million for a full year) also counts against West Virginia.")
r(A,'worked',"School excess levies need only a simple majority and can double school rates for up to five years.","School excess levies need only a simple majority and can double the maximum regular school rate for up to five years.")
r(A,'workedSyn',"and can double school rates for up to five years.","and can double the maximum school rate for up to five years.")
r(A,'reforms',"Nov. 3, 2026: no property tax measure is on the statewide ballot; the only statewide measure is the Citizenship Voting Requirement Amendment.","Nov. 3, 2026: no property tax measure was on the statewide ballot; the only statewide measure was the Citizenship Voting Requirement Amendment.")
for o in ["rate-limits-2022-4.xlsx","levy limits 2022.xlsx"]: res(A,old_t=o,drop=True)
for x in S(A)['res']:
    if 'input=144&year=2026' in x['u']: x['t']='SB 144 (2026) bill history'
    if 'input=724&year=2025' in x['u']: x['t']='SB 724 (2025) bill history'
names={'West Virginia Code Section 11-8-6E':'W. Va. Code §11-8-6e (county and municipal rollback)','West Virginia Code Section 11-8-6F':'W. Va. Code §11-8-6f (school levy rollback)','West Virginia Code Section 11-8-6G':'W. Va. Code §11-8-6g','West Virginia Constitution':'West Virginia Constitution','Bill History – West Virginia Legislature Bills':'SB 167 (2026) bill history','truth in taxation 2024.xlsx':'Lincoln Institute: truth-in-taxation laws by state (2024)','voters-in-seven-states-to-decide-13-property-tax-measures-in-2026':'Ballotpedia: voters in seven states to decide 13 property tax measures (Aug. 2026)','22slsstab1.xlsx':'Census Bureau: state and local government finances, FY2022','Income Tax Credits for Property Taxes Paid':'Tax Division: income tax credits for property taxes paid'}
for o,n in names.items(): res(A,old_t=o,t=n)
addres(A,"Bills & legislative documents","W. Va. Code §11-8-16 (excess levy elections)","https://code.wvlegislature.gov/11-8-16/")
