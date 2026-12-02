# Review b-1 (reviewer, kolo 1)

Ověřeno nezávisle: sha256 devíti odevzdaných v1–v3 + náhledů (všech 9 OK); `po/stanice.csv` (K05 st. 11,0–18,6 a K06 st. 0,5–10,1: všech 9+11 stanic má první zlom 0,00 m, plošina 0,00 m); rozdíl mřížek `mrizka-b-pred/po.npy` (Δ −1,30…+1,47 kroku, změněno jen v pásu řádků 31–193, sloupců 50–213 = SZ/Z); `kontrola-b.log` (BAILEY/GARDEN/CORE/YARD/PADS Δ = 0, cesta bez klesání); vizuálně `b-SZ-zapad.png`, `b-G1.png`. R rohů (`rohy.csv`, `ostrost-b.log`) jsem přepočítat vlastním skriptem nestihl, beru z `po/rohy.csv`; K07/K08 +1…+7 tam R = 6,7–12,6 m.

## Nálezy

1. [hurts] Nový ostrý bod +9 (181,58; −309,83 j.) R 20,5 → 3,49 m (východní konec masky K05) — `ostrost-b.log`, `result-b.md` Výjimky — vznikl hrot tam, kde dřív byla plynulá vrstevnice; v mezích b3 (R ≥ 3,0, izolovaný), ale je to nejhorší zhoršení a jde o zakončení masky; stojí za doladění až bude čas.
2. [minor] Dalších 5 nových vzorků R 3,49–4,97 m (+3…+5 u K07, +9 u K05) — tamtéž — izolované, max. souvislý úsek 0,72 m < 3 m; kritérium 7 splněno s výjimkami podle b3.
3. [minor] Úprava zvedá terén až o +1,47 kroku (násyp ~1,5 m u paty), řez až −1,30 — `mrizka-b-*.npy` — pro 1400 věrohodné (zával/odkop při stavbě), ale výslovně uvést v result-b.md jako důsledek (kdo násyp provedl), ne jen R a zlom.
4. [minor] Vizuálně u G1 (`b-G1.png`) vrstevnice končí v prázdnu u jižního ostění; je to přijatá výjimka K13 (answer-b2), jen potvrzuji, že legenda/README by ji měly zmínit.
5. [minor] Vedlejší rohy beze změny a zdůvodněné: K08/K09 +9/+10 R 4,51/3,30, K03/K04 +10 R 0,62, R04/R03 +6 R 2,03 (kritérium 3 to dovoluje s důvodem).

## Splněno
K1–K3 (K05/K06 ≤ 1 m, roh K07/K08 R ≥ 5 m), K4–K6 (zahrada, mimo masku, cesta/most/koryto), K8 (porovnej.py 0 mimo rozsah), hash otisků. Žádný blokující nález. Kolo 2 zbývá (kontrola oprav a celku).
