import sys
t=open('1-SOURCES/Commentaries/དབུས་དང་མཐའ་རྣམ་པར་འབྱེད་པའི་འགྲེལ་བཤད།.md',encoding='utf-8').read().split('\n')
a,b=int(sys.argv[1]),int(sys.argv[2])
for i in range(a,b+1):
    if t[i-1].strip(): print(f'[{i}] {t[i-1]}')
