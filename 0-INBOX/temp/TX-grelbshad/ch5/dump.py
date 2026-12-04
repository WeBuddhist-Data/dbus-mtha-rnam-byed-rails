import sys
p="1-SOURCES/Commentaries/དབུས་དང་མཐའ་རྣམ་པར་འབྱེད་པའི་འགྲེལ་བཤད།.md"
L=open(p,encoding='utf-8').read().split('\n')
a,b=int(sys.argv[1]),int(sys.argv[2])
for i in range(a,b+1):
    if i<=len(L) and L[i-1].strip(): print(f"[{i}] {L[i-1]}")
