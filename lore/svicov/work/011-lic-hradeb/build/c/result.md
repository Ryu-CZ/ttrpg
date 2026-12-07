# 011-3 — čitelnost krytí

[Výkres](po.excalidraw) · náhledy RS 0,6 [světlý](po-nahled.png) / [tmavý](po-nahled-dark.png) · [výřezy před/po](vyrezy/) RS 1,2.

- **3.1 A–A:** bílý trojúhelník zmizel z řezu pilířem. Kroužek u koruny odkazuje na detail krytí mezi pilíři v trojnásobném měřítku: sklon 60°, kóty 0,42 a 0,72 m, šedá výplň a černý obrys.
- **2.1 F a 3.4 H:** plocha krytí je vyplněná `#e9ecef` a končí u oken, věžičky a v H i u pilířů. H teď ukazuje horní části dvou oken od +7,0 po hrot +7,9 m v poloze a šířce podle F; poznámka vysvětluje přerušení. Geometrie oken se neměnila. Ukončení krytí a odvod vody u ostění zůstává otevřený.

**Ověření:** [regrese v1–v3](regrese.log) rc 0; dva bajtově shodné buildy, 7 139 unikátních ID, vzestupné indexy, 23 rámů 010 a mezery beze změny. [Skript](overeni.py) a [log](overeni.log) potvrzují 40 změn pouze uvnitř 2.1, 3.1 a 3.4, bez kolizí popisků a odkazu v řezu. Prohlédnuty světlé a tmavé výřezy i [nativní výstup Excalidraw](native.log).

SHA-256: `9aa4681f6a77f082c19fb01db779dec2c7d37a4fcbeaf39fb6fa832b2eb841c9`.

Upraveny `maps/nastroje/etapa0.py`, `etapa3.py` a `etapy_zastavby.py`. V4 v `maps/` ani README se neměnily; bez commitu.
