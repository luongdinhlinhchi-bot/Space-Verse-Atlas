# North America Astrophysics & Cosmology (`astro`) — Space-Verse Atlas

Last updated: **2026-12-20** · Branch: `north-america` (branched from `bilingual` `e53e448c`)

## Summary (`astro`)

| Country | Cities | Institutions | Unique Researchers | Total Entries | Can Supervise (`staff`) | Coverage |
|---|---:|---:|---:|---:|---:|---|
| **United States (`USA`)** | 156 | 198 | **5,480** | 5,719 | **2,587** | 75 `full`, 123 `partial` |
| **Canada (`CAN`)** | 28 | 42 | **743** | 803 | **346** | 9 `full`, 33 `partial` |
| **Mexico (`MEX`)** | 18 | 25 | **530** | 530 | **321** | 7 `full`, 18 `partial` |
| **North America Total** | **202** | **265** | **6,740** | **7,052** | **3,253** | **91 `full`, 174 `partial`** |
| **World Total (`astro`)** | **471** | **665** | **19,718** | — | **8,758** | 47 countries |

> Role breakdown (North America `astro`): `staff=3,383` · `student=1,823` · `postdoc=1,155` · `emeritus=353` · `guest=307` · `tech=26` · `unknown=5`.

## Source Layout

- `countries/USA/` — `_country.txt` + 7 regional/sector DSL slices (`a_nasa_national_obs.txt` .. `g_west_coast_hawaii.txt`) -> `countries/USA.json`
- `countries/CAN/` — `_country.txt` + 3 regional slices (`bc_prairies.txt`, `ontario.txt`, `quebec_atlantic.txt`) -> `countries/CAN.json`
- `countries/MEX/` — `_country.txt` + `institutions.txt` -> `countries/MEX.json`
- `tools/merge_country.cjs` — Node.js port of `tools/merge_country.py`

## Verification

- All names, roles, and official `https://` institution/directory URLs were verified against public web sources.
- `0` `vertexaisearch.cloud.google.com` redirect URLs, `0` non-HTTP URLs, `0` empty units, `0` missing sources, `0` intra-unit duplicates.
- City label separation: `USA` `minDist=10.51px`, `CAN` `minDist=10.40px`, `MEX` `minDist=11.38px` (`0` pairs `< 9.5px`).
- `i18n/en.json`: `0` untranslated North America strings (`1,036` baseline European strings unchanged).
- USA detail view uses `d3.geoAlbersUsa()` (contiguous US + Alaska & Hawaii insets).
