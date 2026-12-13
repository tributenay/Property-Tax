"""SD. Applied (enrolled SB 216, SB 96 and SB 21 session laws, enrolled HB 1051, SDCL 10-12-43 and two DOR pages read):
SB 216 growth allowance is 3% for taxes payable 2027-31 (site said 2%), plus the 40% home-improvement exclusion;
school opt-outs may be referred by board resolution as well as petition, with the election by Oct. 1; rate text no
longer calls the owner-occupied school levy lowest (2022 ag levy was lower); 2027 HB 1051 levies added; opt-out
notice described under truth in taxation (status stays No); disabled/paraplegic veteran exemptions and the 70+
deferral added; SB 96 residual credit to other classes and six adopting counties (DOR Nov. 2026); SB 21 repeal of
the ch. 10-18A property tax refund; $110m labeled an estimate; 2024 reform line corrected (no SD abolition measure
was on the 2024 ballot; Referred Law 21 concerned pipelines); Amendment L rejected (unofficial 42.4% yes);
resources (both dead Lincoln workbooks dropped).
Not applied: national comparison; 'Partly' verdict; chart residuals; Sioux Falls 7.13->5.36 mill projection (one
district notice, not loaded); 2026 maxima from the audit (only 2027 values read in HB 1051)."""
from lib import *
A='SD'
fr(A,'levy',"changes, which since 2025 may add no more than 2% or the percentage that growth adds to value, whichever is less.","changes; for taxes payable 2027 through 2031 that growth allowance may add no more than 3%. Additions to an existing owner-occupied home that raise its value by 40% or less do not count as growth.")
fr(A,'levy',"plus growth from improvements of up to 2%.","plus growth from improvements of up to 3% (2027-2031).")
fr(A,'rate',", with the owner-occupied rate lowest (in 2022:"," (in 2022:")
fr(A,'rate',"per $1,000 of taxable value). Schools","per $1,000 of taxable value). HB 1051 (2026) sets the 2027 maxima at 1.051 mills on agricultural property, 0.669 on owner-occupied homes and 4.867 on other property. Schools")
fr(A,'rate',"(3.153 mills on owner-occupied homes in 2022)","(0.669 mills on owner-occupied homes from 2027)")
S(A)['f']['rate']['a']="S.D. Codified Laws §§10-12-2, 10-12-42 (HB 1051, 2026)."
S(A)['f']['tnt'].update(sum="No truth-in-taxation notice. A school opt-out must be published twice under the heading \"ATTENTION TAXPAYERS: NOTICE OF PROPERTY TAX INCREASE OF $\" with the annual amount and the right to refer it, and from 2026 tax bills must point to a state property tax website (HB 1258).",a="S.D. Codified Laws §10-12-43; HB 1258 (2026).",syn="No truth-in-taxation notice. School opt-outs must be published as a notice of property tax increase, and tax bills point to a state property tax website.")
fr(A,'supermajority',"subject to referendum on petition;","which the board itself may refer to voters or residents may refer by petition of 5% of registered voters;")
fr(A,'supermajority',"which residents may refer to voters by petition.","which the board or a petition may send to voters.")
fr(A,'november',"Opt-out referendums are held at elections called after a petition, on dates set by the taxing district.","Opt-out referendums are held at elections called after a petition or board referral, on dates set by the taxing district; a school opt-out election must be held by Oct. 1 of the year before the taxes are payable.")
fr(A,'november',"Opt-out referendums are held at elections called after a petition, on dates each taxing district sets.","Opt-out referendums are held on dates each taxing district sets; school opt-out elections must come by Oct. 1.")
fr(A,'schools',"by a two-thirds board vote, which residents can refer to an election by petition,","by a two-thirds board vote, which the board or a petition can refer to an election,")
fr(A,'homestead',"Owners 65 and older or disabled with incomes below set limits may freeze their assessed value.","Owners 65 and older or disabled with incomes below set limits may freeze their assessed value. Qualifying permanently and totally disabled veterans and surviving spouses may exempt up to $200,000 of assessed value, and certain paraplegic veterans are fully exempt. Owners 70 and older may defer taxes under the \"homestead exemption,\" a lien repaid on sale.")
fr(A,'credits',"SB 96, signed March 12, 2026, lets each county adopt a sales tax of up to 0.5% whose revenue offsets homeowners' county property taxes.","SB 96, signed March 12, 2026, lets each county adopt a gross receipts tax of up to 0.5% on the sales tax base whose revenue offsets homeowners' county property taxes. Six counties (Custer, Fall River, Lawrence, Lincoln, Meade and Pennington) adopted it effective Jan. 1, 2027.")
fr(A,'credits',"It is a local option, and other classes of property get no credit. There is no statewide circuit breaker.","Both figures are estimates. Once the homeowner county levy is fully offset, any excess revenue credits agricultural and other property. SB 21 (2026) repealed the state's property tax refund for low-income seniors and disabled residents (ch. 10-18A); a sales tax refund remains, capped at $500 for one person and $1,000 for larger households.")
fr(A,'credits',"It is a local option; other property gets no credit.","Six counties adopted it for 2027; revenue beyond the homeowner levy credits other property.")
fr(A,'subsidies',"about $110 million a year;","an estimated $110 million a year;")
r(A,'loop',"and voters see an opt-out only when residents force an election by petition.","and voters see an opt-out only when the board refers it or residents force an election by petition.")
r(A,'loop',"A two-thirds board vote is enough; an election follows only if petitioners collect signatures from 5% of registered voters within 20 days of publication.","A two-thirds board vote is enough; an election follows only if the board refers it or petitioners collect signatures from 5% of registered voters within 20 days of publication.")
r(A,'loop',"SB 245 (2026) uses about $110 million a year","SB 245 (2026) uses an estimated $110 million a year")
r(A,'worked',"which voters see only if residents petition for an election.","which voters see only if the board refers it or residents petition for an election.")
r(A,'worked',"will spend about $110 million a year","will spend an estimated $110 million a year")
r(A,'workedSyn',"that reaches voters only on petition.","that reaches voters only on referral or petition.")
r(A,'reforms',"1995: levy limits and opt-outs. 2024: voters rejected Initiated Measure 21, which would have abolished property taxes.","1995: levy limits and opt-outs.")
r(A,'reforms',"2025: SB 216 limited growth in counties' total owner-occupied assessed value to 3% a year (taxes payable 2027-2031) and tightened the levy limit's growth allowance.","2025: SB 216 limited growth in counties' total owner-occupied assessed value to 3% a year (taxes payable 2027-2031) and capped the levy limit's growth allowance at 3% for the same years.")
r(A,'reforms',"Nov. 3, 2026: no property tax measure is on the ballot. The Secretary of State lists four legislative amendments (I through L); Amendment L would require 60% voter approval for future constitutional amendments.","Nov. 3, 2026: no property tax measure was on the ballot. Voters rejected Amendment L, which would have required 60% approval for future constitutional amendments (unofficial: 42.4% yes).")
r(A,'reforms',"was approved for circulation Nov. 3, 2025 and did not reach the ballot.","was approved for circulation Nov. 3, 2025 and did not reach the ballot. Nov. 2026: six counties adopted the SB 96 county tax for 2027.")
for o in ["levy limits 2022.xlsx","rate-limits-2022-4.xlsx"]: res(A,old_t=o,drop=True)
names={'216C Amendment':'SB 216 (2025), Senate amendment 216C','governor-signs-bills-reduce-homeowner-property-taxes-higher-sales-taxes':'Governor signs bills to reduce homeowner property taxes with higher sales taxes (SD Searchlight)','22slsstab1.xlsx':'Census Bureau: state and local government finances, FY2022','Bills ActionLog 26534':'HB 1323 (2026) action log','PRESS RELEASE FOR IMMEDIATE RELEASE':'Comprehensive Property Tax Task Force recommendations (Oct. 24, 2025)','Potential Ballot Questions: South Dakota Secretary of State':'Secretary of State: 2026 ballot questions'}
for o,n in names.items(): res(A,old_t=o,t=n)
addres(A,"Bills & legislative documents","SB 216 (2025), enrolled","https://mylrc.sdlegislature.gov/api/Documents/284483.pdf")
addres(A,"Bills & legislative documents","SB 96 (2026), session law","https://mylrc.sdlegislature.gov/api/Documents/SessionLaw/306478.pdf?Year=2026")
addres(A,"Bills & legislative documents","SB 21 (2026), session law","https://mylrc.sdlegislature.gov/api/Documents/SessionLaw/305067.pdf?Year=2026")
addres(A,"Bills & legislative documents","HB 1051 (2026), enrolled","https://mylrc.sdlegislature.gov/api/Documents/Bill/306737.pdf?Year=2026")
addres(A,"State government","SDCL §10-12-43 (school opt-outs)","https://sdlegislature.gov/Statutes/10-12-43")
addres(A,"State government","Department of Revenue: property tax relief programs","https://dor.sd.gov/individuals/taxes/property-tax/relief-programs/")
addres(A,"State government","Department of Revenue: six counties implement property tax cut (Nov. 2026)","https://dor.sd.gov/newsroom/six-counties-implement-governor-rhoden-s-property-tax-cut/")
addres(A,"State government","Secretary of State: Nov. 3, 2026 ballot question results","https://electionresults.sd.gov/resultsSW.aspx?type=BQ")
