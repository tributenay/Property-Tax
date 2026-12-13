"""Global, after all states. Applied: OH Tax Foundation card's stray copy of the loop's 'New levies' bullet removed;
methods text says 'current charges'; reform definition no longer calls Nov. 3 measures pending; asof/built dates;
per-state 'sources' list (not rendered) resynced to the resource list.
Not applied: rec.eff2024 vs tf.rate mismatch. tf.rate is displayed and labeled as the Tax Foundation's 2026 figure;
eff2024 is the profile's own ACS calculation used in the rate chart. They measure different vintages and stay separate."""
from lib import *
x=[c for c in S('OH')['ttx'] if c['ti']=='State Tax Ballot Measures to Watch in 2026']; assert len(x)==1
x[0]['post']=x[0]['post'].split('\n- New levies:')[0]
import lib; D=lib.D
d16=D['defs'][16]; assert 'charges as a share' in d16['d']
d16['d']=d16['d'].replace('charges as a share of local own-source revenue','current charges as a share of local own-source revenue')
d17=D['defs'][17]; assert 'pending as of the research date' in d17['d']
d17['d']='Enacted, failed and pending measures from 2020 through 2026, including results for measures on the Nov. 3, 2026 ballot.'
D['asof']='December 13, 2026'
D['built']='2026-12-13'
for s in D['states']:
    s['sources']=[r['u'] for r in s['res']]
