# 011-2 — oprava po review-1 (builder)

Základ HEAD, v4 sha `04ed686b…2f92`. Nálezy `review-1.md`. Výstup `work/011-lic-hradeb/build/b/` (po.excalidraw, náhledy RS=0.6, result.md, ověření, výřezy RS=1.2 před/po světlé i tmavé). Python uprav v `maps/nastroje/`; v4 do `maps/` nekopíruj, necommituj, README neupravuj.

1. **H1 (A–A):** krytí 60° musí být vidět: kresli ho plnou čitelnou čarou nad šrafou (např. bílý trojúhelníkový podklad s obrysem a čárkou, nebo přerušená šrafa pod ním), ale tak, aby bylo zřejmé, že je za řezem (popisek zůstává a míří na něj).
2. **H2 (pohledy 2.1 F a 3.4 H):** nakresli horní hranu krytí na +7 → asi +7,73, přerušenou tam, kde zasahuje do oken sálu a pilířů (krytí do otvorů nezasahuje; ověř, zda se u oken krytí s oknem střetává, a pokud by okno krylo, napiš to do result.md jako problém návrhu, neměň okna). Krátký popisek „krytí 60° na koruně“ s odkazem.
3. **M1:** popisek `t-prikos-popis` odsuň od hrany hradby. **M2:** „příkos do +2,50“ v 2.1 dej k čáře +2,50 s odkazem. **M3:** `r-t-pata-z`: nahraď „stupňovaná pata pilíře“ za „pata pilíře se šikmými ústupky (do 0,10 m)“ nebo stručněji, bez slova „stupňovaná“.
M4 se neřeší.
Kritéria: jako `build-brief.md` (regrese rc 0, dvakrát stejný sha, ID/indexy, rozložení 010, diff jen v dotčených náhledech, bez kolizí popisků). Odpověz `herdr agent prompt master 'builder: …'`.
