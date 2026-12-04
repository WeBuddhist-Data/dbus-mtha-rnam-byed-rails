import re,sys
src=sys.argv[1]
lines=open(src,encoding='utf-8').read().split('\n')
ORD=r'(དང་པོ|གཉིས་པ|གསུམ་པ|བཞི་པ|ལྔ་པ|དྲུག་པ|བདུན་པ|བརྒྱད་པ|དགུ་པ|བཅུ་པ|བཅུ་གཅིག་པ|བཅུ་གཉིས་པ|བཅུ་གསུམ་པ|བཅུ་བཞི་པ|བཅོ་ལྔ་པ|བཅུ་དྲུག་པ|བཅུ་བདུན་པ|བཅོ་བརྒྱད་པ|བཅུ་དགུ་པ|ཉི་ཤུ་པ)'
pat=re.compile(r'(?:^|[།༎]\s*|\s)'+ORD+r'(?=[་།\s])')
out=[]
for i,l in enumerate(lines,1):
    for m in pat.finditer(l):
        s=m.start(1)
        out.append(f"{i}:{s}: {l[s:s+110]}")
open(sys.argv[2],'w',encoding='utf-8').write('\n'.join(out))
print(len(out))
