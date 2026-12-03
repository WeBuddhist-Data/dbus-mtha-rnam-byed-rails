import sys
p='1-SOURCES/Commentaries/དབུས་དང་མཐའ་རྣམ་པར་འབྱེད་པའི་ཚིག་ལེའུ་བྱས་པ་ཞེས་བྱ་བའི་མཆན་འགྲེལ།.md'
t=open(p,encoding='utf8').read().split('\n')
a,b=int(sys.argv[1]),int(sys.argv[2])
for i in range(a,b+1):
    if t[i-1].strip(): print(i,t[i-1]);print()
