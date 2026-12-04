import re,sys
C='1-SOURCES/Commentaries/དབུས་དང་མཐའ་རྣམ་པར་འབྱེད་པའི་བསྟན་བཅོས་ཀྱི་འགྲེལ་པ་འོད་ཟེར་ཕྲེང་བ།.md'
L=open(C,encoding='utf-8').read().split('\n')
for p in sys.argv[1:]:
  for i,l in enumerate(L,1):
    for m in re.finditer(p,l): print(i,m.start(),len(l),'|',l[max(0,m.start()-80):m.end()+80].replace('\n',' '))
