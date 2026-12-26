#!/usr/bin/env python3
"""Bảng tổng tiến độ, đếm GIỐNG HỆT dải số liệu trên trang bản đồ:
- Số người: số tên khác nhau trong lĩnh vực (một người ở nhiều đơn vị chỉ tính một lần).
- Có link cá nhân: số tên khác nhau có ít nhất một link chỉ dùng cho riêng người đó.
- Hướng dẫn được: số tên khác nhau được build.cjs xếp loại 'staff' (giảng viên, nhà khoa học biên chế, trưởng nhóm...).
Dùng: DUMP_FIELDS=/tmp/f.json node build.cjs; python3 tools/progress.py /tmp/f.json [baseline.json]"""
import json,sys,unicodedata,collections
def stats(path):
    F=json.load(open(path)); out={}
    for f,D in F.items():
        rows=[]
        for c in D.values():
            for ci in c['cities']:
                for i in ci['institutions']:
                    for u in i.get('units',[]):
                        r=u.get('researchers',{})
                        rows+= [x for x in r.get('people',[])+r.get('external',[]) if x.get('name')]
        cnt=collections.Counter(x.get('url') for x in rows)
        key=lambda x: unicodedata.normalize('NFC',x['name']).lower()
        P={key(x) for x in rows}; L={key(x) for x in rows if x.get('url') and cnt[x['url']]==1}; S={key(x) for x in rows if x.get('k')=='staff'}
        out[f]=(len(P),len(L),len(S))
    return out
NAMES={'astro':'Vật lý thiên văn','sat':'Công nghệ vệ tinh','rs':'Viễn thám','earth':'Khoa học Trái Đất'}
cur=stats(sys.argv[1] if len(sys.argv)>1 else '/tmp/f.json')
base=stats(sys.argv[2]) if len(sys.argv)>2 else None
fmt=lambda n:f'{n:,}'.replace(',','.')
print('| Lĩnh vực | Số người | Có link cá nhân | Hướng dẫn được |\n|---|---|---|---|')
for f in ['astro','sat','rs','earth']:
    if f not in cur: continue
    v=cur[f]; b=base.get(f,(0,0,0)) if base else None
    cells=[fmt(a)+(f' ⬆️ {fmt(a-c)}' if b else '') for a,c in zip(v,b or v)]
    print(f'| {NAMES[f]} | '+' | '.join(cells)+' |')
