import json, re, sys, os
BASE = sys.argv[1]
sys.path.insert(0, os.path.join(BASE, '0-INBOX/temp/TX-odzer/ch5'))
from draft import U, P
fix = {'5.13a.1':'5.13.1','5.13a.2':'5.13.2','5.13b.1':'5.13.3','5.13b.2':'5.13.4'}
C = open(os.path.join(BASE,'1-SOURCES/Commentaries/དབུས་དང་མཐའ་རྣམ་པར་འབྱེད་པའི་བསྟན་བཅོས་ཀྱི་འགྲེལ་པ་འོད་ཟེར་ཕྲེང་བ།.md'),encoding='utf-8').read().split('\n')
assert len(C)==466 and C[0].startswith('༄༅། །ར སྨི མཱ ལ ནཱ མ')
R = open(os.path.join(BASE,'1-SOURCES/Text/དབུས་དང་མཐའ་རྣམ་པར་འབྱེད་པའི་ཚིག་ལེའུར་བྱས་པ།.md'),encoding='utf-8').read().split('\n')
# root verse lines of ch5
keys=[]; buf=[]; cnt={}
for l in R:
    s=l.strip()
    if not s: buf=[]; continue
    if s.startswith('#'): buf=[]; continue
    m=re.search(r'\^(5)-(\d+)([ab]?)\s*$',s)
    buf.append(s)
    if m:
        N=int(m.group(2))
        for _ in buf:
            cnt[N]=cnt.get(N,0)+1; keys.append(f'5.{N}.{cnt[N]}')
        buf=[]
    elif re.search(r'\^\S+\s*$',s): buf=[]
idx={k:i for i,k in enumerate(keys)}
print('root lines ch5:',len(keys), keys[:6], keys[-3:])
err=[]
units=[]
for f,l_,line,ph,toc,gl,note in U:
    f=fix.get(f,f); l_=fix.get(l_,l_)
    units.append(dict(first=f,last=l_,line=line,phrase=ph,toc=toc,gloss=gl,note=note))
# coverage
exp=0
for u in units:
    if u['first'] not in idx or u['last'] not in idx: err.append(('badkey',u['first'],u['last'])); continue
    if idx[u['first']]!=exp: err.append(('gap/overlap at',u['first'],'expected',keys[exp]))
    if idx[u['last']]<idx[u['first']]: err.append(('reverse',u['first']))
    exp=idx[u['last']]+1
if exp!=len(keys): err.append(('not covered to end',exp,len(keys)))
def pos(line,ph):
    if not (1<=line<=466): err.append(('line range',line)); return None
    t=C[line-1]
    if ph is None: return (line,0)
    n=t.count(ph)
    if n!=1: err.append(('phrase count',line,n,ph)); return None
    c=t.index(ph)
    if not t[:c].rstrip().endswith('།'): err.append(('no shad before',line,ph))
    return (line,c)
P2=[dict(blocks=b,line=ln,phrase=ph,evidence=ev,note=nt) for b,ln,ph,ev,nt in P]
seq=[('u',u) for u in units]+[('p',p) for p in P2]
ps=[pos(x['line'],x['phrase']) for _,x in seq]
for i in range(1,len(ps)):
    if ps[i] and ps[i-1]:
        if kind:=None: pass
        a,b=ps[i-1],ps[i]
        strict = seq[i][0]=='u'
        if (b<a) or (strict and b==a): err.append(('order',seq[i-1][1].get('first',seq[i-1][1].get('blocks')),seq[i][1].get('first',seq[i][1].get('blocks')),a,b))
# gloss between position and next position
def span(a,b):
    if b is None: b=(466,len(C[465]))
    if a[0]==b[0]: return C[a[0]-1][a[1]:b[1]]
    s=C[a[0]-1][a[1]:]
    for k in range(a[0]+1,b[0]): s+='\n'+C[k-1]
    return s+'\n'+C[b[0]-1][:b[1]]
for i,(k,x) in enumerate(seq):
    g=x.get('gloss') or x.get('evidence')
    nxt=ps[i+1] if i+1<len(ps) else None
    if ps[i] and g not in span(ps[i],nxt): err.append(('gloss not in span',x.get('first',x.get('blocks')),g))
print('units',len(units)); print('errors',len(err))
for e in err: print(e)
if not err:
    out=os.path.join(BASE,'0-INBOX/temp/TX-odzer')
    json.dump(units,open(out+'/units_ch5.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
    json.dump(P2,open(out+'/place_ch5.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
    from collections import Counter
    print('sizes',sorted(Counter(idx[u['last']]-idx[u['first']]+1 for u in units).items()))
    print('written')
