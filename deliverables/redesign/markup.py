"""Markup changes for the full redesign. Literal, asserted replacements in the render templates; no wording changes."""
import sys
src,dst=sys.argv[1],sys.argv[2]
h=open(src).read()
def lit(old,new,n=1):
    global h
    assert h.count(old)==n,(old[:70],h.count(old)); h=h.replace(old,new)
# Home: the four limit figures move into the hero as its closing band; the map section opens on its own heading
lit("""    <div class="torch" aria-hidden="true">""","""    <div class="torch" aria-hidden="true">""")
lit("""</video></div>
  </div></section>
  <section class="atlas" id="atlas"><div class="wrap">
    ${heroStamp()}
""","""</video></div>
  </div><div class="wrap hero-figs">${heroStamp()}</div></section>
  <section class="atlas" id="atlas"><div class="wrap">
""")
# Home: the two closing pointers become one ruled pair of panels
lit("""<section class="block"><div class="wrap twocol">""","""<section class="block next-steps"><div class="wrap twocol">""")
# Home: the findings get a grid container
lit("""    ${findings(all4, none, nBallot)}""","""    <div class="findings">${findings(all4, none, nBallot)}</div>""")
# State page: the header becomes a document head, title and facts on the left, the stamp set as the seal on the right
lit("""    <header class="shead">
      <div class="bigstamp">${stampSVG(s, '100%', {labels:true, six:true})}</div>
      <div>""","""    <header class="shead">
      <div class="shead-main">""")
lit("""        <div class="actions"><button class="btn" type="button" data-cmp="${ab}">Add to compare</button><button class="btn" type="button" id="copylink">Copy link</button><button class="btn" type="button" onclick="window.print()">Print</button></div>
      </div>
    </header>""","""        <div class="actions"><button class="btn" type="button" data-cmp="${ab}">Add to compare</button><button class="btn" type="button" id="copylink">Copy link</button><button class="btn" type="button" onclick="window.print()">Print</button></div>
      </div>
      <div class="bigstamp">${stampSVG(s, '100%', {labels:true, six:true})}</div>
    </header>""")
open(dst,'w').write(h)
print('ok')
