# 010a — rámy skupin a číslování náhledů ve v4

Výstupy: [Excalidraw](po.excalidraw) · [světlý PNG](po-nahled.png) · [tmavý PNG](po-nahled-dark.png). Oba náhledy: RS=0,6, 4803 × 6836 px.

Výřezy RS=1,2: [Etapa 0–1](vyrez-nadpis-01.png) · [Etapa 2](vyrez-nadpis-2.png) · [Etapa 3](vyrez-nadpis-3.png) · [Etapa 4](vyrez-nadpis-4.png) · [Půdorys](vyrez-nadpis-m.png) · [g → c](vyrez-g-do-c.png) · [j → k](vyrez-j-do-k.png).

## Ověření

- **7026 prvků**: 1567 prvků mapy a legendy shodných podle ID s 009, 5449 prvků v náhledech včetně 18 rámů, 5 skupinových rámů a 5 nadpisů. ID unikátní, indexy přísně vzestupné.
- **Rozložení podle 8.8**: plátno (−992, −4528) až (6952, 6805), 7944 × 11 333 j. Skupinové rámy plné #868e96, tloušťka 2; nadpisy 64, fontFamily 5, #1e1e1e, vsazené do čáry s mezerou 16 j. na každé straně textového boxu.
- **Mezery v jednotkách výkresu:** nejméně 128 mezi skupinovými rámy, 88 od nadpisu k cizímu rámu, 56 mezi náhledy; 112 mezi SZ křídlem a Rychtou a mezi řadami etapy 4. Obsah zkrácených rámů zůstává uvnitř; minimální měřené odstupy jsou p2 16, dvůr 36, e4c 24, d 44 a předhradí 36. Odstup kresby detailu od hlavní kresby: g → c 124, j → k 136. Viz [skript](overeni.py) a [log](overeni.log).
- **Titulky:** 18 číslovaných titulků (0.1, 2.1, 3.1–3.9, 4.1–4.7) ve velikosti 24, bez označení etapy. Detaily g a j mají titulky 14,4 a nemají vlastní rámy. Podtitulky zůstaly beze změny, včetně původního popisku „C. rozvinutý řez…“ v k vedle nově připojené části C.
- **Vizuální kontrola:** nadpisy jsou v mezerách čar bez přeškrtnutí, skupinové a vnitřní rámy jsou rozlišitelné a připojené detaily netvoří třetí úroveň rámování.
- **Regrese:** `bash work/006-etapa-4/build/regrese-a.sh` skončil 0; všech devět souborů v1–v3 se shoduje s vydanými soubory i referenčními otisky [v logu](regrese.log).
- **Dva běhy:** stejný [SHA-256](otisky.txt) `a16d8bee2d549fca4712ffa58f0cae8b47115ca0e7e7c6f50ab0bd5b1bb8e563`.
- **Rozsah:** v generátoru upraven pouze `maps/nastroje/etapa4_rozlozeni.py`. Vydané mapy, README, A2 a 010b beze změny; bez commitu. `git diff --check` prošel.

## Skutečné počty a rozměry

Počet zahrnuje vlastní rám, pokud existuje. Příspěvky g a j jsou uvedené zvlášť, takže c včetně g má 904 prvků a k včetně j 162. U g a j je uveden cíl posunu oblasti, ne obal kresby.

| Rám / obsah | Prvků po | Levý horní roh | Rozměr |
|---|---:|---|---|
| `t-ramec` | 130 | (-912, -4408) | 1064 × 2288 |
| `v-ramec` | 204 | (440, -4408) | 1508 × 1080 |
| `r-ramec` | 271 | (2236, -4408) | 1508 × 1000 |
| `u-ramec` | 59 | (2236, -3352) | 1508 × 1080 |
| `c-ramec` | 765 | (2236, -2216) | 1508 × 2296 |
| `g-ramec` | 139 | (2236, -920) | — (obsah) |
| `s-ramec` | 73 | (3800, -4408) | 1508 × 1100 |
| `k-ramec` | 117 | (3800, -3252) | 1508 × 2696 |
| `j-ramec` | 45 | (3800, -1476) | — (obsah) |
| `q-ramec` | 334 | (5364, -4408) | 1508 × 1560 |
| `w-ramec` | 981 | (5364, -2792) | 1508 × 1360 |
| `x-ramec` | 302 | (5364, -1320) | 1508 × 2040 |
| `y-ramec` | 454 | (5364, 776) | 1508 × 1160 |
| `e4-p2-ramec` | 433 | (-912, 3812) | 936 × 1324 |
| `e4-c5-ramec` | 92 | (80, 3812) | 1320 × 920 |
| `e4-t1-frame` | 199 | (1456, 3812) | 2240 × 1440 |
| `e4-pohled-dvur-ramec` | 149 | (3752, 3812) | 1785 × 840 |
| `e4c-ramec` | 504 | (-912, 5364) | 1639 × 1063 |
| `d-ramec` | 83 | (783, 5364) | 1283 × 1361 |
| `e4-pohled-predhradi-ramec` | 115 | (2122, 5364) | 1420 × 804 |

| Skupinový rám | Levý horní roh | Rozměr |
|---|---|---|
| 01 | (-992, -4488) | 1224 × 2448 |
| 2 | (360, -4488) | 1668 × 1240 |
| 3 | (2156, -4488) | 4796 × 6504 |
| 4 | (-992, 3732) | 6609 × 3073 |
| m | (-992, -1912) | 2792 × 5516 |
