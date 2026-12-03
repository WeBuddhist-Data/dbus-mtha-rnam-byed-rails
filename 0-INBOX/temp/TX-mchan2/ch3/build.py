import json,re
P='1-SOURCES/Commentaries/དབུས་དང་མཐའ་རྣམ་པར་འབྱེད་པའི་ཚིག་ལེའུ་བྱས་པ་ཞེས་བྱ་བའི་མཆན་འགྲེལ།.md'
t=open(P,encoding='utf8').read().split('\n')
assert len(t)==165 and t[0].startswith('༄༅། །དབུས་དང་མཐའ་རྣམ་པར་འབྱེད་པའི་ཚིག་ལེའུ་བྱས་པ་ཞེས་བྱ་བའི་མཆན་འགྲེལ་བཞུགས་སོ')
N=None
U=[ # first,last,line,phrase,toc,note
("3.1.1","3.1.1",62,N,"3.1","Announcement list of the chapter's ten topics (also 3.2.x); each clause of this sentence glossed separately."),
("3.1.2","3.1.2",62,"ཕྱིན་ཅི་མ་ལོག་པའི་མཚན་ཉིད་ཀྱི་དེ་ཁོ་ན་ཉིད་དང་","3.3",""),
("3.1.3","3.1.3",62,"འབྲས་བུ་དང་རྒྱུ་ཡི་དེ་ཁོ་ན་ཉིད་དང་","3.4",""),
("3.1.4","3.1.4",62,"རགས་པ་དང་ནི་ཕྲ་བའི་དེ་ཁོ་ན་ཉིད་དང་","3.5",""),
("3.2.1","3.2.1",62,"གྲགས་པའི་དེ་ཁོ་ན་ཉིད་དང་རྣམ་པར་དག་པའི་སྤྱོད་ཡུལ་གྱི་དེ་ཁོ་ན་ཉིད་དང་","3.6","Line holds two topics (grags pa / rnam dag spyod yul = TOC 3.6 and 3.7); the commentary names both in one clause; kept as one unit."),
("3.2.2","3.2.2",62,"བསྡུ་བའི་དེ་ཁོ་ན་ཉིད་དང་རབ་ཏུ་དབྱེ་བའི་མཚན་ཉིད་ཀྱི་དེ་ཁོ་ན་ཉིད་དང་","3.8","Line holds two topics (bsdu ba / rab tu dbye ba = TOC 3.8 and 3.9); one clause."),
("3.2.3","3.2.4",62,"མཁས་པའི་དེ་ཁོ་ན་རྣམ་པ་བཅུ་ནི་","3.10","Kept whole: one clause ('the ten skilled de kho na are to be known as antidotes to the ten views of self'); the same sentence continues into the list of ten skills at the start of line 64 (which falls inside this unit before the next unit), and the ten views are listed again at line 82."),
("3.3.1","3.3.1",64,"དེ་ལ་རྩ་བའི་དེ་ཁོ་ན་ཉིད་ངོ་བོ་ཉིད་གསུམ་སྟེ་","3.1",""),
("3.3.2","3.3.2",64,"གཞན་གྱི་དབང་གི་མཚན་ཉིད་ནི་ཡོད་ཀྱང་","3.1",""),
("3.3.3","3.3.3",64,"ཡོངས་སུ་གྲུབ་པའི་མཚན་ཉིད་ནི་ཡོད་པ་དང་མེད་པའི་","3.1",""),
("3.3.4","3.3.4",64,"ངོ་བོ་ཉིད་ནི་གསུམ་དུ་འདོད་དོ","3.1",""),
("3.4.1","3.4.1",66,N,"3.2",""),
("3.4.2","3.4.2",66,"གང་ཤེས་ནས་གཟུང་བ་དག་དང་འཛིན་པ་གཉིས་ལ་","3.2",""),
("3.4.3","3.4.4",66,"དངོས་པོ་ཡོད་པ་དང་མེད་པར་སྒྲོ་འདོགས་པ་","3.2","Lines 3-4 kept together: 'sgro 'dogs pa dang skur pa 'debs par lta ba' is one expression, not glossed separately."),
("3.5.1","3.5.2",66,"གང་ཤེས་ནས་ནི་མི་འབྱུང་བ་དེ་ཡོངས་སུ་གྲུབ་པའི་","3.2","The refrain 'gang shes nas ... mi 'byung ba, de ... mtshan nyid' is repeated for each of the three natures in the commentary; only the third occurrence continues in root order, so the unit sits there; the closing sentence 'rtsa ba'i de kho na la phyin ci ma log pa ...' is inside it."),
("3.5.3","3.5.3",66,"རྩ་བའི་དེ་ཁོ་ན་ཇི་ལྟར་མི་རྟག་པ་ལ་སོགས་པར་","3.3","Opens with the question; unit begins at the question."),
("3.5.4","3.5.4",66,"སྐྱེ་ཞིང་འཇིག་པའི་མཚན་ཉིད་ཅན་དང་","3.3",""),
("3.6.1","3.6.1",66,"དྲི་མ་དང་བཅས་ཤིང་དྲི་མ་མེད་པའི་དོན་ཏེ་","3.3",""),
("3.6.2","3.6.2",66,"རྩ་བའི་དེ་ཁོ་ནར་ངོ་བོ་ཉིད་གསུམ་པོ་དག་དང་གོ་རིམ་བཞིན་ནོ","3.3",""),
("3.6.3","3.6.3",68,N,"3.3","Line 3 (sdug bsngal len, mtshan nyid) glossed by the first two natures."),
("3.6.4","3.6.4",68,"ཡོངས་གྲུབ་སྡུག་བསྔལ་དང་འབྲེལ་བའི་ཕྱིར","3.3",""),
("3.7.1","3.7.1",68,"ཡང་སྟོང་པ་ཉིད་གསུམ་ནི་","3.3","Line 1 (dngos med, dngos ma yin) glossed by the first two natures in one run."),
("3.7.2","3.7.2",68,"ཡོངས་སུ་གྲུབ་པའི་མཚན་ཉིད་ནི་སྟོང་པ་ཉིད་ཀྱི་ངོ་བོ་","3.3",""),
("3.7.3","3.7.3",70,N,"3.3",""),
("3.7.4","3.7.4",70,"གཞན་དབང་ལ་མཚན་ཉིད་ཡོད་ཀྱང་","3.3",""),
("3.8.1","3.8.1",70,"ཡོངས་སུ་གྲུབ་པ་ནི་ངོ་བོ་ཉིད་ཀྱིས་བདག་མེད་པས་","3.3",""),
("3.8.2","3.8.2",70,"དེ་ཕྱིར་སྡུག་བསྔལ་བདེན་པར་འདོད་དོ","3.3",""),
("3.8.3","3.8.3",72,N,"3.4","Line 3 (bag chags, kun nas 'byung) glossed together with the opening 'three kinds of kun 'byung'."),
("3.8.4","3.8.4",72,"མ་བྲལ་བའི་ཀུན་འབྱུང་བ་སྟེ་","3.4",""),
("3.9.1","3.9.1",74,N,"3.4",""),
("3.9.2","3.9.2",74,"དྲི་མ་ཞི་བ་སོ་སོར་བརྟགས་པའི་འགོག་པ","3.4",""),
("3.9.3","3.9.3",74,"ལམ་གྱི་བདེན་པ་རྩ་བའི་དེ་ཁོ་ན་རྣམ་པ་གསུམ་དུ་","3.4","Starts at the question; glosses yongs shes / spang ba of the first two natures."),
("3.9.4","3.9.4",74,"ཡོངས་གྲུབ་ཀྱང་ཡོངས་སུ་ཤེས་པ་དང་ཐོབ་པར་","3.4",""),
("3.10.1","3.10.1",74,"ལམ་གྱི་བདེན་པ་ཡང་དག་པར་བཤད་དོ","3.4",""),
("3.10.2","3.10.2",74,"རགས་པ་དང་ཕྲ་བའི་དེ་ཁོ་ན་ཉིད་ནི་ཀུན་རྫོབ་དང་","3.5","Topic sentence for lines 2-4 of the block opens here; the clause-by-clause gloss follows at line 76 (brtags pa'i kun rdzob ... shes pa'i gzhan dbang)."),
("3.10.3","3.10.3",76,"དེ་བཞིན་དུ་བརྗོད་པའི་ཀུན་རྫོབ་ཡོངས་གྲུབ་སྟེ་","3.5",""),
("3.10.4","3.10.4",76,"དམ་པའི་དོན་ནི་ཡོངས་སུ་གྲུབ་པ་གཅིག་པུའོ","3.5",""),
("3.11.1","3.11.1",76,"དེ་ལ་དམིགས་པ་དོན་དམ་ནི་","3.5","Glosses don / thob / sgrub (dmigs pa, thob pa, sgrub pa don dam)."),
("3.11.2","3.11.2",76,"དེ་ལྟར་དོན་དམ་རྣམ་པ་གསུམ་དུ་འདོད་དོ","3.5",""),
("3.11.3","3.11.4",76,"འདུས་མ་བྱས་དང་འདུས་བྱས་ཡོངས་སུ་གྲུབ་པའི་","3.5","Kept whole: one question and answer names both kinds (asamskrta 'gyur med and path 'phyin ci ma log pa') and ends 'two kinds'; not glossed line by line."),
("3.12.1","3.12.1",78,N,"3.6",""),
("3.12.2","3.12.2",78,"ཚད་མ་གསུམ་གྱིས་སྒྲུབ་པ་ནི་རིགས་པའི་གྲགས་པའོ","3.6",""),
("3.12.3","3.12.3",78,"རྣམ་པར་དག་པའི་སྤྱོད་ཡུལ་གྱི་དེ་ཁོ་ན་ཉིད་རྣམ་པ་གཉིས་ཏེ","3.7",""),
("3.12.4","3.12.4",78,"འདི་ནི་ཡོངས་སུ་གྲུབ་པའི་ངོ་བོ་ཉིད་གཅིག་པུ་ཁོ་ནར་བརྗོད་པ་ཡིན་ཏེ","3.7",""),
("3.13.1","3.13.1",80,N,"3.8",""),
("3.13.2","3.13.2",80,"མིང་ནི་ཀུན་ཏུ་བརྟགས་པ་སྟེ་དེ་ལྟར་རྣམ་པ་གཉིས་སུ་བསྡུ་ལ་","3.8",""),
("3.13.3","3.13.3",80,"ཡང་དག་པའི་ཡེ་ཤེས་དང་གཞན་ལས་རབ་ཏུ་གྱུར་པ་དེ་ཁོ་ན་སྟེ་","3.8",""),
("3.13.4","3.13.4",80,"དེ་བཞིན་ཉིད་གཉིས་ནི་ཡོངས་སུ་གྲུབ་པ་གཅིག་པུ་ཁོ་ནས་བསྡུས་པ་ཡིན་ནོ","3.8",""),
("3.14.1","3.14.1",80,"རབ་ཏུ་དབྱེ་བའི་དེ་ཁོ་ན་ཉིད་རྩ་བའི་དེ་ཁོ་ནར་","3.9",""),
("3.14.2","3.14.2",80,"དེ་བཞིན་དུ་གནས་པ་དང་ནི་ངན་པར་ཞུགས་པའམ་","3.9",""),
("3.14.3","3.14.4",80,"མཚན་ཉིད་ཀྱི་དེ་ཁོ་ན་དང་རྣམ་པར་རིག་པའི་དེ་ཁོ་ན་དང་","3.9","Kept whole: the commentary names all four (mtshan nyid, rnam rig, rnam dag, yang dag sgrub) and then says as a group that they are the one parinispanna."),
("3.15.1","3.15.1",82,N,"3.10",""),
("3.15.2","3.15.2",82,"བྱེད་པར་འཛིན་པ་དང་ནི་","3.10",""),
("3.15.3","3.15.3",82,"བདག་པོའི་དོན་དུ་འཛིན་པ་དང་","3.10",""),
("3.15.4","3.15.4",82,"ཉོན་མོངས་པ་དང་རྣམ་པར་དག་པའི་གནས་སུ་འཛིན་པ་དང་","3.10",""),
("3.16.1","3.16.1",82,"རྣལ་འབྱོར་ཅན་དུ་འཛིན་པ་དང་","3.10",""),
("3.16.2","3.16.2",82,"འདི་དག་ལ་ནི་བདག་ཏུ་ལྟའོ","3.10",""),
("3.16.3","3.16.3",82,"མཁས་པའི་དེ་ཁོ་ན་རྣམ་པ་བཅུ་པོ་དག་རྩ་བའི་དེ་ཁོ་ནར་","3.10","Starts at the question."),
("3.16.4","3.16.4",82,"ཆོས་ཉིད་ཀྱི་དོན་གྱིས་གཟུགས་ཀྱི་ཡོངས་སུ་གྲུབ་པ་སྟེ་","3.10",""),
("3.17.1","3.17.1",84,N,"3.10.1","Starts at the opening sentence that introduces the aggregates' three senses; 'du ma'i don' glosses line 1."),
("3.17.2","3.17.2",84,"བསྡུས་པའི་དོན་ནི་དེ་དག་ཐམས་ཅད་","3.10.1","Line 2 (bsdus, yongs su phye): both senses; the clause 'phung po'i don ni spong ba'i don to' ends this unit."),
("3.17.3","3.17.4",84,"ཁམས་ཀྱི་དོན་ནི་འཛིན་པའི་ས་བོན་","3.10.2","Kept whole: the line-4 phrase 'sa bon don' is interleaved in each of the three clauses ('dzin / gzung / de 'dzin pa'i sa bon), and 'gzhan du 'dod' closes the lot."),
("3.18.1","3.18.2",84,"སྐྱེ་མཆེད་ལས་ནང་གི་སྐྱེ་མཆེད་དག་ནི་","3.10.3","Kept whole: 'nyer spyod' and the 'door of arising of consciousness' are said of the inner and outer sources in one sentence, so lines 1-2 are interleaved."),
("3.18.3","3.18.3",84,"རྟེན་ཅིང་འབྲེལ་བར་འབྱུང་བའི་ངོ་བོ་ནི་","3.10.4",""),
("3.18.4","3.18.4",84,"སྒྲོ་འདོགས་པ་མེད་ཅིང་","3.10.4",""),
("3.19.1","3.19.1",86,N,"3.10.5","Opens the seven 'gzhan dbang' of gnas / gnas ma yin pa; line 1 holds mi 'dod, 'dod, rnam dag."),
("3.19.2","3.19.2",86,"མཉམ་དུ་འབྱུང་བ་གཞན་དབང་ནི་","3.10.5","Line 2 holds mnyam du 'byung and dbang byed."),
("3.19.3","3.19.3",86,"འཐོབ་པ་གཞན་དབང་ནི་","3.10.5","Line 3 holds 'thob and kun tu spyod pa."),
("3.19.4","3.19.4",86,"འདི་དག་གཞན་དབང་ཉིད་ཀྱི་དོན་ཏེ་","3.10.5",""),
("3.20.1","3.20.1",88,N,"3.10.6",""),
("3.20.2","3.20.2",88,"དགེ་མི་དགེའི་འབྲས་བུ་ལོངས་སྤྱོད་པ་ལ་","3.10.6",""),
("3.20.3","3.20.3",88,"དུས་བཤད་པ་ནི་","3.10.7","Glosses the first of three times (past); the present is in between, before the next unit."),
("3.20.4","3.20.4",88,"དེ་བཞིན་དུ་གཉིས་ཀ་མ་སྤྱད་པ་","3.10.7",""),
("3.21.1","3.21.1",88,"བདེན་པ་བཤད་པ་ལ་ཟག་བཅས་ཀྱི་","3.10.8",""),
("3.21.2","3.22.2",88,"སྡུག་བསྔལ་དེ་ཡི་རྒྱུ་ལས་དང་","3.10.8","Kept whole and out of order: the root repeats 'de yi rgyu ni sgrub pa yin' (3.21.2 and 3.22.1) and adds 'kun 'byung ba yi bden pa ste' (3.22.2); the commentary has one sentence 'the cause of that suffering ... is the origin truth; those two ceasing ... the path truth', in which the 3.22.1-2 content comes before 3.21.3-4. The three-line sequence cannot be cut in commentary order."),
("3.22.3","3.22.3",90,N,"3.10.9",""),
("3.22.4","3.22.4",90,"དེ་ཡང་སྐྱོན་ཡོན་ཤེས་པ་གཞན་ལས་","3.10.9",""),
("3.23.1","3.23.1",90,"ངེས་པར་འབྱུང་བའི་ཕྱིར་བྱང་ཆུབ་","3.10.9",""),
("3.23.2","3.23.2",90,"འདུས་བྱས་དང་འདུས་མ་བྱས་བཤད་པ་ནི་","3.10.10",""),
("3.23.3","3.23.4",90,"རབ་ཏུ་ཞི་བ་འགོག་པ་དོན་ཏེ་","3.10.10","Kept whole: 'tha ma nyid du bshad pa yin' is only the closing verb of the clause 'rab tu zhi ba ... de bzhin nyid dang bcas pa ni ...'."),
]
if __name__=="__main__":
    import os
    out=[]
    for f,l,ln,ph,toc,note in U:
        line=t[ln-1]
        pos=0
        if ph is not None:
            assert line.count(ph)==1,(f,ph,line.count(ph))
            pos=line.index(ph); assert pos>0,(f,'pos0')
            g=ph
        else:
            g=line
        # gloss: up to ~60 chars at syllable boundary
        seg=g[:70]
        k=max(seg.rfind('་'),seg.rfind('།'))
        gl=g[:k+1].rstrip('།').rstrip() if len(g)>70 and k>20 else g
        gl=gl.rstrip('་།') if len(gl)>0 else gl
        out.append({"first":f,"last":l,"line":ln,"phrase":ph,"toc":toc,"gloss":gl,"note":note})
    json.dump(out,open('0-INBOX/temp/TX-mchan2/units_ch3.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
    ln=92; ph="བསྟན་བཅོས་དབུས་དང་མཐའ་རྣམ་པར་འབྱེད་པ་ལས། དེ་ཁོ་ནའི་ལེའུར་བཅད་པ་ཞེས་བྱ་བ་སྟེ་གསུམ་པའོ"
    assert t[ln-1].count(ph)==1 and t[ln-1].index(ph)>0
    pl=[{"blocks":["3-a"],"line":ln,"phrase":ph,"evidence":ph,"note":"The commentary's closing formula for chapter 3: near-verbatim of the root colophon ^3-a (root has 'ཞེས་བྱ་སྟེ', commentary 'ཞེས་བྱ་བ་སྟེ', one syllable more); it follows the paragraph on the summarised meaning of de kho na (mirror-like and appearing de kho na, line 92), which has no verse lines of its own in the root and is left unplaced."}]
    json.dump(pl,open('0-INBOX/temp/TX-mchan2/place_ch3.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
    print(len(out))
