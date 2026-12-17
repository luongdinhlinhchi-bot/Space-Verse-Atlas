#!/usr/bin/env python3
"""Cập nhật chức danh (và link cá nhân) cho người có sẵn trong một file DSL, theo danh sách chính thức.
Dùng: reroles_src.py <institutes.txt> <raw: url|Tên kèm học vị|Chức danh gốc> <tiền tố url> <bảng dịch json> [only_unknown=1]
So khớp theo họ + chữ cái đầu của tên (bỏ dấu)."""
import sys,re,json,unicodedata
f,raw,prefix,tr=sys.argv[1:5]
TR=json.loads(tr)
def norm(s): return ''.join(c for c in unicodedata.normalize('NFKD',s) if not unicodedata.combining(c)).lower().replace('ß','ss')
TITLES=r'^(prof\.|doz\.|dr\.|dipl\.-ing\.|ing\.|or|mag\.|priv\.-doz\.|apl\.)\s*'
def clean(n):
    n=n.split(',')[0].strip()
    while True:
        m=re.match(TITLES,n,re.I)
        if not m: break
        n=n[m.end():]
    return n.strip()
def key(n):
    p=norm(n).replace('-',' ').split(); p=[x for x in p if not x.endswith('.')] or p
    return (p[-1], p[0][0]) if p else None
src={}
for l in open(raw):
    if not l.strip(): continue
    u,n,r=l.strip().split('|')
    nm=clean(n); src.setdefault(key(nm),[]).append((nm,r.strip(),prefix+u if not u.startswith('http') else u))
L=open(f).read().split('\n'); ch=0; used=set()
for i,l in enumerate(L):
    if not re.match(r'^(p|x|pp|xx): ',l): continue
    tag,rest=l.split(': ',1); parts=rest.split(' | ')
    if len(parts)<3: continue
    nm,role,url=parts[0],parts[1],parts[2]
    k=key(nm); cand=src.get(k)
    if not cand:
        p=norm(nm).replace('-',' ').split()
        # thử khớp họ ghép (ví dụ "Cubillos Vallejos")
        for kk,v in src.items():
            if kk[1]==p[0][0] and norm(v[0][0]).endswith(' '.join(p[1:])): cand=v;break
    if not cand or len(cand)>1: continue
    sn,sr,su=cand[0]
    nr=TR.get(sr)
    if not nr: print('NO TR',sr); continue
    if sys.argv[5:] and not role.startswith('Chưa rõ'): continue
    newurl=su if (url.rstrip('/').count('/')<=4 or 'das-team/weltraumplasmaphysik/'==url.split('institut/')[-1] or url.endswith('/')) else url
    L[i]=f'{tag}: {nm} | {nr} | {newurl}'; ch+=1; used.add(sn)
open(f,'w').write('\n'.join(L))
print('updated',ch,'; nguồn chưa khớp:',[v[0][0] for v in src.values() if v[0][0] not in used])
