import re,glob
src=glob.glob('1-SOURCES/Commentaries/*མི་ཕམ་དགོངས་རྒྱན།.md')[0]
T=open(src,encoding='utf8').read()
T=T.replace('༌','་')
starts=[0]
for m in re.finditer('\n',T): starts.append(m.end())
import bisect
def ln(p): return bisect.bisect_right(starts,p)
ords=['དང་པོ','གཉིས་པ','གསུམ་པ','བཞི་པ','ལྔ་པ','དྲུག་པ','བདུན་པ','བརྒྱད་པ','དགུ་པ','བཅུ་པ']
tree=open('0-INBOX/temp/toc-tree-mipham-dgongs-rgyan.md',encoding='utf8').read().split('\n')
pos=0;hit=0;miss=[];n=0
for l in tree:
    m=re.match(r'\s*\* ([\d.]+) (.*)',l)
    if not m: continue
    n+=1
    t=m.group(2).replace('༌','་')
    t=re.sub(r'[\s།]+$','',t)
    for o in sorted(ords,key=len,reverse=True):
        if t.startswith(o): t=t[len(o):].lstrip('་');break
    # also ordinals like དང་པོའི
    t=t.rstrip('་')
    core=re.sub(r'་པ$','',t)  # tolerate པ
    i=T.find(core,pos)
    if i<0:
        miss.append((m.group(1),t,ln(pos)));
        j=T.find(core)
        print('MISS',m.group(1),t,'prev-pos-line',ln(pos),'first-anywhere',ln(j) if j>=0 else None)
    else:
        hit+=1;pos=i
print(n,hit,len(miss))
