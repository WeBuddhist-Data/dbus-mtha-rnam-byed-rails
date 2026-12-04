import json,re
C='1-SOURCES/Commentaries/དབུས་དང་མཐའ་རྣམ་པར་འབྱེད་པའི་བསྟན་བཅོས་ཀྱི་འགྲེལ་པ་འོད་ཟེར་ཕྲེང་བ།.md'
R='1-SOURCES/Text/དབུས་དང་མཐའ་རྣམ་པར་འབྱེད་པའི་ཚིག་ལེའུར་བྱས་པ།.md'
t=open(C,encoding='utf-8').read();L=t.split('\n')
assert len(L)==466 and L[0].startswith('༄༅། །ར སྨི མཱ ལ ནཱ མ'),(len(L),L[0][:30])
# root line keys
keys=[];cur=[];n={}
for l in open(R,encoding='utf-8').read().split('\n'):
    s=l.strip()
    if not s: 
        cur=[];continue
    m=re.search(r'\^3-(\d+)\s*$',s)
    if s.startswith('#'): cur=[];continue
    cur.append(s)
    if m:
        b=int(m.group(1))
        for x in cur:
            n[b]=n.get(b,0)+1; keys.append(f'3.{b}.{n[b]}')
        cur=[]
    elif re.search(r'\^\d',s): cur=[]
keys=[k for k in keys if k!='3.0.1']
print('root lines',len(keys),keys[0],keys[-1])
U=json.load(open('0-INBOX/temp/TX-odzer/units_ch3.json',encoding='utf-8'))
idx={k:i for i,k in enumerate(keys)}
pos=[];exp=0;err=0
def P(line,ph):
    s=L[line-1]
    if ph is None: return 0
    c=s.count(ph)
    if c!=1: print('NOT UNIQUE',line,c,ph);return None
    i=s.index(ph)
    if not s[:i].rstrip().endswith('།'): print('NO SHAD',line,ph,s[max(0,i-15):i])
    return i
for u in U:
    a,b=idx[u['first']],idx[u['last']]
    if a!=exp or b<a: print('COVER',u['first'],u['last'],exp);err+=1
    exp=b+1
    assert 1<=u['line']<=466
    pos.append((u['line'],P(u['line'],u['phrase'])))
if exp!=len(keys): print('UNCOVERED tail',keys[exp:])
for i in range(1,len(pos)):
    if not pos[i]>pos[i-1]: print('ORDER',U[i]['first'],pos[i-1],pos[i])
# 3-a
pa=json.load(open('0-INBOX/temp/TX-odzer/place_ch3.json',encoding='utf-8'))
pend=(pa[0]['line'],P(pa[0]['line'],pa[0]['phrase']))
assert pend>pos[-1]
ends=pos[1:]+[pend]
for u,(l0,c0),(l1,c1) in zip(U,pos,ends):
    seg='\n'.join(L[l0-1:l1])  # join lines
    # build absolute
    st=sum(len(x)+1 for x in L[:l0-1])+c0; en=sum(len(x)+1 for x in L[:l1-1])+c1
    if u['gloss'] not in t[st:en]: print('GLOSS',u['first'],u['gloss'])
from collections import Counter
print('units',len(U),'sizes',Counter(idx[u['last']]-idx[u['first']]+1 for u in U))
print('done')
