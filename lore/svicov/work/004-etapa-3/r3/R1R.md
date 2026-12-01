# R1R · složení vlny R1, regenerace, výřezy a měření

1. 12. 2026, builder, hlavní repo nad `d54b1ef`. Návrh kresby, ne kánon. Necommitováno.

## R1R-1 · patche a regenerace

- `git apply --3way` na `etapa3.py` v pořadí R1-1a-1, 1a-2, 1a-3, 1b-1, 1b-2, 1c, 2, 3a, 3b, 6a, 6b, 6c, 9: **všech 13 čistě, bez konfliktu**. R1-4, 7 a 8 už byly v commitu. Soubor jsem vyňal z indexu, změny jsou jen v pracovní kopii.
- Terén vygenerovaný z `d54b1ef` (sha256 `9d01f285…dd45`).
- v3: 4572 → 4888 prvků, klíče `index` jedinečné a vzestupné.

## R1R-4 · otisky

| Soubor | sha256 | Kontrola |
|---|---|---|
| v3 `.excalidraw` | `e9ba1ba4e13f8960d460d48d56cd58cfc2a5a029e0ed3aa11986707b475bc5de` | `maps/` = běh 1 = běh 2 |
| v3 náhled (4481 × 4191) | `4084d3ec9e98c29dbd871c6ef91d8b173d757a7a1bdd4e59d2e245558c4f1b60` | `maps/` = běh 1 = běh 2 |
| v1 `.excalidraw` / náhled | `3ec7faa4afca611e…` / `ad1f16a5404f4649…` | README = `maps/` = nové generování |
| v2 `.excalidraw` / náhled | `74b0f911cbba813c…` / `c13351f325820110…` | README = `maps/` = nové generování |
| `etapa3.py` | `90239e6284b11d1b…` | `draw.py` beze změny |

`overeni.sh` (staré režimy) jsem nespouštěl; sdílené skripty se v R1 neměnily.

## R1R-2 · výřezy (`kontrola/r3-R1R/`, světlé, z SVG; v Excalidraw nekontrolováno)

`mapa.png`; půdorys: `pudorys`, `trasa-plan`, `celo-plan`, `mezipatro-dvere`, `pult-plan`, `studna`, `odkaz-plan`; okénka: `rez-schody` (k), `trasa-naert` (s), `pult-rez` (u), `pult-pohled` (c), `celo-pohled` a `cil-w` (w), `okno-q`, `okno-w`, `okno-t`, `okno-v`, `okno-c`, `pohled-etapa2` (v), navíc `pohled-prijimna` (y) a `rez-prijimna` (x). Skript `vyrezy.py`. `pult-pohled`/`okno-c`, `celo-pohled`/`okno-w`/`cil-w` a `okno-v`/`pohled-etapa2` ukazují vždy totéž okénko.

## R1R-3 · měření

Výpisy `vystup-mereni.txt` (skripty kroků na složeném výkresu) a `vystup-kolize.txt`.

| Požadavek | Vyšlo | Stav |
|---|---|---|
| Trasa: šířka ≥0,90 m | vstup z ochozu 0,90; rameno 1,07; výstup a dveře ve štítu 0,9 | splněno |
| Trasa: výška ≥2,00 m | dveře křídla 2,05; vstup 2,05; výstup nad podestou 2,05; štít nad podestou 2,20 | splněno (z kót otvorů, ne z prostorového modelu) |
| Trasa: pás 0,9 m ve zdivu dříku / pod trámem či podlahou | 0 / 0 m² | splněno |
| Ochoz ≥1,00 m | rovný úsek 1,08; před zatáčkou 0,93; hrdlo před otvorem 0,92 | **hrdlo přijaté masterem** (≥0,90) |
| Ochoz u výplně čela | 1,106 m | splněno |
| Mezery čela 0 m | před výplní 0,934 / 0,864 m, po ní nezakryto 0; k čelu, podpoře i knihovně 0 | splněno |
| Okno patra v řezu B–B | +8,00 až +9,50 ve středu zdi (líce +9,48) | splněno |
| Okno mezipatra v řezu B–B | +4,80 až +6,30 ve středu zdi (líce +6,28) | splněno |
| Osa okna v pohledu a v řezu | t = 4,868 m obojí | splněno |
| Pult a lávka | do profilu lávky nezasahuje; mezi lávkou a žlabem 5,1 až 7,3 cm | bez kolize, mezera malá |
| Odstup popisků, okénko `v` (≥4 j.) | popisek štítu 5,2 j. od cizího prvku | splněno |
| `c`: konec odkazu → text (≥3 j.), křížení | 3,5 j.; žádné | splněno |
| `c`: popisek → popisek (≥4 j.) | „podesta“ → „chrlič“ **1,5 j.** | **nesplněno** |

Nadpraží výstupu z věžičky **+10,50** je rozhodnutí mastera (R1-1b-1).

### Rozložení proti stavu před R1

- Nové okénko `k` a `u`; 11 rámečků se nepřekrývá, nic přes hranu, žádný text přes text.
- Texty přes čáry a křížení odkazů: **žádné nové**. Zůstávají starší: `e2-knihovna-t` a „▲“ u cesty; v `q` tři dotyky kóty koruny a `q-kota-6` × `q-kota-7`.
- Neveřejná slova (seznam z HR-3): 0 výskytů.

## Nálezy

**Nový ze složení:** popisek chrliče v pohledu `c` je jen 1,5 j. pod popiskem podesty (vznikl v R1-6c, mém kroku). Neopraveno; stačí posunout popisek chrliče níž nebo do volného sloupce.

**Otevřené z kroků (neopraveno):**
1. R1-1c: dveře do mezipatra se v půdorysu kryjí s dveřmi věžička–dvůr pod nimi (výška dolních neurčená); podesta schodiště na +3,8 a podlaha průchodu nejsou vyřešené.
2. R1-2: výplň a leží 0,90 m² mimo kreslenou střechu; křídlo dveří na ochoz míjí čelo o 0,008 m (méně než 0,01).
3. R1-6: sklon pultu 3,8° (zadání ≈4–5°); mezera pod lávkou nestačí na čištění žlabu; chrlič ústí nad dvorním oknem.
4. R1-9: štít knihovny +14,6 v plné tloušťce by se prolínal s patrem o 0,38 m; pohled `c` ho nekreslí, pohled `y` ano.
