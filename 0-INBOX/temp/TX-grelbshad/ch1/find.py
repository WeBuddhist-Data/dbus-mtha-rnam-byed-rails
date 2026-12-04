import re,json
C='1-SOURCES/Commentaries/དབུས་དང་མཐའ་རྣམ་པར་འབྱེད་པའི་འགྲེལ་བཤད།.md'
R='1-SOURCES/Text/དབུས་དང་མཐའ་རྣམ་པར་འབྱེད་པའི་ཚིག་ལེའུར་བྱས་པ།.md'
t=open(C,encoding='utf-8').read().split('\n')
r=open(R,encoding='utf-8').read().split('\n')
lines=[];buf=[]
for x in r[14:130]:
    x=x.strip()
    if not x: continue
    m=re.search(r'\^1-(\d+)$',x)
    buf.append(re.sub(r'\s*\^1-\d+$','',x))
    if m:
        n=int(m.group(1))
        for i,b in enumerate(buf): lines.append((f'1.{n}.{i+1}',b))
        buf=[]
json.dump(lines,open('0-INBOX/temp/TX-grelbshad/ch1/rootlines.json','w',encoding='utf-8'),ensure_ascii=False,indent=0)
def norm(s): return re.sub(r'[།༄༅\s]','',s).rstrip('་')
for k,b in lines:
    key=norm(b)
    hits=[]
    for i,l in enumerate(t[:546]):
        nl=re.sub(r'[།༄༅\s]','',l)
        c=nl.count(key)
        if c: hits.append(f'{i+1}x{c}' if c>1 else str(i+1))
    print(k,b,'|',' '.join(hits))
