**Smí k uživateli:** jen C (1 obrat, násyp do 18 m, 133 m osy nad 6 m, výkop 12 m, ≈ 390 m, osa mimo starý násep). **Nesmí:** čísla A, B, D, doporučení A ani věta „1 obrat se nevejde“.
## Blokující
1. **A, B, D stojí na náspu zrušené cesty 014** (`grade_bed` v doprava.py zůstal v referenci „014b“). Bez zemních prací cest je násyp: A 52–54 m (s 243–427), B 50 m, D 50 m. Např. (5,−65): −19 s náspem, −65 bez něj.
2. O2 u A je i na 014b hřbet: 5 m vedle osy je terén o 23–36 m níž, 8 m vedle až o 59 m. Měření na ose a ±2 m to nevidí.
3. Oprava: referencí musí být terén bez `grade_bed` cest 014 (skála zůstane), pak hledat znovu. Brief v2 (kritéria 5, 6, 11) teď násep bere jako přírodu a porušuje „násyp ≤ 6 m“ (015) i zrušení JV cesty.
## Přeměření paprskem (síť 014b, jako navrh; osa / hrana ±2 m)
| | obraty | ostatní ohyb/40 m | násyp | výkop | převýšení k F / GM | sklon max | násyp bez náspu |
|---|---|---|---|---|---|---|---|
| A | 2 (121°, 135°) | 97° | 7,4 / 9,7 | 10,8 / 15,2 | — / 71,0 | 17,4 % | **54** |
| B | 3 | 45° | 5,9 / 18,2 | 6,3 / **43** | 64 / — | 17,7 % | **50** |
| C | 1 | 90° | 17,9 / 19,4 | 12,0 / 14,6 | 68 / — | 17,7 % | 17,9 |
| D | 2 | 90° | 10,1 / 17,6 | 12,0 / **39** | 60 / — (mostovka −70) | 17,7 % | **50** |
- A na 014b sedí s navrh.md (délka 445 m, násyp, výkop, převýšení). Hrany B a D navrh neuvádí. Dohled 66 % jsem neověřoval.
## „1 obrat se nevejde“: neprokázáno ani vyvráceno
- `hledani_trasy.py` hledá jen y ≤ 0, přitom A sahá na y = 30, a na referenci s náspem.
- Moje hledání (síť 3 m, y ±219, bez náspu, výkop ≤ 16): přísná verze (bez změny směru zatáčení na < 40 m) našla 1 obrat až při násypu mezi 12 a 18 m (trasa bez obratu, 16,5 m na ose). Volnější verze dávaly trasy s S-ohyby, po přeměření 2–6 obratů. Důkaz to není.
