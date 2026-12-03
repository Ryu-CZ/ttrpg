Reviewer: kolo 1, nic neopravuj, nečti úvahy builderů

# 006 brief d (d1a řez C–C, d1b řez D–D, d2 věž T1) — revize, kolo 1
Zadání: `build-brief-d.md`, `build-brief-d1a.md`, `build-brief-d1b.md`, `build-brief-d2.md`, `navrh.md` (§3–7, 11), `../DECISIONS.md` (konec: rozhodnutí o ochozu 0,56 m u kuchyně, světlosti vjezdu ≥ 4,0 m, výhledu T1), `build/answer-d2*.md`, `build/answer-d1b.md`. `build/result-d1a/d1b/d2.md` čti až po vlastním měření. Moduly: `maps/nastroje/etapa4_rezy_c.py`, `etapa4_rezy_d.py`, `etapa4_t1.py` + úprava dvou dveří v `etapa4_jadro_patro.py`. Výstup: `maps/svicov-plan-v4-etapa4.excalidraw`.
Ověř nezávisle (~/.venvs/svicov/bin/python):
1. v1–v3 beze změny (`build/otisky-a.txt`, `regrese-a.sh`); v4 dvakrát stejně; duplicitní id; výřezy se nepřekrývají mezi sebou ani s c1/c2.
2. K5: kóty řezu C–C proti půdorysům c1 (+3,80, +7,00, převis 0,45), střecha 30°, okap/přesah nesahá nad ochoz ani za vnější líc hradby, horní hrana pultu ≈ +10,98 (proč ne +11,1), ochoz 0,56 m označen.
3. K6: řez D–D (světlost pod trámy ≥ 4,0 m, průvlak mimo pás cesty, štít s římsou, voda nejde na ochoz, stáje 2,724 m).
4. K7: strážnice T1 – dveře 0,8×2,0 m v čelních stěnách přes trasu ochozu (nic za vnějším lícem), schody 3,2 m, otvory v každé stěně, výhled (přepočítej aspoň JV a JZ), střecha +13, chrliče mimo trasu ochozu, dveře c1 upravené jen v povolených řádcích.
5. Vyrenderuj zblízka všechny tři výřezy; texty česky, bez tajemství DM, bez překryvů; kóty souhlasí s půdorysy.
6. Logika: voda ze střech, ochoz průchozí, požární oddělení, výhled strážnice.
Výstup `work/006-etapa-4/review-d-1.md`. Zpráva: herdr agent prompt master 'reviewer: review-d-1 hotová, <počet>'.
