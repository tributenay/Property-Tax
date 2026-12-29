import json,re,collections
U=re.compile(r'https?://[^\s"\'<>)\]\\,`|]+[^\s"\'<>)\]\\,.;:`|]')
F='/root/.claude/projects/-home-user/d7305425-8ebd-53c8-839d-54107ac58500.jsonl'
ev=[];types=collections.Counter();side=0
for line in open(F):
    try: o=json.loads(line)
    except: continue
    types[o.get('type')]+=1
    if o.get('isSidechain'): side+=1
    m=o.get('message') or {}
    c=m.get('content')
    if not isinstance(c,list): continue
    for b in c:
        if isinstance(b,dict) and b.get('type')=='tool_use':
            n=b.get('name');i=b.get('input',{})
            if n in('WebFetch','WebSearch'): ev.append((o.get('timestamp'),n,i.get('url') or i.get('query'),i.get('prompt','')[:120] if n=='WebFetch' else ''))
            elif n=='Bash':
                cmd=i.get('command','')
                if re.search(r'\b(curl|wget|requests\.get|urlopen|fetch\()',cmd):
                    for u in U.findall(cmd): ev.append((o.get('timestamp'),'Bash',u,''))
            elif n=='Agent':
                ev.append((o.get('timestamp'),'Agent',i.get('description',''),i.get('subagent_type','')))
print(types.most_common(), 'sidechain',side)
c=collections.Counter(e[1] for e in ev);print(c)
json.dump(ev,open('transcript_ev.json','w'))
print(min(e[0] for e in ev if e[0]),max(e[0] for e in ev if e[0]))
