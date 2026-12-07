# 010b-2 + 010c — značky a orientace pohledů

[Výkres](po.excalidraw) · náhledy RS=0,6: [světlý](po-nahled.png), [tmavý](po-nahled-dark.png).

- **D–D:** jižní konec je na (600, −880), přesně na konci řezu 4.6. Písmeno a odkaz jsou pod štítkem skladu; ten zůstal na místě. Štítek větrání se kvůli kolizi s osou posunul o 8 j. vlevo a 18 j. dolů. Koncový tah kříží kresbu schodiště.
- **G a M:** G se posunulo o 34 j. vpravo, hroty jsou od sebe nejméně 50,58 j. M se posunulo o 12 j. vpravo; celá značka je mimo cestu, nejméně 6,69 j. od její osy. Směry šipek jsou stejné.
- **4.4 a 4.7:** při pohledu k východu je sever vlevo. V 4.4 je T1 vlevo a dílna vpravo. V 4.7 je rozvinuté severní čelo čítárny vlevo od hlavního pohledu, jižní čelo s průjezdem a okny strážce vpravo. Písmo zůstalo nezrcadlené, měřítka vlevo dole a kóty beze změny.

## 3.5 a) — M3, bez úpravy

Nejde o šikmý průmět ani o chybnou šířku v půdorysu. Je to řez **podél** osy průchodu: box `k-a-otvor` má vodorovný rozsah od `TUR_r` k `RT_TS[1]`, tedy hloubku zobrazeného úseku 0,788 m. Skutečná světlá šířka `RT_W = 0,9 / UNIT_M` leží napříč řezem; výška je v obou případech 2,05 m. Formulace „průchod 0,9 × 2,05“ je správná pro skutečný otvor, ale zavádějící, pokud se čte jako kóta nakresleného boxu.

## Ověření

- [Sestavení](sestav.sh) používá pracovní kopie [rozložení](etapa4_rozlozeni.py) a [pohledů](etapa4_pohledy.py). `maps/` a README jsou beze změny, bez commitu.
- [Diff a kontrola](overeni.py) · [log](overeni.log): **7110 → 7110** prvků, unikátní ID, přísně vzestupné indexy, všechny prvky uvnitř příslušných rámů kromě nadpisů skupin a rejstříku podle původního rozložení. Změněno pouze 14 prvků mapy, 138 prvků v 4.4 a 104 v 4.7; zbytek včetně 3.5 a ostatních náhledů identický. Rozměry reflektované geometrie sedí s přesností zaokrouhlení generátoru.
- [Regrese v1–v3](regrese.log): rc 0, devět souborů bajtově shodných. [Kontrola modulů](moduly.log): samotné jádro i sestava po T1 bez pohledů a rozložení bajtově shodné.
- [Dvě sestavení](otisky.txt): stejný SHA-256 `46c15a7ceaf9b15d61cd9d267242e6c28c03a968e597c2f6cd5ac03628376b1e`.

## Výřezy RS=1,2

| Místo | Před | Po |
|---|---|---|
| D–D jih | [před](vyrez-D-pred.png) | [po](vyrez-D-po.png) |
| G | [před](vyrez-G-pred.png) | [po](vyrez-G-po.png) |
| M | [před](vyrez-M-pred.png) | [po](vyrez-M-po.png) |
| 4.4 | [před](vyrez-44-pred.png) | [po](vyrez-44-po.png) |
| 4.7 | [před](vyrez-47-pred.png) | [po](vyrez-47-po.png) |
