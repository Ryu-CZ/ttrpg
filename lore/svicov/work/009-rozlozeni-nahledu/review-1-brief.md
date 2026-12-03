# Review 009-1 — rozložení vložených náhledů ve v4 (varianta A)

Zadání pro reviewera. Nečti úvahy buildera; čti jen výstupy a zadání. Výsledek napiš do `work/009-rozlozeni-nahledu/review-1.md` (nálezy od nejzávažnějších, nebo „žádné nálezy“), pak odpověz masteru jednou větou přes `herdr agent prompt master 'reviewer: review-1 hotová, N blocking, N hurts, N minor'`.

Zadání buildera: `build-brief.md`; návrh a kontrolní seznam: `navrh.md` (oddíl 8 a 9, tabulka cílů A). Zkoumaný stav: `maps/svicov-plan-v4-etapa4.excalidraw` (commit HEAD), generátor `maps/nastroje/etapa4_rozlozeni.py`, `etapa4.py`, 1 řádek v `draw.py`.

Proveď nezávisle:
1. Všech 9 bodů z `navrh.md` oddíl 9 (v1–v3 regrese: `bash work/006-etapa-4/build/regrese-a.sh`, rc 0; git diff rozsah; mapa podle id beze změny; cíle rámečků ±0,5; stejný vektor pro každý prvek rámečku a počty; mezery ≥ 56 j. a žádné překryvy; nadpisy; vizuální kontrola PNG).
2. Vlastní skript: každý prvek leží celý v jednom rámečku, nebo celý mimo všechny (obal bodů čar!); žádný prvek nezůstal „sirotek“ uvnitř staré polohy; ID unikátní, indexy rostoucí; 7022 prvků.
3. Generuj v4 znovu (`cd maps/nastroje; ETAPY=etapa4.py ~/.venvs/svicov/bin/python -B draw.py ../../work/008-teren-sever/build/teren-s.excalidraw /tmp/x.excalidraw`) a porovnej sha256 s `dd2b4d55f35b74c822cac054165eddf616fe7380ed40675baf8967831e049c80`.
4. Zvětšené výřezy (RS≥1,2) kolem nadpisů a okrajů skupin: ořezané popisky, text přes hranu rámečku, popisek oddělený od svého náhledu.
5. Výkres zůstává černobílý (modrá jen voda); README řádek v4 má správný hash.
Nic neopravuj.
