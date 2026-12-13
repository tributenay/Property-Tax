"""VT. Applied (enacted Act 169 read): excess-spending threshold stays 118% for FY2027 and steps down to 115.5% in FY2028
through 112.5% in FY2032 (Secs. 6-7); circuit breaker threshold ($47,000 to $50,000) and maxima ($5,600/$2,400 to
$6,000/$2,600) apply from FY2028 (Sec. 16(e)); renter cap $3,250 is for claim year 2027 only; '$104.9 million' split
into $100.9 million to the Education Fund and $4 million for the renter expansion (JFO, via audit); '$115 million'
labeled as the December forecast; Act 170 contingency wording corrected (follow-up legislation, not separate acts in
2027 and 2028); reappraisal wording; first-since-1997 limited to the $47,000 threshold; Proposals 3 and 4 passed;
empty card title filled; resources retitled.
Not applied: national comparison; 'Failed' verdict; chart residuals; July JFO 3.84% payment growth (not loaded);
Fiscal Alliance '30% faster' and the 3.4:1 staffing ratio (attributed)."""
from lib import *
A='VT'
fr(A,'spending',"Act 170 (2026) moved the start to July 1, 2029 (FY2030) and made the formula and the statewide tax rate contingent on further legislation in 2027 and 2028.","Act 169 (2026) lowers the excess spending threshold in steps from 115.5% in FY2028 to 112.5% in FY2032. Act 170 (2026) moved the formula's start to July 1, 2029 (FY2030) and made it and the statewide tax rate contingent on two reports and enacted follow-up legislation.")
fr(A,'assessment',"Towns reappraise when ordered,","Towns reappraise on a state-supervised cycle or when ordered,")
fr(A,'assessment',"towns reappraise when ordered,","towns reappraise on a state-supervised cycle or when ordered,")
fr(A,'schools',"The excess spending threshold (118% of the inflation-adjusted statewide average per pupil) is the only standing check.","The excess spending threshold (118% of the inflation-adjusted statewide average per pupil, falling to 112.5% by FY2032 under Act 169) is the only standing check.")
fr(A,'credits',"Act 169 of 2026 (H.949) raised the income level for the fullest credits from $47,000 to $50,000, the first update to the circuit breaker since 1997, and raised the maximum renter credit from $2,500 to $3,250 for one year.","Act 169 of 2026 (H.949) raises the income level for the fullest credits from $47,000 to $50,000 (the first change to that level since 1997) and the maximums to $6,000 and $2,600, from FY2028, and raises the maximum renter credit from $2,500 to $3,250 for claim year 2027 only.")
fr(A,'subsidies',"and $104.9 million for FY2027, which held the average FY2027 bill increase to about 3.5% under Act 169 of 2026 (H.949).","and $104.9 million of one-time money for FY2027 ($100.9 million to the Education Fund to lower rates and $4 million for the one-year renter credit expansion), which held the average FY2027 bill increase to about 3.5% under Act 169 of 2026 (H.949).")
fr(A,'subsidies',"$118 million for FY2026 and $104.9 million for FY2027,","$118 million for FY2026 and $100.9 million for FY2027,")
r(A,'notes',"The state used $104.9 million of one-time money to hold the FY2027 average education tax increase to about 3.5%.","The state used $100.9 million of one-time money to hold the FY2027 average education tax increase to about 3.5%.")
r(A,'loop',"with school districts adding $115 million in education spending and per-pupil spending up 6.8%.","with a forecast of $115 million in added education spending and per-pupil spending up 6.8%.")
r(A,'loop',"State money: the Legislature then spent $104.9 million of one-time General Fund money to hold","State money: the Legislature then put $100.9 million of one-time General Fund money into the Education Fund (part of a $104.9 million package that also expanded the renter credit) to hold")
r(A,'loop',"and made both contingent on more legislation in 2027 and 2028;","and made both contingent on enacted follow-up legislation;")
r(A,'loop',"High threshold: the excess spending check applies only above 118% of the statewide average per pupil,","High threshold: the excess spending check applies only above 118% of the statewide average per pupil (stepping down to 112.5% by FY2032),")
r(A,'worked',"One-time state buy-downs of $118 million for FY2026 and $104.9 million for FY2027 also count against Vermont.","One-time state buy-downs of $118 million for FY2026 and $100.9 million for FY2027 also count against Vermont.")
r(A,'worked',"How localities get around it: School districts added $115 million in education spending for FY2027.","How localities get around it: The December 2025 forecast had school districts adding $115 million in education spending for FY2027.")
r(A,'reforms',"used $104.9 million of one-time General Fund money to buy down rates and raised the circuit breaker income level from $47,000 to $50,000.","used $100.9 million of one-time General Fund money to buy down rates, expanded the renter credit for one year and, from FY2028, raises the circuit breaker income level from $47,000 to $50,000 and lowers the excess spending threshold in steps to 112.5%.")
r(A,'reforms',"and made it and the statewide tax rate contingent on legislation in 2027 and 2028.","and made it and the statewide tax rate contingent on enacted follow-up legislation.")
r(A,'reforms',"Nov. 3, 2026 ballot: no property tax measure. Voters decide Proposal 3 (right to collective bargaining) and Proposal 4 (equal protection).","Nov. 3, 2026 ballot: no property tax measure. Voters approved Proposal 3 (right to collective bargaining) and Proposal 4 (equal protection).")
for x in S(A)['tt']:
    if x['u']=="https://fiscalalliancefoundation.org/vermont.html": x['ti']="Vermont issue page"
names={'Act No. 73 Page 1 of 3':'Act 73 (2025) summary','Property Tax Credit | Department of Taxes':'Department of Taxes: property tax credit','Home Page | Agency of Education':'Agency of Education: statewide education property tax','truth in taxation 2024.xlsx':'Lincoln Institute: truth-in-taxation laws by state (2024)','22slsstab1.xlsx':'Census Bureau: state and local government finances, FY2022','Education Transformation':'Agency of Education: education transformation','Page 1 of 18 No. 169. An act relating to homestead property tax yields, the':'Act 169 (2026), as enacted (H.949)','Vermont — Fiscal Alliance Foundation':'Fiscal Alliance Foundation: Vermont issue page','a modest proposal from 46 states property tax limitations':'Ethan Allen Institute: property tax limits, a modest proposal from 46 states'}
for o,n in names.items(): res(A,old_t=o,t=n)
addres(A,"State government","Department of Taxes: Form HS-122 instructions","https://tax.vermont.gov/instructions/form-HS-122")
addres(A,"News","Vermonters approve constitutional amendments (Nov. 4, 2026)","https://vnews.com/2026/11/04/vermonters-approve-constitutional-amendments/")
