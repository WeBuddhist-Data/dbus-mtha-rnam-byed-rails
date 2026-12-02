import sys,json,re,collections;sys.path.insert(0,'.')
from common import *
P=json.load(open('placements.json',encoding='utf-8'));U=json.load(open('units.json',encoding='utf-8'))
bad=0
def pos(line,ph):
    global bad
    l=COM[line-1]
    if ph is None: return 0
    if l.count(ph)!=1 or l.find(ph)==0: print('BADPHRASE',line,ph);bad+=1;return None
    return l.find(ph)
# Table 1
order=[b for b,_ in root_blocks()]
flat=[b for e in P for b in e['blocks']]
print('T1 order==root order:',flat==order,len(flat),len(set(flat)))
prev=(0,0);back=[]
for i,e in enumerate(P):
    c=pos(e['line'],e['phrase']);
    if c is None: continue
    p=(e['line'],c)
    if p<prev: back.append((e['blocks'],p,prev))
    # evidence
    l=COM[e['line']-1];k=l.find(e['evidence'],c)
    if k<0: print('EVID NOT FOUND',e['blocks']);bad+=1
    else:
        # before next entry position if same line & forward
        if i+1<len(P):
            nc=pos(P[i+1]['line'],P[i+1]['phrase'])
            if nc is not None and P[i+1]['line']==e['line'] and nc>c and k+len(e['evidence'])>nc: print('EVID PAST NEXT',e['blocks']);bad+=1
    prev=p
print('T1 backward steps:',back)
# Table 2
def key(c): return tuple(map(int,c.split('.')))
allL=[]
for bid,ls in root_blocks():
    m=re.fullmatch(r'([1-5])-(\d+)',bid)
    if m: allL+=[(int(m.group(1)),int(m.group(2)),i+1) for i in range(len(ls))]
got=[];prev=(0,0)
for i,u in enumerate(U):
    c=pos(u['line'],u['phrase'])
    if c is None: continue
    p=(u['line'],c)
    if p<=prev: print('NOT INCREASING',u['first']);bad+=1
    prev=p
    f,l=key(u['first']),key(u['last'])
    got+=[x for x in allL if f<=x<=l]
    ln=COM[u['line']-1];k=ln.find(u['gloss'],c)
    if k<0: print('GLOSS NOT FOUND',u['first']);bad+=1
    elif i+1<len(U) and U[i+1]['line']==u['line']:
        nc=pos(U[i+1]['line'],U[i+1]['phrase'])
        if nc and k+len(u['gloss'])>nc: print('GLOSS PAST NEXT',u['first']);bad+=1
print('T2 coverage exact:',got==allL,len(got),len(allL))
sizes=collections.Counter()
for u in U:
    f,l=key(u['first']),key(u['last'])
    sizes[len([x for x in allL if f<=x<=l])]+=1
print('units',len(U),'size dist (lines:count)',sorted(sizes.items()))
print('bad',bad)
print('toc empty:',[u['first'] for u in U if not u['toc']][:5])
