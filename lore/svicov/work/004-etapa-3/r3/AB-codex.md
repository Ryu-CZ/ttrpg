# AB-codex · věžička etapy 3

Začátek 1. 12. 2026 v 14:59:34 CET. Konec práce na výstupech 1. 12. 2026 v 15:08:04 CET.

## Změny

- Ve worktree `a` na `cbd6917` jsem spustil `git apply --3way` s patchem `R2-1d-na-11104e0.patch`. Git neměl pro třícestné sloučení potřebný blob a patch úspěšně aplikoval přímo. Varianta C zvyšuje práh dveří do dvora na +1,5 m a přidává 10 vnitřních a 7 venkovních stupňů.
- Popisek podesty jsem přesunul nad severozápadní hradbu, mimo vrstevnice. Odkaz nyní míří na západní část podlahy průchodu +3,8. Popisek dveří do mezipatra jsem kvůli odstupu od podpory posunul o 3 j. doprava a 2,5 j. nahoru. Začátek odkazu se posunul s ním a cíl zůstal u dveří.
- Porovnání dvou generování po aplikaci R2-1d potvrdilo změnu souřadnic právě čtyř prvků. Texty, geometrie stavby a dalších 5 050 prvků se shodují. Společný patch je proti `cbd6917` a mění pouze `maps/nastroje/etapa3.py`.

## Odstupy a křížení

| Popisek | Rámeček v Excalidrawu → kresba | Obrysy řádků v PNG → kresba | Obrysy řádků v PNG → sousední text |
| --- | ---: | ---: | ---: |
| Podesta a podlaha +3,8 | 4,12 j. k vrstevnici | 5,78 j. k vrstevnici | 8,50 j. ke značce B |
| Dveře z věžičky do mezipatra +3,8 | 3,91 j. k líci podpory | 4,51 j. k líci podpory | 3,98 j. k popisku dveří na ochoz |

Vzdálenost ke kresbě zahrnuje tloušťku tahů a vrstevnice. Vlastní odkazová čára se do odstupu popisku nepočítá. Obrysy řádků jsou měřené obdélníky podle rozměrů písma světlého náhledu.

Vzájemná křížení upravených odkazů **1 → 0**. Kontrola celého plánu skriptem `kolize.py` hlásí **9 → 8** průniků odkazů a kót bez nového průniku. Odkaz podesty cestou k cíli prochází přes vrstevnici, hradbu a trasu ochozu. Vizuální kontrola proběhla ve světlém PNG výřezu.

## Generování a SHA-256

Terén i v3 vznikly podle oddílu 0 v dočasné složce. Otisk terénu odpovídá R2R. Dva běhy z téhož terénu daly shodný v3 i celý PNG.

| Soubor | SHA-256 |
| --- | --- |
| `teren.excalidraw` | `9d01f28533dca7b66c102ee7d0d755e4b722b41a82ccf594ca47bc779100dd45` |
| `v3.excalidraw` | `0cb2e3356a8fa700533b05b7297170d024c742cf712e8777009437250a1c1bf3` |
| `v3.png` (4481 × 4824) | `ee3a332906c84798b6d18803620c1a88d17fa117e8c8c76addd949102acfd26b` |
| `kontrola/r3-AB-codex/vezicka.png` (1560 × 1536) | `7389919c471294f3cd49e871c4db55e7f19f8d47431d770f5ef5b92e02ab6950` |
