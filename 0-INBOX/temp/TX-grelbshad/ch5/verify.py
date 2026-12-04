import json,re
C=open("1-SOURCES/Commentaries/དབུས་དང་མཐའ་རྣམ་པར་འབྱེད་པའི་འགྲེལ་བཤད།.md",encoding="utf-8").read().split('\n')
R=open("1-SOURCES/Text/དབུས་དང་མཐའ་རྣམ་པར་འབྱེད་པའི་ཚིག་ལེའུར་བྱས་པ།.md",encoding="utf-8").read().split('\n')
# root keys
keys=[];buf=[];inch=False
for ln in R:
    if '^5-0' in ln: inch=True; continue
    if not inch: continue
    if '^5-a' in ln: break
    if not ln.strip(): continue
    buf.append(ln)
    m=re.search(r'\^5-(\d+)([ab]?)\s*$',ln)
    if m:
        n=int(m.group(1)); start=sum(1 for k in keys if k[0]==n)
        for i,_ in enumerate(buf): keys.append((n,start+i+1))
        buf=[]
K=[f"5.{n}.{l}" for n,l in keys]
print("root lines",len(K))
U=json.load(open("0-INBOX/temp/TX-grelbshad/units_ch5.json",encoding="utf-8"))
err=[]
idx=0;pos=[]
for u in U:
    if u['first']!=K[idx]: err.append(("gap/overlap",u['first'],K[idx]))
    j=K.index(u['last'])
    if j<K.index(u['first']): err.append(("order",u))
    idx=j+1
    L=u['line']
    if L>1982: err.append(("line",L))
    s=C[L-1]
    if u['phrase'] is None: col=0
    else:
        if s.count(u['phrase'])!=1: err.append(("phrase count",u['first'],s.count(u['phrase'])))
        col=s.find(u['phrase'])
        if not s[:col].rstrip().endswith('།'): err.append(("no shad",u['first']))
    pos.append((L,col))
if idx!=len(K): err.append(("uncovered",K[idx:]))
for a,b in zip(pos,pos[1:]):
    if not b>a: err.append(("pos order",a,b))
# gloss check
def text_between(a,b):
    (l1,c1),(l2,c2)=a,b
    if l1==l2: return C[l1-1][c1:c2]
    return C[l1-1][c1:]+'\n'+'\n'.join(C[l1:l2-1])+'\n'+C[l2-1][:c2]
P=json.load(open("0-INBOX/temp/TX-grelbshad/place_ch5.json",encoding="utf-8"))
ppos=[]
for p in P:
    s=C[p['line']-1]
    if p['phrase'] is None: col=0
    else:
        if s.count(p['phrase'])!=1: err.append(("pphrase",p['blocks']))
        col=s.find(p['phrase'])
        if not s[:col].rstrip().endswith('།'): err.append(("pshad",p['blocks']))
    if p['evidence'] and p['evidence'] not in s: err.append(("evidence",p['blocks']))
    ppos.append((p['line'],col))
ends=pos[1:]+[ppos[0]]
for u,a,b in zip(U,pos,ends):
    if u['gloss'] not in text_between(a,b): err.append(("gloss",u['first'],u['gloss']))
if not ppos[0]>pos[-1]: err.append(("place before last unit",))
for a,b in zip(ppos,ppos[1:]):
    if b<a: err.append(("place order",))
print("units",len(U)); print("errors",len(err))
for e in err: print(e)
from collections import Counter
print(Counter(K.index(u['last'])-K.index(u['first'])+1 for u in U))
