# 009 — v4: rozmístění náhledů, varianta A

Výstup: [po.excalidraw](po.excalidraw) · [světlý PNG](po-nahled.png) · [tmavý PNG](po-nahled-dark.png) (oba RS=0,6; 4431 × 6639 px). Výřezy RS=1,2: [mapa](vyrez-mapa.png), [Etapa 0–1](vyrez-0–1.png), [Etapa 2](vyrez-2.png), [Etapa 3](vyrez-3.png), [Etapa 4](vyrez-4.png).

## Kontrola

- **Regrese v1–v3:** `bash work/006-etapa-4/build/regrese-a.sh` skončil 0. Všech devět souborů je bajtově shodných s vydanými soubory v `maps/` a sedí na referenční otisky skriptu ([log](regrese.log)). V README souhlasí tři hashe Excalidraw; šest uvedených hashů PNG se liší už od nezměněných vydaných PNG. README podle briefu nepřepsáno.
- **Rozsah:** v generátoru změněny pouze `maps/nastroje/etapa4.py`, nový `maps/nastroje/etapa4_rozlozeni.py` a jeden řádek v `maps/nastroje/draw.py`. Vydané mapy ani náhledy nepřepsány; bez commitu. `git diff --check` prošel.
- **Mapa:** všech 1567 prvků včetně legendy je podle ID beze změny. Obal: **x −912…1720, y −1832…3524**. Všech 20 rámečků je přesně na cíli A; každý původní prvek v rámečku má stejný posun jako rámeček, bez změny bodů či stylu.
- **Plátno:** geometrický obal bez výstupního okraje **x −912…6412, y −4272…6732**, tedy **7324 × 11 004 j.** Nejmenší osová mezera **56 j.**: především mezi rámečky, mezi mapou a věží nahoře, mezi mapou a etapou 3 vpravo a mezi mapou a nadpisem etapy 4 dole. Mezi `v` a `r` je **60 j.**, mezi mapou a první řadou etapy 4 **152 j.** Nadpisy začínají **96 j.** nad rámečky: při velikosti písma 40 je návrhová mezera **56 j.** (od spodku 50j. řádkového boxu Excalidraw **46 j.**). Bez překryvu skupin. Výpočet: [overeni.py](overeni.py), [overeni.log](overeni.log).
- **Nadpisy:** čtyři neorámované texty, vlevo, velikost 40, fontFamily 5, barva `#1e1e1e`. Nepřidáno barevné rozlišení etap. Výchozí v4 ovšem není striktně černobílá: stávající barvy mapy i náhledů zůstaly zachované.
- **Vizuálně:** světlý a tmavý PNG ukazují prstenec 0–1 → 2 → 3 → 4, etapu 3 po sloupcích a etapu 4 po řádcích; titulky ani popisky nevykazují ořez. „Poznámky k patrům“ a měřítko 0–5 m patří do `e4c`; detail parapetu zůstal v T1. PNG je náhled z `render.py`, ne nativní export Excalidraw.
- **Opakovatelnost:** dva po sobě jdoucí běhy na `teren-s.excalidraw` daly bajtově shodnou v4. SHA-256: `dd2b4d55f35b74c822cac054165eddf616fe7380ed40675baf8967831e049c80` ([otisky](otisky.txt)).

## Skutečné počty

Vstupní počty zahrnují existující rámečky, u `e4c` je nový rámeček počítaný zvlášť.

| Rámeček | Vstupních prvků | Levý horní roh po posunu |
|---|---:|---:|
| `t-ramec` | 130 | (−912, −4176) |
| `v-ramec` | 204 | (208, −4176) |
| `r-ramec` | 271 | (1776, −4176) |
| `u-ramec` | 59 | (1776, −3120) |
| `c-ramec` | 765 | (1776, −1984) |
| `g-ramec` | 140 | (1776, −688) |
| `s-ramec` | 73 | (3340, −4176) |
| `k-ramec` | 117 | (3340, −3020) |
| `j-ramec` | 46 | (3340, −1244) |
| `q-ramec` | 334 | (4904, −4176) |
| `w-ramec` | 981 | (4904, −2560) |
| `x-ramec` | 302 | (4904, −1144) |
| `y-ramec` | 454 | (4904, 952) |
| `e4-p2-ramec` | 433 | (−912, 3676) |
| `e4-c5-ramec` | 92 | (224, 3676) |
| `e4-t1-frame` | 199 | (1600, 3676) |
| `e4-pohled-dvur-ramec` | 149 | (3896, 3676) |
| `e4c-ramec` | 503 | (−912, 5172) |
| `d-ramec` | 83 | (783, 5172) |
| `e4-pohled-predhradi-ramec` | 115 | (2279, 5172) |
| **Náhledy celkem** | **5450** | |
| **Mapa s legendou** | **1567** | beze změny |
| **Vstup celkem** | **7017** | |

**7017 + 1 rámeček + 4 nadpisy = 7022 prvků**, všechna ID unikátní, indexy rostoucí.
