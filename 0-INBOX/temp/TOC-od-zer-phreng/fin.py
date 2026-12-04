import io,re,os
os.chdir('C:/Users/LENOVO/Obside/dbus-mtha-rnam-byed-rails')
d='0-INBOX/དབུས་དང་མཐའ་རྣམ་པར་འབྱེད་པའི་བསྟན་བཅོས་ཀྱི་འགྲེལ་པ་འོད་ཟེར་ཕྲེང་བ།'
out=d+'/འོད་ཟེར་ཕྲེང་བ། TOC Tree.md'
assert os.path.isdir(d) and not os.path.exists(out)
body=io.open('0-INBOX/temp/toc-tree-od-zer-phreng.md',encoding='utf-8').read().splitlines()
while body and not body[0].startswith('## '): body.pop(0)
fm='---\nregistered_id: od-zer-phreng\nsource_file: 1-SOURCES/Commentaries/དབུས་དང་མཐའ་རྣམ་པར་འབྱེད་པའི་བསྟན་བཅོས་ཀྱི་འགྲེལ་པ་འོད་ཟེར་ཕྲེང་བ།.md\nstage: toc-tree\ndate: 2026-12-04\nstatus: draft\n---\n\n'
io.open(out,'w',encoding='utf-8',newline='\n').write(fm+'\n'.join(body).rstrip()+'\n')
e=[l for l in body if re.match(r'\s*\* ',l)]
print('entries',len(e),'with shad',sum(l.rstrip().endswith('།') for l in e),'max depth',max(l.split()[1].rstrip('.').count('.')+1 for l in e))
for l in e:
    if re.match(r'\* ',l) or re.match(r'   \* \d+\.\d+ ',l) and l.split()[1].startswith(('3.',)): print(l)
