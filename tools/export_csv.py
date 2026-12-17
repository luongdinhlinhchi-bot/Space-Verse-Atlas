#!/usr/bin/env python3
"""Xuất CSV một lĩnh vực từ /tmp/f.json. Dùng: export_csv.py <astro|sat|rs> <out.csv>"""
import json,csv,collections,sys
f,out=sys.argv[1:3]
F=json.load(open('/tmp/f.json'))[f]
VI=dict(ALB='Albania',ARM='Armenia',AUT='Áo',BEL='Bỉ',BGR='Bulgaria',BIH='Bosnia và Herzegovina',BLR='Belarus',CHE='Thụy Sĩ',CYP='Síp',CZE='Séc',DEU='Đức',DNK='Đan Mạch',ESP='Tây Ban Nha',EST='Estonia',FIN='Phần Lan',FRA='Pháp',GBR='Anh',GEO='Gruzia',GRC='Hy Lạp',HRV='Croatia',HUN='Hungary',IRL='Ireland',ISL='Iceland',ITA='Ý',KOS='Kosovo',LTU='Litva',LUX='Luxembourg',LVA='Latvia',MDA='Moldova',MKD='Bắc Macedonia',MLT='Malta',MNE='Montenegro',NLD='Hà Lan',NOR='Na Uy',POL='Ba Lan',PRT='Bồ Đào Nha',ROU='Romania',RUS='Nga',SRB='Serbia',SVK='Slovakia',SVN='Slovenia',SWE='Thụy Điển',TUR='Thổ Nhĩ Kỳ',UKR='Ukraine')
G={'staff':'Giảng viên / nghiên cứu viên chính thức','postdoc':'Sau tiến sĩ','student':'Nghiên cứu sinh / sinh viên','unknown':'Chưa rõ chức danh','tech':'Kỹ sư / kỹ thuật','guest':'Khách / liên kết','emeritus':'Danh dự / nghỉ hưu'}
def nm(v):
    if isinstance(v,dict): return v.get('vi') or v.get('en') or v.get('name') or ''
    return v or ''
rows=[]
for iso,cd in F.items():
  for ci in cd['cities']:
    for i in ci['institutions']:
      for u in i['units']:
        r=u['researchers']
        for x in r.get('people',[])+r.get('external',[]):
          rows.append([iso,VI.get(iso,iso),nm(ci.get('city')),nm(i.get('name')),nm(u.get('name')),x.get('name',''),x.get('role',''),G.get(x.get('k'),x.get('k','')),'Có' if x.get('k')=='staff' else 'Không',x.get('url','')])
cnt=collections.Counter(r[9] for r in rows)
from urllib.parse import urlparse
def personal(u): return bool(u) and cnt[u]==1 and urlparse(u).path.strip('/')!=''
for r in rows: r.append('Trang cá nhân' if personal(r[9]) else ('Trang chung của nhóm/viện' if r[9] else 'Không có'))
rows.sort(key=lambda r:(r[1],r[2],r[3],r[4],r[5]))
with open(out,'w',newline='',encoding='utf-8-sig') as fh:
    w=csv.writer(fh); w.writerow(['Mã nước','Quốc gia','Thành phố','Viện / trường','Nhóm / đơn vị','Họ tên','Chức danh (theo nguồn)','Nhóm chức danh','Hướng dẫn được','Link','Loại link']); w.writerows(rows)
print(out,len(rows),'dòng')
