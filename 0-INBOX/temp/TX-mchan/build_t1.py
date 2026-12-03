import io, contextlib, json
_buf = io.StringIO()
with contextlib.redirect_stdout(_buf):
    exec(open('C:/Users/LENOVO/Obside/dbus-mtha-rnam-byed-rails/0-INBOX/temp/TX-mchan/build.py', encoding='utf8').read())
print(_buf.getvalue().strip())

# ---- manual entries: block -> (line, snippet or None, toc, evidence, note)
MAN = {
 '0-1': (15, None, '', 'དབུས་དང་མཐའ་རྣམ་པར་འབྱེད་པའི་བསྟན་བཅོས་འདི་འཆད་པ་ལ།', 'title line; the commentary opens by naming the treatise and announcing the four parts (mtshan don, bsgyur phyag, gzhung don, jug don); placed at the start of that opening paragraph, before the title-gloss of 0-2'),
 '0-2': (15, 'དང་པོ། རྒྱ་གར་སྐད་དུ།', '', 'བོད་སྐད་དུ། དབུས་མཐའ།', 'the Sanskrit and Tibetan title glossed word by word'),
 '0-3': (17, None, '', 'འཕགས་པ་འཇམ་དཔལ་གཞོན་ནུར་གྱུར་པ་ལ་ཕྱག་འཚལ་ལོ། །ཞེས་པས་བསྟན།', 'homage line, quoted in the second part of the outline'),
 '1-a': (69, 'ལེའུའི་མཚན་ནི།', '', 'ཀུན་བྱང་གི་མཚན་ཉིད་ཀྱི་ཚིག་ལེའུར་བཅད་པ་ཞེས་བྱ་བ་སྟེ་དང་པོའི་འགྲེལ་པའོ།', 'chapter colophon, glossed as the chapter title (the commentary names it ཀུན་བྱང་གི་མཚན་ཉིད་, not མཚན་ཉིད་ཀྱི་, in its own recension)'),
 '2-a': (121, 'བསྟན་བཅོས་དབུས་མཐའ་རྣམ་འབྱེད་ལས་སྒྲིབ་པའི་ལེའུར་བཅད་པའི་འགྲེལ་བའོ།', '', 'སྒྲིབ་པའི་ལེའུར་བཅད་པའི་འགྲེལ་བའོ།', 'chapter colophon, paraphrased as the end of the chapter commentary'),
 '3-a': (209, 'དབུས་མཐའ་རྣམ་འབྱེད་ཀྱི་དེ་ཁོ་ན་ཉིད་ཀྱི་ལེའུའི་འགྲེལ་པའི་སྐབས་སོ།', '', 'དེ་ཁོ་ན་ཉིད་ཀྱི་ལེའུའི་འགྲེལ་པའི་སྐབས་སོ།', 'chapter-end formula of the commentary, not a quotation of the colophon'),
 '4-a': (251, 'དབུས་མཐའ་རྣམ་འབྱེད་ཀྱི་གཉེན་པོ་བསྒོམ་པའི་ལེའུའི་འགྲེལ་པའོ།', '', 'གཉེན་པོ་བསྒོམ་པའི་ལེའུའི་འགྲེལ་པའོ།', 'chapter-end formula of the commentary'),
 '5-a': (363, 'བསྟན་བཅོས་དབུས་མཐའ་རྣམ་འབྱེད་ཀྱི་ཐེག་པ་བླ་ན་མེད་པའི་ལེའུའི་འགྲེལ་པའི་སྐབས་སོ།', '', 'ཐེག་པ་བླ་ན་མེད་པའི་ལེའུའི་འགྲེལ་པའི་སྐབས་སོ།', 'chapter-end formula of the commentary'),
 'a-1': (365, None, '', 'བསྟན་བཅོས་དབུས་དང་མཐའ་རྣམ་པར་འབྱེད་པ་ཞེས་བྱ་བའི་ཚིག་ལེའུར་བྱས་པ་འཕགས་པ་བྱམས་པས་མཛད་པ་རྫོགས་སོ།', 'quoted in full after the heading ཞེས་པ་མཛད་བྱང་ནི། (the sentence opens with གཉིས་པ་མཛད་བྱང་ནི།)'),
 'b-1': (367, 'འགྱུར་བྱང་ནི།', '', 'རྒྱ་གར་གྱི་མཁན་པོ་ཛཱི་ན་མི་ཏྲ་དང་།', 'translator colophon quoted after འགྱུར་བྱང་ནི།'),
 '3-22': (201, None, '3.10.9', 'དེ་ལ་ཐེག་པ་ཞེས་བྱ་བ་ནི།', '3-22 l1-l2 repeat 3-21 l2 and are glossed at line 199 as part of 3-21; l3-l4 and 3-23 l1 are treated here, so the block is placed at this position (together with 3-23)'),
}

# block -> first-line key
def first_key(bid):
    o = oldnum(bid)
    if not o: return None
    c, n, off = o
    return (c, n, off + 1)
ORD = ORDER[:]
# unit index lookup
def unit_of(key):
    for i, u in enumerate(U):
        if key in lines_range(u['first'], u['last']): return i
    return None
ent = []   # dict(blocks, line, col, phrase, toc, evidence, note)
for b in ORD:
    if b in MAN:
        line, snip, toc, ev, note = MAN[b]
        ent.append(dict(blocks=[b], line=line, snip=snip, toc=toc, ev=ev, note=note, ui=None))
    else:
        k = first_key(b)
        ui = unit_of(k)
        u = U[ui]
        note = u['note']
        ent.append(dict(blocks=[b], line=u['line'], col=u['col'], phrase=u['phrase'], toc=u['toc'], ev=u['g'], note=note, ui=ui))
# resolve manual positions
prev = (0, -1)
for e in ent:
    if 'col' not in e:
        t = com[e['line'] - 1]
        if e['snip'] is None: col = 0
        else:
            start = prev[1] + 1 if prev[0] == e['line'] else 0
            col = t.find(e['snip'], start)
            if col < 0: errs.append('T1 SNIP NOT FOUND %s %s' % (e['blocks'], e['snip'])); col = start
        e['col'] = col
        if col == 0: e['phrase'] = None
        else:
            k = max(len(e['snip']), 1)
            while True:
                s = t[col:col + k]
                if count_ov(t, s) == 1: break
                k += 1
                if col + k > len(t): errs.append('T1 NOT UNIQUE %s' % e['blocks']); s = t[col:]; break
            e['phrase'] = s
    if (e['line'], e['col']) < prev: errs.append('T1 BACKWARDS %s %s < %s' % (e['blocks'], (e['line'], e['col']), prev))
    prev = (e['line'], e['col'])
# merge consecutive entries at identical position
merged = []
for e in ent:
    if merged and (merged[-1]['line'], merged[-1]['col']) == (e['line'], e['col']):
        m = merged[-1]; m['blocks'] += e['blocks']
        if e['note'] and e['note'] not in m['note']: m['note'] = (m['note'] + '; ' if m['note'] else '') + e['note']
    else: merged.append(e)
# evidence checks: found at or after position and before next entry's position
for i, e in enumerate(merged):
    a = (e['line'], e['col'])
    b = (merged[i + 1]['line'], merged[i + 1]['col']) if i + 1 < len(merged) else (len(com) + 1, 0)
    if b[0] > len(com): span = seg_text(a, (len(com), len(com[-1])))
    else: span = seg_text(a, b)
    if e['ev'] not in span: errs.append('T1 EVIDENCE NOT IN SPAN %s %s' % (e['blocks'], e['ev'][:30]))
# order / completeness
flat = [x for e in merged for x in e['blocks']]
if flat != ORD: errs.append('T1 ORDER/COMPLETENESS mismatch')
out = [dict(blocks=e['blocks'], line=e['line'], phrase=e['phrase'], toc=e['toc'], evidence=e['ev'], note=e['note']) for e in merged]
# phrase validity
for e in out:
    t = com[e['line'] - 1]
    if e['phrase'] is not None and (count_ov(t, e['phrase']) != 1 or t.find(e['phrase']) == 0):
        errs.append('T1 PHRASE INVALID %s' % e['blocks'])
json.dump(out, open(D + 'placements.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print('T1 entries', len(out), 'blocks', len(flat), 'errors', len(errs))
for x in errs[:40]: print(x)
