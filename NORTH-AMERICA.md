# North America Expansion (`astro`, `sat`, `rs`, `earth`) — Space-Verse Atlas

Last updated: **2026-12-27** · Branch: `north-america`

This expansion adds comprehensive, verified, bilingual (Vietnamese / English) researcher directories for **United States (`USA`)**, **Canada (`CAN`)**, and **Mexico (`MEX`)** across all four Space-Verse Atlas fields:
1. **Astrophysics & Cosmology (`astro`)** — **401** institutions (`207 full`, `194 partial`), **51 / 51** US states & D.C.
2. **Satellite Technology (`sat`)** — **228** institutions (`10 full`, `199 partial`, `19 leaders`), **51 / 51** US states & D.C.
3. **Remote Sensing (`rs`)** — **263** institutions (`12 full`, `237 partial`, `14 leaders`), **51 / 51** US states & D.C.
4. **Earth Sciences (`earth`)** — **358** institutions (`1 full`, `357 partial`), **51 / 51** US states & D.C., structured around the 5 core Earth Sciences branches from Hub for Exploration Opportunities — deepened with verified faculty, research scientists, **667 postdocs**, and **1,295 PhD/MS students**!

## Totals by Field (matching `fmtStats()` in `template.html`)

| Field | Countries | Cities / US States | Institutions | Unique Researchers | Total Entries | Can Supervise (`staff`) | World Total (`countries / insts / uniq / staff`) |
|---|---:|---:|---:|---:|---:|---:|---|
| **`astro`** | 3 | 311 raw (`51` US states + `54` CA/MX) | **401** | **7,736** | 8,086 | **3,948** | `47 / 801 / 20,705 / 9,450` |
| **`sat`** | 3 | 178 raw (`51` US states + `34` CA/MX) | **228** | **3,798** | 3,816 | **2,313** | `31 / 359 / 6,681 / 3,377` |
| **`rs`** | 3 | 185 raw (`51` US states + `56` CA/MX) | **263** | **3,773** | 3,805 | **2,604** | `35 / 392 / 6,256 / 3,703` |
| **`earth`** | 3 | 299 raw (`51` US states + `63` CA/MX) | **358** | **7,833** | 7,883 | **5,360** | `3 / 358 / 7,833 / 5,360` |
| **Sum (field-inst / entries)** | **3** | — | **1,250** | **21,934** (cross-field unique) | **23,590** | **14,225** | **39,423** cross-field unique |

## Breakdown by Country & Field

| Country | `astro` (`cities / inst / uniq / staff`) | `sat` (`cities / inst / uniq / staff`) | `rs` (`cities / inst / uniq / staff`) | `earth` (`cities / inst / uniq / staff`) |
|---|---|---|---|---|
| **United States (`USA`)** | `257 (51 states) / 322 / 6,376 / 3,235` | `144 (51 states) / 166 / 2,883 / 1,781` | `129 (51 states) / 160 / 2,692 / 1,947` | `236 (51 states) / 263 / 6,059 / 4,105` |
| **Canada (`CAN`)** | `32 / 49 / 801 / 376` | `21 / 34 / 577 / 316` | `28 / 49 / 649 / 307` | `39 / 52 / 1,002 / 609` |
| **Mexico (`MEX`)** | `22 / 30 / 573 / 339` | `13 / 28 / 341 / 217` | `28 / 54 / 435 / 351` | `24 / 43 / 774 / 647` |
| **North America Total** | **`311 / 401 / 7,736 / 3,948`** | **`178 / 228 / 3,798 / 2,313`** | **`185 / 263 / 3,773 / 2,604`** | **`299 / 358 / 7,833 / 5,360`** |

## Key Technical Changes

- **4-Field & 3-Region Switcher (`build.cjs` + `template.html`):** Supports `astro`, `sat`, `rs`, and `earth` across `Europe`, `North America`, and `World`.
- **Interactive USA 51-State Map (`geometry/USA-states.json` + `build.cjs` + `template.html`):** Groups USA institutions across all 4 fields into all 50 states + D.C., with clickable East Coast callouts and city subheadings.
- **Bilingual Localization (`i18n/en.json`):** Expanded to **19,907** entries (`0` new untranslated North America strings; `1,036` European baseline unchanged).
- **Node.js DSL Compiler (`tools/merge_country.cjs`):** Compiles `countries/<ISO3>/*.txt` and `fields/{sat,rs,earth}/countries/<ISO3>/*.txt` into JSON without requiring Python.
- **GitHub Pages Workflow (`.github/workflows/pages.yml`):** Updated to trigger on `north-america` as well as default branches.

## Quality Audit (all 12 country-field datasets)

- `vertexaisearch.cloud.google.com` redirect URLs: **`0`**
- Non-HTTP(S) / broken-format URLs: **`0`**
- Empty `#unit` blocks: **`0`**
- Units missing `sources`: **`0`**
- Intra-unit duplicate names: **`0`**
- Overlapping city labels (`< 9.5px`): **`0`** (`10.50px – 11.19px` across CAN/MEX)
- New untranslated Vietnamese strings: **`0`** (`19,907` total entries in `i18n/en.json`)
