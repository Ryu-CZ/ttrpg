# 007 K1 — kde u hradby stojí zlom svahu

Měření dochovaného výkresu **v1 / etapa 0**, před zesílením hradby. Terén ani zdivo se neměnily. Doporučení jsou podklad pro designera, ne schválený návrh.

## Jak bylo měřeno

- **Půdorys:** vnější líc jádra `zdivo-lic-2-0` z v1, včetně líce věže, který hradbu uzavírá. K01–K13 jdou od severního ostění G1 kolem jádra k jižnímu ostění G1; průjezd samotný a vnitřní ostění G2 nejsou obvodová hradba. R01–R04 jsou těleso `zdivo-operna`, nikoli stáje ani zeď k hlavní bráně. R01/R02 jsou izolované zbytky líce po booleovském ořezu na styku s jádrem; žádný fiktivní profil přes mezery. Výkres je 4× zvětšený (`SCALE=4`); souřadnice `j` jsou po dělení čtyřmi, 1 j = 0,12 m, +x na východ, +y na jih.
- **Stanice:** zjednodušení obrysu o 1 j určuje makroúseky; na každém stejně husté středy dílů (rozestup ≤1 m) promítnuté kolmo zpět na skutečný líc. Délka je tětiva makroúseku, u věže délka oblouku a stanice radiálně ven. Mikrohrany a koncové čepičky se samostatně neměří.
- **Výšky:** přímo `HF = HILL.H` z `terrain.py` / `kopec.py` po `Hill.solve()`, včetně odvodnění a srázu pod věží. Parametry v1 z README: `t=0.6 gdrop=1.0 west=3 river=1 lmin=-7 kfar=0.2 kbank=0.4 south=1 hill=1`. Nula je datum modelu, ne studna ani nadmořská výška. Převod 1 krok ≈ 1 m je odhad; setiny nejsou přesnost terénu. Sklon v tabulce je **znaménkový**: záporný = od zdi dolů.
- **První zlom:** velikost sklonu v 1m okně po 0,25 m (první okno od paty, dál středové). První přechod do **P** (<0,15 m/m) nebo **S** (>0,50 m/m) vyžaduje čtyři po sobě jdoucí stanice na normále v nové třídě. Úsek strmý už od paty nemusí mít žádný další zlom. Plošina je souvislá třída P **od paty**, nikoli vzdálenější lavice. Na normále končí klasifikace před cizím zdivem; uvedené výšky a sečny jsou i za ním hodnoty samotného terénního modelu. Bez průniku je nejvzdálenější střed okna 9,5 m.
- **Rohy:** izolinie celých kroků z mřížky generátoru (0,24 m, před grafickým ořezem a vyhlazením). Na vnějším bisektoru makroohybu ≥10° měřím poloměr kružnice skrz tři body na izolině (±0,75 m od průsečíku po izolině); obě ramena měřená na ±2 m musí ležet do 15° od odpovídajících líců. Příznak společného ostrého zlomu vyžaduje zároveň R <5 m a shodný typ prahu v profilech obou líců do 4 m od rohu, s tolerancí 2 m v odsazení. Je to lokální test, ne důkaz příčiny; výsledky bez shody prahu jsou v CSV, ne v příznacích.

## Výsledky

Rozsahy jsou minima a maxima mezi stanicemi téhož úseku. `n` je počet stanic; u zlomu v závorce jen počet, kde byl detekován daný typ. M = 0,15–0,50 m/m; ? = první metrové okno není celé volné. Pomlčka = nenaměřeno v dostupném rozsahu, ne nulová vzdálenost.

| Úsek | A → B [j] | Délka [m] | n | z₀ [krok] | z₂ [krok] | z₅ [krok] | z₁₀ [krok] | s₀–₂ [m/m] | s₂–₅ [m/m] | s₅–₁₀ [m/m] | Pata P/M/S/? (n) | První zlom [m] (n) | Plošina >3 m (n; šířka [m]) | Průnik zdiva (n) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| K01 | (223.5; -226.8) → (241.6; -241.1) | 2.77 | 3 | 9.74 až 10.12 | 8.51 až 9.39 | 4.98 až 8.50 | 0.93 až 3.06 | -0.62 až -0.28 | -1.18 až -0.30 | -1.09 až -0.81 | 0/1/1/1 | — | — | 3 |
| K02 | (241.6; -241.1) → (240.1; -243.0) | 0.29 | 1 | 9.82 | 6.12 | -0.37 | -0.15 | -1.85 | -2.16 | 0.04 | 0/0/0/1 | — | — | 1 |
| K03 | (240.1; -243.0) → (242.1; -244.7) | 0.32 | 1 | 10.37 | 7.71 | 3.65 | 0.56 | -1.33 | -1.36 | -0.62 | 0/0/1/0 | — | — | 0 |
| K04 | (242.1; -244.7) → (199.4; -293.8) | 7.81 | 8 | 7.70 až 10.78 | 4.67 až 6.20 | -0.53 až 0.84 | -1.12 až -0.25 | -2.45 až -1.35 | -2.23 až -1.50 | -0.39 až 0.06 | 0/0/7/1 | P: 5.75 až 7.75 (7) | — | 1 |
| K05 | (199.4; -293.8) → (41.9; -316.9) | 19.10 | 20 | 8.69 až 10.97 | 7.12 až 10.87 | 3.90 až 10.43 | -1.36 až 5.36 | -0.78 až -0.05 | -1.07 až -0.14 | -1.27 až -1.01 | 14/4/2/0 | S: 0.75 až 5.50 (18) | 9; 3.25 až 4.00 | 0 |
| K06 | (41.9; -316.9) → (-34.1; -246.1) | 12.47 | 13 | 10.96 až 11.10 | 10.80 až 10.95 | 4.50 až 10.72 | -7.09 až 1.58 | -0.12 až -0.05 | -2.10 až -0.07 | -3.22 až -1.80 | 13/0/0/0 | S: 2.50 až 6.25 (13) | 11; 3.25 až 5.50 | 0 |
| K07 | (-34.1; -246.1) → (-102.3; -130.6) | 16.09 | 17 | 10.31 až 11.02 | 3.15 až 10.73 | -7.10 až 1.57 | -4.41 až 0.44 | -3.72 až -0.15 | -3.82 až -3.05 | -1.20 až 1.51 | 2/4/11/0 | S: 0.75 až 7.25 (17) | — | 0 |
| K08 | (-102.3; -130.6) → (-80.4; -47.3) | 10.33 | 11 | 10.78 až 11.48 | 3.24 až 9.49 | -7.10 až -0.87 | -3.00 až 0.23 | -3.85 až -0.81 | -3.82 až -3.34 | -0.43 až 1.47 | 0/6/5/0 | S: 0.75 až 7.50 (11) | — | 0 |
| K09 | (-80.4; -47.3) → (-12.1; -5.8) | 9.60 | 10 | 11.23 až 12.07 | 9.53 až 11.85 | 2.62 až 10.78 | -6.97 až 7.18 | -0.96 až -0.11 | -2.40 až -0.36 | -1.92 až -0.66 | 1/2/7/0 | S: 0.75 až 8.75 (4) | — | 0 |
| V | (-12.1; -5.8) → (86.7; 60.2) | 25.54 | 26 | 10.98 až 12.04 | 7.10 až 11.99 | 2.34 až 11.82 | -6.17 až 11.18 | -1.95 až -0.02 | -1.68 až -0.06 | -2.51 až 0.25 | 1/2/23/0 | P: 4.00 až 6.50 (6); S: 0.75 až 8.00 (12) | — | 1 |
| K10 | (86.7; 60.2) → (140.2; 47.1) | 6.62 | 7 | 8.52 až 11.42 | 6.96 až 9.14 | 5.38 až 5.95 | 3.16 až 3.20 | -1.29 až -0.78 | -1.25 až -0.38 | -0.55 až -0.44 | 0/0/7/0 | S: 4.00 až 8.50 (6) | — | 0 |
| K11 | (140.2; 47.1) → (140.3; -62.6) | 13.17 | 14 | 8.92 až 11.59 | 4.37 až 9.43 | 3.98 až 5.94 | 4.52 až 6.36 | -2.52 až -1.08 | -1.16 až 0.18 | 0.06 až 0.11 | 1/1/10/2 | P: 2.75 až 5.00 (10); S: 1.00 (2) | — | 2 |
| K12 | (140.3; -62.6) → (182.9; -194.9) | 16.67 | 17 | 11.59 až 11.62 | 8.90 až 11.57 | 5.91 až 8.91 | 6.11 až 8.05 | -1.34 až -0.02 | -1.78 až 0.00 | -0.29 až 0.06 | 16/0/1/0 | P: 2.25 (1); S: 1.00 až 3.75 (16) | 3; 3.25 až 3.50 | 2 |
| K13 | (182.9; -194.9) → (208.9; -215.2) | 3.97 | 4 | 10.25 až 10.61 | 8.85 až 9.30 | 8.53 až 8.91 | 7.85 až 8.37 | -0.88 až -0.48 | -0.13 až -0.09 | -0.21 až -0.05 | 0/0/4/0 | P: 1.50 až 2.50 (4) | — | 0 |
| R01 | (240.1; -247.0) → (239.8; -248.7) | 0.21 | 1 | 10.69 | 5.38 | -0.30 | 0.27 | -2.66 | -1.89 | 0.11 | 0/0/1/0 | P: 5.25 (1) | — | 0 |
| R02 | (241.3; -241.6) → (240.8; -243.6) | 0.25 | 1 | 10.38 | 5.36 | -0.26 | 0.30 | -2.51 | -1.87 | 0.11 | 0/0/1/0 | P: 5.25 (1) | — | 0 |
| R03 | (271.0; -100.1) → (241.4; -240.9) | 17.27 | 18 | 6.93 až 9.88 | 3.70 až 5.27 | -0.20 až 1.22 | 0.36 až 1.52 | -2.31 až -1.45 | -1.82 až -0.93 | 0.06 až 0.11 | 0/0/18/0 | P: 5.00 až 5.25 (18) | — | 0 |
| R04 | (261.5; -77.9) → (271.0; -100.1) | 2.90 | 3 | 6.51 až 6.97 | 5.37 až 6.68 | 6.42 až 6.58 | 0.55 až 0.81 | -0.80 až 0.09 | -0.08 až 0.35 | -1.18 až -1.12 | 0/1/2/0 | P: 2.75 (1); S: 2.00 (1) | — | 2 |

**Plošiny:** 23 ze 175 profilů, na K05, K06 a K12. Staničení od bodu A v tabulce.

**Ostré kopírování rohu:** K07/K08 (−102,3; −130,6 j) je jediná shoda všech geometrických a prahových filtrů: hladiny −7 až −4 v odsazení 4,05–6,01 m, R = 3,12–3,81 m. Pozor: nejbližší profily už jsou strmé v patě a v 5 m dosahují až úrovně koryta (≈ −7 kroků); pozdní přechod do S tu může být **protější břeh**, ne odsazený horní zlom. Samotné horní vrstevnice +1 až +7 přesto roh kopírují (odsazení 0,97–2,60 m, R = 1,83–2,13 m). Další ostré souběžné **vrstevnice bez potvrzené shody prahu**: K03/K04 (hladina +10, d = 0,11 m, R = 0,62 m), K08/K09 (+9 až +10, d = 1,97–2,28 m, R = 3,30–4,51 m) a R04/R03 (+6, d = 0,56 m, R = 2,03 m).

## Doporučení pro další průchod

Kóty posunu níže jsou vůči **dnešnímu vnějšímu líci**, s pracovním cílem dostat počátek strmého boku do prvního metru u zdi. Před modelováním přepočítat cíle na **nový vnější líc zesílené paty**, ne hýbat zdí. Časy jsou odhady minut práce na dílčím kroku, ne skutečné časy práce v editoru nebo stavby.

| Úsek | Navržený krok a kontrola | Odhad |
|---|---|---:|
| K05 | Na staničení 11,0–18,6 m přiblížit počátek svahu z 4,75–5,50 m k patě (posun cca 3,75–5,50 m). Podélně plynule vytratit u konců mělkého pásu, navázat obloukem na K06, ne zlomem podle nároží. | 8 min |
| K06 | Na staničení 0,5–10,1 m přiblížit počátek z 3,50–6,25 m (posun cca 2,50–6,25 m). Nechat pozvolný přechod do už strmého K07; společný severozápadní oblouk ladit na R ≥5 m. | 8 min |
| K07/K08 | Paty u společného rohu jsou už strmé; **posun horní hrany 0 m**. Zaoblit horní vrstevnice +1 až +7 na R ≥5 m, změnu vytratit před korytem. Nepřesouvat nízký práh na protějším břehu. | 8 min |
| K08/K09 | Vedlejší kontrola: u hladin +9 až +10 zkusit hladký přechod R ≥5 m bez posouvání zlomu (0 m do potvrzení v řezu); nezasahovat do srázu pod věží. | 5 min |
| K12 | Pouze staničení 9,3–11,3 m: přiblížit okraj místní plošiny z 3,50–3,75 m (posun cca 2,50–3,75 m). Zkusit plynulé zaoblení s R ≥5 m napojené do zahradní hrany. Nejdřív prověřit, zda pás nepatří k funkčnímu povrchu zahrady; pokud ano, vrátit rozhodnutí designerovi, ne zahradu seříznout automaticky. | 8 min |
| K03/K04 | Vedlejší kontrola: již strmý bok; posun 0 m. Ověřit a případně zaoblit hladinu +10 (R ≥5 m) mimo napojení opěrné zdi a průjezd G1. | 5 min |
| R04/R03 | Vedlejší kontrola: dlouhý líc R03 je strmý už od paty; posun 0 m. U hladiny +6 zkusit R ≥5 m pouze venku od zalomení zdi; nezměnit spád cesty ani hranu stájí. | 6 min |
| Kontrola po změně | Přeměřit 0/2/5/10 m, ověřit cílené zúžení plošin, R a návaznost na koryto, zahradu, cestu a G1. V plánu ověřit, že přechod netvoří nový ostrý roh. | 8 min |

Vzdálenější přechody do P (např. R03 v 5,00–5,25 m) nejsou plošiny přístupné od paty bez překonání strmého pásu; nepřesouvat je podle čísla samotného.

## Reprodukce a kontrola

Z kořene `lore/svicov/` v hlavním repozitáři; Python se Shapely (stejný venv jako `draw.py`):

```sh
~/.venvs/svicov/bin/python -B work/007-hradby-teren/mereni/mer.py --vse \
  > work/007-hradby-teren/mereni/tabulka.md
```

[Tabulka](mereni/tabulka.md), [jednotlivé stanice](mereni/stanice.csv), [test rohů](mereni/rohy.csv), [skript](mereni/mer.py). Pro jeden úsek bez zápisu použij místo `--vse` např. `--usek K07 --csv`.

1. **Čísla s jednotkami:** 18 úseků / 175 profilů, 4 výšky a 3 sečnové sklony na profil; při chybějícím přechodu je pomlčka vysvětlená. Test jednoho úseku K07 na syntetické 4m lavici prošel s rozlišením 0,25 m.
2. **Reprodukce:** výpočet a generátor v1 nad tímtéž řešením; reprodukovaný výkres má SHA-256 `90a252d8e4452c99e68cc7e7bfd7ffd74d31b02805d9451e5d7666b511db0125`, shodně s v1 i README ([log](mereni/beh.log)). Dočasné výstupy generátoru vznikly a byly odstraněny uvnitř `mereni/`.
3. **Beze změn v mapách:** žádný rozdíl v indexu ani pracovním obsahu sledovaných souborů v `maps/`. Doslovně prázdný `git status --short -- maps` nelze potvrdit: už při vstupu tam byl nesledovaný `maps/svicov-plan-etapa3-vize.excalidraw`, ponechaný beze změny. Vlastní zápisy jen pod `work/007-hradby-teren/`; souběžné změny jiné práce pod `work/` jsem neupravoval.

Omezení: podélně kratší než cca 1 m a lokální zlomy mezi celočíselnými vrstevnicemi může test minout. Špičky sklonu u řeky nebo u překřížených zdí nevyvozují stabilitu či dostupnost ve skutečném terénu. Do Excalidraw nebylo nic importováno k vizuálnímu schválení; kontroly jsou numerické nad nativní geometrií a reprodukovaným souborem.

**Zpráva:** Prioritou jsou plošiny K05/K06 na severozápadě a krátký úsek K12 u zahrady. Západní roh K07/K08 zaoblit nad korytem, nikoli do něj posouvat patu svahu.
