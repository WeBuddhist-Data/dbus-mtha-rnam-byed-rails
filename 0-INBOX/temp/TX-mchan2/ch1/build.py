import json,re
from collections import Counter
p='1-SOURCES/Commentaries/དབུས་དང་མཐའ་རྣམ་པར་འབྱེད་པའི་ཚིག་ལེའུ་བྱས་པ་ཞེས་བྱ་བའི་མཆན་འགྲེལ།.md'
T=open(p,encoding='utf8').read().split('\n')
assert len(T)==165 and T[0].startswith('༄༅། །དབུས་དང་མཐའ་རྣམ་པར་འབྱེད་པའི་ཚིག་ལེའུ་བྱས་པ་ཞེས་བྱ་བའི་མཆན་འགྲེལ་བཞུགས་སོ')
R=open('1-SOURCES/Text/དབུས་དང་མཐའ་རྣམ་པར་འབྱེད་པའི་ཚིག་ལེའུར་བྱས་པ།.md',encoding='utf8').read().split('\n')
s=[i for i,l in enumerate(R) if '^1-0' in l][0]; e=[i for i,l in enumerate(R) if '^1-a' in l][0]
vl=[];cur=[]
for l in R[s+1:e]:
    if l.strip():
        cur.append(l)
        m=re.search(r'\^1-(\d+)\s*$',l)
        if m:
            b=int(m.group(1))
            for k in range(len(cur)): vl.append(f"1.{b}.{k+1}")
            cur=[]
assert not cur
S=[
("1.1.1","1.1.4",5,None,"","Whole stanza kept as one unit: one enumerating sentence (body of the treatise = characteristic, obscuration, reality, antidotes, cultivation, its basis, result, unsurpassed vehicle) that echoes the four lines in order without glossing any separately."),
("1.2.1","1.2.1",5,"མཚན་ཉིད་ལས་བརྩམས་ཏེ་བཤད་པ་ནི","1.1.1","Opens with the announcement that the explanation starts from the characteristic (toc node 1)."),
("1.2.2","1.2.2",5,"དེ་ལ་གཟུང་བ་དང་འཛིན་པ་གཉིས་པོ་ཡོད་པ་མ་ཡིན་ཞིང","1.1.2",""),
("1.2.3","1.2.3",5,"གཟུང་འཛིན་དང་བྲལ་བའི་སྟོང་པ་ཉིད་ནི","1.1.1",""),
("1.2.4","1.2.4",5,"སྟོང་པ་ཉིད་དེ་ལ་ཡང་ནི་ཡང་དག་པ་མ་ཡིན་པའི་ཀུན་ཏུ་རྟོག་པ་དེ་ཡོད་དོ","1.1.1","The sutra-style conclusion that follows (gang la gang med pa ...) sums up the whole stanza 1-2, so it falls inside this last unit."),
("1.3.1","1.3.1",7,None,"1.1",""),
("1.3.2","1.3.2",7,"དེ་ལྟ་བས་ན་ཡང་དག་པ་མ་ཡིན་པའི་ཀུན་རྟོག་ཅེས་པ","1.1",""),
("1.3.3","1.3.3",7,"ཡང་དག་པ་མ་ཡིན་པའི་ཀུན་ཏུ་རྟོག་པ་ཡོད་པས་དང","1.1",""),
("1.3.4","1.3.4",7,"ཐམས་ཅད་གཅིག་ཏུ་སྟོང་པ་ཡང་མ་ཡིན་ལ","1.1","Closing remark (de ltar 'di ni shes rab kyi pha rol tu phyin pa ... mthun par byas pa) on the sources of the stanza falls here; the unit also runs to the start of line 9."),
("1.4.1","1.4.2",9,"ད་ནི་ཡང་དག་པ་མ་ཡིན་པའི་ཀུན་རྟོག་རང་གི","1.1.3","Lines 1-2 together: the appearing as object/sentient being/self/consciousness is one run ending in the six consciousnesses; not separable."),
("1.4.3","1.4.3",9,"རབ་ཏུ་སྐྱེའོ","1.1.3","Starts mid-sentence at the verb that finishes the run opened under 1.4.2."),
("1.4.4","1.4.4",9,"དེ་མེད་པས་བདག་དང་རྣམ་པར་རིག་པར་སྣང་བ","1.1.3",""),
("1.5.1","1.5.2",9,"ཡང་དག་པ་མ་ཡིན་པའི་ཀུན་ཏུ་རྟོག་པ་དེ་ནི་དེ་ལྟར་སྣང་བ","1.1.3","Line 1 is only the subject of line 2's predicate in the commentary (one clause)."),
("1.5.3","1.5.3",9,"ཇི་ལྟ་བ་དེ་བཞིན་ཡོད་པ་མ་ཡིན་པ","1.1.3",""),
("1.5.4","1.5.4",9,"འདི་ལྟར་དེ་ཟད་ནས་ནི་གྲོལ་བར་འདོད་དོ","1.1.3","Explanation continues into the first sentence of line 11 (gzhan du na bcing ba dang thar ba ...). The question 'why not non-existent at all' just before is taken with 1.5.3."),
("1.6.1","1.6.2",11,"ངོ་བོ་ཉིད་གསུམ་དུ་ཇི་ལྟར","1.1.4","The three natures are named in one list (lines 1-2)."),
("1.6.3","1.6.4",11,"འདི་དག་རིམ་པ་བཞིན་དོན་དུ་འཛིན་པའི་ཕྱིར","1.1.4","Lines 3-4 give three reasons matched in order to the three natures; one sentence, taken together."),
("1.7.1","1.7.2",13,None,"1.1.5","First half of the 'entry into non-existence' (external object not apprehended)."),
("1.7.3","1.7.4",13,"གཟུང་བྱའི་དོན་མི་དམིགས་པ་ལ་བརྟེན་ནས","1.1.5","Second half (the grasper not apprehended)."),
("1.8.1","1.8.2",13,"དམིགས་བྱའི་དོན་མེད་པ་དེ་ཡི་ཕྱིར་ན","1.1.5",""),
("1.8.3","1.8.4",13,"དེ་ལྟ་བས་ན་མི་དམིགས་པའི་ངོ་བོ་ཉིད་ཡིན་ཡང","1.1.5",""),
("1.9.1","1.9.2",15,None,"1.1.6","First sentence: imagination of the unreal is included in mind and mental factors of the three realms."),
("1.9.3","1.9.3",15,"རྣམ་གྲངས་ཀྱི་མཚན་ཉིད་ཀྱང་དེ་ལ་དོན་ཙམ་མཐོང་བ","1.1.7",""),
("1.9.4","1.9.4",15,"དོན་དེ་ཡི་ཁྱད་པར་མཐོང་བ་ནི","1.1.7",""),
("1.10.1","1.10.1",15,"འཇུག་པའི་མཚན་ཉིད་ཀྱང་གཅིག་ཀུན་གཞིའི","1.1.8",""),
("1.10.2","1.10.2",15,"གཉིས་པ་འཇུག་པའི་རྣམ་པར་ཤེས་པ་ནི་གཟུགས","1.1.8",""),
("1.10.3","1.10.3",15,"ཉེ་བར་སྤྱོད་པ་ཚོར་བ་དང་ཡོངས་སུ་གཅོད་པ","1.1.8",""),
("1.10.4","1.10.4",15,"རྣམ་པར་ཤེས་པ་དེ་ཡི་འཇུག་པར་བྱེད་པ","1.1.8",""),
("1.11.1","1.11.1",17,None,"1.1.9","Reasons 1-2 of the eleven (ignorance obscures; formations sow)."),
("1.11.2","1.11.2",17,"རྣམ་ཤེས་ཀྱིས་སྐྱེ་བའི་གནས་སུ་ཁྲིད་པའི་ཕྱིར","1.1.9","Reasons 3-4."),
("1.11.3","1.11.3",17,"སྐྱེ་མཆེད་དྲུག་གིས་ལུས་ཀྱི་གནས་སྐབས","1.1.9","Reasons 5-6."),
("1.11.4","1.11.4",17,"ཚོར་བས་བདེ་སྡུག་གི་རང་བཞིན་ལ","1.1.9","Reasons 7-8 (feeling; craving). Root says ཉེ་བར་གཅོད, commentary says ཉེ་བར་སྤྱོད་པའི་ཕྱིར."),
("1.12.1","1.12.1",17,"ལེན་པས་རྣམ་པར་ཤེས་པ་སྐྱེ་བ་དང་མཐུན","1.1.9","Reasons 9-10 (grasping; becoming)."),
("1.12.2","1.12.2",17,"སྐྱེ་བ་དང་རྒ་ཤིས་སྡུག་བསྔལ་བར","1.1.9","Reason 11 and the conclusion that beings are afflicted."),
("1.12.3","1.12.3",19,None,"1.1.9","Three kinds and two kinds of affliction."),
("1.12.4","1.12.4",19,"རྣམ་པ་བདུན་ནི་རྒྱུ་རྣམ་པར་བདུན་ཏེ","1.1.9","The recap of the nine characteristics in line 21 (no root text) falls at the end of this unit's span, just before 1.13.1 begins."),
("1.13.1","1.13.2",21,"ད་ནི་སྟོང་པ་ཉིད་ཇི་ལྟར་ཤེས་པར་བྱ་བ་དེ་སྟོན་ཏེ","1.2","Announcing sentence; lines 1-2 are then quoted verbatim on lines 23-24 (the embed sits before the announcement, not before the quotation)."),
("1.13.3","1.13.4",26,None,"1.2","Lines 3-4 are paraphrased (not quoted) as the list of five topics; taken together."),
("1.14.1","1.14.2",26,"མཚན་ཉིད་ཇི་ལྟར་ཤེས་པར་བྱ་ཞེ་ན","1.2.1",""),
("1.14.3","1.14.3",26,"དངོས་པོ་མེད་པའི་ངོ་བོ་ཉིད་གང་ཡིན་པ","1.2.1",""),
("1.14.4","1.14.4",26,"ཆོས་དང་ཆོས་ཉིད་གཞན་མ་ཡིན་པས","1.2.1",""),
("1.15.1","1.15.1",28,None,"1.2.2","Question plus verbatim quotation of the line."),
("1.15.2","1.15.4",28,"དེ་བཞིན་ཉིད་དང་ཡང་དག་པའི་མཐའ་དང་མཚན་མ་མེད་པ","1.2.2","Lines 2-4 are one list of the synonyms, closed by 'ming gi rnam grangs so'; kept together."),
("1.16.1","1.16.1",28,"རྣམ་གྲངས་ཀྱི་དོན་ཇི་ལྟར་ཤེས་པར་བྱ་ཞེ་ན","1.2.3","Covers both items of the line (gzhan min, phyin ci log ma yin)."),
("1.16.2","1.16.2",28,"མཚན་མ་དེ་འགོག་པའི་ཕྱིར","1.2.3","Both items (de 'gog; 'phags pa'i spyod yul)."),
("1.16.3","1.16.3",28,"འཕགས་པའི་ཆོས་ཀྱི་རྒྱུ་ཡི་ཕྱིར","1.2.3",""),
("1.16.4","1.16.4",28,"འདི་དག་རྣམ་གྲངས་ཀྱི་དོན་ཏེ་གོ་རིམ་བཞིན","1.2.3","One closing sentence ('in order'); tiny but it is the only gloss of this line."),
("1.17.1","1.17.1",30,None,"1.2.4",""),
("1.17.2","1.17.2",30,"དེ་ནི་དྲི་མ་དང་བཅས་པ་དང་དྲི་མ་མེད་པའི","1.2.4",""),
("1.17.3","1.17.4",30,"འོ་ན་དེ་འགྱུར་བའི་ཆོས་ཅན་ཡིན་པས","1.2.4","Lines 3-4 are one simile (water, gold, space ... purified); starts at the objection it answers. The commentary text does not split the simile."),
("1.18.1","1.18.1",32,None,"1.2.4","Opening sentence on the sixteen emptinesses frames 1-18 onward."),
("1.18.2","1.18.2",32,"གནས་ཀྱི་གཞི་སྣོད་ཀྱི་འཇིག་རྟེན་དེ་ཡི","1.2.4",""),
("1.18.3","1.18.3",32,"ནང་གི་སྐྱེ་མཆེད་ལ་སོགས་པ་དེ་ཡང་བློ་གང་གིས","1.2.4",""),
("1.18.4","1.18.4",32,"གང་ཕྱིར་དེ་ཡང་སྟོང་པ་ཉིད་དེ་སྟོང་པ་ཉིད་སྟོང་པ་ཉིད་དོ","1.2.4","Also contains the framing sentence 'gang gi phyir byang chub sems dpa' sgrub par byed pa de yang stong pa nyid do, de gang yin zhe na', which anticipates the last line of 1-20 and leads into the reasons of 1-19 and 1-20."),
("1.19.1","1.19.1",32,"འདུས་བྱས་དང་འདུས་མ་བྱས་ཀྱི་དགེ་བ་གཉིས","1.2.4",""),
("1.19.2","1.19.2",34,None,"1.2.4",""),
("1.19.3","1.19.3",34,"འཁོར་བ་ནི་ཐོགས་མ་དང་ཐ་མ་མེད་པ་སྟེ","1.2.4",""),
("1.19.4","1.19.4",34,"ཕུང་པོ་ལྷག་མེད་དུ་མྱ་ངན་ལས་འདས་པ་ནའང","1.2.4",""),
("1.20.1","1.20.1",34,"རང་བཞིན་དུ་གནས་པ་ནི་རང་བཞིན་ཏེ","1.2.4",""),
("1.20.2","1.20.2",34,"མཚན་དང་དཔེ་བྱད་ནི་རང་གི་མཚན་ཉིད","1.2.4",""),
("1.20.3","1.20.3",34,"སྟོབས་ལ་སོགས་པ་ནི་ཆོས་ཐམས་ཅད་དེ","1.2.4",""),
("1.20.4","1.20.4",34,"བྱང་ཆུབ་སེམས་དཔའ་རྣམས་ཀྱིས་སྒྲུབ་པར་བྱེད་དོ","1.2.4","One short closing clause; the same predicate is also anticipated in the framing sentence of line 32 (see 1.18.4)."),
("1.21.1","1.21.2",34,"གང་ཟག་དང་ནི་ཆོས་རྣམས་ཀྱི་བདག་གི་དངོས་པོ","1.2.4",""),
("1.21.3","1.21.4",34,"དེ་ཡི་དངོས་པོ་མེད་པའི་དངོས་པོ་ཡོད་པ","1.2.4","Lines 3-4 are one run; the closing sentence 'de gnyis ni gang zag dang chos su sgro 'dogs pa ... go rim bzhin no' summarises the whole stanza and falls in this unit."),
("1.22.1","1.22.2",36,None,"1.2.5","First condition and its consequence in one sentence."),
("1.22.3","1.22.4",36,"གལ་ཏེ་གཉེན་པོ་སྐྱེས་ཀྱང་རྣམ་པར་དག་པ","1.2.5","Second condition and its consequence in one sentence."),
("1.23.1","1.23.1",36,"དེ་ལྟ་ན་སེམས་ནི་རང་བཞིན་གྱིས་འོད་གསལ་བས","1.2.5",""),
("1.23.2","1.23.2",36,"དེའི་ཕྱིར་དེ་ནི་དག་པ་དང་མ་དག་པ་ཡང་མིན་ནོ","1.2.5","Followed by the recap sentence (stong pa nyid kyi don bsdus pa ...) and the closing formula placed with 1-a."),
]
idx={v:i for i,v in enumerate(vl)}
units=[];exp=0;errs=[]
for (f,l,line,ph,toc,note) in S:
    if idx[f]!=exp: errs.append(('gap',f,exp))
    exp=idx[l]+1
    units.append(dict(first=f,last=l,line=line,phrase=ph,toc=toc,gloss='',note=note))
if exp!=len(vl): errs.append(('end',exp,len(vl)))
pos=[]
for u in units:
    t=T[u['line']-1]
    if u['phrase'] is None: c=0
    else:
        k=t.count(u['phrase'])
        if k!=1: errs.append(('phrase count',u['first'],k))
        c=t.find(u['phrase'])
        if c==0: errs.append(('phrase at 0',u['first']))
    pos.append((u['line'],c))
for a,b in zip(pos,pos[1:]):
    if not a<b: errs.append(('order',a,b))
for i,u in enumerate(units):
    ln,c=pos[i]
    end=pos[i+1] if i+1<len(units) else (38,10**9)
    text=T[ln-1]
    lim=len(text) if end[0]!=ln else end[1]
    g=text[c:min(lim,c+45)]
    u['gloss']=g
    span=[]
    for L in range(ln,end[0]+1):
        t=T[L-1]
        a=c if L==ln else 0
        b=end[1] if L==end[0] else len(t)
        span.append(t[a:b])
    if g not in '\n'.join(span): errs.append(('gloss',u['first']))
print(len(units),'units',len(vl),'verse lines','errors:',errs)
sz=[idx[u['last']]-idx[u['first']]+1 for u in units]
print(sorted(Counter(sz).items()))
json.dump(units,open('0-INBOX/temp/TX-mchan2/units_ch1.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
def pl(blocks,line,ph,ev,note):
    t=T[line-1]
    if ph is not None: assert t.count(ph)==1 and t.find(ph)>0,ph
    assert line<=165
    if ev not in t: print('evidence not in line',blocks)
    return dict(blocks=blocks,line=line,phrase=ph,evidence=ev,note=note)
P=[
pl(["0-1"],1,None,T[0][:81],"Commentary's own title line: it embeds the root title but wraps it (dbus dang mtha' rnam par 'byed pa'i tshig le'ur byas pa zhes bya ba'i mchan 'grel bzhugs so). Not verbatim; only a near-quote of root 0-1 (... tshig le'ur byas pa bzhugs so)."),
pl(["0-2"],3,None,"རྒྱ་གར་སྐད་དུ། མདྷྱཱནྟ་བི་བྷཾ་ག་ཀཱ་རི་ཀཱ། བོད་སྐད་དུ། དབུས་དང་མཐའ་རྣམ་པར་འབྱེད་པའི་ཚིག་ལེའུར་བྱས་པ།","Near-verbatim quotation of the root's Sanskrit and Tibetan title; spelling variant of the Sanskrit (མདྷྱཱནྟ vs root མ་དྷྱཱནྟ), otherwise identical."),
pl(["0-3"],3,"འཇམ་དཔལ་གཞོན་ནུར་གྱུར་པ་ལ་ཕྱག་འཚལ་ལོ","འཇམ་དཔལ་གཞོན་ནུར་གྱུར་པ་ལ་ཕྱག་འཚལ་ལོ།","Verbatim quotation of the homage; follows 0-2 in the same line."),
pl(["1-a"],38,"བསྟན་བཅོས་དབུས་དང་མཐའ་རྣམ་པར་འབྱེད་པ་ལས། མཚན་ཉིད་ཀྱི་ལེའུར་བཅད་པ་ཞེས་བྱ་བ་སྟེ་དང་པོའོ","བསྟན་བཅོས་དབུས་དང་མཐའ་རྣམ་པར་འབྱེད་པ་ལས། མཚན་ཉིད་ཀྱི་ལེའུར་བཅད་པ་ཞེས་བྱ་བ་སྟེ་དང་པོའོ།།","Verbatim closing formula of chapter 1, last sentence of line 38 (after the recap of the chapter)."),
]
json.dump(P,open('0-INBOX/temp/TX-mchan2/place_ch1.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
