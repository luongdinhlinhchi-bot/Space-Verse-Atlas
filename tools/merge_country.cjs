/**
 * Build countries/<ISO3>.json from compact DSL files in countries/<ISO3>/*.txt.
 * Usage: node tools/merge_country.cjs [rootDir] [ISO3 ...]
 */
const fs = require('fs');
const path = require('path');

const ROLE = {
  GS: 'Giáo sư',
  GSTN: 'Giáo sư; trưởng nhóm',
  JP: 'Giáo sư trẻ',
  BC: 'Nghiên cứu viên biên chế / trưởng nhóm',
  NCV: 'Nghiên cứu viên',
  PD: 'Nghiên cứu sau tiến sĩ',
  NCS: 'Nghiên cứu sinh',
  THS: 'Học viên thạc sĩ',
  SV: 'Sinh viên',
  GD: 'Giám đốc',
  TN: 'Trưởng nhóm nghiên cứu',
  EM: 'Danh dự (emeritus)',
  KM: 'Khách mời',
  LK: 'Thành viên liên kết',
  TL: 'Trợ lý nghiên cứu',
  NH: 'Đã nghỉ hưu',
  TBP: 'Trưởng bộ phận',
  PGS: 'Phó giáo sư',
  TrGS: 'Trợ lý giáo sư (assistant professor)',
  GV: 'Giảng viên',
};

function parseCountryFolder(folder) {
  const country = { cities: [], networks: {} };
  const cities = new Map();
  const insts = [];
  const files = fs.readdirSync(folder)
    .filter(f => f.endsWith('.txt'))
    .sort()
    .map(f => path.join(folder, f));

  for (const f of files) {
    let inst = null;
    let unit = null;
    const closeUnit = () => {
      if (unit !== null) inst._units.push(unit);
    };
    const lines = fs.readFileSync(f, 'utf8').split(/\r?\n/);
    for (let i = 0; i < lines.length; i++) {
      const line = lines[i];
      if (!line.trim() || line.startsWith('//')) continue;
      const where = `${path.basename(f)}:${i + 1}`;
      if (line.startsWith('@country ')) {
        country.country = line.slice(9).trim();
        inst = 'COUNTRY';
        continue;
      }
      if (line.startsWith('@city ')) {
        const parts = line.slice(6).split('|').map(s => s.trim());
        const [lon, lat] = parts[2].split(',').map(x => Number(x.trim()));
        const c = { id: parts[0], city: parts[1], coordinates: [lon, lat], institutions: [] };
        if (parts.length > 3 && parts[3]) {
          c.offset = parts[3].split(',').map(x => Number(x.trim()));
        }
        cities.set(parts[0], c);
        continue;
      }
      if (line.startsWith('@inst ')) {
        if (inst && typeof inst === 'object') {
          closeUnit();
          insts.push(inst);
        }
        inst = { name: line.slice(6).trim(), _units: [], structure: '', structureUrl: '', scope: '' };
        unit = null;
        continue;
      }
      if (line.startsWith('#unit ')) {
        closeUnit();
        unit = {
          u: { name: line.slice(6).trim(), kind: 'Nhóm nghiên cứu', parent: '', topics: '', url: '' },
          src: [],
          p: [],
          x: [],
        };
        continue;
      }
      const colonIdx = line.indexOf(':');
      const k = (colonIdx >= 0 ? line.slice(0, colonIdx) : line).trim();
      const v = (colonIdx >= 0 ? line.slice(colonIdx + 1) : '').trim();
      if (inst === 'COUNTRY') {
        country[k] = k === 'pin' ? parseInt(v, 10) : v;
        continue;
      }
      if (inst === null) {
        throw new Error(`${where}: key outside block`);
      }
      if (unit === null) {
        inst[k] = v;
        continue;
      }
      if (['kind', 'parent', 'topics', 'url', 'note', 'location'].includes(k)) {
        unit.u[k] = v;
      } else if (k === 'src') {
        unit.src = v.split(' ; ').map(s => s.trim()).filter(Boolean);
      } else if (k === 'pp' || k === 'xx') {
        const pipeIdx = v.indexOf('|');
        const role = (pipeIdx >= 0 ? v.slice(0, pipeIdx) : v).trim();
        const ns = (pipeIdx >= 0 ? v.slice(pipeIdx + 1) : '').trim();
        const target = k[0];
        for (const nm of ns.split(';').map(s => s.trim()).filter(Boolean)) {
          unit[target].push({
            name: nm,
            role: ROLE[role] || role,
            url: unit.src[0] || unit.u.url,
          });
        }
      } else if (k === 'p' || k === 'x') {
        const parts = v.split('|').map(s => s.trim());
        const person = { name: parts[0] };
        if (parts.length > 1 && parts[1]) {
          person.role = ROLE[parts[1]] || parts[1];
        }
        person.url = (parts.length > 2 && parts[2]) ? parts[2] : (unit.src[0] || unit.u.url);
        unit[k].push(person);
      } else {
        throw new Error(`${where}: unknown key ${k}`);
      }
    }
    if (inst && typeof inst === 'object') {
      closeUnit();
      insts.push(inst);
    }
  }

  const checked = country.checked || '';
  for (const inst of insts) {
    const cid = inst.city;
    delete inst.city;
    if (!cities.has(cid)) {
      throw new Error(`${inst.name}: unknown city ${cid}`);
    }
    const units = [];
    const rawUnits = inst._units;
    delete inst._units;
    for (const u of rawUnits) {
      if (!u.u.url) u.u.url = u.src[0] || inst.url || '';
      if (!u.src.length) u.src = [u.u.url];
      for (const p of [...u.p, ...u.x]) {
        if (!p.url || !p.url.startsWith('http')) {
          throw new Error(`${inst.name} / ${u.u.name}: bad url for ${p.name}`);
        }
      }
      const seen = new Set();
      for (const p of [...u.p, ...u.x]) {
        const key = p.name.toLowerCase();
        if (seen.has(key)) {
          throw new Error(`duplicate ${p.name} in ${u.u.name}`);
        }
        seen.add(key);
      }
      u.u.researchers = {
        people: u.p,
        external: u.x,
        sources: u.src,
        note: '',
        checked,
      };
      units.push(u.u);
    }
    const out = {
      name: inst.name,
      type: inst.type || 'institute',
      research: inst.research || '',
      url: inst.url || '',
      coverage: inst.coverage || 'full',
      structure: inst.structure,
      structureUrl: inst.structureUrl || (units.length ? units[0].url : (inst.url || '')),
      scopeNote: inst.scope,
      units,
      networks: [],
    };
    if (inst.note) out.note = inst.note;
    cities.get(cid).institutions.push(out);
  }

  country.cities = [...cities.values()].filter(c => c.institutions.length > 0);
  return country;
}

if (require.main === module) {
  const root = process.argv[2] || 'countries';
  const filterCodes = process.argv.slice(3);
  const dirs = fs.readdirSync(root, { withFileTypes: true })
    .filter(d => d.isDirectory())
    .map(d => d.name)
    .filter(code => !filterCodes.length || filterCodes.includes(code))
    .sort();

  for (const code of dirs) {
    const folder = path.join(root, code);
    const c = parseCountryFolder(folder);
    if (c.country !== code) {
      throw new Error(`${folder}: @country must be ${code}`);
    }
    fs.writeFileSync(path.join(root, `${code}.json`), JSON.stringify(c, null, 1) + '\n', 'utf8');
    const nInst = c.cities.reduce((s, ci) => s + ci.institutions.length, 0);
    const nP = c.cities.reduce(
      (s, ci) => s + ci.institutions.reduce(
        (s2, i) => s2 + i.units.reduce(
          (s3, u) => s3 + u.researchers.people.length + u.researchers.external.length, 0), 0), 0);
    console.log(code, 'cities', c.cities.length, 'institutions', nInst, 'people', nP);
  }
}

module.exports = { parseCountryFolder };
