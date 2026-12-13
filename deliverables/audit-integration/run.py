import sys,importlib,glob,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import lib; lib.load()
only=sys.argv[1:] 
files=sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)),'patches','*.py')))
for f in files:
    n=os.path.basename(f)[:-3]
    if only and n not in only and n!='00_global': continue
    exec(compile(open(f).read(),f,'exec'),{'__name__':n})
lib.recount()
print('ok',len(files))
