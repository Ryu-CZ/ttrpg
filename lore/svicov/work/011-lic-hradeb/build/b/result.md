# 011-2 — oprava po review-1

[Výkres](po.excalidraw) · náhledy RS 0,6 [světlý](po-nahled.png) / [tmavý](po-nahled-dark.png) · [výřezy před/po](vyrezy/) RS 1,2.

- **3.1 A–A:** plná šikmá hrana krytí na bílém trojúhelníku odděluje jeho průmět od šrafy pilíře. Odkaz „Za řezem“ míří přímo na hranu. Popisek paty uvádí šikmé ústupky do 0,10 m; profil pilíře se nemění.
- **2.1 F a 3.4 H:** doplněna horní hrana krytí do +7,73 m s odkazem. Je přerušená u otvorů a věžičky, v H také u pilířů. H nadále neukazuje obrysy oken sálu. V F je popisek příkosu u čáry +2,50 m s odkazem; v 0.1 je odsazený od hrany hradby. M4 beze změny.

**Střet s okny:** souvislé krytí by zakrylo část otvoru v pásu +7,00 až +7,73 m. Hrot okna je na +7,90 m, jen asi 0,17 m nad horní hranou krytí. Krytí proto nesmí pokračovat přes otvory; detail ukončení a odvedení vody u ostění zůstává otevřený. Okna se neměnila.

## Ověření

- [Skript](overeni.py) a [log](overeni.log): v4 vygenerována dvakrát bajtově stejně, 7 128 unikátních ID a přísně vzestupné indexy. Všech 23 rámů 010 a mezery beze změny. Bez pořadových indexů se liší jen 21 prvků uvnitř čtyř dotčených náhledů, včetně ověřených přerušení u otvorů a pilířů. Popisky zkontrolovány ve světlých i tmavých výřezech a v [Excalidraw](native.log).
- [Regrese v1–v3](regrese.log): rc 0; plány i světlé a tmavé náhledy shodné. Geometrie příkosu, kóty a výsledky [prvního buildu](../result.md) mimo uvedené změny platí dál.
- Výsledný SHA-256: `395006bb6e349d04aafd888dda39bde27e92d8c9c5924166fbba03b0033f64b3`.

Upraveno v `maps/nastroje/`: `etapa0.py`, `etapa3.py`, `etapy_vez.py`, `etapy_zastavby.py`. V4 v `maps/` ani README se neměnily; bez commitu.
