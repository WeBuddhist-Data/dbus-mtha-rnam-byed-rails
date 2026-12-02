import re,glob
f=glob.glob('1-SOURCES/Commentaries/*མི་ཕམ་དགོངས་རྒྱན།.md')[0]
L=open(f,encoding='utf8').read().split('\n')
ords='དང་པོ|གཉིས་པ|གསུམ་པ|བཞི་པ|ལྔ་པ|དྲུག་པ|བདུན་པ|བརྒྱད་པ|དགུ་པ|བཅུ་པ|བཅུ་གཅིག་པ|བཅུ་གཉིས་པ'
pat=re.compile(r'(?:(?<=།)|(?<=། )|^)\s*((?:'+ords+r')[^།]{0,70}།?)')
out=[]
for i,l in enumerate(L,1):
    ms=pat.findall(l)
    out.append(f"[{i}] len{len(l)} :: "+' | '.join(m.strip() for m in ms))
open('0-INBOX/temp/TOC-mipham-dgongs-rgyan/w-tree/ord.txt','w',encoding='utf8').write('\n'.join(out))
