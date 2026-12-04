import json,re
B='C:/Users/LENOVO/Obside/dbus-mtha-rnam-byed-rails/'
L=open(B+'1-SOURCES/Commentaries/དབུས་དང་མཐའ་རྣམ་པར་འབྱེད་པའི་བསྟན་བཅོས་ཀྱི་འགྲེལ་པ་འོད་ཟེར་ཕྲེང་བ།.md',encoding='utf-8').read().split('\n')
assert len(L)==466 and L[0].startswith('༄༅། །ར སྨི མཱ ལ ནཱ མ')
R=open(B+'1-SOURCES/Text/དབུས་དང་མཐའ་རྣམ་པར་འབྱེད་པའི་ཚིག་ལེའུར་བྱས་པ།.md',encoding='utf-8').read()
seq=[];buf=[]
for ln in R.split('\n'):
    s=ln.strip()
    if not s or s.startswith('#'): buf=[];continue
    m=re.search(r'\^(4)-(\d+)$',s)
    buf.append(s)
    if re.search(r'\^\S+$',s):
        if m:
            for i,_ in enumerate(buf,1): seq.append(f"4.{m.group(2)}.{i}")
        buf=[]
print('root lines',len(seq),seq[-1])
U=json.load(open(B+'0-INBOX/temp/TX-odzer/units_ch4.json',encoding='utf-8'))
P=json.load(open(B+'0-INBOX/temp/TX-odzer/place_ch4.json',encoding='utf-8'))
idx={k:i for i,k in enumerate(seq)}
exp=0;pos=[];err=[]
def p2(line,ph):
    t=L[line-1]
    if ph is None: return 0
    c=t.count(ph)
    if c!=1: err.append(f'{line} phrase count {c}: {ph}');return -1
    k=t.index(ph)
    if not t[:k].rstrip().endswith('།'): err.append(f'no shad before {ph}')
    return k
for u in U:
    a,b=idx[u['first']],idx[u['last']]
    if a!=exp: err.append(f"gap/overlap at {u['first']}")
    if b<a: err.append('bad range')
    exp=b+1
    assert 1<=u['line']<=466
    pos.append((u['line'],p2(u['line'],u['phrase'])))
if exp!=len(seq): err.append('not full coverage')
for pl in P: pos.append((pl['line'],p2(pl['line'],pl['phrase'])))
for i in range(len(pos)-1):
    if not pos[i]<pos[i+1]: err.append(f'order {i} {pos[i]} {pos[i+1]}')
# gloss lies between position and next
def text_between(s,e):
    (l1,c1),(l2,c2)=s,e
    if l1==l2: return L[l1-1][c1:c2]
    return '\n'.join([L[l1-1][c1:]]+L[l1:l2-1]+[L[l2-1][:c2]])
for i,u in enumerate(U):
    seg=text_between(pos[i],pos[i+1])
    if u['gloss'] not in seg: err.append(f"gloss not in segment {u['first']}: {u['gloss']}")
print('errors:',err or 'none')
from collections import Counter
print(Counter(idx[u['last']]-idx[u['first']]+1 for u in U))
print(L[308][:60])
