"""Adds to transcript_new.json every web-search result and every page opened by a tool on dates the file does not yet cover,
leaving out addresses the site cites and the site's own and local addresses."""
import json,re,pickle,sys
F='/root/.claude/projects/-home-user/d7305425-8ebd-53c8-839d-54107ac58500.jsonl'
# Base list: the pre-Part 4 file, so reruns pick up every later date
TN=json.load(open('transcript_new.bak.json')); have={(o['url'],o['query']) for o in TN}; dates={o['date'] for o in TN}
rows,_=pickle.load(open('rows.pkl','rb')); site={e['url'] for e in rows}
skip=lambda u: u in site or re.search(r'localhost|propertytaxes\.netlify|claude\.ai|anthropic|\$|\{',u)
uses={}; out=[]
for l in open(F):
    try: o=json.loads(l)
    except Exception: continue
    ts=(o.get('timestamp') or '')[:10]; m=o.get('message') or {}
    for b in (m.get('content') if isinstance(m.get('content'),list) else []):
        if not isinstance(b,dict): continue
        if b.get('type')=='tool_use': uses[b['id']]=(ts,b['name'],b.get('input') or {})
        if b.get('type')=='tool_result' and b.get('tool_use_id') in uses:
            d,name,inp=uses[b['tool_use_id']]
            if d in dates: continue
            txt=json.dumps(b.get('content'))
            if name=='WebSearch':
                q=inp.get('query','')
                for mm in re.finditer(r'\\"title\\":\\"(.*?)\\",\\"url\\":\\"(https?://.*?)\\"',txt):
                    t,u=mm.group(1),mm.group(2)
                    try: t=json.loads('"'+t.replace('\\\\','\\')+'"')
                    except Exception: pass
                    if not skip(u) and (u,q) not in have: have.add((u,q)); out.append({'url':u,'date':d,'how':'search result','query':q,'title':t})
            elif name=='Agent':
                for u in re.findall(r'https?://[^\s"\'<>)]+',json.dumps(inp)):
                    u=u.rstrip('\\').rstrip('.,')
                    if not skip(u) and (u,'') not in have: have.add((u,'')); out.append({'url':u,'date':d,'how':'read in session','query':'','title':''})
            elif name=='Bash' and re.search(r'\b(curl|node (heads|req|dl|lk|inter)\.js)\b',inp.get('command','')):
                for u in re.findall(r'https?://[^\s"\'<>)]+',inp.get('command','')):
                    u=u.rstrip('\\')
                    if not skip(u) and (u,'') not in have: have.add((u,'')); out.append({'url':u,'date':d,'how':'read in session','query':'','title':''})
json.dump(TN+out,open('transcript_new.json','w'),indent=0,ensure_ascii=False)
import collections; print(len(out),'added',collections.Counter((x['date'],x['how']) for x in out))
