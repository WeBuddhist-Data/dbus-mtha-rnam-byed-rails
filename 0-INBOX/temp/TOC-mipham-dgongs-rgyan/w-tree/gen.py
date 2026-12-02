import re
L=[l.rstrip('\n') for l in open('plain.txt',encoding='utf8') if l.strip()]
cnt=[];out=['## དཀར་ཆག / Table of Contents','']
def shad(t):
    t=t.rstrip('་')
    c=t[-1]
    if c=='ང': return t+'༌།'
    if c in 'ཀགཤ': return t+' །'
    return t+'།'
for l in L:
    d=len(l)-len(l.lstrip('.'))
    t=l.lstrip('.')
    while len(cnt)<d: cnt.append(0)
    del cnt[d:]
    cnt[d-1]+=1
    out.append('   '*(d-1)+'* '+'.'.join(map(str,cnt))+('.' if d==1 else '')+' '+shad(t))
open('../../toc-tree-mipham-dgongs-rgyan.md','w',encoding='utf8').write('\n'.join(out)+'\n')
print(len(L))
