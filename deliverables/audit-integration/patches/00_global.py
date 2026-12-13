"""Global: 'charges and fees' share. Site used Census line 22 (current charges + miscellaneous general revenue, which includes
interest earnings, special assessments, property sales and fines). Audit: use current charges (line 23). Verified against
22slsstab1.xlsx: all 50 site values reproduce for line 22; U.S. 34.3% -> 26.8% on line 23."""
import json
from lib import *
CH=json.load(open('/tmp/claude-0/-home-user/d7305425-8ebd-53c8-839d-54107ac58500/scratchpad/census/charges.json'))
for s in D['states']:
    s['mix']['charges']=CH[s['name']]['cc']
D['us']['charges']=CH['United States Total']['cc']
