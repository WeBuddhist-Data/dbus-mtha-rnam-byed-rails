import json,collections
B=r"C:\Users\LENOVO\Obside\dbus-mtha-rnam-byed-rails\\"
p=B+r"1-SOURCES\Commentaries\དབུས་དང་མཐའ་རྣམ་པར་འབྱེད་པའི་ཚིག་ལེའུ་བྱས་པ་ཞེས་བྱ་བའི་མཆན་འགྲེལ།.md"
t=open(p,encoding='utf8').read().split('\n')
assert len(t)==165 and t[0].startswith("༄༅། །དབུས་དང་མཐའ་རྣམ་པར་འབྱེད་པའི་ཚིག་ལེའུ་བྱས་པ་ཞེས་བྱ་བའི་མཆན་འགྲེལ་བཞུགས་སོ")
U=json.load(open(B+r"0-INBOX\temp\TX-mchan2\units_ch4.json",encoding='utf8'))
exp=[]
for b in range(1,20):
    for l in range(1,(3 if b==18 else 4)+1): exp.append("4.%d.%d"%(b,l))
got=[]
for x in U:
    f=[int(v) for v in x["first"].split('.')];l=[int(v) for v in x["last"].split('.')]
    assert f[1]==l[1]
    for k in range(f[2],l[2]+1): got.append("4.%d.%d"%(f[1],k))
print("coverage ok" if got==exp else ("COVERAGE BAD",set(exp)^set(got)))
pos=[]
for x in U:
    ln=x["line"];assert 1<=ln<=165
    s=t[ln-1]
    if x["phrase"] is None: c=0
    else:
        n=s.count(x["phrase"]);c=s.find(x["phrase"])
        if n!=1 or c==0: print("PHRASE BAD",x["first"],n,c)
    pos.append((ln,c))
for a,b in zip(pos,pos[1:]):
    if not a<b: print("ORDER BAD",a,b)
P=json.load(open(B+r"0-INBOX\temp\TX-mchan2\place_ch4.json",encoding='utf8'))[0]
pp=(P["line"],t[P["line"]-1].find(P["phrase"]))
print("4-a",pp,t[P["line"]-1].count(P["phrase"]),pp>pos[-1])
ends=pos[1:]+[pp]
for x,a,e in zip(U,pos,ends):
    # text from a to e
    if a[0]==e[0]: seg=t[a[0]-1][a[1]:e[1]]
    else:
        seg=t[a[0]-1][a[1]:]+"\n"+"\n".join(t[a[0]:e[0]-1])+"\n"+t[e[0]-1][:e[1]]
    if x["gloss"] not in seg: print("GLOSS BAD",x["first"])
    if seg.count(x["gloss"])>1: print("gloss multi",x["first"])
sizes=collections.Counter(len(range(int(x["first"].split('.')[2]),int(x["last"].split('.')[2])+1)) for x in U)
print(len(U),sizes)
