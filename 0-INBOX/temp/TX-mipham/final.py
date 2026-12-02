import sys;sys.path.insert(0,'.')
exec(open('build.py',encoding='utf-8').read().split('# coverage')[0].replace("print(len(units)","pass #"))
def key(c): return tuple(map(int,c.split('.')))
# fix glosses to stay before next unit start
for i,u in enumerate(units):
    ln,col=u['line'],u['_col']
    lim=len(COM[ln-1])
    if i+1<len(units) and units[i+1]['line']==ln: lim=units[i+1]['_col']
    g=COM[ln-1][col:min(col+45,lim)].strip()
    if len(g)<8: print('SHORT gloss',u['first'],repr(g))
    u['gloss']=g
json.dump([{k:v for k,v in u.items() if k!='_col'} for u in units],open('units.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
blocks=[b for b,_ in root_blocks()]
def unit_of(c):
    k=key(c)
    for u in units:
        if key(u['first'])<=k<=key(u['last']): return u
def addpos(line,phrase): return (line,pos_of(line,phrase))
entries=[]
def E(bl,line,phrase,evid,note=''):
    col=pos_of(line,phrase)
    assert COM[line-1].count(evid)>=1 and COM[line-1].find(evid)>=col,(bl,evid)
    entries.append(dict(blocks=bl,line=line,phrase=phrase,toc=toc_for(line,col),evidence=evid,note=note,_col=col))
E(['0-1'],32,'དབུས་དང་མཐའ་རྣམ་པར་འབྱེད་པ་ནི་འདིར','དབུས་དང་མཐའ་རྣམ་པར་འབྱེད་པ་ནི་འདིར་བཤད་པར་བྱ་བའི་ཆོས་སོ','title of the root text, treated in the introduction (the title is only named, not the wording of the root title line)')
E(['0-2'],32,'རྒྱ་གར་སྐད་དུ། མ་དྷྱ','རྒྱ་གར་སྐད་དུ། མ་དྷྱ་ཞེས་པ་ནི་དབུས། ཨནྟ་ཞེས་པ་ནི་མཐའ། བི་བྷ་ག་ཞེས་པ་ནི་རྣམ་པར་འབྱེད་པའོ')
E(['0-3'],32,'འཕགས་པ་ཞེས་པ་ནས','འཕགས་པ་ཞེས་པ་ནས་ཕྱག་འཚལ་ལོ་ཞེས་པའི་བར་ནི་ལོ་ཙཱ་བས་བཀོད་པའི་མཆོད་བརྗོད་དོ')
AEND={1:(88,'མཚན་ཉིད་ཀྱི་ལེའུར་བཅད་པ་སྟེ','མཚན་ཉིད་ཀྱི་ལེའུར་བཅད་པ་སྟེ། ལེའུ་དང་པོའི་རྣམ་འགྲེལ་ལོ'),2:(154,'སྒྲིབ་པའི་ལེའུར་བཅད་པ་སྟེ','སྒྲིབ་པའི་ལེའུར་བཅད་པ་སྟེ། ལེའུ་གཉིས་པའི་བཤད་པའོ'),3:(214,'དེ་ཁོ་ནའི་ལེའུར་བཅད་པ་སྟེ','དེ་ཁོ་ནའི་ལེའུར་བཅད་པ་སྟེ། ལེའུ་གསུམ་པའི་བཤད་པའོ'),4:(262,'གཉེན་པོ་སྒོམ་པའི་ལེའུར་བཅད་པ་སྟེ','གཉེན་པོ་སྒོམ་པའི་ལེའུར་བཅད་པ་སྟེ། ལེའུ་བཞི་པའི་བཤད་པའོ'),5:(355,'ཐེག་པ་བླ་ན་མེད་པའི་ལེའུར་བཅད་པ་སྟེ','ཐེག་པ་བླ་ན་མེད་པའི་ལེའུར་བཅད་པ་སྟེ། ལེའུ་ལྔ་པའི་རྣམ་པར་བཤད་པའོ')}
for ch in range(1,6):
    bs=[b for b in blocks if re.fullmatch(r'%d-\d+'%ch,b)]
    groups=[]
    for b in bs:
        u=unit_of('%d.%s.1'%(ch,b.split('-')[1]))
        p=(u['line'],u['phrase'])
        if groups and groups[-1]['p']==p: groups[-1]['bl'].append(b)
        else: groups.append(dict(p=p,bl=[b],u=u))
    for g in groups:
        u=g['u']
        notes=set()
        for b in g['bl']:
            n=b.split('-')[1]
            for x in units:
                if x['note'] and key(x['first'])<=(ch,int(n),4)  and key(x['last'])>=(ch,int(n),1): notes.add(x['note'])
        ev=u['gloss']
        E(g['bl'],u['line'],u['phrase'],ev,'; '.join(sorted(notes)))
    l,ph,ev=AEND[ch]; E(['%d-a'%ch],l,ph,ev)
E(['a-1'],392,None,'བཤད་ཟིན་ཏོ','not treated: the root colophon (author Maitreya) has no passage in the commentary; placed at the end of the treatise text (end-of-text statement)')
E(['b-1'],392,None,'བཤད་ཟིན་ཏོ','not treated: the translators colophon has no passage in the commentary; placed with a-1 at the end of the treatise text')
out=[{k:v for k,v in e.items() if k!='_col'} for e in entries]
json.dump(out,open('placements.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print(len(out),'entries',sum(len(e['blocks']) for e in out),'blocks of',len(blocks))
