import re,json,io
V='C:/Users/LENOVO/Obside/dbus-mtha-rnam-byed-rails/'
COM=open(V+'1-SOURCES/Commentaries/དབུས་དང་མཐའ་རྣམ་པར་འབྱེད་པའི་རྣམ་པར་བཤད་པ་མི་ཕམ་དགོངས་རྒྱན།.md',encoding='utf-8').read().split('\n')
ROOT=open(V+'1-SOURCES/Text/དབུས་དང་མཐའ་རྣམ་པར་འབྱེད་པའི་ཚིག་ལེའུར་བྱས་པ།.md',encoding='utf-8').read().split('\n')
TOCF=V+'0-INBOX/དབུས་དང་མཐའ་རྣམ་པར་འབྱེད་པའི་རྣམ་པར་བཤད་པ་མི་ཕམ་དགོངས་རྒྱན།/མི་ཕམ་དགོངས་རྒྱན། TOC Tree.md'
def root_blocks():
    """ordered list of (id, [lines])"""
    out=[];buf=[]
    for l in ROOT:
        m=re.search(r'\^([0-9a-z]+(?:-[0-9a-z]+)*)\s*$',l)
        if l.strip()=='' : continue
        if m:
            bid=m.group(1)
            txt=l[:m.start()].rstrip()
            buf.append(txt)
            if not bid.endswith('-0') and not l.startswith('#'):
                out.append((bid,buf))
            buf=[]
        elif l.startswith('#'): buf=[]
        else: buf.append(l.rstrip())
    return out
def toc_nodes():
    nodes=[]
    for l in open(TOCF,encoding='utf-8').read().split('\n'):
        m=re.match(r'\s*\* (\d+(?:\.\d+)*)\.? (.*)',l)
        if m: nodes.append((m.group(1),m.group(2).strip()))
    return nodes

ORD=['དང་པོ་','གཉིས་པ་','གསུམ་པ་','བཞི་པ་','ལྔ་པ་','དྲུག་པ་','བདུན་པ་','བརྒྱད་པ་','དགུ་པ་','བཅུ་པ་']
def toc_positions():
    res=[];cur=(1,0)
    for n,t in toc_nodes():
        cands=[t.rstrip('། ')]
        for o in ORD:
            if t.startswith(o): cands.append(t[len(o):].rstrip('། '))
        pos=None
        for c in cands:
            if len(c)<4: continue
            for i in range(cur[0],len(COM)+1):
                s=cur[1]+1 if i==cur[0] else 0
                k=COM[i-1].find(c,s)
                if k>=0: pos=(i,k);break
            if pos: break
        if pos: res.append((pos,n)); cur=pos
    return res
TP=toc_positions()
def toc_for(line,col):
    best=''
    for (p,n) in TP:
        if p<=(line,col+0): best=n
    return best
def pos_of(line,phrase):
    l=COM[line-1]
    if phrase is None: return 0
    assert l.count(phrase)==1,(line,phrase,l.count(phrase))
    k=l.find(phrase); assert k>0,(line,phrase,'at0'); return k
