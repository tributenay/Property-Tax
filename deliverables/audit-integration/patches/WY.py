"""WY. Applied: Initiative 1 failed Nov. 3, 2026, 80,047 for and 105,209 against (Multistate tally; matches the audit's
certified figures; it needed a majority of all ballots cast); 4% cap acquisition rule now lists the statutory
exceptions (transfers between spouses, by court order, to a trust for the prior owner, to an entity the prior owner
holds) and the structural-change reset (2024 HB 45 enrolled text, 39-11-105(a)(xliii)(B)); SF 69 eight-month residency
from tax year 2026 with the military exception (enrolled text); cap-litigation status re-dated to December 2026 (no
merits ruling found in news search; latest reporting is the July 2026 stipulated interim order); MSPC 84% figure kept
attributed with the Census 82% comparison; current charges 56.5% (still the highest state share); resources retitled,
dead Lincoln workbooks dropped.
Not applied: HB 124 (2%) failing introduction 31-29 (not verified against the bill history; the reforms line already
reports 7 of 16 bills failing introduction); state 'separate mill under 9-4-302' detail; FY2013 chart residual;
national comparison; verdict; Freedom Caucus and WTA figures (attributed advocacy)."""
from lib import *
A='WY'
fr(A,'assessment',"property acquired during the prior calendar year is valued at full value.",
   "property acquired during the prior calendar year, or whose value rose because of new construction or additions, is valued at full value; transfers between spouses, under a court order, to a trust for the prior owner or to an entity the prior owner holds do not count as acquisitions.")
fr(A,'assessment',"on the first $1 million of value. Assessment ratios",
   "on the first $1 million of value; from tax year 2026 the claimant must live in the home at least eight months a year, with an exception for active-duty military. Assessment ratios")
fr(A,'assessment',"Pending: in June 2026","Unresolved: in June 2026")
fr(A,'assessment',"no ruling on the merits had been reported as of Nov. 4, 2026, and either side is expected to appeal to the Wyoming Supreme Court (WyoFile, July 2026).",
   "no ruling on the merits had been reported as of December 2026, and either side is expected to appeal to the Wyoming Supreme Court (WyoFile, July 2026). The cap remains in force while the case proceeds.")
fr(A,'assessment',"but it resets at the time of sale.","but it resets after a sale or new construction.")
fr(A,'homestead',"recipients cannot also take the SF 69 exemption, and an owner cannot claim it together with an Initiative 1 exemption if that becomes law.",
   "recipients cannot also take the SF 69 exemption.")
fr(A,'homestead',"\nPending: Initiative 1 (Nov. 3, 2026) would exempt 50% of the assessed value of the dwelling on a primary residence; the ballot language says the exemption applies to the residential structure (see Reforms).",
   "\nVoters rejected Initiative 1, a further 50% exemption on the dwelling, on Nov. 3, 2026 (see Reforms).")
fr(A,'subsidies',"The People's Initiative on the November 2026 ballot, a 50% exemption for primary residences, contains no backfill.",
   "Initiative 1, the 50% exemption voters rejected in November 2026, contained no backfill.")
r(A,'notes',"Initiative 1 on the Nov. 3, 2026 ballot would exempt half the assessed value of the dwelling on every primary residence without backfilling local governments.",
  "Voters rejected Initiative 1, which would have exempted half the assessed value of the dwelling on every primary residence without backfilling local governments, on Nov. 3, 2026.")
r(A,'loop',"A Laramie County judge ordered the board on June 19, 2026 to apply the cap for now.",
  "A Laramie County judge ordered the board on June 19, 2026 to apply the cap, and the board agreed in July to honor it until the case ends; no merits ruling had been reported as of December 2026.")
r(A,'loop',"Reset at sale: the 4% cap does not apply to property acquired during the prior calendar year, which is valued at full value.",
  "Reset at sale: the 4% cap does not apply to property acquired during the prior calendar year (transfers between spouses, to a trust for the prior owner and similar transfers excepted), which is valued at full value.")
r(A,'loop',"Fees: fees and charges are 64.5% of local own-source revenue (Census FY2022), the highest share in the nation,",
  "Fees: current charges are 56.5% of local own-source revenue (27% nationally; Census FY2022), the highest share in the nation,")
r(A,'worked',"Fees and charges supply 64.5% of local own-source revenue, the highest share nationally.",
  "Current charges supply 56.5% of local own-source revenue (27% nationally), the highest state share.")
r(A,'reforms',"Nov. 3, 2026 ballot: Initiative 1, the first citizen initiative on Wyoming's ballot in 30 years, would exempt 50% of the assessed value of the dwelling on a primary residence, and the ballot language says the exemption applies to the residential structure (Secretary of State ballot propositions; Ballotpedia, as of October 12, 2026). The state's fiscal note puts the loss to the state at $92.6 million in FY2028 and does not estimate local losses; about 173,000 properties would qualify, with no reimbursement of local revenue losses.",
  "Nov. 3, 2026: voters rejected Initiative 1, the first citizen initiative on Wyoming's ballot in 30 years, 80,047 for and 105,209 against; it carried only Lincoln County. It would have exempted 50% of the assessed value of the dwelling on a primary residence, land excluded. The state's fiscal note projected a $92.6 million state loss in FY2028 and did not estimate local losses; about 173,000 properties would have qualified, with no reimbursement of local revenue losses.")
r(A,'reforms',"No legislative constitutional amendment on property tax is on the ballot.","No legislative constitutional amendment on property tax was on the ballot.")
tt(A,"Ballot Guide 2026",rep_post=("noting that property taxes supply 84% of local government revenue in Wyoming (72% nationally),",
   "noting that property taxes supply 84% of local government revenue in Wyoming (72% nationally; Census FY2022 puts property tax at 82% of local tax revenue),"))
tt(A,"Ballot Guide 2026",rep_post=("puts the state revenue loss at $92.6 million","projects the state revenue loss at $92.6 million"))
tt(A,"Ballot Guide 2026",rep_post=("and a Department of Revenue analysis puts the state and local loss at up to $124.7 million that year.",
   "and a Department of Revenue analysis projects a state and local loss of up to $124.7 million that year. Voters rejected the measure on Nov. 3, 2026."))
ballot(A,'Initiative 1',note="The first citizen initiative on Wyoming's ballot since 1996. It failed, 80,047 for and 105,209 against; it needed yes votes from a majority of everyone who cast a ballot in the election.")
for o in ["rate-limits-2022-4.xlsx","truth in taxation 2024.xlsx"]: res(A,old_t=o,drop=True)
names={'wyoming-voters-to-decide-on-ballot-initiative-to-exempt-50-of-home-property-value-from-taxes-the-first-initiative-to-appear-on-the-states-ballot-in-30-years':'Ballotpedia: Initiative 1 qualifies for the ballot (Jan. 2025)',
 'voters-in-seven-states-to-decide-13-property-tax-measures-in-2026':'Ballotpedia: voters in seven states to decide 13 property tax measures (Aug. 2026)',
 '22slsstab1.xlsx':'Census Bureau: state and local government finances, FY2022',
 '24LSO-0108':'2024 HB 45 (Enrolled Act 54): 4% residential assessment cap',
 '25LSO-0171':'2025 SF 69 (Enrolled Act 60): 25% homeowner exemption',
 '26LSO-0099':'2026 HB 45 (Enrolled Act 23): long-term homeowner exemption',
 'Digest HB0045.docx':'Legislative digest of 2026 HB 45',
 '2026 Statewide Ballot Propositions':'Secretary of State: 2026 statewide ballot propositions',
 'Property Tax Relief From The 2025 Legislative Session':'AARP Wyoming: property tax relief from the 2025 session'}
for o,n in names.items(): res(A,old_t=o,t=n)
addres(A,"News","Cowboy State Daily: voters reject Proposition 1 (Nov. 3, 2026)","https://cowboystatedaily.com/2026/11/03/voters-reject-proposition-1-to-cut-wyoming-property-tax-50/")
addres(A,"News","WyoFile: Equalization board agrees to apply tax cap while legal battle unfolds (July 2026)","https://wyofile.com/equalization-board-agrees-to-apply-tax-cap-while-legal-battle-unfolds/")
