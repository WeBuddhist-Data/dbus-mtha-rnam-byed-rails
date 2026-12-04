import re,sys
src=open(sys.argv[1],encoding='utf-8').read()
tree=open(sys.argv[2],encoding='utf-8').read().splitlines()
ORD=['དང་པོ་','གཉིས་པ་','གསུམ་པ་','བཞི་པ་','ལྔ་པ་','དྲུག་པ་','བདུན་པ་','བརྒྱད་པ་','དགུ་པ་','བཅུ་པ་']
def norm(s):
    s=s.replace('༌','་'); s=re.sub(r'[།༎\s]+','',s); return s
# build normalized src with map to line numbers
ns=[];lm=[]
for i,l in enumerate(src.split('\n'),1):
    n=norm(l); ns.append(n); lm+= [i]*len(n)
N=''.join(ns)
cur=0;hit=0;miss=[]
for t in tree:
    m=re.match(r'\s*\* ([\d.]+) (.*)',t)
    if not m: continue
    num,txt=m.groups()
    for o in ORD:
        if txt.startswith(o): txt=txt[len(o):];break
    w=norm(txt).rstrip('་')
    p=N.find(w,cur)
    if p>=0 and lm[p]-lm[min(cur,len(lm)-1)]<=60: hit+=1; cur=p; print('OK ',num,lm[p],txt)
    elif p>=0:
        q=N.find(w); miss.append((num,txt,lm[p])); print('FAR',num,txt,'next-after-cursor:',lm[p],'first:',lm[q])
    else:
        q=N.find(w); miss.append((num,txt,lm[q] if q>=0 else None)); print('MISS',num,txt,'anywhere:',lm[q] if q>=0 else None)
print('matched',hit,'missed',len(miss))
