# North America Astrophysics & Cosmology (`astro`) — Space-Verse Atlas

Last updated: **2026-12-20** · Branch: `north-america` (branched from `bilingual` `e53e448c`)

## Summary (`astro`)

| Country | Cities | Institutions | Unique Researchers | Total Entries | Can Supervise (`staff`) | Coverage |
|---|---:|---:|---:|---:|---:|---|
| **United States (`USA`)** | 257 | 322 | **6,376** | 6,649 | **3,235** | 181 `full`, 141 `partial` |
| **Canada (`CAN`)** | 32 | 49 | **801** | 864 | **376** | 18 `full`, 31 `partial` |
| **Mexico (`MEX`)** | 22 | 30 | **573** | 573 | **339** | 8 `full`, 22 `partial` |
| **North America Total** | **311** | **401** | **7,736** | **8,086** | **3,948** | **207 `full`, 194 `partial`** |
| **World Total (`astro`)** | **580** | **801** | **20,705** | — | **9,450** | 47 countries |

> Role breakdown (North America `astro`): `staff=4,081` · `student=1,984` · `postdoc=1,217` · `emeritus=389` · `guest=373` · `tech=30` · `unknown=12`.

## Source Layout

- `countries/USA/` — `_country.txt` + 7 regional/sector DSL slices (`a_nasa_national_obs.txt` .. `g_west_coast_hawaii.txt`) -> `countries/USA.json`
- `countries/CAN/` — `_country.txt` + 3 regional slices (`bc_prairies.txt`, `ontario.txt`, `quebec_atlantic.txt`) -> `countries/CAN.json`
- `countries/MEX/` — `_country.txt` + `institutions.txt` -> `countries/MEX.json`
- `tools/merge_country.cjs` — Node.js port of `tools/merge_country.py`

## Verification

- All names, roles, and official `https://` institution/directory URLs were verified against public web sources.
- `0` `vertexaisearch.cloud.google.com` redirect URLs, `0` non-HTTP URLs, `0` empty units, `0` missing sources, `0` intra-unit duplicates.
- City label separation: `USA` `minDist=10.27px`, `CAN` `minDist=10.97px`, `MEX` `minDist=10.94px` (`0` pairs `< 9.5px`).
- `i18n/en.json`: `0` untranslated North America strings (`1,036` baseline European strings unchanged).
- USA detail view uses `d3.geoAlbersUsa()` (contiguous US + Alaska & Hawaii insets).
