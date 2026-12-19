# North America Astrophysics & Cosmology (`astro`) — Space-Verse Atlas

Last updated: **2026-12-19** · Branch: `north-america` (branched from `bilingual` `e53e448c`)

## Summary (`astro`)

| Country | Cities | Institutions | Unique Researchers | Total Entries | Can Supervise (`staff`) | Coverage |
|---|---:|---:|---:|---:|---:|---|
| **United States (`USA`)** | 156 | 198 | **3,544** | 3,723 | **2,505** | 49 `full`, 149 `partial` |
| **Canada (`CAN`)** | 28 | 42 | **678** | 738 | **343** | 6 `full`, 36 `partial` |
| **Mexico (`MEX`)** | 18 | 25 | **436** | 436 | **319** | 7 `full`, 18 `partial` |
| **North America Total** | **202** | **265** | **4,652** | **4,897** | **3,166** | **62 `full`, 203 `partial`** |
| **World Total (`astro`)** | **471** | **665** | **17,653** | — | **8,673** | 47 countries |

> Role breakdown (North America `astro`): `staff=3,288` · `postdoc=719` · `emeritus=353` · `guest=305` · `student=203` · `tech=26` · `unknown=3`.

## Source Layout

- `countries/USA/` — `_country.txt` + 7 regional/sector DSL slices (`a_nasa_national_obs.txt` .. `g_west_coast_hawaii.txt`) -> `countries/USA.json`
- `countries/CAN/` — `_country.txt` + 3 regional slices (`bc_prairies.txt`, `ontario.txt`, `quebec_atlantic.txt`) -> `countries/CAN.json`
- `countries/MEX/` — `_country.txt` + `institutions.txt` -> `countries/MEX.json`
- `tools/merge_country.cjs` — Node.js port of `tools/merge_country.py`

## Verification

- All names, roles, and official `https://` institution/directory URLs were verified against public web sources.
- `0` `vertexaisearch.cloud.google.com` redirect URLs, `0` non-HTTP URLs, `0` empty units, `0` missing sources, `0` intra-unit duplicates.
- City label separation: `USA` `minDist=10.51px`, `CAN` `minDist=9.84px`, `MEX` `minDist=9.90px` (`0` pairs `< 9.5px`).
- `i18n/en.json`: `0` untranslated North America strings (`1,036` baseline European strings unchanged).
- USA detail view uses `d3.geoAlbersUsa()` (contiguous US + Alaska & Hawaii insets).
