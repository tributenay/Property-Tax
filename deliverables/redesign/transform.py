"""Design pass over the site stylesheet. Systematic passes first (weights, spacing grid, radii, hairlines,
casing, tracking, italics, motion), then hand edits, then a component layer appended at the end."""
import re, sys
src, dst, layer = sys.argv[1], sys.argv[2], sys.argv[3]
c = open(src).read()
log = []

def sub(pat, rep, s, flags=0, name=None, expect=None):
    n = len(re.findall(pat, s, flags))
    if expect is not None:
        assert n == expect, (name or pat, n, expect)
    log.append(f'{name or pat}: {n}')
    return re.sub(pat, rep, s, flags=flags)

def lit(old, new, s, count=1):
    assert s.count(old) == count, (old[:80], s.count(old))
    return s.replace(old, new)

# 1. Type weights: 400/500/600, 700 only for display figures and h1
WMAP = {'450': '400', '620': '500', '650': '600', '750': '600', '800': '700'}
c = sub(r'(font:\s*)(450|620|650|750|800)\b', lambda m: m.group(1) + WMAP[m.group(2)], c, name='font shorthand weights')
c = sub(r'(font-weight:\s*)(450|620|650|750|800)\b', lambda m: m.group(1) + WMAP[m.group(2)], c, name='font-weight weights')

# 2. Spacing on a 4px grid (padding, margin, gap). Values under 8 stay except 5 and 7.
def grid(v):
    v = int(v)
    if v < 8:
        return {5: 4, 7: 8}.get(v, v)
    r = v % 4
    if r == 0: return v
    return v - r if r < 2 else v + (4 - r)
def fix_decl(m):
    prop, val = m.group(1), m.group(2)
    val2 = re.sub(r'(?<![\d.])(\d+)px', lambda n: f'{grid(n.group(1))}px', val)
    return f'{prop}:{val2}'
c = sub(r'((?:padding|margin)(?:-(?:top|bottom|left|right|inline|block))?|gap|row-gap|column-gap)\s*:\s*([^;}]+)', fix_decl, c, name='spacing decls')

# 3. Radii: controls 8, small 4, cards 12, panels 16
RMAP = {'7px': '8px', '9px': '8px', '14px': '12px', '18px': '16px', '20px': '16px'}
c = sub(r'(border-radius:\s*)(7px|9px|14px|18px|20px)(?=[;}])', lambda m: m.group(1) + RMAP[m.group(2)], c, name='radii')

# 4. Hairlines: 1.5px borders become 1px
c = sub(r'(border(?:-[a-z]+)?:\s*)1\.5px', r'\g<1>1px', c, name='1.5px borders')
c = sub(r'inset 0 0 0 1\.5px var\(--line-2\)', 'inset 0 0 0 1px var(--line-2)', c, name='1.5px inset')

# 5. Sentence case: drop uppercase transforms and their tracking
c = sub(r'letter-spacing:\.\d+em;text-transform:uppercase;', '', c, name='upper+track A')
c = sub(r'text-transform:uppercase;letter-spacing:\.\d+em;', '', c, name='upper+track B')
c = sub(r'text-transform:uppercase', 'text-transform:none', c, name='upper rest')

# 6. No positive tracking on small text
c = sub(r';?letter-spacing:\.0\dem', '', c, name='positive tracking')

# 7. No italic for source lines
c = sub(r'font:italic ', 'font:400 ', c, name='italic')

# 8. Dashed dividers become hairlines
c = sub(r'1px dashed var\(--line(-2)?\)', r'1px solid var(--line\1)', c, name='dashed rules')

# 9. Motion: one curve, named properties, no layout tweens
c = lit('transition:font-size .2s ease,color .2s ease,background-color .2s ease,padding .2s ease',
        'transition:color .15s var(--ease),background-color .15s var(--ease)', c)
c = lit('transition:all .2s ease', 'transition:background-color .15s var(--ease),border-color .15s var(--ease),transform .2s var(--ease)', c)
c = sub(r'\.sbar \.fill\{([^}]*)transition:width \.25s\}', r'.sbar .fill{\1transition:width .25s var(--ease)}', c, name='sbar fill', expect=1)

# Hand edits
# Metric-matched fallbacks so text does not reflow when the web fonts arrive
c = lit("--ui:'Public Sans',system-ui", "--ui:'Public Sans','Public Sans Fallback',system-ui", c)
c = lit("--read:'Literata',Georgia", "--read:'Literata','Literata Fallback',Georgia", c)
# Dot centering after grid rounding
c = c.replace('width:8px;height:8px;margin-top:-4px;','width:8px;height:8px;margin-top:-6px;')
c = c.replace('width:14px;height:14px;margin-top:-8px;','width:14px;height:14px;margin-top:-9px;')
c = lit('position:sticky;top:67px;z-index:30', 'position:sticky;top:66px;z-index:30', c)
# Tokens: quieter shadow, slightly lighter page, motion curve
c = lit('--grid:rgba(16,36,59,.07); --shadow:0 1px 2px rgba(16,36,59,.08),0 10px 30px rgba(16,36,59,.09);',
        '--grid:rgba(16,36,59,.07); --shadow:0 1px 2px rgba(16,36,59,.06),0 4px 12px rgba(16,36,59,.06);\n'
        '  --ease:cubic-bezier(.23,1,.32,1); --r-ctl:10px; --r-card:12px; --r-panel:16px;', c)
c = lit('--paper:#f1f3f7; --surface:#ffffff; --surface-2:#e4e9f0;', '--paper:#f4f6f9; --surface:#ffffff; --surface-2:#e8ecf2;', c)
c = sub(r'--shadow:0 1px 2px rgba\(0,0,0,\.3\),0 12px 32px rgba\(0,0,0,\.3\);', '--shadow:0 1px 2px rgba(0,0,0,.3),0 4px 12px rgba(0,0,0,.24);', c, name='dark shadow', expect=2)
# Focus ring: 2px, offset 2px
c = lit(':focus-visible{outline:3px solid var(--focus);outline-offset:2px;border-radius:6px}',
        ':focus-visible{outline:2px solid var(--focus);outline-offset:2px;border-radius:6px}', c)
# Header rule 3px -> 2px
c = lit('border-bottom:3px solid #f9333d}', 'border-bottom:2px solid #f9333d}', c, count=1)
c = lit("top:67px;left:0;right:0;background:#10243b;border-bottom:3px solid #f9333d", "top:66px;left:0;right:0;background:#10243b;border-bottom:2px solid #f9333d", c)
# Nav: no icon lift or scale on hover
c = lit('nav.main a:hover .nv-i,nav.main a:focus-visible .nv-i{stroke:#f9333d;transform:translateY(-1px) scale(1.08)}',
        'nav.main a:hover .nv-i,nav.main a:focus-visible .nv-i{stroke:#fff}', c)
c = lit('transition:stroke .18s,transform .18s}', 'transition:stroke .15s var(--ease)}', c)
c = lit('transition:background .18s,color .18s}', 'transition:background-color .15s var(--ease),color .15s var(--ease)}', c)
c = lit('transition:transform .2s ease}', 'transition:transform .2s var(--ease)}', c)
# Hero: flat navy with a small tone shift in one hue
c = lit('background:radial-gradient(120% 90% at 85% 100%,#1b3a5e 0%,#10243b 55%,#0c1c2f 100%)',
        'background:linear-gradient(180deg,#10243b 0%,#0e2036 100%)', c)
# Map board: no graph-paper wash
c = lit('\n  background-image:linear-gradient(var(--grid) 1px,transparent 1px),linear-gradient(90deg,var(--grid) 1px,transparent 1px);background-size:22px 22px;background-position:-1px -1px}', '}', c)
# Tiles: ring on hover in place of a lift
c = lit('.tile:hover{transform:translateY(-2px);box-shadow:0 4px 12px rgba(0,0,0,.18);z-index:2}',
        '.tile:hover{box-shadow:0 0 0 2px var(--ink);z-index:2}', c)
c = lit('transition:opacity .2s, transform .15s, box-shadow .15s}', 'transition:opacity .2s var(--ease),box-shadow .15s var(--ease)}', c)
# TOC: current item changes colour and surface only, no size jump
c = lit('.toc button[aria-current]{font-size:1.08rem;font-weight:600;color:var(--brand-ink);background:color-mix(in srgb,var(--brand) 13%,transparent);padding-top:12px;padding-bottom:12px}',
        '.toc button[aria-current]{font-weight:600;color:var(--brand-ink);background:color-mix(in srgb,var(--brand) 10%,transparent)}', c)
c = lit('box-shadow:0 0 0 5px color-mix(in srgb,var(--brand) 22%,transparent)}', 'box-shadow:0 0 0 4px color-mix(in srgb,var(--brand) 18%,transparent)}', c)
c = lit('.toc button[aria-current]{font-size:.92rem;padding:8px 16px;', '.toc button[aria-current]{padding:8px 12px;', c)
# Back-to-map link: a quiet full-width row
c = sub(r'\.backmap\{[^}]*\}', '.backmap{display:flex;align-items:center;justify-content:center;gap:8px;margin-top:40px;height:56px;padding:0 24px;border-radius:var(--r-card);background:var(--surface);border:1px solid var(--line-2);color:var(--ink);font:600 1.05rem var(--ui);text-decoration:none;transition:background-color .15s var(--ease),border-color .15s var(--ease),transform .12s var(--ease)}', c, name='backmap', expect=1)
c = sub(r'\.backmap:hover\{[^}]*\}', '.backmap:hover{background:var(--surface-2);border-color:var(--ink-3)}.backmap:active{transform:scale(.99)}', c, name='backmap hover', expect=1)
# Dialog: softer depth, no blur
c = lit('box-shadow:0 24px 80px rgba(0,0,0,.35)', 'box-shadow:0 2px 8px rgba(0,0,0,.12),0 16px 48px rgba(0,0,0,.2)', c)
c = lit('dialog::backdrop{background:rgba(10,22,18,.5);backdrop-filter:blur(2px)}', 'dialog::backdrop{background:rgba(11,21,34,.5)}', c)
# Panels with a coloured left rule: one radius
c = lit('border-left:4px solid var(--red);border-radius:6px 14px 14px 6px;', 'border-left:4px solid var(--red);border-radius:var(--r-card);', c)
# Choice cards: no shadow pop on hover
c = lit('.mp-g:hover{border-color:var(--line-2);box-shadow:var(--shadow)}', '.mp-g:hover{border-color:var(--ink-3)}', c)

c = c.rstrip() + '\n' + open(layer).read()
open(dst, 'w').write(c)
print('\n'.join(log))
