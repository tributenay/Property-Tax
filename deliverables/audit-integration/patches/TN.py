"""TN. Applied (Comptroller certified-rate and tax relief pages read): the certified rate is calculated by the assessor
and the jurisdiction's chief executive, reviewed by the State Board of Equalization and formally determined by the
governing body (site said the Board certifies it); proof sent to the Board is the affidavit of publication plus a
certified copy of the rate ordinance; individual bills can rise at the certified rate; relief is a reimbursement in the
first year and a voucher presented with the bill afterward, which the state pays to the collecting jurisdiction;
disabled-veteran relief covers specified service-connected disabilities beyond the 100% category; Mt. Juliet proposal
described as quadrupling the rate (a 300% increase, the site's '400%' confused level and change); Public Chapter 1049
conditions; Amendment 2 passed (66.7% yes, unofficial; also needs a majority of the governor vote, which it cleared);
current charges 38.3%; resources retitled.
Not applied: national comparison; 'Worked' verdict; chart residuals; Beacon's Nashville, Shelby and city percentages
(kept as Beacon's attributed figures); HB 1873 vs HB 2607 wording (site already keeps them separate)."""
from lib import *
A='TN'
f=S(A)['f']
fr(A,'tnt',"After each reappraisal the State Board of Equalization certifies a tax rate that would raise the same revenue as the prior year from existing property (new construction excluded).","After each reappraisal the assessor and the jurisdiction's chief executive calculate a certified tax rate that would raise the same revenue as the prior year from existing property (new construction excluded); the State Board of Equalization reviews it and the governing body formally determines it.")
fr(A,'tnt',"with proof of publication sent to the State Board within 30 days.","then sending the State Board the affidavit of publication and a certified copy of the rate ordinance or resolution.")
fr(A,'tnt',"After each reappraisal the State Board of Equalization certifies a rate that raises the same revenue as last year from existing property.","After each reappraisal each county and city calculates a certified rate, reviewed by the State Board of Equalization, that raises the same revenue as last year from existing property.")
fr(A,'rollback',"Between reappraisals there is no rollback.","Between reappraisals there is no rollback. A home whose value rose faster than the jurisdiction's total can still pay more at the certified rate.")
fr(A,'credits',"veterans with a 100%…","veterans with specified…")
fr(A,'credits',"…service-connected disability (and certain surviving spouses) receive relief on the first $175,000 of market value without an income test.","…service-connected disabilities, including a 100% permanent and total disability, and certain surviving spouses receive relief on the first $175,000 of market value without an income test.")
fr(A,'credits',"and on $175,000 for 100% disabled veterans.","and on $175,000 for qualifying disabled veterans.")
fr(A,'subsidies',"The state pays these amounts to the owners after the tax is paid, so they belong in the credits and rebates row.","In the first year the state reimburses owners after they pay; in later years owners present a relief voucher with their bill, pay the balance and the state reimburses the collecting office. Either way the money follows individual tax bills, so it belongs in the credits row.")
fr(A,'statewide',"Constitutional Amendment #2 on the Nov. 3, 2026 ballot would add to Article II, section 28 a ban on a state property tax on real, personal or mixed property.","Voters approved Constitutional Amendment #2 on Nov. 3, 2026, adding to Article II, section 28 a ban on a state property tax on real, personal or mixed property; local property taxes are unaffected.")
fr(A,'statewide',"A constitutional amendment to ban one led with 66% yes in partial returns from the Nov. 3, 2026 vote.","Voters added a ban on one to the constitution on Nov. 3, 2026 (66.7% yes, unofficial).")
r(A,'loop',"Mt. Juliet approved a 164% increase (down from a 400% proposal),","Mt. Juliet approved a 164% increase (down from a proposal to quadruple the rate),")
r(A,'loop',"Fees and charges are 47% of local own-source revenue.","Current charges are 38.3% of local own-source revenue (27% nationally).")
r(A,'reforms',"Gov. Bill Lee signed a law letting counties and cities refund property taxes owed to a taxpayer in annual installments credited against future taxes, under a written agreement (Bloomberg Tax, May 27, 2026).","Public Chapter 1049 (SB 198/HB 162, May 2026) lets counties and cities settle property tax refunds over $500,000 as credits against the same parcels' future taxes under a signed agreement, completed within ten years, through June 30, 2041.")
r(A,'reforms',"would add a ban on a state property tax to Article II, section 28. In partial unofficial returns (about 35% of votes counted) it led with 66% yes; adoption also requires yes votes from a majority of everyone voting for governor.","added a ban on a state property tax to Article II, section 28. It passed with 66.7% yes in unofficial returns (about 1.33 million votes), above the required majority of everyone voting for governor.")
ballot(A,'Amendment 2',note="Passed: 66.7% yes (unofficial, about 1.33 million yes votes), clearing the required majority of all votes cast for governor.")
names={'Certified Tax Rate':'Comptroller: property tax reappraisal and certified tax rate','Levy a Tax Rate in Excess of the Certified Tax Rate':'UT CTAS: levying a rate above the certified tax rate','Where do I apply? Contact your county trustee to apply.':'Tax relief brochure, 2026 program (Grainger County Trustee)','voters-in-seven-states-to-decide-13-property-tax-measures-in-2026':'Ballotpedia: voters in seven states to decide 13 property tax measures (Aug. 2026)','2025 PD Book Covers':'Tennessee Farm Bureau: 2026 constitutional amendments','truth in taxation 2024.xlsx':'Lincoln Institute: truth-in-taxation laws by state (2024)','22slsstab1.xlsx':'Census Bureau: state and local government finances, FY2022','Bill Information - Tennessee General Assembly':'HB 2607 (2026) bill history'}
for o,n in names.items(): res(A,old_t=o,t=n)
addres(A,"State government","Comptroller: property tax relief program and vouchers","https://comptroller.tn.gov/office-functions/pa/property-taxes/property-tax-programs/tax-relief")
addres(A,"Bills & legislative documents","HB 162 / Public Chapter 1049 (2026) bill history","https://wapp.capitol.tn.gov/apps/BillInfo/Default?BillNumber=HB0162&GA=114")
addres(A,"News","Tennessee voters approve Amendment 2 (Nov. 2026)","https://www.wsmv.com/2026/11/04/tn-constitutional-amendment-2-which-prohibits-state-imposing-property-tax-passes/")
