import glob,sys
f=glob.glob('1-SOURCES/Commentaries/*མི་ཕམ་དགོངས་རྒྱན།.md')[0]
L=open(f,encoding='utf8').read().split('\n')
a,b,h,t=map(int,sys.argv[1:5])
for i in range(a,b+1):
    l=L[i-1]
    if not l.strip():continue
    print(f"[{i}] "+(l if len(l)<=h+t else l[:h]+' ... '+l[-t:]))
