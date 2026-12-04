import re
C='1-SOURCES/Commentaries/དབུས་དང་མཐའ་རྣམ་པར་འབྱེད་པའི་བསྟན་བཅོས་ཀྱི་འགྲེལ་པ་འོད་ཟེར་ཕྲེང་བ།.md'
t=open(C,encoding='utf-8').read(); L=t.split('\n')
print(len(L),len(t),L[0][:40])
for i,l in enumerate(L,1):
    if re.search(r'ལེའུ་(སྟེ་)?(དང་པོ|གཉིས་པ|གསུམ་པ)',l) and ('འོ།' in l[-60:] or 'ཞེས' in l): print(i,len(l),l[-150:])
