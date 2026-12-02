import re,sys
t=open('0-INBOX/temp/toc-candidates-mipham-dgongs-rgyan.md',encoding='utf8').read().split('\n')
out=[];n=0
i=0
while i<len(t):
    if t[i].startswith('SECTION_TITLE:'):
        n+=1
        title=t[i][14:].strip()
        items=[]
        j=i+2
        while j<len(t) and t[j].strip():
            items.append(t[j].strip());j+=1
        out.append(f"{n}|{title}|{' ; '.join(items) if items!=['[implicit]'] else ''}")
        i=j
    else:i+=1
open('0-INBOX/temp/TOC-mipham-dgongs-rgyan/w-tree/compact.txt','w',encoding='utf8').write('\n'.join(out))
print(n)
