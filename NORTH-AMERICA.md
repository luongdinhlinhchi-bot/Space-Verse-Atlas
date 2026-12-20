# North America Expansion (`astro`, `sat`, `rs`) — Space-Verse Atlas

Last updated: **2026-12-20** · Branch: `north-america`

This expansion adds comprehensive, verified, bilingual (Vietnamese / English) researcher directories for **United States (`USA`)**, **Canada (`CAN`)**, and **Mexico (`MEX`)** across all three Space-Verse Atlas fields:
1. **Astrophysics & Cosmology (`astro`)** — deepened with verified PhD/Master's students, postdocs/fellows, and research staff
2. **Satellite Technology (`sat`)**
3. **Remote Sensing (`rs`)**

## Totals by Field (matching `fmtStats()` in `template.html`)

| Field | Countries | Cities | Institutions | Unique Researchers | Total Entries | Can Supervise (`staff`) | World Total (`countries / insts / uniq / staff`) |
|---|---:|---:|---:|---:|---:|---:|---|
| **`astro`** | 3 | 202 | **265** | **6,740** | 7,052 | **3,253** | `47 / 665 / 19,718 / 8,758` |
| **`sat`** | 3 | 117 | **149** | **2,307** | 2,314 | **1,621** | `31 / 280 / 5,191 / 2,685` |
| **`rs`** | 3 | 119 | **149** | **2,315** | 2,331 | **1,777** | `35 / 278 / 4,803 / 2,877` |
| **Sum (field-inst / entries)** | **3** | — | **563** | **11,078** (cross-field unique) | **11,697** | **6,651** | **28,607** cross-field unique |

## Breakdown by Country & Field

| Country | `astro` (`cities / inst / uniq / staff`) | `sat` (`cities / inst / uniq / staff`) | `rs` (`cities / inst / uniq / staff`) |
|---|---|---|---|
| **United States (`USA`)** | `156 / 198 / 5,480 / 2,587` | `90 / 103 / 1,728 / 1,233` | `83 / 93 / 1,618 / 1,315` |
| **Canada (`CAN`)** | `28 / 42 / 743 / 346` | `16 / 24 / 349 / 221` | `19 / 28 / 406 / 236` |
| **Mexico (`MEX`)** | `18 / 25 / 530 / 321` | `11 / 22 / 231 / 168` | `17 / 28 / 294 / 227` |
| **North America Total** | **`202 / 265 / 6,740 / 3,253`** | **`117 / 149 / 2,307 / 1,621`** | **`119 / 149 / 2,315 / 1,777`** |

## Key Technical Changes

- **3-Region Map Switcher (`build.cjs` + `template.html`):** Precomputes `Europe` (`projEu`), `North America` (`projNa`), and `World` (`projWorld`) SVG paths (`data-d-{eu,na,world}` / `data-lp-{eu,na,world}`), with region-filtered `fmtStats()`.
- **USA Detail Projection (`build.cjs`):** Uses `d3.geoAlbersUsa().fitExtent([[32,20],[728,440]],detailFeature)` so contiguous US, Alaska, and Hawaii render cleanly with city offsets (`minDist >= 10.38px`, `0` pairs `< 9.5px` across all 9 country-field datasets).
- **Bilingual Localization (`i18n/en.json`):** Expanded to **11,219** entries (`+4,829` new North America entries across `astro`, `sat`, `rs`), leaving **`0`** new untranslated Vietnamese strings (`1,036` baseline European strings unchanged).
- **Node.js DSL Compiler (`tools/merge_country.cjs`):** Compiles `countries/<ISO3>/*.txt` and `fields/{sat,rs}/countries/<ISO3>/*.txt` into JSON without requiring Python.
- **GitHub Pages Workflow (`.github/workflows/pages.yml`):** Updated to trigger on `north-america` as well as default branches.

## Quality Audit (all 9 country-field datasets)

- `vertexaisearch.cloud.google.com` redirect URLs: **`0`**
- Non-HTTP(S) / broken-format URLs: **`0`**
- Empty `#unit` blocks: **`0`**
- Units missing `sources`: **`0`**
- Intra-unit duplicate names: **`0`**
- Overlapping city labels (`< 9.5px`): **`0`**
- New untranslated Vietnamese strings: **`0`** (`11,219` total entries in `i18n/en.json`)

## Source Files

- `astro`: `countries/{USA,CAN,MEX}/` -> `countries/{USA,CAN,MEX}.json`
- `sat`: `fields/sat/countries/{USA,CAN,MEX}/` -> `fields/sat/countries/{USA,CAN,MEX}.json`
- `rs`: `fields/rs/countries/{USA,CAN,MEX}/` -> `fields/rs/countries/{USA,CAN,MEX}.json`
