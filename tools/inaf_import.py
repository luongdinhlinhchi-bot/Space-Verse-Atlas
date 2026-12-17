#!/usr/bin/env python3
"""Nhập danh bạ 'Elenco telefonico per ruolo' của một đài INAF (dạng Cognome Nome|Ruolo|user-id).
Dùng: inaf_import.py <raw> <institutes.txt> <chuỗi con @inst> <url gốc user/> <tên unit> <src>"""
import sys,subprocess,tempfile
raw,f,inst,base,unit,src=sys.argv[1:7]
R={'Direttore':'Giám đốc đài (Direttore)','Dirigente di ricerca':'Giám đốc nghiên cứu (Dirigente di ricerca), ngạch nghiên cứu cao nhất INAF',
'Primo ricercatore':'Nghiên cứu viên chính (Primo ricercatore), biên chế INAF','Ricercatore':'Nghiên cứu viên biên chế INAF (Ricercatore)',
'Ricercatore astronomo':'Nhà thiên văn biên chế INAF (Ricercatore astronomo)','Astronomo associato':'Nhà thiên văn biên chế INAF (ngạch Astronomo assoc.)',
'Astronomo ordinario':'Nhà thiên văn biên chế INAF (Astronomo ordinario)',
'Dirigente tecnologo':'Kỹ thuật – công nghệ: Dirigente tecnologo','Primo tecnologo':'Kỹ thuật – công nghệ: Primo tecnologo','Tecnologo':'Kỹ thuật – công nghệ: Tecnologo',
'Assegnista':'Nghiên cứu sau tiến sĩ (Assegnista di ricerca)','Postdoc':'Nghiên cứu sau tiến sĩ (postdoc)','Contrattista':'Nghiên cứu viên hợp đồng (Contrattista)',
'Incarico di ricerca':'Nghiên cứu viên hợp đồng (Incarico di ricerca)','Borsista':'Nghiên cứu viên hợp đồng (Borsista)',
'Dottorando':'Nghiên cứu sinh (Dottorando)','Associato Inaf':'Cộng tác viên (Associato INAF)'}
ppl=[];skip=0
for l in open(raw):
    l=l.strip()
    if not l: continue
    n,r,u=l.split('|')
    if r not in R: skip+=1; continue
    w=n.split(); 
    # 'Cognome Nome': họ ghép khi có tiền tố viết hoa ngắn (De, Di, Da, Dal, La...)
    k=1
    while k<len(w)-1 and w[k-1] in ('De','Di','Da','Dal','Del','Della','La','Lo','Li','Fusi','Perez','Isla','Lopez'): k+=1
    name=' '.join(w[k:])+' '+' '.join(w[:k])
    ppl.append(f'{name}|{R[r]}|{base}{u}')
t=tempfile.NamedTemporaryFile('w',delete=False); t.write('\n'.join(ppl)); t.close()
print('bỏ (hành chính/kỹ thuật vận hành):',skip)
print(subprocess.run(['python3','tools/add_people_dsl.py',f,inst,unit,t.name,'Toàn bộ nhân sự khoa học theo danh bạ đài.',src,src],capture_output=True,text=True).stdout)
