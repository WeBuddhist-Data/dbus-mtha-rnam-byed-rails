import sys,glob
sys.path.insert(0,'.')
from common import *
RB=dict(root_blocks())
def lines_of(ch):
    out=[]
    for bid,ls in root_blocks():
        m=re.fullmatch(r'(\d+)-(\d+)',bid)
        if m and int(m.group(1))==ch:
            for i in range(len(ls)): out.append((ch,int(m.group(2)),i+1))
    return out
def snippet(line,col,n=45):
    s=COM[line-1][col:col+n]
    return s
units=[];prob=[]
files=sorted(glob.glob('spec[0-9].txt'))
for f in files:
    for raw in open(f,encoding='utf-8'):
        raw=raw.rstrip('\n')
        if not raw.strip() or raw.startswith('#'): continue
        p=raw.split(';')
        a,b,ln,ph=p[0],p[1],int(p[2]),p[3]
        note=p[4] if len(p)>4 else ''
        gl=p[5] if len(p)>5 else None
        ph=None if ph=='-' else ph
        try: col=pos_of(ln,ph)
        except AssertionError as e: prob.append(('PHRASE',raw[:60],str(e)[:80]));continue
        g=snippet(ln,col) if gl is None else gl
        if gl is not None and gl not in COM[ln-1][col:]: prob.append(('GLOSS',raw[:60]))
        units.append(dict(first=a,last=b,line=ln,phrase=ph,toc=toc_for(ln,col),gloss=g,note=note,_col=col))
# coverage
def key(c):
    x=c.split('.');return tuple(map(int,x))
for ch in range(1,6):
    exp=lines_of(ch)
    got=[]
    for u in units:
        if int(u['first'].split('.')[0])!=ch: continue
        f,l=key(u['first']),key(u['last'])
        seq=[e for e in exp if f<=e<=l]
        got+=seq
        if f not in exp or l not in exp: prob.append(('BADLINE',u['first'],u['last']))
    if got!=exp:
        missing=[e for e in exp if e not in got];dup=[e for e in got if got.count(e)>1]
        prob.append(('COVER',ch,'missing',missing[:12],'dup',dup[:5],'orderok',got==sorted(got)))
prev=(0,0)
for u in units:
    p=(u['line'],u['_col'])
    if p<=prev: prob.append(('POSORDER',u['first'],p,prev))
    prev=p
print(len(units),'units');
for x in prob: print(x)
import collections
json.dump([{k:v for k,v in u.items() if k!='_col'} for u in units],open('units.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
