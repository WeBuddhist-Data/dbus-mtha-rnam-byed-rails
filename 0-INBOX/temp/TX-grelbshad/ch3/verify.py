import json,re
L=open('1-SOURCES/Commentaries/དབུས་དང་མཐའ་རྣམ་པར་འབྱེད་པའི་འགྲེལ་བཤད།.md',encoding='utf-8').read().split('\n')
R=open('1-SOURCES/Text/དབུས་དང་མཐའ་རྣམ་པར་འབྱེད་པའི་ཚིག་ལེའུར་བྱས་པ།.md',encoding='utf-8').read().split('\n')
# root keys for chapter 3
keys=[];buf=[]
for s in R:
    s=s.strip()
    m=re.search(r'\^3-(\d+)$',s)
    if s.startswith('##'): buf=[];continue
    if not s: continue
    if m:
        buf.append(s); n=int(m.group(1))
        for i,_ in enumerate(buf,1): keys.append(f"3.{n}.{i}")
        buf=[]
    elif '^' not in s and keys is not None and s.endswith('།') : buf.append(s)
# restrict buf collection to chapter 3 section
start=[i for i,s in enumerate(R) if s.startswith('## ལེའུ་གསུམ་པ')][0]
end=[i for i,s in enumerate(R) if s.rstrip().endswith('^3-a')][0]
keys=[];buf=[]
for s in R[start+1:end]:
    s=s.strip()
    if not s: continue
    m=re.search(r'\^3-(\d+)$',s); buf.append(s)
    if m:
        n=int(m.group(1)); keys+= [f"3.{n}.{i}" for i in range(1,len(buf)+1)]; buf=[]
print('root lines',len(keys))
U=json.load(open('0-INBOX/temp/TX-grelbshad/units_ch3.json',encoding='utf-8'))
idx={k:i for i,k in enumerate(keys)}
err=[]
exp=0;pos=[]
for u in U:
    a,b=idx[u['first']],idx[u['last']]
    if a!=exp: err.append(('gap/overlap',u['first']))
    if b<a: err.append(('order',u['first']))
    exp=b+1
    ln=u['line']; s=L[ln-1]
    if ln>1982 or ln<854: err.append(('line',ln))
    if u['phrase'] is None: col=0
    else:
        c=s.count(u['phrase'])
        if c!=1: err.append(('phrase count',u['first'],c)); col=0
        else:
            col=s.index(u['phrase'])
            if not s[:col].rstrip().endswith('།'): err.append(('no shad',u['first']))
    pos.append((ln,col))
if exp!=len(keys): err.append(('coverage end',exp,len(keys)))
for i in range(1,len(pos)):
    if not pos[i]>pos[i-1]: err.append(('pos order',U[i]['first']))
# gloss
def text_between(p,q):
    (l1,c1),(l2,c2)=p,q
    if l1==l2: return L[l1-1][c1:c2]
    return '\n'.join([L[l1-1][c1:]]+L[l1:l2-1]+[L[l2-1][:c2]])
P=json.load(open('0-INBOX/temp/TX-grelbshad/place_ch3.json',encoding='utf-8'))
pl=P[0]; s=L[pl['line']-1]; c=s.count(pl['phrase']); col=s.index(pl['phrase'])
print('3-a count',c,'shad',s[:col].rstrip().endswith('།'))
endpos=(pl['line'],col)
for i,u in enumerate(U):
    q=pos[i+1] if i+1<len(U) else endpos
    if u['gloss'] not in text_between(pos[i],q): err.append(('gloss',u['first']))
print(err or 'OK')
from collections import Counter
sz=[idx[u['last']]-idx[u['first']]+1 for u in U]
print(len(U),sorted(Counter(sz).items()))
