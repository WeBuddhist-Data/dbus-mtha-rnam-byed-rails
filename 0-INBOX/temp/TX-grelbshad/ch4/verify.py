import json,re,sys
C=open('1-SOURCES/Commentaries/དབུས་དང་མཐའ་རྣམ་པར་འབྱེད་པའི་འགྲེལ་བཤད།.md',encoding='utf8').read().split('\n')
R=open('1-SOURCES/Text/དབུས་དང་མཐའ་རྣམ་པར་འབྱེད་པའི་ཚིག་ལེའུར་བྱས་པ།.md',encoding='utf8').read().split('\n')
# root line keys for ch4
keys=[];buf=[]
st=False
for l in R:
    if '^4-0' in l: st=True; continue
    if not st: continue
    if '^4-a' in l: break
    if l.strip(): buf.append(l)
    m=re.search(r'\^4-(\d+)\s*$',l)
    if m:
        for i,_ in enumerate(buf,1): keys.append(f"4.{m.group(1)}.{i}")
        buf=[]
print('root lines',len(keys))
U=json.load(open('0-INBOX/temp/TX-grelbshad/units_ch4.json',encoding='utf8'))
err=[];pos=[]
exp=0
for u in U:
    if keys.index(u['first'])!=exp: err.append(('gap/overlap',u['first']))
    exp=keys.index(u['last'])+1
    if keys.index(u['last'])<keys.index(u['first']): err.append(('rev',u['first']))
    L=u['line']
    if not (1<=L<=1982): err.append(('line',L))
    t=C[L-1]
    if u['phrase'] is None: col=0
    else:
        if t.count(u['phrase'])!=1: err.append(('phrase count',u['first'],t.count(u['phrase']))); col=0
        else:
            col=t.index(u['phrase'])
            if not t[:col].rstrip().endswith('།'): err.append(('no shad',u['first']))
    if not t.strip(): err.append(('empty line',u['first']))
    pos.append((L,col))
if exp!=len(keys): err.append(('coverage end',exp,len(keys)))
for a,b in zip(pos,pos[1:]):
    if not b>a: err.append(('order',a,b))
# gloss between position and next
ends=pos[1:]+[(1506,C[1505].index('བསྟན་བཅོས་དབུས་དང་མཐའ་རྣམ་པར་འབྱེད་པ་ལས་གཉེན་པོ'))]
for u,(L,c),(L2,c2) in zip(U,pos,ends):
    seg='\n'.join([C[L-1][c:]]+C[L:L2-1]+[C[L2-1][:c2]]) if L2>L else C[L-1][c:c2]
    if u['gloss'] not in seg: err.append(('gloss',u['first']))
P=json.load(open('0-INBOX/temp/TX-grelbshad/place_ch4.json',encoding='utf8'))
for p in P:
    t=C[p['line']-1]; c=t.index(p['phrase'])
    if t.count(p['phrase'])!=1 or not t[:c].rstrip().endswith('།') or p['evidence'] not in t[c:]: err.append(('place',p))
    if (p['line'],c)<=pos[-1]: err.append(('place order',))
print('units',len(U),'errors',err or 'none')
from collections import Counter
print(Counter(keys.index(u['last'])-keys.index(u['first'])+1 for u in U))
