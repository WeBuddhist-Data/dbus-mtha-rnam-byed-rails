import json,re
C='1-SOURCES/Commentaries/དབུས་དང་མཐའ་རྣམ་པར་འབྱེད་པའི་བསྟན་བཅོས་ཀྱི་འགྲེལ་པ་འོད་ཟེར་ཕྲེང་བ།.md'
R='1-SOURCES/Text/དབུས་དང་མཐའ་རྣམ་པར་འབྱེད་པའི་ཚིག་ལེའུར་བྱས་པ།.md'
t=open(C,encoding='utf-8').read();L=t.split('\n')
assert len(L)==466 and L[0].startswith('༄༅། །ར སྨི མཱ ལ ནཱ མ'),len(L)
r=open(R,encoding='utf-8').read()
# root lines for chapter 1
lines=[]
for m in re.finditer(r'((?:[^\n]+\n)+?)[^\n]*\^1-(\d+)\b',''):pass
blocks=re.split(r'\n\s*\n',r)
for b in blocks:
    m=re.search(r'\^1-(\d+)\s*$',b.strip())
    if m:
        n=int(m.group(1))
        if n==0: continue
        ls=[x for x in b.strip().split('\n') if x.strip()]
        for i in range(len(ls)): lines.append(f"1.{n}.{i+1}")
print('root ch1 lines',len(lines))
U=json.load(open('0-INBOX/temp/TX-odzer/units_ch1.json',encoding='utf-8'))
P=json.load(open('0-INBOX/temp/TX-odzer/place_ch1.json',encoding='utf-8'))
err=[]
idx={k:i for i,k in enumerate(lines)}
exp=0
def pos(it):
    l=L[it['line']-1]; p=it['phrase']
    if p is None: return (it['line'],0)
    c=l.count(p)
    if c!=1: err.append(f"{it} phrase count {c}"); return (it['line'],l.find(p))
    i=l.find(p)
    if not l[:i].rstrip().endswith('།'): err.append(f"no shad before {p}")
    return (it['line'],i)
for u in U:
    a,b=idx[u['first']],idx[u['last']]
    if a!=exp: err.append(f"gap/overlap at {u['first']}")
    if b<a: err.append('rev '+u['first'])
    exp=b+1
    if not (1<=u['line']<=466): err.append('line')
if exp!=len(lines): err.append(f'coverage ends {exp}/{len(lines)}')
seq=[('P0',P[0]),('P1',P[1])]+[(u['first'],u) for u in U]+[('P2',P[2])]
ps=[pos(x) for _,x in seq]
for i in range(1,len(ps)):
    if not ps[i]>ps[i-1]: err.append(f'order {seq[i][0]} {ps[i]} <= {ps[i-1]}')
# gloss between position and next
for i,(k,u) in enumerate(seq):
    if 'gloss' not in u: continue
    s=ps[i]; e=ps[i+1]
    text='\n'.join(L[s[0]-1:e[0]]) ; 
    st=s[1]; en=len(text)-(len(L[e[0]-1])-e[1])
    seg=text[st:en]
    if u['gloss'] not in seg: err.append(f'gloss misplaced {k}')
for j,p in enumerate(P):
    s=ps[[0,1,len(ps)-1][j]]
    if p['evidence'] not in L[s[0]-1][s[1]:]: err.append(f'evidence {p["blocks"]}')
print('units',len(U)); print('ERR',err or 'none')
from collections import Counter
print(Counter(idx[u['last']]-idx[u['first']]+1 for u in U))
