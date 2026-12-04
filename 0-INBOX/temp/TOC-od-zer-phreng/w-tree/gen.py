import sys
ORD=['དང་པོ་','གཉིས་པ་','གསུམ་པ་','བཞི་པ་','ལྔ་པ་','དྲུག་པ་','བདུན་པ་','བརྒྱད་པ་','དགུ་པ་','བཅུ་པ་']
rows=[l.split('|',1) for l in open('tree.txt',encoding='utf-8').read().splitlines() if l.strip()]
cnt=[0]*20; out=['## དཀར་ཆག / Table of Contents','']
prev=0
for d,t in rows:
    d=int(d); assert d<=prev+1,(d,t); prev=d
    cnt[d-1]+=1
    for k in range(d,20): cnt[k]=0
    num='.'.join(str(c) for c in cnt[:d])+('.' if d==1 else '')
    n=cnt[d-1]
    o=[i+1 for i,x in enumerate(ORD) if t.startswith(x)]
    if o and o[0]!=n: print('ORD MISMATCH',num,t)
    t=t.rstrip('་')
    if t.endswith('ང'): t+='༌།'
    elif t[-1] in 'གཀཤ': t+=' །'
    else: t+='།'
    out.append('   '*(d-1)+f'* {num} {t}')
open('../../toc-tree-od-zer-phreng.md','w',encoding='utf-8').write('\n'.join(out)+'\n')
print(len(rows))
