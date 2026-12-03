# 008 – rozhodnutí mastera

1. **Doběh:** varianta 1. 15 m se měří ve vnějším svahu; východní doběh se stočí od G1 ven do svahu. U chráněného příjezdu G1 zůstává změna nulová (007b). Na západě platí 15 m.
2. **Pás je ve výškovém poli** (mělké rameno kopce kolem +10, `kopec.py:hill_land`). Oprava tedy patří do terénu (v hill=1 režimu), ne do ořezu vrstevnic. Starší režimy a hashe v1 se nesmí změnit; v1–v3 smí změnit jen hill=1 režim.
3. **Aktuální náhled je součást zadání.** Dosavadní náhledy (RS=0.6) pás nerozliší. Postup:
   - Nejdřív z aktuální v3/v4 vyrenderuj výřez severního a SSZ úseku hradby (RS ≥ 1.2, ořez podle souřadnic, viz `scratchpad` skripty `box.py`/`crop.py` nebo vlastní) a ulož jako `build/pred-sever.png`. Porovnej s `uzivatel-prazdno-sever.png` – musí ukazovat stejný prázdný pás, jinak je diagnóza špatná.
   - Po opravě ulož stejný výřez jako `build/po-sever.png` (světlý i tmavý) a výřez celé hradby při RS=0.6.
   - Kritérium: mezi vnějším lícem hradby a první vrstevnicí není vizuálně prázdný pás; vrstevnice navazují na zlom svahu u paty.
4. Změň po opravě změřené hodnoty (světlost vjezdu D–D ≥ 4,0 m, stáje ≥ 2,40 m, výhled T1, c2 podpřevisem ≥ 2,2 m) a uveď před/po v `result.md`.
5. Neměň mapy v `maps/`; výstup do `build/`, master sloučí.

Odevzdej `build/result.md` a pošli `herdr agent prompt master "builder: 008 hotový, viz work/008-teren-sever/build/result.md"`.
