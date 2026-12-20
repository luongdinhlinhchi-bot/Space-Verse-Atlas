# North America Expansion (`astro`, `sat`, `rs`) — Space-Verse Atlas

Last updated: **2026-12-20** · Branch: `north-america`

This expansion adds comprehensive, verified, bilingual (Vietnamese / English) researcher directories for **United States (`USA`)**, **Canada (`CAN`)**, and **Mexico (`MEX`)** across all three Space-Verse Atlas fields:
1. **Astrophysics & Cosmology (`astro`)** — 401 institutions (207 `full`, 194 `partial`), deepened with verified faculty, research staff, postdocs/fellows, and PhD/Master's students across major universities, federal labs, observatories, and undergraduate astronomy colleges
2. **Satellite Technology (`sat`)**
3. **Remote Sensing (`rs`)**

## Totals by Field (matching `fmtStats()` in `template.html`)

| Field | Countries | Cities | Institutions | Unique Researchers | Total Entries | Can Supervise (`staff`) | World Total (`countries / insts / uniq / staff`) |
|---|---:|---:|---:|---:|---:|---:|---|
| **`astro`** | 3 | 311 | **401** | **7,736** | 8,086 | **3,948** | `47 / 801 / 20,705 / 9,450` |
| **`sat`** | 3 | 117 | **149** | **2,307** | 2,314 | **1,621** | `31 / 280 / 5,191 / 2,685` |
| **`rs`** | 3 | 119 | **149** | **2,315** | 2,331 | **1,777** | `35 / 278 / 4,803 / 2,877` |
| **Sum (field-inst / entries)** | **3** | — | **699** | **12,050** (cross-field unique) | **12,731** | **7,346** | **29,570** cross-field unique |

## Breakdown by Country & Field

| Country | `astro` (`cities / inst / uniq / staff`) | `sat` (`cities / inst / uniq / staff`) | `rs` (`cities / inst / uniq / staff`) |
|---|---|---|---|
| **United States (`USA`)** | `257 / 322 / 6,376 / 3,235` | `90 / 103 / 1,728 / 1,233` | `83 / 93 / 1,618 / 1,315` |
| **Canada (`CAN`)** | `32 / 49 / 801 / 376` | `16 / 24 / 349 / 221` | `19 / 28 / 406 / 236` |
| **Mexico (`MEX`)** | `22 / 30 / 573 / 339` | `11 / 22 / 231 / 168` | `17 / 28 / 294 / 227` |
| **North America Total** | **`311 / 401 / 7,736 / 3,948`** | **`117 / 149 / 2,307 / 1,621`** | **`119 / 149 / 2,315 / 1,777`** |

## Key Technical Changes

- **3-Region Map Switcher (`build.cjs` + `template.html`):** Precomputes `Europe` (`projEu`), `North America` (`projNa`), and `World` (`projWorld`) SVG paths (`data-d-{eu,na,world}` / `data-lp-{eu,na,world}`), with region-filtered `fmtStats()`.
- **USA Detail Projection (`build.cjs`):** Uses `d3.geoAlbersUsa().fitExtent([[32,20],[728,440]],detailFeature)` so contiguous US, Alaska, and Hawaii render cleanly with city offsets (`minDist >= 10.27px`, `0` pairs `< 9.5px` across all 9 country-field datasets).
- **Bilingual Localization (`i18n/en.json`):** Expanded to **12,019** entries (`+5,629` new North America entries across `astro`, `sat`, `rs`), leaving **`0`** new untranslated Vietnamese strings (`1,036` baseline European strings unchanged).
- **Node.js DSL Compiler (`tools/merge_country.cjs`):** Compiles `countries/<ISO3>/*.txt` and `fields/{sat,rs}/countries/<ISO3>/*.txt` into JSON without requiring Python.
- **GitHub Pages Workflow (`.github/workflows/pages.yml`):** Updated to trigger on `north-america` as well as default branches.

## Quality Audit (all 9 country-field datasets)

- `vertexaisearch.cloud.google.com` redirect URLs: **`0`**
- Non-HTTP(S) / broken-format URLs: **`0`**
- Empty `#unit` blocks: **`0`**
- Units missing `sources`: **`0`**
- Intra-unit duplicate names: **`0`**
- Overlapping city labels (`< 9.5px`): **`0`**
- New untranslated Vietnamese strings: **`0`** (`12,019` total entries in `i18n/en.json`)
