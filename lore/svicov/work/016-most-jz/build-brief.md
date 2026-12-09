# 016 v2 · Pokyny pro buildera: most na JZ a cesta varianty A

**Nestavět, dokud master nezapíše do DECISIONS volbu varianty** (navrh.md, otevřený bod 1). Při volbě B nebo C platí tento brief s čísly dané varianty.

## Platná rozhodnutí (při rozporu se zastav a napiš masterovi)
- **005 a 9. 12.:** Most stojí na JZ pod věží. JV most a cesta 015 v režimu 016 nejsou. Skála pod věží se smí přetvarovat na lavici.
- **Volba varianty:** Počet obratů a mostovka jsou podle zápisu v DECISIONS. Pro A to jsou 2 obraty a mostovka −78.
- **014b:** Skála před lícem zdí leží 0–1,5 m před lícem a kontroly skály 014b se nemění. Jádro, nádvoří a práh GM −7,00 zůstávají.
- **Kánon:** Kánon, `maps/` ani 2D výkresy neměň.

## Vstupy
- Referenční terén = síť „Skalní ostroh a údolí“ z exportu `--teren=014b` beze změn.
  - Rastr vyrob skriptem `teren_paprsek.py SCENA_014b.json REF.npz`.
  - Měř vždy proti tomuto rastru, nikdy proti hotové síti 016.
- `trasa-body.json` obsahuje uzly s poloměry, osu po 2 m a most.
  - Osa je závazná, odchylka ≤ 1,5 m.
  - Niveletu bodů ber z JSON a mezi body interpoluj lineárně.
- Měřicí skript `trasa_016.py` přepoužij nebo napiš nezávislý. Výsledná čísla musí sedět s `varianty/A_osa.txt` na ±0,3 m a ±0,3 %.

## Úkoly
1. **Režim `SVICOV_TEREN=016`.**
   - Základ terénu = rastr nebo síť 014b.
   - Vynech JV most (`Most přes řeku` u (150,−150)) a všechny objekty cest 014/015 (`Opěrky cest` a podobné).
   - Režimy 008/014/014b/015 zůstanou beze změny.
2. **Nový `cesta_016.py`.**
   - Osa: přímky a tečné oblouky podle uzlů, plus osa brány F → GM.
   - Lavice 4,0 m: příčně vodorovná, vnější hrana s obrubou.
3. **Zemní práce v pásu ±8 m od osy.**
   - Násyp: svah 1:1,5; kde by byl vyšší než 3 m, opěrná zeď.
   - Výkop: na vnější straně otevřený; na vnitřní straně svah 2:1 nebo tesaná skalní stěna podle 7.
   - Mimo pás se terén 014b nemění.
4. **Most.** Kamenný, mostovka −78, z W (−85,−78) do E (−18,−78), délka 67 m. Hladinu ani osu řeky neměň.
5. **Brána.** Úsek F → GM, 18 m na 14 %, jako zděná rampa s násypem ≤ 7 m. Napojení na práh −7,00 se schodem ≤ 5 cm.
6. **Výstup.** `result.md` s čísly ke kritériím 1–14 a s cestou k logu měření.

## Kritéria (strojově, na hotové síti 016 a na rastru REF)
1. **Most.**
   - Střed přechodu řeky je 75–90 m od TC (3,708; −4,404), v azimutu 195–230°.
   - Mostovka je ≥ 10 m nad hladinou.
   - Na obou koncích je |mostovka − terén 016| ≤ 0,5 m.
2. **Obraty.** Počet změn směru > 120° na 40 m osy = počet v DECISIONS (A: 2).
   - Žádný jiný ohyb nepřesáhne 100°; ohyb v F je ≤ 20°.
   - Poloměr osy v obratu je ≥ 6,5 m.
3. **Sklon nivelety** (klouzavě po 10 m).
   - Všude ≤ 17,5 %; v obratech ≤ 8,5 %; posledních 18 m 14,0 ± 0,3 %.
   - Úseků nad 16,5 % je dohromady ≤ 400 m.
   - Mezi dvěma úseky nad 16,5 % leží úsek ≤ 9 % dlouhý ≥ 15 m. Tím se sklon nedá řetězit.
4. **Délky.**
   - Osa 445 ± 5 m, most 67 ± 3 m.
   - Převýšení po zaoblení je 71,0 ± 0,1 m (mostovka → GM).
5. **Násyp** (niveleta − REF, na ose a na hranách ±2 m, po 2 m).
   - ≤ 6,0 m všude kromě s 0–45 (≤ 8,0 m) a F→GM (≤ 7,0 m).
6. **Výkop** (REF − niveleta, totéž měření).
   - Na ose ≤ 11,5 m, na hranách ≤ 16 m.
   - Na vnější, nižší hraně ≤ 7,5 m. Kaňon není přípustný.
7. **Tesaná stěna.**
   - Výška nad niveletou ≤ 16 m a jen na vnitřní straně v s 45–75 a s 219–300.
   - Stěna není nikde postavená na násypu: pod patou má REF ≥ niveleta.
8. **Dohled.**
   - Paprsek jde z 12 bodů ochozu věže (kruh r 7 m kolem TC, z 24) a z koruny jádra (body po 4 m, z 7) na hlavu chodce (osa, z + 1,7), po 4 m osy.
   - Překážkou je hotová síť 016 bez stavby, ze které se dívá.
   - Viditelných bodů ≥ 60 %, nejdelší krytý úsek ≤ 100 m. Vypiš % a kryté úseky.
9. **Křížení.** Osa je jednoduchá (shapely `is_simple`).
   - Nesousední ramena (rozdíl s > 60 m) jsou ≥ 9 m vodorovně od sebe.
10. **Lavice.**
    - Na hotové síti 016 je po 5 m šířka vodorovné plochy 3,5–4,2 m. Plochu tvoří body ±0,05 m od nivelety, na příčném řezu po 0,25 m.
    - Příčný sklon je ≤ 3 %.
11. **Skála a zdi 014b.**
    - Kontroly skály 014b (0–1,5 m před lícem) projdou beze změny.
    - Do 10 m od obrysu staveb je |terén 016 − REF| ≤ 0,05 m, kromě pásu F→GM.
12. **Jádro.**
    - Nezávislý skript porovná dva exporty, `--teren=014b` a `--teren=016`, a sítě se shodují vrcholy na ≤ 1 mm.
      - Porovnávají se sítě všech skupin kromě Krajina, Most přes řeku a Opěrky cest.
      - Podklad podlozi.py se nepoužije.
    - Vypiš počet porovnaných sítí; ten nesmí být 0.
13. **Řeka a JV.**
    - Osa a hladina řeky Δ = 0.
    - V exportu 016 není síť s těžištěm v x > 100 a y < −120 ze skupin Most, Cesta ani Opěrky.
14. **Build.**
    - `make.sh` končí s rc 0 a manifold je OK.
    - Rychlá smyčka trvá ≤ 90 s.
    - Frozen 008/014/014b/015 dávají stejný hash.

## Mutace pro `test-smycky.sh` (každá musí shodit uvedené kritérium)
| # | Mutace | Kritérium |
|---|---|---|
| 1 | most přesunutý na (150,−150) | 1, 13 |
| 2 | západní konec mostu na (−86,−66) s mostovkou −74 (4 m ve vzduchu) | 1 |
| 3 | přidaný třetí obrat (uzel navíc u (45,−114)) | 2 |
| 4 | osa brány pootočená o 25° | 2 |
| 5 | R2 na 20 % v délce 60 m | 3 |
| 6 | O2 na 14 % | 3 |
| 7 | R1 + R2 + R3 přeskládané na 17 % bez obratů mezi nimi | 3 |
| 8 | násyp 10 m u s = 300 | 5 |
| 9 | niveleta R1 o 8 m níž (výkop 19 m) | 6 |
| 10 | zářez 9 m na vnější hraně R2 (kaňon) | 6 |
| 11 | tesaná stěna 20 m v s 100 | 7 |
| 12 | R1 zapuštěné o 12 m do zářezu (dohled pod 60 %) | 8 |
| 13 | uzel 7 přesunutý tak, že R4 protne R3 | 9 |
| 14 | lavice zúžená na 2,5 m v R3 | 10 |
| 15 | příčný sklon 6 % v R2 | 10 |
| 16 | výkop 1 m ve 3 m od líce hradby jádra | 11 |
| 17 | vrchol sítě Hlavní věž posunutý o 5 cm | 12 |
| 18 | zbytek objektu JV mostu nebo opěrek cest 015 | 13 |

Hotovo oznam zprávou `herdr agent prompt master 'builder: 016 hotovo …'`.

## Pokrytí review-0
| Bod | Kde |
|---|---|
| 1 | REF a výpis v navrh.md |
| 2 | kritérium 2 |
| 3 | 5, 6 |
| 4 | 6 |
| 5 | 7 |
| 6 | 8 |
| 7 | 3 |
| 8 | 12 |
| 9 | 11 |
| 10 | 10 |
| 11 | mutace 8–16 |
| 12 | stop do zápisu v DECISIONS a kritérium 2 = DECISIONS |
| 13 | navrh, bod 2 |
| 14 | 4 |
| 15 | kritérium 1 |
