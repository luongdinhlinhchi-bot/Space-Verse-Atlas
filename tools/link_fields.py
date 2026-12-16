#!/usr/bin/env python3
"""Gán link trang cá nhân cho người trong fields/<field>/countries/*/institutes.txt.

Nguồn: link-sources/*.txt và link-sources/<field>/*.txt (định dạng như apply_links.py:
#inst <một phần tên cơ quan>, #prefix/#suffix, rồi các dòng "Tên | url").
Chỉ khớp theo họ tên đầy đủ (không khớp chữ cái đầu + họ), chỉ khi tên ứng với đúng
một link trong nguồn, và chỉ thay link đang dùng chung (link trang danh sách/nguồn).
Dùng: python3 tools/link_fields.py <field>
"""
import sys, re, pathlib
from collections import defaultdict, Counter
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from apply_links import keys

field = sys.argv[1]
root = pathlib.Path('.')
base = root / 'countries' if field == 'astro' else root / 'fields' / field / 'countries'

def load(d, tag=''):
    out = []
    for f in sorted(d.glob('*.txt')):
        insts, prefix, suffix, entries = [], '', '', []
        for line in f.read_text(encoding='utf8').splitlines():
            line = line.strip()
            if not line or line.startswith('//'): continue
            if line.startswith('#inst'): insts.append(line[5:].strip())
            elif line.startswith('#prefix'): prefix = line[7:].strip()
            elif line.startswith('#suffix'): suffix = line[7:].strip()
            elif line.startswith('#') or '|' not in line: continue
            else:
                nm, url = [x.strip() for x in line.split('|', 1)]
                entries.append((nm, url if url.startswith('http') else prefix + url + suffix))
        idx = defaultdict(set)
        for nm, url in entries:
            for k in keys(nm):
                if not k.startswith('il:'): idx[k].add(url)
        out.append((tag + f.name, insts, idx))
    return out

srcs = load(root / 'link-sources') + load(root / 'link-sources' / field, field + '/')
def kk(n): return [k for k in keys(n) if not k.startswith('il:')]

changed = Counter()
for f in sorted(base.glob('*/*.txt')):
    if f.name == '_country.txt': continue
    lines = f.read_text(encoding='utf8').split('\n')
    urlcount = Counter(m.group(1) for l in lines for m in [re.match(r'^[px]: .*\|\s*(\S+)\s*$', l)] if m)
    active, shared = [], set()
    for i, line in enumerate(lines):
        if line.startswith('@inst '):
            name = line[6:].strip()
            active = [(fn, idx) for fn, ins, idx in srcs if any(x in name for x in ins)]
        elif line.startswith('#unit '): shared = set()
        elif line.startswith('src: '): shared |= {s.strip() for s in line[5:].split(' ; ')}
        elif line.startswith('url: '): shared.add(line[5:].strip())
        mm = re.match(r'^(pp|xx): (.*?)\|(.*)$', line)
        if mm and active:
            tag, role, names = mm.group(1), mm.group(2).strip(), mm.group(3)
            keep, linked = [], []
            for nm in [x.strip() for x in names.split(';') if x.strip()]:
                hit = None
                for fn, idx in active:
                    hit = next((next(iter(idx[k])) for k in kk(nm) if len(idx.get(k, ())) == 1), None)
                    if hit: changed[fn] += 1; break
                if hit: linked.append(f'{tag[0]}: {nm} | {role} | {hit}')
                else: keep.append(nm)
            lines[i] = '\n'.join(([f'{tag}: {role} | ' + '; '.join(keep)] if keep else []) + linked)
            continue
        m = re.match(r'^([px]): (.*?) \| (.*?) \| (\S+)$', line)
        if m and active:
            tag, nm, role, url = m.groups()
            if url not in shared and urlcount[url] == 1: continue   # đã có link riêng
            for fn, idx in active:
                hit = next((next(iter(idx[k])) for k in kk(nm) if len(idx.get(k, ())) == 1), None)
                if hit:
                    lines[i] = f'{tag}: {nm} | {role} | {hit}'; changed[fn] += 1; break
    f.write_text('\n'.join(lines), encoding='utf8')
for k, v in changed.most_common(): print(f'{v:4d}  {k}')
print('total', sum(changed.values()))
