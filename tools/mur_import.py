#!/usr/bin/env python3
"""Nhập danh bạ giảng viên của Bộ Đại học Ý (cercauniversita.mur.gov.it) vào file DSL.
Dùng: mur_import.py <raw: Fascia|COGNOME Nome|Ateneo|Struttura> <institutes.txt> <map.json> <SSD> <tên unit>
map.json: {"ATENEO": "chuỗi con @inst"} hoặc {"ATENEO": {"new": {...thông tin viện mới...}}}"""
import sys,json,re,subprocess,os,tempfile
raw,f,mp,ssd,unit=sys.argv[1:6]
M=json.load(open(mp))
ROLE={'Ordinario':'Giáo sư chính thức (Professore ordinario)',
 'Associato':'Phó giáo sư (Professore associato)',
 'Ricercatore':'Nghiên cứu viên biên chế (Ricercatore a tempo indeterminato)',
 'Ricercatori a tempo determinato L.79/2022':'Nghiên cứu viên tenure-track (RTT, L.79/2022)',
 'Ricercatori a tempo determinato L.240/10 tipo B':'Nghiên cứu viên tenure-track loại B (RTD-b)',
 'Ricercatori a tempo determinato L.240/10 tipo A':'Nghiên cứu viên hợp đồng có thời hạn loại A (RTD-a)'}
def tc(w): return '-'.join("'".join(p[:1].upper()+p[1:].lower() for p in x.split("'")) for x in w.split('-'))
def name(s):
    w=s.split(); i=0
    while i<len(w) and w[i]==w[i].upper() and re.search(r'[A-ZÀ-Ý]',w[i]): i+=1
    sur=' '.join(tc(x) for x in w[:i]); first=' '.join(w[i:])
    return f'{first} {sur}'.strip()
SRC='https://cercauniversita.mur.gov.it/'
groups={}
for l in open(raw):
    l=l.strip()
    if not l: continue
    fa,n,at,st=l.split('|')
    groups.setdefault(at,[]).append(f'{name(n)}|{ROLE[fa]} — danh bạ MUR ({ssd}), {st}|{SRC}')
L=open(f).read()
for at,ppl in groups.items():
    tgt=M.get(at)
    if tgt is None: print('!! chưa có ánh xạ:',at,len(ppl)); continue
    if isinstance(tgt,dict):
        nw=tgt['new']
        if f"@inst {nw['name']}" not in L:
            if nw.get('city_line') and nw['city_line'].split('|')[0].strip() not in L:
                lines=L.split('\n'); last=max(i for i,x in enumerate(lines) if x.startswith('@city')); lines.insert(last+1,nw['city_line']); L='\n'.join(lines)
            L=L.rstrip('\n')+f"\n\n@inst {nw['name']}\ncity: {nw['city']}\ntype: university\nurl: {nw['url']}\nresearch: {nw['research']}\ncoverage: leaders\nstructure: \nstructureUrl: {SRC}\nscope: Giảng viên theo danh bạ Bộ Đại học Ý (MUR, 12/2026).\n"
            open(f,'w').write(L)
        tgt=nw['name']
    tmp=tempfile.NamedTemporaryFile('w',delete=False,suffix='.txt'); tmp.write('\n'.join(ppl)); tmp.close()
    out=subprocess.run(['python3','tools/add_people_dsl.py',f,tgt,unit,tmp.name,f'Giảng viên và nghiên cứu viên ngành {ssd} theo danh bạ quốc gia của Bộ Đại học Ý.',SRC,SRC],capture_output=True,text=True)
    print(at,'→',tgt[:50],':',out.stdout.strip() or out.stderr.strip()[-200:])
    L=open(f).read()
