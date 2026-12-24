import sys
src,css,out=sys.argv[1:4]
h=open(src).read(); a=h.index('<style>')+7; b=h.index('</style>')
open(out,'w').write(h[:a]+open(css).read()+h[b:])
