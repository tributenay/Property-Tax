"""AK. Applied: HB 13 (ch. 25 SLA 2026) local full-home exemption; oil-gas 'fell $215M->$131M' removed (Treasury/Census show a
nominal rise; real state component per resident fell $203->$178, ~10% of decline); cities in unorganized borough levy and get the
credit; $1,500 as alternative, sliding schedule 2014; bond exclusion scope (AS 29.45.100 -> .080-.090); local school contribution
can come from any revenue (2.65 mills capped at 45% basic need; extra capped at greater of 23% or 2 mills); REAAs; service areas are
borough/unified powers; homestead surviving spouse 60+; subsidies dated FY1997/tax year 1996 + school debt reimbursement context;
Anchorage cap base 'prior year approved'; 3/5 charter amendments; fees can't fill tax remainder; PILOT 'often' -> Red Dog example;
Fairbanks borough 'authorized up to'; HB 381 House vote July 16; SB 200; ballot results; resource labels; ADN 404 replaced.
Not applied: status changes (none proposed)."""
from lib import *
A='AK'
fr(A,'levy',"plus a separate…","or, under an alternative calculation,…")
fr(A,'levy',"limit of $1,500 per resident. It only binds","$1,500 per resident; in the state assessor's practice the sliding schedule (in place since 2014) gives the higher limit. It binds chiefly")
fr(A,'levy',"municipalities with exceptionally large tax bases per resident, chiefly the North Slope Borough's oil infrastructure.","municipalities with exceptionally large tax bases per resident, such as the North Slope Borough's oil infrastructure.")
fr(A,'levy',"Local voter-approved caps (Anchorage, Matanuska-Susitna Borough, City of Fairbanks and others) do the work elsewhere. Taxes for voter-approved bonds are excluded from all state limits (AS 29.45.100).",
   "Local caps (Anchorage's levy cap, the Matanuska-Susitna Borough's 10.5-mill areawide rate cap, the City of Fairbanks and others) do the work elsewhere. Taxes pledged to bond principal and interest are exempt from the limits of AS 29.45.080-.090 (AS 29.45.100).")
S(A)['f']['levy']['a']="AS 29.45.090, 29.45.100 (enacted 1972; sliding schedule since 2014); Alaska Taxable 2025, pp. 8, 29-31."
fr(A,'assessment',"The mandatory senior/disabled-veteran exemption (first $150,000) is the only statewide shield for long-time owners.",
   "The mandatory senior/disabled-veteran exemption (first $150,000) is the main statewide exemption; since 2026 municipalities may also exempt all or part of an owner-occupied home (HB 13). Farm-use valuation is a separate benefit.")
fr(A,'rate',"Taxes for bonded debt are outside the limits.","Taxes pledged to bond principal and interest are outside these limits (AS 29.45.100).")
fr(A,'supermajority',"Exceeding local charter caps follows each charter's terms (typically a public vote).","Exceeding local charter caps follows each charter's terms; amending Anchorage's charter, including its tax cap, takes three-fifths of voters.")
fr(A,'use_restrictions','Borough and city "service area" levies','Borough and unified-municipality "service area" levies')
fr(A,'schools',"Alaska has no independent school districts; boroughs and home-rule/first-class cities fund their schools inside the same 30-mill operating limit.",
   "Alaska has no independent school districts; boroughs and home-rule/first-class cities fund their schools inside the same 30-mill operating limit, and regional educational attendance areas in the unorganized borough have no local taxing sponsor.")
fr(A,'schools',"requires a minimum local contribution (the equivalent of 2.65 mills on full value) and caps how much more a municipality may contribute, so school-related local taxes have both a floor and a ceiling set by the state.",
   "requires a minimum local contribution equal to 2.65 mills on full value (capped at 45% of the prior year's basic need), which a municipality may pay from any revenue, and caps additional contributions at the greater of 23% of basic need or 2 mills, so local school funding has both a floor and a ceiling set by the state.")
fr(A,'homestead',"a veteran with a 50%+ service-connected disability, or certain surviving spouses","a veteran with a 50%+ service-connected disability, or certain surviving spouses 60 or older")
fr(A,'homestead','Local option: municipalities may exempt up to $75,000 of assessed value of any owner-occupied residence (a general "homestead" exemption); whether and how much varies by municipality.',
   'Local option: municipalities may exempt up to $75,000 of assessed value of any owner-occupied residence, and since HB 13 (ch. 25, SLA 2026) may exempt all or part of a permanent home that a resident owns and occupies; whether and how much varies by municipality.')
S(A)['f']['homestead']['a']="AS 29.45.030(e); AS 29.45.050, including (dd)-(ee) added by ch. 25, SLA 2026 (HB 13)."
fr(A,'subsidies',"The Legislature has not funded the reimbursement since 1997,","The Legislature last funded the reimbursement in FY1997 (tax year 1996),")
fr(A,'subsidies',"K-12 foundation aid, with its required local contribution, and Community Assistance revenue sharing are general aid and do not count.",
   "K-12 foundation aid, with its required local contribution, and Community Assistance revenue sharing are general aid and do not count. The separate school construction debt reimbursement program, when funded, offsets local bond payments.")
fr(A,'statewide',"so in organized areas it mostly serves as a state backstop; in the unorganized borough the state keeps the full tax.",
   "including city taxes in the unorganized borough (Valdez, for example), so it mostly serves as a state backstop; the state keeps the full tax only where no municipality taxes the property.")
S(A)['f']['statewide']['a']="AS 43.56.010; 15 AAC 56.050."
r(A,'juris',"The unorganized borough has no local property tax; the state's 20-mill oil and gas property tax applies statewide.","The unorganized borough levies no borough tax, though nine cities inside it levied property tax in 2025; the state's 20-mill oil and gas property tax applies statewide.")
r(A,'juris',"17 special districts, none of which levy property tax).","17 special districts, none of which reported property tax revenue).")
r(A,'jnote',"The unorganized borough has no local property tax; the state's 20-mill oil and gas property tax applies statewide.","The unorganized borough levies no borough tax, though nine cities inside it levied property tax in 2025; the state's 20-mill oil and gas property tax applies statewide.")
r(A,'loop',"Why: two forces outside the limits explain part of the decline. The state's oil and gas property tax fell from $215 million to $131 million over the period, and population grew less than 1%. The data cannot separate the effect of local caps such as Anchorage's from those forces.",
  "Why: part of the recent decline lies outside the local caps. The state's oil and gas property tax rose in nominal dollars ($121.5 million in FY2019, $130.9 million in FY2024, Census), but per resident after inflation it fell from $203 to $178, about a tenth of the statewide decline from FY2019 to FY2024. The data cannot separate the effect of local caps such as Anchorage's from changes in oil infrastructure values.")
r(A,'loop',"which also tied the cap to taxes collected (the looser formula had used the maximum allowable).","which also based the cap on the prior year's taxes approved (the looser formula had used the maximum allowable).")
r(A,'loop',"Proposition 8 (60%+)","Proposition 8, which cleared the three-fifths threshold for charter amendments")
r(A,'loop',"residents cited rising assessments and an appraisal method change (Anchorage Daily News).","voters interviewed cited rising assessments and an appraisal method change (Anchorage Daily News).")
r(A,'loop',"held its FY2027 mill rate flat by drawing about $600,000 from its general fund","held its FY2027 mill rate flat by authorizing up to about $600,000 from its general fund")
r(A,'loop',"Revenue mix: property tax supplies 76% of local taxes (U.S.: 70%); local sales taxes (average 1.82%, up to 7.85%), bed taxes and fees fill the rest. Large resource projects often pay boroughs negotiated payments in lieu of taxes, which take the place of standard levies.",
  "Revenue mix: property tax supplies 76% of local taxes (U.S.: 70%) and sales and gross receipts taxes 22% (local sales tax rates average 1.82%, up to 7.85%); current charges are 29.5% of local own-source revenue (U.S.: 27%). Some resource projects pay boroughs negotiated payments in lieu of taxes; the Red Dog Mine's agreement with the Northwest Arctic Borough is one.")
r(A,'worked',"Taxes for voter-approved bonds fall outside all state limits.","Taxes pledged to bonds fall outside the state limits.")
r(A,'worked',"and part of the recent decline came from falling oil and gas property tax.","and part of the recent decline came from a falling state oil and gas property tax per resident after inflation.")
r(A,'reforms',"The Senate passed a version narrowly in July; the House rejected it; a third special session ended Aug. 25, 2026 without action.",
  "The Senate passed the HB 381 conference compromise in July; the House rejected it July 16; a third special session ended Aug. 25, 2026 without an agreement.")
r(A,'reforms',"2026 (Anchorage):","2026 (enacted): HB 13 (ch. 25, SLA 2026) lets municipalities exempt all or part of an owner-occupied permanent home, adds first-time-homebuyer, volunteer, rental-conversion, mobile-home-park and low-income-rental exemption options, and changes interest on certain property tax refunds. SB 200 changes service-area procedures and amends farm-use assessment from Feb. 1, 2027.\n2026 (Anchorage):")
r(A,'reforms',"Ballot Measure 1 (campaign contribution limits) was on the Aug. 18 primary ballot. None concerns property tax.","Ballot Measure 1 (campaign contribution limits) was on the Aug. 18 primary ballot. Measure 1 passed in August; in November Measure 2 failed and Measure 3 passed. None concerns property tax.")
res(A,url="https://www.commerce.alaska.gov/dcra/admin/Taxable/ViewFile/2de31798-e2aa-42c9-8a50-43e1c7c6ddb8",t="Alaska Taxable 2025 (Office of the State Assessor)")
res(A,url="https://www.akleg.gov/basis/statutes.asp#29.45.090",t="AS 29.45.090, municipal tax limits")
res(A,url="https://www.akleg.gov/basis/statutes.asp#43.56",t="AS 43.56.010, oil and gas property tax")
res(A,url="https://muni.org/Departments/Assembly/Documents/AIM%208-2025.pdf",t="Anchorage AIM 8-2025, sales tax proposal crosswalk (AO 2024-105)")
res(A,url="https://www.adn.com/article/20160405/anchorage-voters-support-tax-cap-initiative-and-marijuana-taxes",t="Anchorage election night, April 2016 (Alaska Public Media)",u="https://alaskapublic.org/news/2016-04-06/anchorage-election-night-ends-with-two-races-still-undecided")
res(A,url="https://www.lincolninst.edu/app/uploads/2025/01/levy_limits_2022.xlsx",t="Lincoln Institute, levy limits summary tables (2022)")
res(A,url="https://law.justia.com/codes/alaska/title-29/chapter-45/article-1/section-29-45-090/",t="AS 29.45.090 (Justia)")
res(A,url="https://www.akleg.gov/basis/Bill/Detail/34?Root=HB%20169",t="HB 169 (34th Legislature), bill history")
res(A,url="https://www.akleg.gov/pdf/34/Bills/HB0169A.pdf",t="HB 169, as introduced")
res(A,url="https://www.akleg.gov/basis/Bill/Detail/34?Root=SB%20259",t="SB 259 (34th Legislature), bill history")
res(A,url="https://muni.org/Departments/Assembly/Documents/DRAFT%20AR%20re%20Property%20Tax%20Excalation%20Limitations.pdf",t="Draft Anchorage resolution on property tax escalation limits (Sulte, Feb. 25, 2025)")
addres(A,"Bills & legislative documents","HB 13, ch. 25 SLA 2026 (enrolled)","https://www.akleg.gov/PDF/34/Bills/HB0013Z.PDF")
addres(A,"Bills & legislative documents","SB 200 (enrolled)","https://www.akleg.gov/PDF/34/Bills/SB0200Z.PDF")
