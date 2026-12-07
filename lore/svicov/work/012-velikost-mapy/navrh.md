# 012 — velikost mapy proti náhledům (návrh designera)

Návrh, ne kánon. Výchozí stav: v4 po 011 (sha `a01b7aac…9428`). Souřadnice jsou konečné jednotky v4 (SC = 4, `scale` = 1). Měřeno skriptem nad `maps/svicov-plan-v4-etapa4.excalidraw` a nad náhledem PNG.

## 0. Doporučení v kostce

**Ano, zvětšit Půdorys 2× (varianta B).** Čtyři hlavní změny:

1. Půdorys včetně textů 2× (33,3 → 66,7 j./m). Odpovídá to ISO dvojici 1 : 200 / 1 : 100.
2. Terén se ořízne na okno kolem hradu, mostu a cesty do Voskovic.
3. Legenda a rejstřík zůstanou 1× a budou pod mapou.
4. Etapa 4 se přeskládá do pravého sloupce pod etapu 3.

Výsledek:
- List bude 9596 × 10920 j. místo 8056 × 11333 j., plocha +15 %.
- Na obrazovce 16 : 9 je celý list o 4 % větší, protože je méně vysoký.
- Hrad zabere 10,6 % listu místo 3 % a je 3,4× větší než největší náhled (dnes je menší).

Cena:
- Půdorys má jiné měřítko než dílčí půdorysy 0.1, 2.1, 4.1, 4.3, 4.5. To je odchylka od HABS 5.2.5.
- Etapa 4 už není pod mapou: prstenec 0–1 → 2 → 3 → 4 obepíná mapu jen shora a zprava. Variantu A „mapa uvnitř prstence“ potvrdil uživatel, proto to označuji k rozhodnutí v § 8.

## 1. Dnešní poměry (měřeno)

### 1.1 Plochy

| Položka | Rozměr (j.) | Podíl na plátně |
|---|---|---|
| Plátno (s nadpisy) | 8056 × 11 333 = 91,3 M j.² | 100 % |
| Skupina Půdorys (rám) | 2792 × 5516 | 16,9 % |
| z toho kresba mapy s terénem (vrstevnice) | 2632 × 3832 | 11,0 % |
| z toho hrad (zdivo) | 1638 × 1693 (≈ 49 × 51 m) | **3,0 %** |
| legenda pod mapou | 1359 × 1376 | 2,0 % |
| Etapa 3 (rám) | 4908 × 6504 | 35,0 % |
| Etapa 4 (rám) | 6609 × 3073 | 22,2 % |
| Etapa 0–1 / Etapa 2 | 1224 × 2448 / 1668 × 1240 | 3,3 % / 2,3 % |
| největší náhled (4.3 T1) | 2240 × 1440 = 3,2 M j.² | 3,5 % (víc než hrad) |

Hrad je dnes menší než největší náhled. Je zhruba stejně široký jako jeden sloupec etapy 3 (1508).

### 1.2 Měřítka (délka měřítka v j., odvozeno j./m)

| j./m | Výkresy |
|---|---|
| **33,3** | **Půdorys** (0–10 m = 333,3), 0.1, 2.1, 3.1, 4.1–4.7 |
| 46,7 | 3.8, 3.9 |
| 50 | 3.3, 3.7 |
| 66,7 | 3.2, 3.4, 3.6 |
| 87 / 100 / 104 / 150 | 3.5 b / 3.5 a / 3.5 d / 3.5 c |
| 133 | 4.3 detail parapetu (0,50 m = 66,7) |

Půdorys tedy má **stejné** měřítko jako většina řezů a pohledů a menší než detaily. List má celkem 9 měřítek. HABS 5.2.8 radí „avoid … too many different scales“. To je starší nález mimo úkol 012 (§ 8, otázka 3).

### 1.3 Písmo a čáry

| | Půdorys | Náhledy |
|---|---|---|
| Nejčastější velikosti písma | 28 (24×), 24 (18×), 14,4 (15×), 14 (12×), 20 (9×); „věž“ 80, „brána“ 41 | 12,8 (286×), 16 (52×), 16,8 (48×), 14 (40×); titulky 24 |
| Legenda | 28 (řádky), 36 (titul), 20 (měřítko) | — |
| Tloušťky čar | 1,5 (1075×), 3,0 (104×), 1,0 (115×) | 1,5 (3271×), 1,0 (394×), 3,0 (172×) |
| Rozteč šraf | 8,4 | (stejný generátor) |

Co je čitelné. Za hranici čitelnosti beru ≈ 9 px výšky písma.

| Pohled | px/j. | mapa 28 | mapa 14 | náhled 12,8 | hrad na výšku |
|---|---|---|---|---|---|
| celý list na 1920 × 1080 (dnes) | 0,095 | 2,7 px | 1,3 px | 1,2 px | 161 px |
| list na šířku obrazovky (dnes) | 0,238 | 6,7 px | 3,3 px | 3,0 px | 403 px |
| tisk A0 na výšku (dnes) | 0,104 mm/j. | 2,9 mm | 1,5 mm | 1,3 mm | — |

Zblízka jsou mapa i náhledy čitelné stejně: obojí je ve stejném měřítku a podobně velkým písmem. Při pohledu na celek není čitelné nic. Mapu ale nejde ani rozpoznat jako hlavní výkres: je menší než náhledy a její značky řezů (24 / 14,4) se ztrácí.

## 2. Prameny

| # | Zdroj | Stav | Co říká |
|---|---|---|---|
| P1 | ISO 5455:1979 *Technical drawings — Scales*, ukázka iTeh (S1 z 010), text vytažen `pdftotext` | ověřeno | 5.1: doporučená zmenšení 1:2, 1:5, 1:10, 1:20, 1:50, **1:100, 1:200**, 1:500… 5.2: „The scale to be chosen for a drawing will depend upon the complexity of the object … In all cases, the selected scale shall be large enough to permit easy and clear interpretation of the information depicted.“ 5.3: detaily jsou „adjacent to the main representation … drawn to a larger scale“. |
| P2 | NPS, *HABS Guidelines: Recording … with HABS Measured Drawings* (S3 z 010), text vytažen `pdftotext` | ověřeno | 5.2.1: měřítko „large enough to provide useful information“. 5.2.2: situace v menším (inženýrském) měřítku. 5.2.4: velkou stavbu nejprve celou v malém měřítku na jednom listu, pak po částech ve větším. **5.2.5: „Plans and elevations are always drawn/plotted at the same scale.“** Řezy obvykle stejně, smí být „one scale larger“, ale všechny řezy v jednom. 5.2.8: málo měřítek. 4.3.2: tloušťky čar se „may need to be adjusted“ podle měřítka. 5.4.2–5.4.3: nenechávat velké prázdné plochy, nepřeplňovat. 5.7.1–5.7.2: každý výkres má titulek a měřítko, jedna dvojice měřítek pro každé měřítko na listu. |
| P3 | NPÚ 2004 (S4 / Z2 z 009–010), s. 16–17 | ověřeno v 010 | Zaměření 1 : 50 a detaily ve větších měřítcích. Zmenšení 1 : 200 slouží jako podklad. Hlavní výkres má menší nebo stejné měřítko než detaily. |
| P4 | Vyhláška 499/2006 Sb., příl. 1 C.1–C.3 (zakonyprolidi.cz, znění do 31. 12. 2023, zrušena 283/2021 Sb.) | ověřeno, ale neplatné znění | Situační výkresy 1 : 200 až 1 : 50 000, v památkové zóně 1 : 200. Půdorysy, řezy a pohledy (D.1–D.3) měřítko nemají. Pro náš poměr to dokládá jen to, že situace bývá v menším měřítku než půdorysy. |
| P5 | Vyhláška 499/2006 příl. 12–13 (půdorysy 1 : 100, 1 : 50) | sekundární (souhrn nástroje, text nečten) | Nepoužívám. |
| P6 | Skutečné publikované listy hradů s klíčovým plánem a řezy (Historic England, HES, Durdík / Plaček) | nenalezeno | HE 403 (viz 010); Kirkdale 2016 má každý výkres na vlastní straně (010 Z3). Nic z toho nevyvozuji. |

**Co z pramenů plyne pro nás:**
- Ve skutečné dokumentaci se hlavní výkres nezvětšuje. Zvětšují se detaily (P1 5.3, P2 5.2.5–5.2.8, P3).
- Hlavní výkres je velký, protože má **vlastní list**. Má velké měřítko proto, že je složitý (P1 5.2).
- My máme jeden list pro všechno. Mapa je nejhustší výkres: 1619 prvků v ploše 1638 × 1693 j. hradu, popisky a značky v ní se tlačí. Náhledy ve stejném měřítku jsou řídké.
- P1 5.2 a P2 5.2.1 („large enough …“) proto mluví pro větší měřítko mapy.
- P2 5.2.5 mluví proti, protože půdorysy a pohledy mají mít stejné měřítko.
- Kompromis: **celočíselný poměr 2 : 1, oba členy z doporučené řady ISO (1 : 100 / 1 : 200)**, a měřítko u každého výkresu (P2 5.7.1).

## 3. Varianty

| | A: ponechat 1× | **B: 2× s ořezem terénu (doporučeno)** | B′: 2× bez ořezu | C: 1,5× |
|---|---|---|---|---|
| Měřítko mapy | 33,3 j./m (≙ 1:200) | 66,7 (≙ 1:100) | 66,7 | 50 (≙ 1:133, mimo řadu ISO) |
| Hrad | 1638 × 1693 | 3276 × 3386 | 3276 × 3386 | 2457 × 2540 |
| Plátno | 8056 × 11 333 | **9596 × 10 920** | 10 460 × 11 888 | ≈ 9144 × 11 700 |
| Celý list na 1920 × 1080 | 0,095 px/j. | **0,099** (+4 %) | 0,091 (−5 %) | ≈ 0,092 |
| Hrad na výšku při celém listu | 161 px | **335 px** | 308 px | ≈ 234 px |
| Mapa 28→56 při šířce listu na obrazovku | 6,7 px | **11,2 px** | 10,3 px | — |
| Náhledy 12,8 tamtéž | 3,0 px | 2,6 px | 2,4 px | — |
| Tisk A0 na výšku | 0,104 mm/j. | 0,088 (−16 %) | 0,080 | ≈ 0,092 |
| Souhlas s HABS 5.2.5 | ano | ne (2 : 1) | ne | ne |
| Práce | žádná | hák: transformace, ořez 25 čar, přesun skupin | hák bez ořezu, velká prázdná plocha | jako B, nevyhovuje briefu (celočíselný poměr) |

- **A** obhájím normou, ale nesplní přání uživatele: mapa zůstane menší než náhledy. Jediné, co by šlo zlepšit, jsou větší značky řezů v mapě.
- **B′**: 2× bez ořezu přidá 2 600 j. výšky prázdných vrstevnic jižně od řeky. To je proti HABS 5.4.2.
- **C** zamítám, protože poměr není celočíselný.
- **B** zvětší celý list jen o 15 % plochy. Na obrazovce se celek zvětší, protože list je méně vysoký. Náhledy ztratí 16 % jen v tisku na A0.

Rozložení pro B:

```
L1 (doporučeno)                    L2 (etapa 4 dole, prstenec zachován)
┌────┐┌──────┐        ┌────────┐  ┌────┐┌──────┐       ┌────────┐
│0–1 ││  2   │        │        │  │0–1 ││  2   │       │   3    │
│    │└──────┘        │   3    │  │    │└──────┘       │        │
└────┘                │        │  └────┘               │        │
┌──────────────────┐  │        │  ┌──────────────────┐ │        │
│                  │  └────────┘  │                  │ └────────┘
│   Půdorys 2×     │  ┌────────┐  │   Půdorys 2×     │   (prázdno
│                  │  │   4    │  │                  │   4908×4080)
│                  │  │ 3 řady │  │                  │
├──────────┬───────┤  │        │  ├──────────┬───────┤
│ legenda  │rejstř.│  └────────┘  │ legenda  │rejstř.│
└──────────┴───────┘              └──────────┴───────┘
                                  ┌────────────────────────────┐
                                  │            4               │
                                  └────────────────────────────┘
9596 × 10 920                     9596 × ≈ 13 840 (celý list 0,078 px/j., −18 %)
```

Doporučuji L1. Pořadí čtení zůstává 0–1 → 2 → 3 → 4 po směru hodin, jen se prstenec stáčí podél pravého okraje dolů. L2 nechá pod etapou 3 prázdný pás 4908 × 4080 (proti HABS 5.4.2) a celý list zmenší o 18 %.

## 4. Návrh B / L1 v číslech

### 4.1 Okno a transformace mapy

- Okno ořezu ve **stávajících** souřadnicích v4: `W = (−880, −1720) – (1320, 1460)`, 2200 × 3180 j.
  - Obsahuje celý hrad (−433…1205 × −1297…396), značky řezů (−476…942 × −1334…−50), severku (−796…−724 × −1688…−1460), nápis „dravá řeka“, most, cestu a šipku „Voskovice“ (−856…−662 × 863…1003) a šipku toku (1006…1109 × 1378…1432).
  - Měřeno: uvnitř 1464 prvků, okno protíná 25 čar (24 `vrst-*` a `e-reka-1`), 2 čáry `vrst-*` leží celé venku. Žádný text ani jiný než čárový prvek okno nekříží.
- Transformace pro všechny prvky mapy: `X' = 2·X + 848`, `Y' = 2·Y + 1608`.
  - Bod (−880, −1720) se zobrazí na (−912, −1832), tedy na vnitřní roh rámu Půdorys (pad 80), jako dnes.
  - Okno W' po transformaci: (−912, −1832) – (3488, 4528), 4400 × 6360.
- `width`, `height` a `points` ×2.

### 4.2 Písmo, čáry, značky

| Co | Pravidlo | Důvod |
|---|---|---|
| Text v mapě | `fontSize` ×2 (14 → 28, 28 → 56, značky 24 → 48, čísla 14,4 → 28,8), `width`/`height` přepočítat přes `text_el`. Výjimka: „věž“ (`MzTsiKBz0AsC11sm4P0VU`) 80 → **128**, střed zachovat. | Mapa jako celek (brief). Strop 128 = 2× nadpis skupiny 64, aby jeden popisek nepřebil nadpisy. |
| Tloušťky čar | **beze změny** (1,5 / 3,0 / 4,0 …) | Stejný význam čáry má na celém listu stejnou tloušťku. Terén pak vyjde při 2× světlejší a hrad vynikne. HABS 4.3.2 úpravu dovoluje, ale nevyžaduje. Jestli líc zdiva 3,0 bude v PNG působit slabě, rozhodne revize; povolená oprava je jen `-lic-` 3,0 → 4,0. |
| Šrafy | geometrie ×2 → rozteč 16,8 | Legenda zůstane 8,4 jako náhledy. Druh šrafy (směr, křížení) zůstává rozlišitelný. |
| Severka | s mapou ×2 | Je uvnitř W. |
| Značky řezů a pohledů (`_E4_MARKS`, `_E4_AB_NUMBERS`, `e3-rez-*`) | s mapou ×2, včetně čar a hrotů | Polohy jsou v mapě. |

### 4.3 Legenda, měřítko, rejstřík, nadpis

- **Legenda** (`leg*` kromě měřítka, včetně `leg-teren-007`) zůstane 1×, posun o (−112, +2492): z (−800, 2148) na (−912, 4640). Spodní okraj 3524 + 2492 = 6016.
- **Titul legendy** `leg-titul`: „Svícov – půdorys v4: etapa 4 (1 jednotka náčrtu = 0,12 m)“ → „Svícov – půdorys v4: etapa 4 (měřítko 2× větší než u řezů a pohledů)“. Velikost 36 zůstává. Když text přeteče šířku legendy 1359, rozdělit ho na 2 řádky za „4“.
- **Měřítko mapy** `m-meritko*` (čára, 10 dílků, texty 0 / 5 / 10 m): zůstane na místě v legendě (posun jako legenda). Délka ×2, tedy x bodů a dílků se násobí 2 od levého konce. Čára má 666,7 j. na 10 m. Texty velikost 20 ponechat, každý vystředit nad svým dílkem. Pravý konec −912 + 666,7 + 6 < 447 (pravý okraj legendy) ✓.
- **Rejstřík** `e4-rejstrik-*` 1×, posun z (384, −3100) na **(560, 4640)**, 112 vpravo od legendy (pravý okraj legendy 447). Rozsah 560…1070 × 4640…5150.
- **Nadpis skupiny** Půdorys: text „Půdorys (2× větší měřítko)“, velikost 64.

### 4.4 Rámy skupin a cílové polohy (levé horní rohy, konečné j.)

Mezery jako v 010: skupiny ≥ 128, podskupiny (řady etapy 4) 112, náhledy v řadě 56, pad rámu 80.

| Skupina | Rám (l, t) – (r, b) | Změna |
|---|---|---|
| Etapa 0–1 | (−992, −4488) – (232, −2040) | beze změny |
| Etapa 2 | (360, −4488) – (2028, −3248) | beze změny (rejstřík z ní odchází) |
| Půdorys | (−992, −1912) – (3568, 6096) | mapa (−912, −1832)–(3488, 4528) + 112 + legenda/rejstřík (4640…6016) |
| Etapa 3 | (3696, −4488) – (8604, 2016) | celá skupina **dx = +1540**, dy = 0 (všechny tx v `_E4_LAYOUT["3"]` +1540) |
| Etapa 4 | (3696, 2144) – (8464, 6392) | přeskládat na 3 řady, viz níže |

Etapa 4, cílové levé horní rohy rámů náhledů:

| Řada | Náhled | ID rámu | Rozměr | Cíl (x, y) |
|---|---|---|---|---|
| A | 4.1 | `e4-p2-ramec` | 936 × 1324 | (3776, 2224) |
| A | 4.2 | `e4-c5-ramec` | 1320 × 920 | (4768, 2224) |
| A | 4.3 | `e4-t1-frame` | 2240 × 1440 | (6144, 2224) → pravý okraj 8384 |
| B | 4.4 | `e4-pohled-dvur-ramec` | 1785 × 840 | (3776, 3776) |
| B | 4.5 | `e4c-ramec` | 1736 × 1063 | (5617, 3776) |
| C | 4.6 | `d-ramec` | 1283 × 1361 | (3776, 4951) |
| C | 4.7 | `e4-pohled-predhradi-ramec` | 1420 × 804 | (5115, 4951) → spodní okraj 6312 |

Řady: A končí 2224 + 1440 = 3664, B začíná 3664 + 112 = 3776, B končí 4839, C začíná 4951. Čte se zleva doprava a shora dolů, 4.1 → 4.7.

**Plátno:** x −992…8604, y −4528 (nadpis) … 6392, tedy **9596 × 10 920**.
- Spodní okraje sloupců: Půdorys 6096, etapa 4 6392 (rozdíl 296).
- Volné místo zůstává jen vpravo od etapy 2 nad mapou: 2028…3696 × −4488…−2040.

## 5. Pravidla pro buildera

Platí jako v 009/010: měníš jen `maps/nastroje/etapa4_rozlozeni.py`. `draw.py`, `etapa0–3.py` ani ostatní moduly etapy 4 neměň. v1–v3 musí mít stejné hashe (regrese).

Pořadí kroků v `POST_LAYOUT`:

1. Stávající krok 1 (přesun náhledů podle `_E4_LAYOUT`, `map_boxes`), slučování, titulky, texty, `_E4_TEXT_X/Y` beze změny. `_E4_LAYOUT` zatím **nechat na dnešních hodnotách**: přesun dělá až krok 3, aby se nerozbily absolutní polohy v `_E4_TEXT_X/Y`, `_E4_SCALES` a `e4c-a-cast`.
2. `_e4_annotations` volat **před** výpočtem rámů skupin (dnes se volá po nich).
3. Nový krok **012**: každý prvek kromě rámů a nadpisů skupin zařaď **jednou**, podle středu svého obalu, do jedné z tříd:
   - **náhled**: střed uvnitř rámu některého náhledu po kroku 1 (± 8). Posun o rozdíl cíl − dnešní levý horní roh rámu (etapa 3: +1540 / 0; etapa 4 podle tabulky 4.4).
   - **legenda**: ID začíná `leg`. Posun (−112, +2492).
   - **měřítko mapy**: ID začíná `m-meritko`. Posun jako legenda a natažení podle 4.3.
   - **rejstřík**: ID začíná `e4-rejstrik`. Posun (176, 7740).
   - **mapa**: vše ostatní uvnitř dnešního rámu Půdorys (−992, −1912)–(1800, 3604). Transformace 4.1 a písmo 4.2.
   - Nezařazený prvek je chyba: `assert`.
4. Ořez mapy na W'. Prvek celý venku smaž. Čáru, která W' protíná, rozděl na úseky uvnitř: segmenty ořízni na hraně okna a přidej průsečíky.
   - První úsek ponechá původní `id` a `index`.
   - Další úseky dostanou `id` `<id>-o2`, `-o3`… a `index` `<index>V1`, `V2`… (nikdy nekončí „0“). Vlož je hned za originál.
   - Jiný prvek než čára, který W' protíná, je chyba: `assert`. Dnes 0 takových prvků.
5. Rámy a nadpisy skupin spočítat z nových poloh. Skupina m dostane obaly mapy (ořezané), legendy, měřítka a rejstříku. Etapa 3 a 4 dostanou rámy náhledů. Nadpis m: text podle 4.3.
6. `assert` v `draw.py` (vzestupné indexy, unikátní ID) musí projít.

Nic jiného neměň: texty náhledů, velikosti v náhledech, tloušťky čar.

## 6. Dopad na značky řezů a rejstřík

- Stopy řezů C–C, D–D a A–A, B–B, šipky F–M a čísla „/3.1“… se zvětší s mapou. Písmena budou 48, čísla 28,8, tloušťky čar 4 / 1,5 / 1 se nemění.
  - Ručně ladené odsazení textů (`_E4_MARK_TEXT_OFFSETS`) se zdvojnásobí samo, protože transformace bere polohy textů.
  - Dotyky s kresbou zůstanou stejné jako dnes, protože se škáluje všechno.
  - Výjimka: „věž“ (strop 128) a měřítko. Výřez věže zkontrolovat.
- Odkazy z mapy na náhledy (čísla náhledů) zůstávají platné. Čísla 0.1–4.7 se nemění, mění se jen poloha etap 3 a 4.
- Rejstřík: obsah beze změny, jen se přesune k legendě.
- Odkazy uvnitř náhledů („viz řez 3.2“, „viz 4.2“) se nemění.

## 7. Kontrolní seznam (kritéria přijetí)

1. [ ] v1–v3: hashe beze změny (regrese).
2. [ ] Mapa: hrad −18…3258 × −986…2400 (± 2). Měřítko mapy 0–10 m = 666,7 j. Severka uvnitř okna.
3. [ ] Okno W' (−912, −1832)–(3488, 4528): žádný prvek mapy nepřesahuje. 25 čar rozdělených, 2 smazané. Výpis ID v result.md.
4. [ ] Texty mapy mají 2× původní velikost, „věž“ 128. Tloušťky čar všech prvků mají stejné hodnoty jako před úkolem.
5. [ ] Rámy skupin podle tabulky 4.4 (± 2). Mezery mezi rámy ≥ 128. Mezi řadami etapy 4 112, v řadě 56. Nic se nepřekrývá.
6. [ ] Plátno 9596 × 10 920 (± 4).
7. [ ] Legenda a rejstřík 1×, pod mapou, legenda vlevo, rejstřík 112 vpravo. Nový titul legendy a nadpis „Půdorys (2× větší měřítko)“.
8. [ ] Každý prvek náhledů 3 a 4 se posunul přesně o posun svého rámu (kontrola: relativní polohy uvnitř náhledu beze změny). Měřítka `k-a/b/c`, `e4c-a-cast`, `e4c-b-*` jsou ve svých náhledech.
9. [ ] Počet prvků = dnes − 2 (smazané vrstevnice) + nové úseky. Indexy vzestupné, žádný nekončí „0“.
10. [ ] Náhled PNG (RS = 0.6, světlý i tmavý) a výřezy RS = 1.2: věž, značky C, D, M, legenda s měřítkem, rejstřík, okraje ořezu (vrstevnice končí čistě na hraně), řada C etapy 4.
11. [ ] Kontrola v Excalidraw: list se otevře, rámy a ořez sedí.
12. [ ] result.md: naměřené obaly skupin, plátno, px/j. při celém listu na 1920 × 1080 (cíl ≈ 0,099), změněná ID.

## 8. K rozhodnutí mastera

1. **B (2×) nebo A (ponechat).** Doporučuji B. A by šlo obhájit normou (HABS 5.2.5), ale nesplní cíl uživatele.
2. **L1 nebo L2.** L1 posouvá etapu 4 vpravo pod etapu 3. Uživatel potvrdil variantu A s mapou uvnitř prstence, kde byla etapa 4 pod mapou. Doporučuji L1 a dát ho uživateli na vědomí jako změnu tvaru prstence. Pořadí 0–1 → 2 → 3 → 4 se nemění. Jestli uživatel trvá na etapě 4 dole, pak L2 (celý list −18 %, prázdný pás pod etapou 3).
3. **Mimo 012** (návrh na později): dílčí půdorysy 4.1 a 4.5 ve 2× by šly porovnávat s mapou bez přepočtu. List má 9 měřítek (HABS 5.2.8). Sjednotit 3.8 a 3.9 (46,7) na 50 a 3.5 b (87) na 100 by ubralo dvě.
