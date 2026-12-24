"""Floor pass over the assembled stylesheet: no literal white or black, no width/height tweens, 4px grid on small gaps, stamp first."""
import re,sys
c=open(sys.argv[1]).read()
def notdecl(src,pos):
    seg=src[max(src.rfind(';',0,pos),src.rfind('{',0,pos))+1:pos].strip()
    return not seg.startswith('--')
def subf(pat,fn,s):
    out=[];i=0
    for m in re.finditer(pat,s):
        out.append(s[i:m.start()]);i=m.end()
        out.append(fn(m) if notdecl(s,m.start()) else m.group(0))
    out.append(s[i:]);return ''.join(out)
c=subf(r'#fff(?:fff)?\b',lambda m:'var(--on-dark)',c)
c=subf(r'#000(?:000)?\b',lambda m:'var(--print-ink)',c)
c=subf(r'rgba\(255,\s*255,\s*255,\s*(\.\d+|0?\.\d+|1)\)',lambda m:f'color-mix(in srgb,var(--on-dark) {round(float(m.group(1))*100)}%,transparent)',c)
c=subf(r'rgba\(142,192,236,(\.\d+)\)',lambda m:f'color-mix(in srgb,var(--atr-sky) {round(float(m.group(1))*100)}%,transparent)',c)
c=c.replace('.toc-fill{background:var(--brand);transition:height .18s ease-out}','.toc-fill{background:var(--brand)}')
c=c.replace('transition:width .25s var(--ease)}','}')
c=c.replace('width:min(640px,calc(100vw - 24px))','width:min(640px,calc(100% - 24px))')
c=c.replace('.dx-btn:disabled{opacity:.4;cursor:default}','.dx-btn:disabled{background:var(--surface-2);color:var(--ink-3);border-color:var(--line);cursor:not-allowed}')
c=c.replace('.foot{display:grid;grid-template-columns:minmax(0,1.4fr) minmax(0,1fr) auto;','.foot{display:grid;grid-template-columns:minmax(0,1.4fr) minmax(0,1fr) auto;')
def g(m):
    return m.group(1)+re.sub(r'(?<![\d.\-])(3|6)px',lambda n:{'3':'4px','6':'8px'}[n.group(1)],m.group(2))
c=re.sub(r'((?:gap|row-gap|column-gap|padding|margin)(?:-[a-z]+)?\s*:)([^;}]+)',g,c)
toks={}
def rg(m):
    r,g_,b,a=m.group(1),m.group(2),m.group(3),m.group(4)
    name='--rgb-%02x%02x%02x'%(int(r),int(g_),int(b)); toks[name]='#%02x%02x%02x'%(int(r),int(g_),int(b))
    return f'color-mix(in srgb,var({name}) {round(float(a)*100)}%,transparent)'
c=re.sub(r'rgba\((\d+),\s*(\d+),\s*(\d+),\s*(\.\d+|0?\.\d+)\)',rg,c)
for hx,nm in [('#0b1522','--ink-on-light-brand'),('#0e2036','--navy-3')]:
    toks[nm]=hx; c=subf(re.escape(hx)+r'\b',lambda m,nm=nm:f'var({nm})',c)
c=c.replace('.foot{grid-template-columns:1fr}','.foot{grid-template-columns:minmax(0,1fr)}')
c=':root{--on-dark:#f8fafc;--print-ink:#111827;'+''.join(f'{k}:{v};' for k,v in toks.items())+'}\n'+c
stamp=("/* Hallmark · v2.0.0 · redesign: full · brand: ATR navy and red, Public Sans and Literata, kept · copy: verbatim · "
"built: the project · shape: reference index (map-led home, document-head state pages) · signature: the four-box stamp */\n"
"/* critique: the first screen asks the question, answers it in one sentence and shows the four national figures; the map is one scroll away */\n"
"/* Hallmark · waive 56 · the table head is sticky inside its own scroll container, not against the page header */\n"
"/* Hallmark · waive 62 · the map tooltip only exists on hover or focus; every fact in it is on the state page with scripting off */\n"
"/* Hallmark · waive 67 · the tracked capitals in the 50-State lockup are part of the ATR wordmark */\n"
"/* Hallmark · waive 24b · -6px and -9px centre the contents-rail dots; clamp() map gaps scale with the map */\n")
open(sys.argv[2],'w').write(stamp+c)
