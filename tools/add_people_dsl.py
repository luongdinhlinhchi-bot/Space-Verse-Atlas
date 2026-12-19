#!/usr/bin/env python3
"""Thêm (hoặc nâng chức danh) người vào một viện trong file DSL institutes.txt.
Dùng: add_people_dsl.py <institutes.txt> <chuỗi con tên @inst> <tên #unit> <people.txt: Tên|Chức danh|url> [topics] [url unit] [src]
- Người đã có trong viện (khớp họ + chữ cái đầu tên, bỏ dấu): chỉ cập nhật chức danh nếu chức danh cũ chưa rõ / chung chung, và đổi link nếu link cũ dùng chung.
- Người chưa có: thêm vào #unit (tạo unit nếu chưa có)."""
import sys,re,unicodedata
f,inst,unit,pf=sys.argv[1:5]; topics,uurl,src=(sys.argv[5:8]+['','',''])[:3]
def norm(s): return ''.join(c for c in unicodedata.normalize('NFKD',s) if not unicodedata.combining(c)).lower()
def key(n):
    n=re.sub(r'\(.*?\)','',n); p=[x for x in norm(n).replace('-',' ').replace('.',' ').split() if x not in('dr','prof','professor','mr','ms','mrs','sir')]
    return (p[-1],p[0][0]) if p else ('','')
GENERIC=re.compile(r'^(chưa rõ|thành viên|member|nhà nghiên cứu \(|nhân sự|researcher$)',re.I)
L=open(f).read().split('\n')
s=next(i for i,l in enumerate(L) if l.startswith('@inst') and inst in l)
e=next((i for i in range(s+1,len(L)) if L[i].startswith('@inst') or L[i].startswith('@city')),len(L))
urlcount={}
for l in L:
    m=re.match(r'^(p|x|pp|xx): (.*)',l)
    if m:
        u=m.group(2).split(' | ')[-1]; urlcount[u]=urlcount.get(u,0)+1
idx={}
for i in range(s,e):
    m=re.match(r'^(p|x|pp|xx): (.*)',L[i])
    if m: idx.setdefault(key(m.group(2).split(' | ')[0]),[]).append(i)
new=[];up=0
for l in open(pf):
    l=l.strip()
    if not l: continue
    n,r,u=(l.split('|')+['',''])[:3]; n,r,u=n.strip(),r.strip(),u.strip()
    k=key(n)
    if k in idx:
        for i in idx[k]:
            if i<0: continue
            tag,rest=L[i].split(': ',1); parts=rest.split(' | ')
            ch=False
            if GENERIC.match(parts[1]) and r: parts[1]=r; ch=True
            if u and (urlcount.get(parts[2],0)>1 or not parts[2].startswith('http')): parts[2]=u; ch=True
            if ch: L[i]=f'{tag}: '+' | '.join(parts); up+=1
        continue
    new.append(f'p: {n} | {r} | {u or uurl}'); idx[k]=[-1]
if new:
    ui=next((i for i in range(s,e) if L[i]==f'#unit {unit}'),None)
    if ui is None:
        pname=next((L[i].split(':',1)[1].strip() for i in range(s,e) if L[i].startswith('parent:')),None)
        block=[f'#unit {unit}','kind: Nhóm nghiên cứu']+([f'parent: {pname}'] if pname else [])+[f'topics: {topics}',f'url: {uurl}',f'src: {src}']
        # chèn sau dòng cuối cùng của viện (bỏ dòng trống cuối)
        j=e
        while j>s and not L[j-1].strip(): j-=1
        L[j:j]=['']+block+new
    else:
        j=ui+1
        while j<e and L[j].strip() and not L[j].startswith('#unit'): j+=1
        L[j:j]=new
open(f,'w').write('\n'.join(L))
print(f'thêm {len(new)}, cập nhật {up}')
