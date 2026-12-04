import json
O='0-INBOX/temp/TX-grelbshad/'
t=open('1-SOURCES/Commentaries/དབུས་དང་མཐའ་རྣམ་པར་འབྱེད་པའི་འགྲེལ་བཤད།.md',encoding='utf-8').read().split('\n')
assert len(t)==1982,len(t)
root=[k for k,_ in json.load(open(O+'ch1/rootlines.json',encoding='utf-8')) if not k.startswith('1.0')]
U=json.load(open(O+'units_ch1.json',encoding='utf-8'))
P=json.load(open(O+'place_ch1.json',encoding='utf-8'))
err=[]
def pos(e):
    ln=e['line']; ph=e['phrase']
    if not (1<=ln<=1982): err.append(('line',e)); return None
    s=t[ln-1]
    if ph is None: return (ln,0)
    c=s.count(ph)
    if c!=1: err.append(('phrase count %d'%c,ln,ph)); return None
    i=s.index(ph)
    if not s[:i].rstrip().endswith('།'): err.append(('no shad',ln,ph))
    return (ln,i)
# coverage
idx=0
for u in U:
    if root[idx]!=u['first']: err.append(('gap/overlap',u['first'],root[idx]))
    j=root.index(u['last'])
    if j<root.index(u['first']): err.append(('order in unit',u))
    idx=j+1
if idx!=len(root): err.append(('not covered to end',root[idx:]))
ps=[pos(u) for u in U]
for a,b,u in zip(ps,ps[1:],U[1:]):
    if a and b and not a<b: err.append(('not increasing',u['first'],a,b))
# gloss between position and next
def text_between(a,b):
    if b is None: b=(546,len(t[545]))
    if a[0]==b[0]: return t[a[0]-1][a[1]:b[1]]
    s=t[a[0]-1][a[1]:]+'\n'+'\n'.join(t[a[0]:b[0]-1])+'\n'+t[b[0]-1][:b[1]]
    return s
for k,u in enumerate(U):
    if ps[k] is None: continue
    nxt=ps[k+1] if k+1<len(ps) else None
    if u['gloss'] not in text_between(ps[k],nxt): err.append(('gloss not in span',u['first'],u['gloss']))
pp=[pos(p) for p in P]
if pp[0] and ps[0] and not pp[-2]<ps[0]: err.append('front matter after first unit')
if pp[-1] and ps[-1] and not ps[-1]<pp[-1]: err.append('1-a before last unit')
for p in P:
    if p['evidence'] not in t[p['line']-1]: err.append(('evidence',p['blocks']))
from collections import Counter
sz=Counter(root.index(u['last'])-root.index(u['first'])+1 for u in U)
print('units',len(U),'sizes',dict(sorted(sz.items())))
print('errors',err if err else 'none')
