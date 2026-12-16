#!/usr/bin/env python3
"""Thêm một đơn vị "nhân sự toàn viện" vào dữ liệu nước dạng cũ (<nuoc>-units.json + <nuoc>-researchers.json).
Chỉ thêm người chưa có trong cơ quan đó (so tên đã chuẩn hoá); người đã có mà link đang dùng chung thì được thay link riêng.
Dùng: python3 tools/add_people_legacy.py <nuoc> spec.json
spec = {"inst": "...", "unit": {...name, kind, topics, url}, "source": url, "people": [[ten, vai_tro, url], ...]}
"""
import json, sys, re, unicodedata, collections
def norm(n):
    n=unicodedata.normalize('NFKD',n).encode('ascii','ignore').decode().lower()
    return ' '.join(w for w in re.split(r'[^a-z]+',n) if w and w not in('dr','prof','apl'))
country, specf = sys.argv[1], sys.argv[2]
S=json.load(open(specf))
U=json.load(open(f'{country}-units.json')); R=json.load(open(f'{country}-researchers.json'))
inst=S['inst']; assert inst in U['institutions'], inst
use=collections.Counter(p.get('url') for r in R['units'].values() for p in r['people']+r['external'])
have={}
for k,r in R['units'].items():
    if k.split('::')[0]==inst:
        for p in r['people']+r['external']:
            have[norm(p['name'])]=p
            w=norm(p['name']).split()
            if w: have['il:'+w[0][0]+' '+w[-1]]=p
new=[]; upgraded=0
for n,role,url in S['people']:
    w=norm(n).split()
    p=have.get(norm(n)) or (have.get('il:'+w[0][0]+' '+w[-1]) if w else None)
    if p:
        if use[p.get('url')]>1 and url and url not in use:
            p['url']=url; p['profile']=True; upgraded+=1
        continue
    new.append({'name':n,'role':role,'url':url,'profile':True})
un=S['unit']; un.setdefault('parent',inst)
units=U['institutions'][inst]['units']
if not any(u['name']==un['name'] for u in units): units.append(un)
key=inst+'::'+un['name']
R['units'][key]={'sources':[S['source']],'people':new,'external':[],'note':S.get('note','')}
json.dump(U,open(f'{country}-units.json','w'),ensure_ascii=False,indent=1)
json.dump(R,open(f'{country}-researchers.json','w'),ensure_ascii=False,indent=1)
print(f'{inst}: +{len(new)} người mới, {upgraded} người được thay link riêng')
