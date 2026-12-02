# Review c-1 (reviewer, kolo 1)

Ověřeno: sha256 devíti odevzdaných plánů/náhledů podle `build/otisky-c.txt` (OK); `git diff` generátorů a výkresů čistý (jen starý nesledovaný `maps/svicov-plan-etapa3-vize.excalidraw`); `porovnej.py --vyrezy-c` na v2/v3-c proti odevzdaným: 141/187 změn, 0 mimo rozsah (bez přepínače hlásí 55/101 – očekávané, nový obsah výřezů); tabulka v `result-c.md` a `kontrola-c.log` (koruna beze změny, pata 1,898–1,904 m, Δ zemní čáry ≤ 0,002 m, římsy +2,5/+5,0, A–A a lávka +4,5); `etapy_zastavby.py:272–275` (horní římsa +4,5 u oken, parapet +4,8 → 0,30 m od horního okraje, krycí kámen jde pod kótu); mrtvý pás A–A přepočten ručně; vizuálně `c-AA/BB/xx/knihovna/vez`.

## Nálezy

1. [minor] Mrtvý pás A–A: můj hrubý přepočet (oko +8,6 m nad lícem koruny, tečna přes dolní římsu +2,5 na patě 0,63 m, rovný terén) dává ≈ 0,51 m, tabulka 0,63 m — `result-c.md` tabulka. Rozdíl se vejde do sklonu terénu a krycího kamene +0,08 m (model v `zkontroluj-c.py`); řád i pořadí A–A > B–B > x–x sedí. B–B a x–x jsem nepřepočítal, beru z tabulky. Nic se podle toho nemění.
2. [minor] Mrtvý úhel „před“ = 0,00 m ve všech řezech platí jen pro svislý líc ve stejné ose oka; v textu je to řečeno, stačí neinterpretovat jako „dnes nic není skryté“.
3. [minor] Řez pod lávkou je dál oříznutý od +3,5 (pata a spodní římsa mimo výkres) — rozhodnutí mastera `answer-c.md`, jen připomínám, že kritérium 2 (tloušťka na patě) se tam dokládá jen v A–A/B–B.

## Splněno
Kritéria 1–7: soupis, tloušťka paty 1,9 ± 0,1, koruna ± 0,02 (beze změny), římsy, soulad s plánem, římsa ≥ 0,30 m pod parapetem, zemní čára z nového terénu, mrtvé pásy v tabulce, `porovnej.py` bez změn mimo rozsah. V renderech jsem nenašel překryv ani chybějící kótu; římsy proti oknům knihovny sedí. Žádný blokující nález.
