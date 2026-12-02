import re,glob
F=glob.glob('1-SOURCES/Commentaries/*མཆན་འགྲེལ།.md')[0]
L=open(F,encoding='utf8').read().split('\n')
off=[];s=''
for i,l in enumerate(L,1):
    off.append(len(s)); s+=l+'\n'
def norm(x): return re.sub(r'[\s།༌་]','',x.replace('༌','་'))
# normalized text with map to line
ns='';mp=[]
for i,l in enumerate(L,1):
    for ch in l:
        if ch in ' །་༌\t': continue
        ns+=ch;mp.append(i)
ords=['དང་པོ','གཉིས་པ','གསུམ་པ','བཞི་པ','ལྔ་པ','དྲུག་པ','བདུན་པ','བརྒྱད་པ','དགུ་པ','བཅུ་པ']
pos=0;hit=0;miss=[];lines=[]
for line in open('0-INBOX/temp/toc-tree-mchan-grel.md',encoding='utf8'):
    m=re.match(r'\s*\* ([\d.]+?)\.? (.*)',line)
    if not m: continue
    num,t=m.groups(); t=norm(t)
    # ordinal removed
    for o in ords:
        if t.startswith(norm(o)) and len(t)>len(norm(o))+1: 
            if t[len(norm(o)):].startswith(('ལ',)) and len(t)<=len(norm(o))+2: break
            t=t[len(norm(o)):];break
    k=ns.find(t,pos)
    if k<0:
        g=ns.find(t); miss.append((num,t,mp[g] if g>=0 else None)); continue
    hit+=1;pos=k+1;lines.append((num,mp[k]))
print(hit,len(miss))
for x in miss:print(x)
print(lines)
