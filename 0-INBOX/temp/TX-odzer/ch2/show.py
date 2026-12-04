import sys
C='1-SOURCES/Commentaries/དབུས་དང་མཐའ་རྣམ་པར་འབྱེད་པའི་བསྟན་བཅོས་ཀྱི་འགྲེལ་པ་འོད་ཟེར་ཕྲེང་བ།.md'
L=open(C,encoding='utf-8').read().split('\n')
a,b=int(sys.argv[1]),int(sys.argv[2])
for i in range(a,b+1): print(f'[{i}] len={len(L[i-1])}\n{L[i-1]}')
