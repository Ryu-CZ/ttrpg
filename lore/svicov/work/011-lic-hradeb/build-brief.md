# 011a + 011b — builder: vnější líc hradeb ve v4

Rozhodnutí masteru: **varianta A** (příkos od paty po +2,50) **i W** (šikmé krytí 60° na policích +7); v1–v3 netknuté, do legendy plánu v4 poznámka, že v1–v3 ukazují starší kresbu s římsami.

Přečti `work/011-lic-hradeb/navrh.md` celý; drž oddíly 1, 3, 5, 6 a kritéria v oddílu 7 (pro W: § 3 „Varianta W“; patu pilíře A–A nech).
Výstupy: `work/011-lic-hradeb/build/` — upravené .py jako kopie nebo přímo v `maps/nastroje/` (pak uveď které), `po.excalidraw`, `po-nahled(-dark).png` (RS=0.6), `result.md`, ověřovací skript a log, výřezy RS=1.2 každého měněného řezu a pohledu před/po. Nekopíruj v4 do `maps/`, necommituj, README neupravuj.
Příkaz: `cd maps/nastroje; ETAPY=etapa4.py ~/.venvs/svicov/bin/python -B draw.py ../../work/008-teren-sever/build/teren-s.excalidraw <výstup>`. Základ v4 sha `e19d7e86…7bd1`.
Kritéria navíc: `regrese-a.sh` rc 0; dvakrát stejný sha; ID unikátní, indexy vzestupné; rozložení 010 (rámy, mezery, nic přes rám) drží; diff prvků proti základu jen v dotčených řezech, pohledech a legendě; popisky a kóty bez kolizí.
Po dokončení: `herdr agent prompt master 'builder: …cesta k result.md'`.
