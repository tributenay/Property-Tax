import sys,glob,json,re,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import lib;lib.load()
for f in sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)),'patches','*.py'))): exec(compile(open(f).read(),f,'exec'),{})
lib.recount()
D=lib.D
DIR='/home/user/Property-Tax/deliverables'
json.dump(D,open(DIR+'/data.json','w'),ensure_ascii=False,indent=1)
h=open(DIR+'/index.html').read()
pre='<script id="data" type="application/json">'
i=h.index(pre)+len(pre); j=h.index('</script>',i)
blob=json.dumps(D,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
h=h[:i]+blob+h[j:]
open(DIR+'/index.html','w').write(h)
print('built',len(h))
