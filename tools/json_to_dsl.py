#!/usr/bin/env python3
"""Inverse of merge_country.py: write countries/<ISO3>/{_country.txt,institutes.txt} from <ISO3>.json.
Used once to restore DSL sources from a built page's FIELDS data.
Usage: python3 tools/json_to_dsl.py fields.json <field> <out_root>
"""
import json, sys, os
F = json.load(open(sys.argv[1], encoding="utf8"))[sys.argv[2]]
root = sys.argv[3]
def one(s): return " ".join(str(s or "").split())
for code, c in sorted(F.items()):
    d = os.path.join(root, code); os.makedirs(d, exist_ok=True)
    hdr = [f"@country {code}", f"checked: {one(c.get('checked'))}", f"pin: {c.get('pin', 5)}",
           f"coordinateNote: {one(c.get('coordinateNote'))}", f"listSource: {one(c.get('listSource'))}"]
    open(os.path.join(d, "_country.txt"), "w", encoding="utf8").write("\n".join(hdr) + "\n")
    out = []
    for ci in c["cities"]:
        line = f"@city {ci['id']} | {ci['city']} | {ci['coordinates'][0]}, {ci['coordinates'][1]}"
        if ci.get("offset"): line += f" | {ci['offset'][0]}, {ci['offset'][1]}"
        out.append(line)
    for ci in c["cities"]:
        for i in ci["institutions"]:
            out += ["", f"@inst {one(i['name'])}", f"city: {ci['id']}", f"type: {i.get('type','institute')}", f"url: {one(i.get('url'))}",
                    f"research: {one(i.get('research'))}", f"coverage: {i.get('coverage','full')}", f"structure: {one(i.get('structure'))}",
                    f"structureUrl: {one(i.get('structureUrl'))}", f"scope: {one(i.get('scopeNote'))}"]
            if i.get("note"): out.append(f"note: {one(i['note'])}")
            for u in i["units"]:
                out += ["", f"#unit {one(u['name'])}", f"kind: {one(u.get('kind'))}", f"parent: {one(u.get('parent'))}",
                        f"topics: {one(u.get('topics'))}", f"url: {one(u.get('url'))}"]
                for k in ("note", "location"):
                    if u.get(k): out.append(f"{k}: {one(u[k])}")
                out.append("src: " + " ; ".join(u["researchers"]["sources"]))
                for tag, key in (("p", "people"), ("x", "external")):
                    for p in u["researchers"][key]:
                        out.append(f"{tag}: {one(p['name'])} | {one(p.get('role'))} | {p['url']}")
    open(os.path.join(d, "institutes.txt"), "w", encoding="utf8").write("\n".join(out) + "\n")
    print(code, sum(len(ci["institutions"]) for ci in c["cities"]))
