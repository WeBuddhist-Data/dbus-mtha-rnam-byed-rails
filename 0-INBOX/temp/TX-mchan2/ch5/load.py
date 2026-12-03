import sys
P=r'C:\Users\LENOVO\Obside\dbus-mtha-rnam-byed-rails\1-SOURCES\Commentaries\དབུས་དང་མཐའ་རྣམ་པར་འབྱེད་པའི་ཚིག་ལེའུ་བྱས་པ་ཞེས་བྱ་བའི་མཆན་འགྲེལ།.md'
t=open(P,encoding='utf8').read()
L=t.split('\n')
if __name__=='__main__':
    print(len(L),len(t),L[0][:60],file=sys.stderr)
    import re
    for i,l in enumerate(L,1):
        if re.search(r'\^5-|ལེའུ་(ལྔ|བཞི)པ',l) or True:
            pass
