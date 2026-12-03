import json
P='1-SOURCES/Commentaries/དབུས་དང་མཐའ་རྣམ་པར་འབྱེད་པའི་ཚིག་ལེའུ་བྱས་པ་ཞེས་བྱ་བའི་མཆན་འགྲེལ།.md'
T=open(P,encoding='utf8').read().split('\n')
assert len(T)==165 and T[0].startswith('༄༅། །དབུས་དང་མཐའ་རྣམ་པར་འབྱེད་པའི་ཚིག་ལེའུ་བྱས་པ་ཞེས་བྱ་བའི་མཆན་འགྲེལ་བཞུགས་སོ')
U=json.load(open('0-INBOX/temp/TX-mchan2/units_ch2.json',encoding='utf8'))
pl=json.load(open('0-INBOX/temp/TX-mchan2/place_ch2.json',encoding='utf8'))
# coverage
exp=[(b,l) for b in range(1,20) for l in range(1,5)]
got=[]
for u in U:
    a=tuple(map(int,u['first'].split('.')[1:]));b=tuple(map(int,u['last'].split('.')[1:]))
    i=exp.index(a);j=exp.index(b);assert i<=j
    got+=exp[i:j+1]
assert got==exp,'coverage'
def pos(u):
    L=u['line'];assert 1<=L<=165
    t=T[L-1];ph=u['phrase']
    if ph is None: return (L,0)
    assert t.count(ph)==1,('count',u['first'],t.count(ph))
    c=t.index(ph);assert c>0,('pos0',u['first']);return (L,c)
ps=[pos(u) for u in U]
for k in range(1,len(ps)): assert ps[k]>ps[k-1],('order',U[k]['first'],ps[k-1],ps[k])
def text_between(a,b):
    if a[0]==b[0]: return T[a[0]-1][a[1]:b[1]]
    s=T[a[0]-1][a[1]:]
    for L in range(a[0]+1,b[0]): s+=T[L-1]
    return s+T[b[0]-1][:b[1]]
for k,u in enumerate(U):
    end=ps[k+1] if k+1<len(U) else (len(T),0)
    if k+1==len(U): end=(61,0)
    seg=text_between(ps[k],end)
    assert u['gloss'] in seg,('gloss',u['first'],u['gloss'])
for p in pl:
    t=T[p['line']-1];assert t.count(p['phrase'])==1 and p['evidence'] in t
    assert (p['line'],t.index(p['phrase']))>ps[-1]
print('ok',len(U))
import collections
print(collections.Counter(len([1 for b in exp[exp.index(tuple(map(int,u['first'].split('.')[1:]))):exp.index(tuple(map(int,u['last'].split('.')[1:])))+1]]) for u in U))
