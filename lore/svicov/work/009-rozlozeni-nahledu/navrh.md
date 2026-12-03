# 009 — rozmístění vložených náhledů ve v4: návrh designera (3. 12. 2026)

Stav: návrh, nic není kánon ani výkres. Platí jen pro v4 (`etapa4.py` → `POST_LAYOUT`). Soubory i hashe v1–v3 se nemění. Všechny souřadnice jsou konečné jednotky v `maps/svicov-plan-v4-etapa4.excalidraw`, tedy po změně měřítka.

## 1. Zdroje

### Ověřené (text jsem přečetl)

| # | Zdroj | Co v něm je (doslova nebo těsně) |
|---|---|---|
| Z1 | ISO 5456-2:1996 *Technical drawings — Projection methods — Part 2: Orthographic representations*, ukázka normy: https://cdn.standards.iteh.ai/samples/11502/b576be294da54eaab2b3b3fa748b8d1d/ISO-5456-2-1996.pdf | Čl. 5.1, promítání v 1. kvadrantu: „View B: the view from above is placed underneath“ a „View C: the view from left is placed on the right“. Čl. 5.3, šipky pro směr pohledu: „the use of the reference arrows method permits the various views to be freely positioned“. Pohled kromě hlavního má mít písmeno a lze ho umístit „irrespective of the principal view“. |
| Z2 | Girsa, V. – Holeček, J. – Jerie, P. – Michoinová, D.: *Předprojektová příprava a projektová dokumentace v procesu péče o stavební památky*. NPÚ, Odborné a metodické publikace sv. 27, Praha 2004, ISBN 80-86234-36-3. https://hrad-pernstejn.cz/publikace/met27predproj.pdf | s. 17: zaměření SÚRPMO „dle jednotné metodiky … (černý tisk s barevným přítiskem popisu a kótování)“, 1 : 50, po zmenšení 1 : 200 podklad pro SHP. s. 26: grafická část SHP obsahuje „graficky diferencovaně zpracovaný rozbor vývoje objektu“. s. 50: současný a navrhovaný stav ukázat tak, aby šly snadno porovnat, „například dvě ‚paralelní‘ zobrazení na jediném výkresu“. s. 52: „základní plánovou dokumentaci (půdorysy, řezy, pohledy)“; „Nepřehledné partie je nutno zkreslit dle potřeby v dílčích řezech či pohledech.“ |
| Z3 | Kirkdale Archaeology (P. Fox): *Castle Campbell*, standing building survey. Historic Scotland Properties in Care, Minor Archaeological Works 2015/2016, HSCO-90063-2016-01. https://archaeologydataservice.ac.uk/catalogue/adsdata/arch-1656-1/dissemination/pdf/kirkdale1-280269_1.pdf | Obrázky jdou od celku k části: „Figure 1.1: Castle Campbell“ → „Figure 1.2: The east elevation…“ → „Figure 1.3: The position of the eight components of the east elevation“. Etapy se odlišují barvou přímo v pohledu, Plate 2.1: „The red build is original, the brown build was added, and the yellow build represents the insertion of the new 3rd floor vault…“ |
| Z4 | Kirkdale Archaeology (G. Ewart): *Crichton Castle Standing Building Recording*, 2008 (CC08). https://archaeologydataservice.ac.uk/catalogue/adsdata/arch-1656-1/dissemination/pdf/kirkdale1-249669_1.pdf | „Figure 1: Location of Crichton Castle“, „Figure 2: Location of internal components of Crichton Castle (based on a 1920 plan by CST Calder and held by the RCAHMS)“. Na celkovém plánu se nejdřív ukáže, kde je která část; podrobnosti následují za ním. |

### Neověřené (zdroj existuje, ale stránka se nedala přečíst: 403 nebo CAPTCHA)

Pro rozhodnutí jsem je nepoužil.
- Historic England, *Understanding Historic Buildings* (HEAG099, 2016). Podle souhrnu ve výsledcích hledání ukazuje stavební etapy tónem (tmavší = starší), barvou nebo řadou schémat.
- Canmore/Trove (RCAHMS, HES): záznamy „Survey drawing; phased plan“, „Crawford Castle: Phased second floor plan“ a Kilmartin Castle DC 24819 (půdorysy, pohledy a řezy na jednom listu). Známe jen názvy záznamů; jak jsou výkresy na listu rozložené, nevíme.
- NPÚ, *Metodika stavebněhistorického průzkumu* (Beránek – Macek eds., 2015).

### Co z toho vyvozuji (vlastní výklad, ne citace)

1. Mapa je klíčový plán (Z3 obr. 1.3, Z4 obr. 2) a náhledy jsou jeho přílohy. Mapa proto zůstane na místě a náhledy ji obklopí.
2. Náhledy smí stát kdekoli, pokud mají vlastní označení (Z1 čl. 5.3). Naše je mají: titulky a řezy A–A až E–E′. Řadit je podle etapy místo podle směru pohledu je tedy v pořádku.
3. Uvnitř skupiny platí pořadí půdorys → řez → pohled (Z2 s. 52).
4. Etapy se mají graficky odlišit (Z2 s. 26, Z3). Výkres je černobílý, takže místo barvy etapu odliší skupina s nadpisem.
5. Stavy se mají dát porovnat na jednom listu (Z2 s. 50). Všechny skupiny proto zůstávají na jednom plátně, vedle sebe.
6. Žádný ověřený zdroj nepředepisuje prstenec ve směru hodinových ručiček. Je to uživatelův požadavek a v obou variantách je uplatněný jen jako pořadí skupin.

## 2. Inventura (měřeno ve v4, sha `f64f7602…`)

- Mapa s legendou: všechny prvky mimo rámečky mají obal **x −912…1720, y −1832…3524**. Vrstevnice sahají o 56 j. dál vlevo a o 220 j. dál vpravo, než uvádí zadání (−856…1500).
- Mapa se v obou variantách **nehýbe** (posun 0, 0).
- Plátno dnes: x −912…12 880, y −1888…11 032.
- Žádný náhled není jen z etapy 0, protože v1 rámečky nemá. Etapa 0 a etapa 1 proto tvoří jednu skupinu „Etapa 0–1“: věž `t` ukazuje zdivo etapy 0 a v něm Ramonova podlaží a dřevěnou nadstavbu z etapy 1 (ARCHITECTURE.md, Věž, varianta B).

## 3. Varianta A: prstenec ve směru hodinových ručiček (doporučuji)

- Skupiny obíhají mapu od levého horního rohu: nahoře **Etapa 0–1** a **Etapa 2**, vpravo **Etapa 3**, dole pod mapou i pod etapou 3 **Etapa 4**.
- Levou stranu mapy nechávám volnou. Leží tam západní sráz a legenda terénu, a kdyby tam něco stálo, bod 4 pravidel by se nesplnil bez rozdělení skupiny.
- Pořadí skupin ve směru hodinových ručiček je zároveň pořadí čtení A4: horní řada, pak pravý blok, pak spodek.
- Etapa 3 se čte po sloupcích shora dolů, stejně jako mřížka v1–v3.
- Etapa 4 se čte po řádcích zleva doprava.
- Plátno: **x −912…6412, y −4272…6732 (7324 × 11 004)**, poměr výšky k šířce 1,50, tedy blízko A4 na výšku (1,41). Dnešní plátno má 13 792 × 12 920.
- Pořadí v etapě 3 je po stavbách: knihovna (r, u, c, g) → s (patro a věžička) → věžička (k, j) → SZ křídlo (q, w) → Rychta (x, y).
- Pořadí v etapě 4: jádro (p2 půdorys, c5 řez, t1 T1, dvůr pohled) → předhradí (e4c půdorysy, d řez a stáje, předhradí pohled).

```
 y −4272  [Etapa 0–1][Etapa 2 ] [Etapa 3 ......................]
          [ t      ][ v      ] [ r ][ s ][ q ]
          [        ]           [ u ][ k ][ w ]
 y −1832  [ MAPA (beze změny)  ] [ c ][ j ][ x ]
          [                    ] [ g ]     [ y ]
 y  3524  [                    ]
 y  3580  [Etapa 4 ...........................................]
          [ p2 ][ c5 ][ t1        ][ dvůr        ]
          [ e4c     ][ d    ][ předhradí ]
```

## 4. Varianta B: čtecí řady A4, mapa uprostřed

- Po jednom sloupci (1508) vlevo i vpravo od mapy, takže mapa stojí přesně uprostřed šířky.
- Čte se zleva doprava a shora dolů:
  1. Horní pás: t, v, r, u; pod r a u leží c a g.
  2. Pás vedle mapy: levý sloupec s, k, j, q, pak pravý sloupec w, x, y.
  3. Dolní pás: etapa 4 ve třech řadách.
- Plátno: **x −2476…3284, y −4280…7740 (5760 × 12 020)**, poměr 2,09. List je úzký a vysoký a A4 se nepřibližuje.
- Proti B mluví hlavně to, že **etapa 3 se rozpadne na tři kusy** (nad mapou, vlevo a vpravo od ní) a jeden nadpis ji nepokryje. Navíc je list úzký, s prázdnými kouty u věže a pod pravým sloupcem.

## 5. Doporučení

**A.** Má jednolité skupiny, každá pod jedním nadpisem, a mapa zůstane, kde je. List vychází nejblíž A4 a čte se stejně po směru hodin jako po řádcích A4. Pořadí uvnitř etapy 3 navazuje na mřížku v1–v3.

## 6. Nadpisy skupin: ano

- Čtyři texty: „Etapa 0–1“, „Etapa 2“, „Etapa 3“, „Etapa 4“. Bez názvů období, protože model vývoje v ARCHITECTURE.md číslování etap na mapách přesně neodpovídá a nový název by tvrdil něco, co v kánonu není.
- Styl jako titulky rámečků: fontFamily 5, barva #1e1e1e, zarovnání vlevo, velikost **40** (titulky rámečků mají 24–28, nadpis musí být o stupeň výš).
- Nadpis bez linky a bez rámečku.
- Pás nadpisu: text začíná na horní hraně pásu a rámečky začínají **96 j.** pod ní (40 text + 56 mezera). Levý okraj textu = levý okraj skupiny.
- id: `e4-skupina-01-t`, `e4-skupina-2-t`, `e4-skupina-3-t`, `e4-skupina-4-t`.

## 7. Tabulka náhledů

Rozměry a polohy jsou levé horní rohy rámečků v konečných jednotkách. U `e4c` je poloha obalu přízemí i pater předhradí, rámeček přidá `POST_LAYOUT` jako v prototypu. „Etapa“ je podle titulku, obsahu a verze, ve které náhled poprvé je.

| rámeček | obsah | etapa (proč) | š × v | dnes | cíl A | cíl B |
|---|---|---|---|---|---|---|
| `t-ramec` | Věž: řez a vstupní podlaží | 0–1 (zdivo 0, podlaží a nadstavba 1; od v2) | 1064 × 2288 | (1640, −1888) | (−912, −4176) | (−2476, −4184) |
| `v-ramec` | Knihovna, stav etapy 2 | 2 (titulek; od v2) | 1508 × 1080 | (1860, 448) | (208, −4176) | (−1356, −4184) |
| `r-ramec` | Knihovna, et. 3: příčný řez | 3 (titulek) | 1508 × 1000 | (1860, 1584) | (1776, −4176) | (208, −4184) |
| `u-ramec` | Knihovna, et. 3: řez za sev. štítem | 3 (titulek) | 1508 × 1080 | (3424, 448) | (1776, −3120) | (1772, −4184) |
| `c-ramec` | Knihovna, et. 3: pohled z nádvoří | 3 (titulek) | 1508 × 1240 | (1860, 3796) | (1776, −1984) | (208, −3128) |
| `g-ramec` | Jižní štít knihovny: svislý řez | 3 (patro +16,6; jen v3+) | 1508 × 1000 | (1860, 5092) | (1776, −688) | (1772, −3048) |
| `s-ramec` | Severní konec patra a věžička | 3 (nadstavba +8,3; jen v3+) | 1508 × 1100 | (1860, 2640) | (3340, −4176) | (−2476, −1832) |
| `k-ramec` | Věžička: z ochozu do knihovny | 3 (nadstavba +8,3; jen v3+) | 1508 × 1720 | (4988, −192) | (3340, −3020) | (−2476, −676) |
| `j-ramec` | Řez schodištěm věžičky | 3 (mezipatro; jen v3+, titulek etapu neuvádí) | 1508 × 920 | (3424, 4616) | (3340, −1244) | (−2476, 1100) |
| `q-ramec` | SZ křídlo, et. 3: příčný řez | 3 (titulek) | 1508 × 1560 | (3424, 1584) | (4904, −4176) | (−2476, 2076) |
| `w-ramec` | SZ křídlo, et. 3: pohled z nádvoří | 3 (titulek) | 1508 × 1360 | (3424, 3200) | (4904, −2560) | (1776, −1832) |
| `x-ramec` | Rychta, et. 3: příčný řez | 3 (titulek) | 1508 × 2040 | (4988, 1584) | (4904, −1144) | (1776, −416) |
| `y-ramec` | Rychta, et. 3: pohled z nádvoří | 3 (titulek) | 1508 × 1160 | (4988, 3680) | (4904, 952) | (1776, 1680) |
| `e4-p2-ramec` | 2. patro +3,8 nad jádrem | 4 (jen v4) | 1080 × 1360 | (6960, −192) | (−912, 3676) | (−2476, 3788) |
| `e4-c5-ramec` | C–C příčný řez kuchyní | 4 (jen v4) | 1320 × 920 | (8200, 7000) | (224, 3676) | (−1340, 3788) |
| `e4-t1-frame` | T1: půdorys +7,0 a řez E–E′ | 4 (jen v4) | 2240 × 1440 | (8240, 8400) | (1600, 3676) | (36, 3788) |
| `e4-pohled-dvur-ramec` | Východní křídlo, pohled z nádvoří | 4 (jen v4) | 2320 × 840 | (8200, 10000) | (3896, 3676) | (−2476, 5284) |
| `e4c-ramec` (nový) | Přízemí a patra předhradí + poznámky | 4 (jen v4) | 1639 × 1270 | (1888, 6832) | (−912, 5172) | (−100, 5284) |
| `d-ramec` | D–D Vjezd, detail stájí | 4 (titulek) | 1440 × 1560 | (10960, 6800) | (783, 5172) | (1595, 5284) |
| `e4-pohled-predhradi-ramec` | Brána a čítárna, pohled z předhradí | 4 (jen v4) | 2280 × 840 | (10600, 10000) | (2279, 5172) | (−2476, 6900) |

Nadpisy, horní levý roh textu:
- **A:** Etapa 0–1 (−912, −4272); Etapa 2 (208, −4272); Etapa 3 (1776, −4272); Etapa 4 (−912, 3580).
- **B:** Etapa 0–1 (−2476, −4280); Etapa 2 (−1356, −4280); Etapa 3 (208, −4280); Etapa 4 (−2476, 3692).

Obě varianty jsem přepočítal skriptem: mezi rámečky, mapou a pásy nadpisů je všude ≥ 56 j. a nic se nepřekrývá. Ve variantě A je mezera v–r 60 j., protože etapa 3 začíná 56 j. od pravého okraje mapy.

## 8. Pravidla pro buildera

1. **Přiřazuj podle skutečného obalu bodů, ne podle středu `x + width/2`.**
   - U čar se počítá `x + min(points.x) … x + max(points.x)` a stejně pro y.
   - Ve v4 pak každý prvek leží buď celý v jednom rámečku (tolerance ±1), nebo celý mimo všechny. Částečný průnik nemá žádný prvek.
   - Středový test z prototypu dělá chyby:
     - s rámečkem `t` by přesunul 6 prvků mapy: `vrst--2-12-0`, `vrst--1-14-0`, `vrst-0-16-0`, `vrst-1-17-0`, `vrst-2-20-0`, `zdivo-lic-2-0`;
     - 5 čar přiřadí k nesprávnému rámečku: `pohled-hradba-lic-0-0` je ve `v`, ne v `u`; `pohled5b-zed-lic-0-0` je ve `w`; `rez6-stit-lic-0-0` a `rez6-vez-lic-0-0` jsou v `x`;
     - asi 40 čar vynechá, například `pohled4c-*` v `c`, `pohled6-*` v `y`, `e4-p2-hradba-lic-*` v `p2` a `e4-pohled-dvur-t1-teleso`.
2. **Oblast `e4c`** je (1888, 6832)–(3527, 8102). Patří do ní i blok „Poznámky k patrům“ a měřítko 0–5 m.
3. **Kontrolní počty prvků v rámečcích** (rámeček započten, `e4c` bez nového rámečku): v 204, t 130, r 271, s 73, u 59, c 765, q 334, w 981, x 302, y 454, k 117, g 140, j 46, e4-p2 433, e4-c5 92, d 83, e4-t1 199, pohled-dvůr 149, pohled-předhradí 115, e4c 503. Součet s mapou musí dát všech 7017 prvků vstupu, nově přidané 1 rámeček a 4 nadpisy počítej zvlášť.
4. **Posun** je jeden vektor `(dx, dy)` na rámeček podle tabulky, tedy cíl minus dnes. Přidává se ke `x` a `y` prvku, body se nemění. Zaokrouhli na 2 desetinná místa jako v prototypu.
5. **Nový rámeček `e4c-ramec` a 4 nadpisy** připoj na konec seznamu. Indexy musí rostoucím pořadím projít assertem v `draw.py`, například poslední index + „V“, „W“, „X“, „Y“, „Z“. Nadpisy vznikají až v `POST_LAYOUT`, ne přes `EXTRA_TEXT`, který se kreslí před změnou měřítka.
6. **Hák** zůstává jako v prototypu: jeden řádek v `draw.py` za změnou měřítka a tlouštěk čar a `POST_LAYOUT` jen v `etapa4.py`. Bez `POST_LAYOUT` se nic nezmění.
7. **Po sestavení** znovu udělej světlý i tmavý náhled v4. V README v `maps/nastroje/` aktualizuj sha v4, protože se změní. v1–v3 zůstávají.

## 9. Kontrolní seznam pro reviewera

- [ ] v1, v2 a v3 vygenerované znovu mají sha256 jako v README (excalidraw i oba PNG).
- [ ] `git diff` mění jen `maps/nastroje/etapa4.py`, jeden řádek `draw.py`, v4 a její náhledy a README (řádek v4).
- [ ] Prvky mapy mají v nové v4 stejné souřadnice jako dnes, porovnáno podle id. Mapa se neposunula.
- [ ] Každý rámeček má levý horní roh podle sloupce „cíl A“ (±0,5). Každý prvek se posunul o stejný vektor jako jeho rámeček a počty z bodu 8.3 sedí.
- [ ] Mezi rámečky, mapou a nadpisy je všude ≥ 56 j., nic se nepřekrývá a nic nestojí mimo svou skupinu.
- [ ] Nadpisy „Etapa 0–1 / 2 / 3 / 4“ mají velikost 40, fontFamily 5, barvu #1e1e1e, bez barev a bez rámečku. Výkres zůstává černobílý.
- [ ] Na náhledu PNG: skupiny jdou po směru hodin (0–1 → 2 → 3 → 4), etapa 3 se čte po sloupcích, etapa 4 po řádcích a titulky ani popisky se neuseknou.
- [ ] Popisky a legendy, které k náhledu patří (měřítka, „Poznámky k patrům“, detail parapetu T1), jsou u svého náhledu.

## Otevřené otázky

- Uživatel volí A, nebo B. Doporučuji A.
- Pokud uživatel trvá na mapě přesně uprostřed, nabízí se A+: do volného pruhu vlevo od mapy se přesune skupina Etapa 0–1 (t) a ostatní zůstanou podle A. List se tím rozšíří asi na 8450 j. (1064 + 56 navíc). Polohy jsem pro tuto možnost nepočítal.
