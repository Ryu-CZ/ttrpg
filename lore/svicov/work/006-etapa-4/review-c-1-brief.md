Reviewer: kolo 1, nic neopravuj, nečti úvahy builderů

# 006 brief c (c1 2. patro jádra + ochoz, c2 patra předhradí) — revize, kolo 1
Zadání: `build-brief-c1.md`, `build-brief-c2.md`, `build-brief-c.md`, `navrh.md` (§3–7, 11), `answer-b2.md`, `../DECISIONS.md`, `../ASSUMPTIONS.md`. `build/result-c1.md`, `build/result-c2.md` čti až po vlastním měření. Výstup sloučení: `maps/svicov-plan-v4-etapa4.excalidraw` (+ náhledy; moduly `maps/nastroje/etapa4_jadro_patro.py`, `etapa4_predhradi_patro.py`), default E4_MODULES = všechny čtyři.

Ověř nezávisle (~/.venvs/svicov/bin/python):
1. v1–v3 beze změny (sha256 proti `build/otisky-a.txt`); v4 se generuje dvakrát stejně; žádné duplicitní id; moduly se nepřekrývají a výřezy se nepřekrývají s ostatními.
2. K3a–c (c1): převis 0,45 m, hrázděná dvorní stěna, požární zeď K3 s dveřmi, komín, schody z kuchyně a do T1 (počty stupňů, výška 3,2 m), S1 dveře, plochy místností (přepočítej), ochoz.
3. K4 (c2): čítárna −2,8 (hrázděná jen západní stěna, převis 0,45 m, žádné dveře čítárna–sklad ani čítárna–strážce), sklad −3,6, byt strážce −3,6 (krb v komíně východního pilíře, okna, dveře na osu schodů); světlost pod převisem nad cestou ≥ 2,2 m (přepočítej).
4. Nic nového za vnějším lícem hradby, v G1/G2 (výjimky v DECISIONS), na cestě.
5. Vyrenderuj výřezy zblízka (ne jen náhled); texty česky, „knihy“, bez „(předpoklad)“ kde nemá být, bez překryvů, bez tajemství DM.
6. Logická kontrola: kudy chodí lidé, kde kouří komíny, ohně vs. knihy, nosnost převisů, požární oddělení.
Výstup `work/006-etapa-4/review-c-1.md`. Zpráva: herdr agent prompt master 'reviewer: review-c-1 hotová, <počet>'.
