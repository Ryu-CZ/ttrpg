Reviewer: kolo 1, nic neopravuj, nečti úvahy buildera

# 006 brief a (etapa 4: kostra v4, měření, přízemí vjezdu a skladu) — revize, kolo 1

Zadání `build-brief-a.md`, návrh `navrh.md` (oddíly 1–11), předpoklady `../ASSUMPTIONS.md` (006-A*), rozhodnutí `../DECISIONS.md`. Výsledek `build/result-a.md` čti až po vlastním měření. Výstupy: `maps/nastroje/etapa4.py`, `maps/svicov-plan-v4-etapa4.excalidraw` (+ PNG), `build/`.

Ověř nezávisle (~/.venvs/svicov/bin/python):
1. Kritéria 1–8 briefu a; zvlášť: v1–v3 v `maps/` beze změny proti otisku při zahájení (`build/otisky-a.txt`), v4 se generuje dvakrát se stejným sha256, legenda v4 („zdivo etapy 4“, „hrázdění“) nepřekrývá nic.
2. Tabulka K1a (výšky koruny/ochozu, šířka vjezdu, plocha skladu) — přepočítej 3–4 hodnoty z v3 přímo (JSON), ne z builderova skriptu.
3. Geometrie přízemí: okraj cesty ≥ 0,5 m od obou pilířů vjezdu; plocha skladu 37,6 ± 2 m²; nic za vnějším lícem hradby ani v průchodech G1/G2.
4. Soulad s návrhem etapy 4 (navrh.md) a kánonem: vjezd zůstává otevřený, bez nechtěných změn jinde než podle K0–K1c; vstupní dům se v popiscích jmenuje **Rychta**, ne Přijímna.
5. Vizuálně vyrenderuj v4 (celek + výřez vjezd/sklad) a prohlédni; popisky bez pracovního žargonu (návrh, varianta, krok K…).
6. `git status`: změny jen povolené cesty.

Výstup `work/006-etapa-4/review-a-1.md` (nálezy nebo „no findings“). Zpráva: herdr agent prompt master 'reviewer: review-a-1 hotová, <počet>'.
