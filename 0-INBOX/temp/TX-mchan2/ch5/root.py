import re
R=r'C:\Users\LENOVO\Obside\dbus-mtha-rnam-byed-rails\1-SOURCES\Text\དབུས་དང་མཐའ་རྣམ་པར་འབྱེད་པའི་ཚིག་ལེའུར་བྱས་པ།.md'
def load():
    lines=open(R,encoding='utf8').read().split('\n')
    out={}  # key -> text
    buf=[];order=[]
    cnt={}
    for l in lines:
        if not l.strip(): continue
        m=re.search(r'\^(5)-(\d+)([ab]?)\s*(\^\w+)?\s*$',l)
        if m and not l.startswith('#'):
            n=int(m.group(2))
            txt=re.sub(r'\s*\^[\w-]+','',l).strip()
            buf.append(txt)
            for t in buf:
                cnt[n]=cnt.get(n,0)+1
                k=f'5.{n}.{cnt[n]}'
                out[k]=t;order.append(k)
            buf=[]
        elif re.search(r'\^5-\d+[ab]?',l) is None and not l.startswith('#') and not re.search(r'\^[\w-]+\s*$',l):
            buf.append(l.strip())
        else:
            buf=[] if l.startswith('#') else buf
    return order,out
if __name__=='__main__':
    o,d=load()
    print(len(o))
    for k in o: print(k,d[k])
