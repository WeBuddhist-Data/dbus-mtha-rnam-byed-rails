import json,re
C='1-SOURCES/Commentaries/དབུས་དང་མཐའ་རྣམ་པར་འབྱེད་པའི་འགྲེལ་བཤད།.md'
R='1-SOURCES/Text/དབུས་དང་མཐའ་རྣམ་པར་འབྱེད་པའི་ཚིག་ལེའུར་བྱས་པ།.md'
L=open(C,encoding='utf-8').read().split('\n'); assert len(L)==1982
# root lines of ch2
rl=[];cur=[]
for ln in open(R,encoding='utf-8').read().split('\n'):
    if ln.strip()=='' : continue
    if ln.startswith('#'): cur=[]; continue
    m=re.search(r'\^2-(\d+)\s*$',ln)
    cur.append(ln)
    if m:
        for i,x in enumerate(cur): rl.append((int(m.group(1)),i+1))
        cur=[]
    elif re.search(r'\^\S+\s*$',ln) or ln.startswith('#'): cur=[]
keys=[f"2.{b}.{l}" for b,l in rl]
print('root lines',len(keys))
U=json.load(open('0-INBOX/temp/TX-grelbshad/units_ch2.json',encoding='utf-8'))
P=json.load(open('0-INBOX/temp/TX-grelbshad/place_ch2.json',encoding='utf-8'))
def pos(u):
    t=L[u['line']-1]
    if u['phrase'] is None: return (u['line'],0)
    assert t.count(u['phrase'])==1,('phrase count',u)
    c=t.index(u['phrase']); assert t[:c].rstrip().endswith('།'),('no shad',u)
    return (u['line'],c)
idx=0;prev=None;errs=0
ps=[pos(u) for u in U]+[pos(P[0])]
for k,u in enumerate(U):
    assert keys[idx]==u['first'],(u,keys[idx]); j=keys.index(u['last']); assert j>=idx; idx=j+1
    assert 1<=u['line']<=1982
    if prev: assert ps[k]>prev,('order',u)
    prev=ps[k]
    a=ps[k];b=ps[k+1]
    text='\n'.join(L[a[0]-1:b[0]]) ; s=sum(len(x)+1 for x in L[a[0]-1:a[0]-1]) 
    # gloss between a and b
    seg=L[a[0]-1][a[1]:] if a[0]!=b[0] else L[a[0]-1][a[1]:b[1]]
    if a[0]!=b[0]: seg+='\n'+'\n'.join(L[a[0]:b[0]-1])+'\n'+L[b[0]-1][:b[1]]
    if u['gloss'] not in seg: print('GLOSS MISS',u['first']);errs+=1
assert idx==len(keys),('coverage',idx)
sizes={}
for u in U:
    n=keys.index(u['last'])-keys.index(u['first'])+1; sizes[n]=sizes.get(n,0)+1
print('units',len(U),'sizes',sorted(sizes.items()),'errs',errs,'OK')
