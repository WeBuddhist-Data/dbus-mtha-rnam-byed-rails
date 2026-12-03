import sys, json
sys.path.insert(0, r'C:\Users\LENOVO\Obside\dbus-mtha-rnam-byed-rails\0-INBOX\temp\TX-mchan2\ch5')
from load import L, t
import root
from spec1 import S1
from spec2 import S2
from spec3 import S3

OUT = r'C:\Users\LENOVO\Obside\dbus-mtha-rnam-byed-rails\0-INBOX\temp\TX-mchan2'
assert len(L) == 165 and L[0].startswith('༄༅། །དབུས་དང་མཐའ་རྣམ་པར་འབྱེད་པའི་ཚིག་ལེའུ་བྱས་པ་ཞེས་བྱ་བའི་མཆན་འགྲེལ་བཞུགས་སོ')
order, rootd = root.load()
assert len(order) == 137
U = S1 + S2 + S3

# placements
def col(line, phrase):
    s = L[line - 1]
    if phrase is None:
        return 0
    c = s.count(phrase)
    assert c == 1, ('phrase count', c, line, phrase)
    i = s.index(phrase)
    assert i > 0, ('phrase at 0', line, phrase)
    return i

P = [
 {"blocks": ["5-a"], "line": 158, "phrase": "བསྟན་བཅོས་དབུས་དང་མཐའ་རྣམ་པར་འབྱེད་པ་ལས། ཐེག་པ་བླ་ན་མེད་པའི་ལེའུར་བཅད་པ་ཞེས་བྱ་བ་སྟེ་ལྔ་པའོ",
  "evidence": "བསྟན་བཅོས་དབུས་དང་མཐའ་རྣམ་པར་འབྱེད་པ་ལས། ཐེག་པ་བླ་ན་མེད་པའི་ལེའུར་བཅད་པ་ཞེས་བྱ་བ་སྟེ་ལྔ་པའོ།། །།",
  "note": "Verbatim repeat of the root's chapter-end line ^5-a at the end of line 158 (closing formula of chapter 5), not a paraphrase."},
 {"blocks": ["a-1"], "line": 160, "phrase": None,
  "evidence": "བསྟན་བཅོས་དབུས་དང་མཐའ་རྣམ་པར་འབྱེད་པ་ཞེས་བྱ་བའི་ཚིག་ལེའུར་བྱས་པ་འཕགས་པ་བྱམས་པས་མཛད་པ་རྫོགས་སོ།། །།",
  "note": "Whole line 160 repeats the root's author colophon ^a-1 verbatim (treatise closing formula, authorship by Maitreya)."},
 {"blocks": ["b-1"], "line": 162, "phrase": None,
  "evidence": "རྒྱ་གར་གྱི་མཁན་པོ་ཛི་ན་མི་ཏྲ་སྟེ་རྒྱལ་བའི་བཤེས་གཉེན་དང་ཤྲཱི་ལེནྡྲ་བོ་དྷི་སྟེ་ཁྲིམས་འབྱུང་དབང་པོ་དང་། ཞུ་ཆེན་གྱི་ལོ་ཙཱ་བ་བནྡེ་ཞང་སྣ་ནམ་ཡེ་ཤེས་སྡེས་བསྒྱུར་ཅིང་ཞུས་ཏེ་གཏན་ལ་ཕབ་པའོ།། །།",
  "note": "Line 162 is the root's translator colophon ^b-1 expanded with interlinear glosses (Jinamitra = rgyal ba'i bshes gnyen, Silendrabodhi = khrims 'byung dbang po, 'Bande Zhang Sna nam Ye shes sde' for 'Bande Ye shes sde'); not a mere paraphrase. Line 164 (the commentary's own dedication note, no root counterpart) is not placed."},
]
pos = []
for u in U:
    pos.append((u[2], col(u[2], u[3])))
for p in P:
    pos.append((p["line"], col(p["line"], p["phrase"])))
# order
for a, b in zip(pos, pos[1:]):
    assert a < b, ('order', a, b)
# coverage
exp = []
for u in U:
    f, l = u[0], u[1]
    assert f in order and l in order, u
    i, j = order.index(f), order.index(l)
    assert i <= j
    exp += order[i:j + 1]
assert exp == order, 'coverage mismatch'
# line starts at boundaries (new unit starts at line 1 of a root line is implied)
# gloss check
offs = [sum(len(x) + 1 for x in L[:ln - 1]) + c for ln, c in pos]
res = []
for k, u in enumerate(U):
    s, e = offs[k], offs[k + 1]
    seg = t[s:e]
    g = u[5]
    assert '\n' not in g
    assert g in seg, ('gloss not in span', u[0], g)
    assert len(u[3] or '') >= 0
    ent = {"first": u[0], "last": u[1], "line": u[2], "phrase": u[3], "toc": u[4], "gloss": g, "note": u[6]}
    res.append(ent)
assert all(p["line"] <= 165 for p in P)
for p in P:
    s = offs[len(U) + P.index(p)]
    seg = t[s:]
    assert p["evidence"].replace('།། །།', '') [:20] in seg
json.dump(res, open(OUT + r'\units_ch5.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
json.dump(P, open(OUT + r'\place_ch5.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
sizes = []
for u in U:
    sizes.append(order.index(u[1]) - order.index(u[0]) + 1)
from collections import Counter
print(len(U), sorted(Counter(sizes).items()))
print('whole kept:', [(u[0], u[1]) for u in U if u[6].startswith('Kept')])
