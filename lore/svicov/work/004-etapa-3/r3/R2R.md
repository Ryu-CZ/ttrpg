# R2R · složení vlny R2, regenerace, výřezy a měření

1. 12. 2026, builder, hlavní repo nad `512c463`. Návrh kresby, ne kánon. Necommitováno.

## Patche

- `git apply --3way` v pořadí R2-1, R2-2, R2-3. R2-1 a R2-3 čistě.
- **R2-2: konflikt v `etapa3.py`.** R2-1 i R2-2 přidávají nový blok na stejné místo před `PLAN_TITLE`. Vyřešeno ponecháním obou bloků celých v pořadí R2-1, R2-2; kód v nich jsem neupravoval. Každý blok je v souboru právě jednou, součet řádků diffu odpovídá patchům (+151, −3).
- Soubor jsem vyňal z indexu, změny jsou jen v pracovní kopii.

## Regenerace a otisky

Terén z commitu `6458a83` (sha256 `9d01f285…dd45`, stejný jako v R1R).

| Soubor | sha256 | Kontrola |
|---|---|---|
| v3 `.excalidraw` | `e85d00673b6bd1cb63aaf209e3e84c7e250263f0f1edff271a14008e6b3aa431` | `maps/` = běh 1 = běh 2 |
| v3 náhled (4481 × 4824, dřív × 4191) | `dd96b1a47c21c8970b1b4f554b86fe881cd230c7224ad758b5a6c9faf185dbc4` | `maps/` = běh 1 = běh 2 |
| v1 `.excalidraw` / náhled | `3ec7faa4afca611e…` / `ad1f16a5404f4649…` | README = `maps/` = nové generování |
| v2 `.excalidraw` / náhled | `74b0f911cbba813c…` / `c13351f325820110…` | README = `maps/` = nové generování |
| `etapa3.py` | `cab138f965afd5b3…` | `draw.py` beze změny |

v3: 4888 → 5046 prvků, id jedinečná, klíče `index` jedinečné a vzestupné. Nový rámeček `g` (řez štítem).

## Měření na složeném výkresu (`vystup-mereni.txt`, `vystup-kolize.txt`)

| Co | Hodnota | Požadavek |
|---|---|---|
| Podesta +3,8: šířka / plocha / podchozí výška | 1,07 m / 2,46 m² / ≥2,09 m | výška ≥2,0 |
| Průchod k čelu: délka pásu 0,9 m / výška | 1,105 m na podlaze, mimo výplně / 2,8 m | ≥0,9 × 2,0 |
| Štít knihovny / průnik s patrem | +14,6 / 0 | — |
| Výplň u podpory mimo střechu | 0 m² | 0 |
| Popisek podesty → chrliče (pohled `c`) | 5,25 j. | ≥4 j. |
| Rámečky přes sebe, přes hranu, text × text | 0 | 0 |
| Text × čára | 2, obě už dřív | bez nových |
| Křížení odkazů a kót | 9 (dřív 4) | viz níže |

Z pěti nových křížení jsou čtyři koncové značky kót v rámečku `g` na vlastní kótovací čáře. **Jedno je skutečné:** `e3-r2-odkaz` × `e3-szk-dvm-odkaz` v půdorysu (odkazy R2-1 a dveří do mezipatra). Neopraveno.

## Výřezy (`kontrola/r3-R2R/`, světlé, z SVG; v Excalidraw nekontrolováno)

`mezipatro-dvere`, `okno-c`, `pohled-prijimna`, `celo-plan`, `celo-pohled`, `mapa`; navíc `rez-stit` (g) a `trasa-naert` (s). Skript `vyrezy.py`. V `celo-plan` je popisek podesty uříznutý okrajem výřezu, celý je v `mezipatro-dvere`.

## Otevřené

1. **Trasa dvůr → podesta +3,8 není doložená** (kolize z R2-1: rameno z přízemí se nad dveřmi do dvora nevejde). K rozhodnutí mastera.
2. Křížení odkazů v půdorysu, viz výše; odkaz R2-1 vede i přes ochoz a trasu.
3. Statika a uložení: průvlak, stěna patra na odstupku 0,38 m, lem střechy pod nadstavbou; neověřeno (`r3/R2-1.md` až `R2-3.md`).
4. Kontrola v Excalidraw (nález 4 revize 2).
