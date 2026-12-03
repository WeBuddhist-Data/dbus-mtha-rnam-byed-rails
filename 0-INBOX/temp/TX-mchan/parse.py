import glob,re,json
root=open(glob.glob('1-SOURCES/Text/*.md')[0],encoding='utf8').read().split('\n')
com=open(glob.glob('1-SOURCES/Commentaries/*.md')[0],encoding='utf8').read().split('\n')
def blocks():
    out=[];cur=[]
    for l in root:
        if not l.strip(): cur=[];continue
        m=re.search(r'\^([0-9a-z-]+)\s*$',l)
        cur.append(l)
        if m:
            out.append((m.group(1),cur));cur=[]
    return out
