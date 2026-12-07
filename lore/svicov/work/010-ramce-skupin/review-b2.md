# Review 010-b2 — značky D–D, G, M a zrcadlení pohledů 4.4, 4.7

Zkoumáno: HEAD `f67d22e`, v4 sha `46c15a7c…6b1e`, proti `HEAD~1` (`44636bb0…2771`). Výsledek: **1 blocking, 1 hurts, 2 minor**. Nic jsem neopravoval.

## Blocking

**B1 — 4.7: rozvinuté jižní čelo je zrcadlově obrácené.**
- Na jižní čelo se dívá od jihu k severu, takže západ je vlevo a východ vpravo.
- Pulty padají k západu do předhradí, horní hrana je na východní zdi (`006-etapa-4/navrh.md:119`). Vlevo má být nízký okap, vpravo vysoká hrana.
- Nakresleno je to naopak: čárkovaný pult i stupně štítu jsou vysoké vlevo (`e4-pohled-predhradi-stit-brany*`).
- Obráceně jsou i otvory. Osy oken mají být 1,65 a 5,25 m od západní, tedy levé hrany (`e4c_gs`). Teď jsou tak daleko od pravé hrany. Průjezd je zrcadlený také.
- Verze v `HEAD~1` měla toto čelo správně. Pohled na čelo zvenčí se otočením hlavního pohledu nemění, mělo se jen přemístit.
- Příčina: `etapa4_pohledy.py`, `line, _ = _e4v_mirror(…, start + gate_w + south_start)` před `gable("stit-brany", …)`. Správně je čisté posunutí `start` → `south_start` bez překlopení.
- K tomu mohlo svést znění `build-brief-c.md` bod 3 („zrcadlí se geometrie včetně rozvinutých čel“).
- Severní čelo je správně: východ vlevo (vysoká hrana), západ vpravo u hlavního pohledu.

## Hurts

**H1 — Jižní „D /4.6“ je odtržené od své značky.**
- Čára a šipka končí na y −880, písmeno je až na y −834.
- Mezi nimi stojí „sklad (etapa 3)“. Pod písmenem hned začíná „schody do knih“.
- Box písmene je 1 j. od `e3-sklad-t` a o 4 j. zasahuje do boxu `e4-sachta-t` (glyfy se v rastru nepřekrývají).
- Na pohled se „D /4.6“ čte jako součást bloku štítků skladu. Horní šipka u skladu zůstává bez písmene.

## Minor

**m1 — 4.4: „Š1 schody do knih“ je vystředěné pod dveřmi skladu**, ne pod užšími dveřmi Š1 vpravo od nich (střed popisku x 4714, dveře skladu 4713, dveře Š1 4781). Před 010c to bylo stejné, zrcadlení chybu jen přeneslo.

**m2 — Jižní značka D je natěsnaná:** hrot leží přes líce přizdívky skladu, čára a dřík jsou 2 j. od boxu „← větrání nahoře“. Čitelné to zůstává.

## Prošlo

- **Prvky:** 7110 = 7110, ID, pořadí i indexy beze změny, indexy vzestupné. Mimo 4.4 a 4.7 se změnilo 14 prvků: 5× D-j, 4× G, 4× M, `e3-vetrani-t` (−8, +18). Mapa je jinak beze změny.
- **Rámy:** žádný prvek nově mimo rám, v 4.4 a 4.7 okraj všude aspoň 10 j., rámy beze změny.
- **Zrcadlení:** u čar sedí tvary i y, texty nejsou zrcadlené. Změnily se jen dva texty („Jih vlevo“ → „Sever vlevo“). Nadpisy, měřítko a řádek úrovní zůstaly na místě.
- **4.4 proti půdorysu:** zleva T1 (odsazený průmět), vjezd, sklad, Š1, kuchyně, dílna. Terén klesá doleva, k severu. Nižší konec střechy je na severu, komín na jižním konci kuchyně, úzká pole v zalomení vpravo.
- **4.7 proti půdorysu:** zleva čítárna, požární zeď, sklad nad stájemi, strážce. Terén klesá doprava, k jihu (−6,2 → −7,8). Dveře, komíny a požární zeď jsou na správných stranách.
- **Čela:** severní je vlevo, jižní (s bránou) vpravo, popisky odpovídají. Orientace obsahu viz B1.
- **D–D:** konec jižní značky y −880 odpovídá konci řezu 4.6.
- **G, M:** hrot G je 50,6 j. od `e3-odtok-pult-hrot`. M je mimo cestu. U obou není kolize a směr se nezměnil.
- **Regenerace:** dvakrát `46c15a7c…6b1e`, shodné s `maps/`. `regrese-a.sh` rc 0. README má nový hash. Rerender PNG RS=0,6 světlý i tmavý je bajtově shodný.
- **Zrak:** 4.4, 4.7 a mapa u D, G, M ve světlém režimu; 4.4, 4.7 a mapa u D a M v tmavém. Jiné ořezy ani kolize jsem nenašel.

## Mimo rozsah (nepočítáno)

- Severní značka D končí na y −1300, řez 4.6 začíná na −1256. Značka tam stojí celá za koncem řezu, jižní celá uvnitř. 010c ji neměnilo.
