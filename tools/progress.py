#!/usr/bin/env python3
"""In bảng tổng tiến độ: số người, số có link cá nhân, số người hướng dẫn được (theo chức danh).
Dùng sau khi build: DUMP_FIELDS=/tmp/f.json node build.cjs; python3 tools/progress.py /tmp/f.json
Hướng dẫn được = giáo sư, phó giáo sư, giảng viên, trưởng nhóm/ban, giám đốc, nghiên cứu viên cao cấp/có biên chế, Docent;
không tính nghiên cứu sinh, học viên, hành chính, kỹ thuật, khách mời, danh dự, chức danh chưa rõ."""
import json,re,sys,collections
F=json.load(open(sys.argv[1] if len(sys.argv)>1 else '/tmp/f.json'))
YES=re.compile(r'giáo sư|giảng viên|trưởng|giám đốc|cao cấp|docent|professor|group leader|head of|director|senior|lecturer|reader|nhân viên khoa học|scientific staff|nghiên cứu viên chính|chủ nhiệm|lãnh đạo|PGS|\bGS\b|Privatdoz|research fellow|primo ricercatore|dirigente di ricerca|nghiên cứu viên biên chế|giám đốc nghiên cứu',re.I)
NO=re.compile(r'nghiên cứu sinh|học viên|sinh viên|phd student|master|thư ký|hành chính|trợ lý|assistant|kỹ thuật|technical|danh dự|emerit|khách mời|visiting|chưa rõ|cựu|nghỉ hưu|retired|biên tập|editor',re.I)
NAMES={'astro':'Vật lý thiên văn','sat':'Công nghệ vệ tinh','rs':'Viễn thám'}
print('| Lĩnh vực | Số người | Có link cá nhân | Hướng dẫn được |\n|---|---|---|---|')
for f,D in F.items():
    ppl=[]
    def walk(x):
        if isinstance(x,list): [walk(i) for i in x]
        elif isinstance(x,dict):
            for k in ('people','external'):
                if isinstance(x.get(k),list): ppl.extend(p for p in x[k] if isinstance(p,dict) and p.get('name'))
            [walk(v) for v in x.values()]
    walk(D)
    n=collections.Counter(p.get('url') for p in ppl)
    pers=sum(1 for p in ppl if p.get('url') and n[p['url']]==1)
    sup=sum(1 for p in ppl if YES.search(p.get('role') or '') and not NO.search(p.get('role') or ''))
    print(f"| {NAMES.get(f,f)} | {len(ppl):,} | {pers:,} | {sup:,} |".replace(',', '.'))
