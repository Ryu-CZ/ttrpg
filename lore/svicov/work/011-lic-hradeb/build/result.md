# 011a + 011b — v4: příkos a krytí koruny

Hotovo podle variant **A + W**. [Výkres](po.excalidraw) · náhledy RS 0,6 [světlý](po-nahled.png) / [tmavý](po-nahled-dark.png) · [výřezy před/po](vyrezy/) RS 1,2 v obou režimech. Půdorysné zdivo, terén, vnitřní líce, tloušťky paty a koruny, ochozy, cimbuří a T1 se nemění. Statika příkosu není ověřená.

## Řezy

| Řez | Δ [m] | Terén u paty [m] | H [m] | α | Mrtvý pás před → po [m] |
|---|---:|---:|---:|---:|---:|
| A–A | 0,632 | −2,436 | 4,936 | 82,70° | 0,633 → 0,000 |
| R1-6 | 0,636 | −0,996 | 3,496 | 79,70° | — |
| B–B | 0,787 | −1,324 | 3,824 | 78,37° | 0,541 → 0,000 |
| Rychta | 0,753 | −0,466 | 2,966 | 75,75° | — |
| C–C | 1,115 | −0,332 | 2,832 | 68,51° | 0,508 → 0,000 |
| D–D | 0,821 | −1,262 | 3,762 | 77,68° | — |

Δ je rozdíl šířky paty a koruny v rovině řezu; H je výška příkosu od terénu po +2,50 m. Mrtvý pás je odečtený na stejném terénu metodou 007c (oko +8,60 nad vnějším lícem koruny). R1-6 začíná až na +3,50 m; spodní profil je u něj změřený před ořezem a kóta výslovně odkazuje pod výřez. V pohledech věže a knihovny je jediná plná čára příkosu na +2,50 m.

**Krytí W:** 60° ven, výška 0,721 m u A–A, 0,693 m u R1-6 a 0,434 m u Rychty. A–A řeže pilíř: jeho pata zůstala beze změny a krytí mezi pilíři je zakreslené čárkovaně za řezem.

## Ověření

- [Ověřovací skript](overeni.py) a [log](overeni.log): dvakrát stejný SHA-256, 7 111 unikátních ID, přísně vzestupné indexy. 23 rámů 010 a mezery shodné. Po odhlédnutí od pořadových indexů se 69 dotčených prvků liší jen uvnitř určených řezů a pohledů nebo ve dvou textech legendy. Nové popisky a kóty bez kolizí.
- [Nativní kontrola](native.log): výkres otevřen v Excalidraw, zkontrolovány řezy, pohledy a legenda (výřezy `native-*`).
- Z textů s „říms“ zůstává okapová římsa knihovny +8,6 (`p-kota-t3`), severní štítová římsa D–D (`d-stit-t`) a výslovná poznámka o starší kresbě v1–v3 (`leg-teren-007`). Nezměněné čáry říms jsou i v pohledu z nádvoří (`c-rimsa`) a na štítech předhradí.
- [Regrese v1–v3](regrese.log): rc 0, shodné plány i světlé a tmavé náhledy bajt po bajtu.
- Výchozí SHA-256: `e19d7e8620f5bb9b0fcbe3ff57b6f8a7cb63889e82cce2c593637d719aab7bd1`.
- Výsledný SHA-256: `04ed686b29cb3849427c42f0620666ab595efc27a4330750ebbd494292d72f92`.

Upraveno přímo v `maps/nastroje/`: `etapa0.py`, `etapa3.py`, `etapa4.py`, `etapa4_rezy_c.py`, `etapa4_rezy_d.py`, `etapy_vez.py`, `etapy_zastavby.py`. V4 nebyla kopírována do `maps/`; README beze změny, bez commitu.
