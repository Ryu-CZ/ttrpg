# 016 · Pokyny pro buildera: most na JZ a serpentina po jižním boku

## Platná rozhodnutí (při rozporu se zastav a napiš masterovi)
- **005 a 9. 12.:** Most stojí na JZ pod věží. Starý most na JV ani cesta 015 neexistují. Platí od etapy 1.
- **9. 12. odpoledne (vzkaz uživatele):** Smí se zvednout most a přidat serpentiny. Návrh proto používá mostovku −74 a 3 obraty; potvrzení čeká u mastera. Do potvrzení dělej jen náhledovou větev, ne finální build.
- **015:** Násyp ani opěrka nesmí být vyšší než ~6 m. Jádro hradu, jeho výšky, nádvoří a vnější brána −7,00 se nemění.
- **014b:** Skála je integrovaná se zdí. Hrana skály leží 0–1,5 m před lícem.
- **Kánon:** Řeka teče asi 90 m pod nádvořím. Kánon, `maps/` ani 2D výkresy neměň.

## Vstupy
- `navrh.md`, `trasa.png`, `trasa-body.json`. Lomové body jsou orientační: osu dolaď po vrstevnicích, odchylka nejvýš 8 m.
- Hodnoty kreslené v `trasa.png` jsou ze sítě 014b, mřížka ≈ 1 m.

## Úkoly
1. Nový `cesta_016.py`, který nahradí `cesta_015.py`; 015 zůstane jako referenční režim.
   - Osu postav z `Cesta` v `cesty.py`: most, R1–R4, osa brány F → GM.
   - Obraty O1–O3: r ≥ 7 m, sklon v oblouku ≤ 6 %.
   - Ramena: sklon 14–16 %, na úsecích do 30 m smí mít až 18 %.
2. Most −74 na `trasa-body.json` → `most`: kamenná mostovka 4–5 oblouků. Hladinu ani osu řeky nech beze změny.
3. Terén (`krajina.py` / `skala.py`):
   - Lavice vytesané do skály, šířka 3,5–4 m, příčný sklon ≤ 3 %.
   - Na vnější hraně nízká zídka. Násypy jen tam, kde to je nutné, nejvýš 6 m.
   - Násypy a opěry 015 na JV vrať na terén 014b. Starý JV nástup má zůstat sráz.
4. Napojení na GM: posledních 18 m vede v ose brány (`GDIR`) se sklonem 14 %. Rampa předhradí k G1 zůstává jako v 015.
5. Kamery:
   - Doplň `trasa-jz` (most a R1 z údolí od JZ) a `serpentina-j` (celý jižní bok od J).
   - Vytvoř srovnávací list s `trasa.png`.

## Kritéria (číslovaná; strojově v `kontroly.txt`)
1. **Most v JZ kvadrantu pod věží.**
   - Střed mostovky leží v kvadrantu x < xTC a y < yTC.
   - Azimut od věže leží mezi 190° a 250°.
   - Mostovka kříží osu řeky. Vzdálenost od středu věže ≤ 90 m. Mostovka ≥ hladina + 12 m.
2. **Směr úseků.**
   - R1 a R3 mají převážně směr V: cos(směr·x̂) ≥ 0,7 na ≥ 80 % délky.
   - R2 a R4 mají převážně směr Z.
   - Posledních 18 m míří k bráně na SSV v toleranci ±10° od `GDIR`.
3. **Sklon.**
   - Ramena ≤ 16 %. Úseky ≤ 30 m smí mít ≤ 18 %.
   - Obraty ≤ 6 %. Žádný úsek nesmí mít záporný sklon.
   - Měř v lomech terénní mřížky.
4. **Obraty.**
   - Za obrat se počítá změna směru > 120° na úseku ≤ 40 m. Počet obratů musí být přesně 3, každý s r ≥ 7 m.
   - Jiný ohyb nesmí mít víc než 120° (bod F má asi 110°).
5. **Bez křížení a smyčky.**
   - Osa se sama neprotíná v půdorysu (shapely `is_simple`).
   - Kumulativní otočení < 360° mezi dvěma obraty.
   - Nesousední ramena mají odstup ≥ 10 m.
6. **Zemní práce.**
   - Násyp (niveleta − terén) ≤ 6,0 m a opěrné zdivo ≤ 6,0 m.
   - Výkop je bez limitu, ale vypiš jeho maximum a místo.
   - Svah mezi rameny ≤ 45°, nebo je to skála výslovně označená jako tesaná stěna; R3/R4 má asi 60°.
7. **Délka a převýšení.**
   - Celková délka 480–580 m. Převýšení od mostovky do GM 67,0 ± 0,1 m.
   - Práh GM −7,00, schod v napojeních ≤ 5 cm.
8. **Palba.** Každý bod osy je ≤ 120 m od koruny hradby nebo věže. Vypiš maximum.
9. **Řeka a jádro beze změny.**
   - Osa a hladina řeky se nemění: Δ = 0.
   - 205/205 sítí jádra shodných s 015; nádvoří Δ = 0.
   - V modelu nezbyl JV most ani JV cesta, ani jejich objekty a názvy.
10. **Build.** `make.sh` končí s rc 0, manifold OK, rychlá smyčka ≤ 90 s. Frozen 008/014/015 se reprodukují.

## Mutace pro `test-smycky.sh` (každá musí selhat)
- most posunutý na (150,−150);
- R1 obrácený na Z;
- sklon jednoho ramene 20 % v délce 60 m;
- přidaný 4. obrat;
- uzel R4 přesunutý tak, že osa protne R3;
- násyp 8 m u (90,−96);
- osa brány pootočená o 25°;
- mostovka −89 (pod hladinou + 0,5 m);
- zbytek objektu „Most JV“.

Výstup: `result.md` s naměřenými čísly ke kritériím 1–10. Hotovo oznam zprávou `herdr agent prompt master 'builder: 016 hotovo …'`.
