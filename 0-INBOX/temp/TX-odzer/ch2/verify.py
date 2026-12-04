import json,re
C='1-SOURCES/Commentaries/དབུས་དང་མཐའ་རྣམ་པར་འབྱེད་པའི་བསྟན་བཅོས་ཀྱི་འགྲེལ་པ་འོད་ཟེར་ཕྲེང་བ།.md'
R='1-SOURCES/Text/དབུས་དང་མཐའ་རྣམ་པར་འབྱེད་པའི་ཚིག་ལེའུར་བྱས་པ།.md'
t=open(C,encoding='utf-8').read(); L=t.split('\n'); assert len(L)==466 and L[0].startswith('༄༅། །ར སྨི མཱ ལ ནཱ མ')
# root keys
keys=[];buf=[];cnt={}
inch=False
for l in open(R,encoding='utf-8').read().split('\n'):
    if l.startswith('## '): inch = '^2-0' in l; continue
    if not inch or not l.strip(): continue
    m=re.search(r'\^2-(\d+)\s*$',l)
    if m and m.group(1)=='a': break
    buf.append(l)
    if m:
        n=int(m.group(1))
        for x in buf:
            cnt[n]=cnt.get(n,0)+1; keys.append(f'2.{n}.{cnt[n]}')
        buf=[]
print('root lines',len(keys))
U=json.load(open('0-INBOX/temp/TX-odzer/units_ch2.json',encoding='utf-8'))
P=json.load(open('0-INBOX/temp/TX-odzer/place_ch2.json',encoding='utf-8'))
off=[0];
for l in L: off.append(off[-1]+len(l)+1)
def pos(u):
    l=L[u['line']-1]
    if u['phrase'] is None: return off[u['line']-1]
    p=u['phrase']; assert l.count(p)==1,(u,l.count(p))
    i=l.index(p); assert l[:i].rstrip().endswith('།'),('noshad',u)
    return off[u['line']-1]+i
err=0; idx=0; prev=-1
ps=[pos(u) for u in U]+[pos(P[0])]
for k,u in enumerate(U):
    assert 1<=u['line']<=466
    a=keys.index(u['first']); b=keys.index(u['last'])
    if a!=idx: print('gap/overlap at',u['first']); err+=1
    assert b>=a; idx=b+1
    if ps[k]<=prev: print('order',u); err+=1
    prev=ps[k]
    seg=t[ps[k]:ps[k+1]]
    if u['gloss'] not in seg: print('gloss not in range',u['first'],u['gloss']); err+=1
assert idx==len(keys),('coverage',idx,len(keys))
assert ps[-1]>ps[-2]
print('units',len(U),'errors',err)
from collections import Counter
print(Counter(keys.index(u['last'])-keys.index(u['first'])+1 for u in U))
