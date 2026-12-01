# AB-pi · schody a popisky věžičky

- Začátek: `2026-12-01T14:59:17+01:00`; konec: `2026-12-01T15:07:14+01:00`.
- Základ `cbd6917`, worktree `/home/tomt/sandbox/ttrpg-wt/b`. `git apply --3way` u vstupního patche nenašel preimage blob a čistě použil přímou aplikaci, bez konfliktu.
- Popisek podesty jsem posunul nad vrstevnice a jeho odkaz zleva napojil na západní cíp podlahy +3,8. Popisek dveří do mezipatra jsem posunul o 3 j. vpravo a 3 j. nahoru kvůli odstupu od výkresu. Jeho odkaz, znění obou popisků a stavební geometrie zůstaly beze změny. Proti samotnému R2-1d se z 5054 prvků v3 liší jen dva popisky a jeden odkaz.

## Kontrola

Vzdálenosti v jednotkách náčrtu: obálky viditelných řádků textu v SVG proti geometrii v3 včetně poloviční tloušťky tahů, vrstevnic a vlastních odkazů. V Excalidraw neověřeno.

| Popisek | Minimum od kresby před → po | Minimum od jiného textu po |
|---|---:|---:|
| Podesta a podlaha +3,8 | 0 → **5,69 j.** (vrstevnice) | 9,50 j. |
| Dveře do mezipatra +3,8 | 1,12 → **4,12 j.** (vlastní odkaz; od ostatní kresby 4,28 j.) | 4,48 j. |

**Křížení odkazů v okolí věžičky: 1 → 0.** Odstup obou odkazů včetně tahu je 12,76 j. Odkaz podesty nadále prochází přes prvky půdorysu, mimo jiné přes jednu vrstevnici a hradbu; žádný z obou popisků kresbu neprotíná.

`patches/AB-pi.patch` obsahuje R2-1d i opravu popisků. Zpětná aplikace na `cbd6917` v dočasném indexu dala bajtově shodný `etapa3.py`. Bez commitu či pushe; nic přegenerovaného v `maps/`.

## SHA-256

Terén vygenerovaný postupem z oddílu 0 `result.md`; v3 a náhled ve druhém běhu bajtově shodné. Úplné výstupy v `/tmp/svicov-AB-pi.YisNXj/`.

| Soubor | SHA-256 |
|---|---|
| `teren.excalidraw` | `9d01f28533dca7b66c102ee7d0d755e4b722b41a82ccf594ca47bc779100dd45` |
| `v3.excalidraw` | `78902695a1caa65684f268774ef931a265b8166ec5b3068d914bb6a739b05b7b` |
| `v3.png` (4481 × 4824) | `baff99a0b1912d32a8e78bab2d6baf98efdf17a8f0466b528f9dc04167b7f44e` |
| `kontrola/r3-AB-pi/vezicka.png` (1380 × 1280) | `28ec212d1abfb294ea26a5bc75ffc500b84253b3df05e93e66ea4afce10e1a77` |
