Reviewer: kolo 1, nic neopravuj, nečti úvahy builderů

# 006 brief b (b1 jádro, b2 předhradí + sloučení) — revize, kolo 1
Zadání: `build-brief-b1.md`, `build-brief-b2.md`, původní `build-brief-b.md`, `navrh.md` (§3, 5, 6, 7, 11), rozhodnutí `answer-b2.md`, `../DECISIONS.md`, `../ASSUMPTIONS.md`. Výsledky `build/result-b1.md`, `build/result-b2.md` čti až po vlastním měření. Výstup sloučení: `maps/svicov-plan-v4-etapa4.excalidraw` (+ náhledy; moduly `maps/nastroje/etapa4_jadro.py` a `etapa4_predhradi.py`), běh `E4_MODULES` default = oba.

Ověř nezávisle (~/.venvs/svicov/bin/python):
1. v1–v3 beze změny (sha256 proti `build/otisky-a.txt` s dodatkem Rychta); v4 se generuje dvakrát stejně; moduly se nepřekrývají (žádný prvek ve v4 nemá dvě verze/duplicitní id) a sloučená v4 obsahuje obě poloviny.
2. K1d: věžička S1 (R 1,25 m, zeď 0,4 m, tečná k oběma dvorním lícům u K3_NW), schody z kuchyně (převýšení, počet stupňů, plocha, nezakrývají dveře do skladu/dvora), svod u věžičky.
3. K2a/K2b: nová západní zeď stájí 0,78 m, požární zeď y ≈ −12, dveře čítárny, schody čítárny 17×0,20, schody strážce **16 × 0,20 m** (rozhodnutí `answer-b2.md`, ne 19), komín strážce v východním pilíři, krb čítárny; světlá výška stáje pod ramenem ≥ 2,40 m — přepočítej vlastním skriptem.
4. Nic nového za vnějším lícem hradby, v G1/G2, na cestě (≥ 0,5 m od okraje cesty, kde se to požaduje).
5. Zub u G2 (`e4-vjezd-severni-podpora`) vyhlazen; vyrenderuj celek v4 a výřezy: věžička, vjezd, sklad, předhradí, schody; texty česky (Rychta), bez žargonu, bez překryvů.
6. Logická kontrola: dává smysl stavebně a provozně (kdo kudy chodí, kde kouří komíny, vlhkost, ohně vs. knihy).
Výstup `work/006-etapa-4/review-b-1.md`. Zpráva: herdr agent prompt master 'reviewer: review-b-1 hotová, <počet>'.
