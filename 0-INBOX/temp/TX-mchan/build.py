import glob, json, re, sys, os
os.chdir('C:/Users/LENOVO/Obside/dbus-mtha-rnam-byed-rails')
D='0-INBOX/temp/TX-mchan/'
com=open(glob.glob('1-SOURCES/Commentaries/*.md')[0],encoding='utf8').read().split('\n')
root=open(glob.glob('1-SOURCES/Text/*.md')[0],encoding='utf8').read().split('\n')

# ---- root: blocks and verse lines
blocks=[]  # (id, [lines])
cur=[]
for l in root:
    if not l.strip(): cur=[]; continue
    cur.append(l)
    m=re.search(r'\^([0-9a-zA-Z-]+)\s*$',l)
    if m:
        blocks.append((m.group(1),cur)); cur=[]
# fix stray id on 5-17a block
ids=[b[0] for b in blocks]
ORDER=[]
for b,_ in blocks:
    if b.endswith('-0') or b in('0-0',): continue
    ORDER.append('5-17a' if b=='a8285d' else b)
# old numbering for chapter lines
def oldnum(bid):
    m=re.match(r'^(\d)-(\d+)([ab]?)$',bid)
    if not m: return None
    c,n,s=m.groups(); n=int(n); off=0
    if s=='b': off=2
    if bid=='5-18b': off=0
    return int(c),n,off
verse_lines={}  # chapter -> list of (c,n,l)
blk_len={b:len(ls) for b,ls in blocks}
blk_len['5-17a']=blk_len.get('a8285d',2)
for bid in ORDER:
    o=oldnum(bid)
    if not o: continue
    c,n,off=o
    L=blk_len[bid]
    for i in range(L):
        verse_lines.setdefault(c,[]).append((c,n,off+i+1))
def key(x): return tuple(int(v) for v in x.split('.'))
def lines_range(first,last):
    f,l=key(first),key(last)
    c=f[0]; assert l[0]==c,(first,last)
    vl=verse_lines[c]
    try:
        i=vl.index(f); j=vl.index(l)
    except ValueError: raise Exception('bad C.B.L %s %s'%(first,last))
    assert i<=j,(first,last)
    return vl[i:j+1]

def count_ov(s,sub):
    n=0;i=s.find(sub)
    while i!=-1:
        n+=1;i=s.find(sub,i+1)
    return n
def pos_text(line,col): return (line,col)

# ---- parse unit specs
U=[]
for fn in sorted(glob.glob(D+'units_ch*.txt')):
    for ln,raw in enumerate(open(fn,encoding='utf8').read().split('\n'),1):
        if not raw.strip() or raw.startswith('#'): continue
        f=raw.split('|')
        while len(f)<7: f.append('')
        first,last,line,snip,toc,g,note=[x.strip() for x in f[:7]]
        U.append(dict(first=first,last=last,line=int(line),snip=snip,toc=toc,g=g,note=note,src=os.path.basename(fn)+':'+str(ln)))
errs=[]
prev=(0,-1)
for u in U:
    t=com[u['line']-1]
    if u['snip']=='':
        col=0
    else:
        start=prev[1]+1 if prev[0]==u['line'] else 0
        col=t.find(u['snip'],start)
        if col<0:
            errs.append('SNIP NOT FOUND %s %s'%(u['src'],u['snip'])); col=start
    if (u['line'],col)<=prev and not (prev==(0,-1)):
        errs.append('NOT INCREASING %s %s'%(u['src'],(u['line'],col,prev)))
    u['col']=col; prev=(u['line'],col)
    if col==0: u['phrase']=None
    else:
        k=max(len(u['snip']),1)
        while True:
            s=t[col:col+k]
            if count_ov(t,s)==1: break
            k+=1
            if col+k>len(t):
                errs.append('NOT UNIQUE %s'%u['src']); s=t[col:]; break
        u['phrase']=s
# spans and gloss
def seg_text(a,b):
    # text from position a=(line,col) to b=(line,col) exclusive; b None => to end of that line... returns joined with \n
    (l1,c1),(l2,c2)=a,b
    if l1==l2: return com[l1-1][c1:c2]
    parts=[com[l1-1][c1:]]
    for l in range(l1+1,l2): parts.append(com[l-1])
    parts.append(com[l2-1][:c2])
    return '\n'.join(parts)
def auto_gloss(txt):
    s=txt[:70]
    if len(txt)>70:
        i=max(s.rfind('་'),s.rfind('།'),s.rfind(' '))
        if i>20: s=s[:i+1]
    return s.strip()
for i,u in enumerate(U):
    a=(u['line'],u['col'])
    if i+1<len(U): b=(U[i+1]['line'],U[i+1]['col'])
    else: b=(u['line']+1,0)
    span=seg_text(a,b)
    u['span']=span
    if u['g']:
        if u['g'] not in span: errs.append('GLOSS NOT IN SPAN %s %s'%(u['src'],u['g']))
    else:
        u['g']=auto_gloss(span.split('\n')[0] if span else '')
        if u['g'] not in span: errs.append('AUTO GLOSS BAD %s'%u['src'])
# coverage per chapter
by={}
for u in U: by.setdefault(key(u['first'])[0],[]).append(u)
for c,us in by.items():
    exp=verse_lines[c]; got=[]
    for u in us: got+=lines_range(u['first'],u['last'])
    if got!=exp:
        # report first mismatch
        for i,(x,y) in enumerate(zip(got,exp)):
            if x!=y: errs.append('COVERAGE ch%d mismatch at %d: got %s exp %s'%(c,i,x,y)); break
        else: errs.append('COVERAGE ch%d length got %d exp %d'%(c,len(got),len(exp)))
out=[]
for u in U:
    out.append(dict(first=u['first'],last=u['last'],line=u['line'],phrase=u['phrase'],toc=u['toc'],gloss=u['g'],note=u['note']))
json.dump(out,open(D+'units.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('units',len(out),'errors',len(errs))
for e in errs[:60]: print(e)
EOF_X=1
