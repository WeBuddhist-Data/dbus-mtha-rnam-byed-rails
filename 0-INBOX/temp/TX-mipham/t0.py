from common import *
b=root_blocks()
print(len(b),[ (i,len(l)) for i,l in b if len(l)!=4])
print([i for i,l in b][:5],[i for i,l in b][-5:])
nodes=toc_nodes();print(len(nodes))
miss=0
for n,t in nodes:
    pos=None
    for i,l in enumerate(COM,1):
        k=l.find(t.rstrip('།').rstrip())
        if k>=0: pos=(i,k);break
    if not pos: miss+=1;print('MISS',n,t[:40])
print(miss)
