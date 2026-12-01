# 5b vráceno: ochoz a podlaha nadstavby nejsou ve stejné výšce

Builder, 1. 12. 2026. Nic nenakresleno; `etapa3.py`, v3 ani PNG se neměnily.

## Rozpor

Bod 0 chce podlahu patra na úrovni ochozu **a** podlahy nadstavby (čeká +8,3) a dveře 0,9 m přímo na ochoz. V generátoru jsou to dvě různé výšky:

| Prvek | Výška (m) | Zdroj |
|---|---|---|
| Ochoz = koruna hradby | **+7,0** | `H_WALL`; řez věží `H_F1`, cimbuří do +8,0; ARCHITECTURE.md („ochozu (asi +7 m)“) |
| Dřík věžičky a spodek trámu | +8,0 | `H_SUP0` |
| Podlaha nadstavby („dveře na ochoz“) | **+8,3** | `H_SUP0 + 0.3`, popisek náčrtu 4b |

Dveře z podlahy +8,3 by ústily 1,3 m nad ochozem. Dveře nadstavby na ochoz ani stupně k nim generátor nekreslí, je tam jen popisek.

## Změřeno (půdorys v3, hash shodný s 345fc35)

- Po koruně se kolem věžičky **po rovině neprojde**: pod trámem nadstavby zbývá **1,0 m** výšky. Vedle dříku (do +8,0) má koruna volných nejméně **0,63 m** z asi 1,1 m.
- Nadstavba leží nad zdivem v ploše 2,37 m², s okapem 4,63 m². Podél SZ líce přesahuje dřík asi o 0,5 m. Příčný rozměr nadstavby je předpoklad ze 4b.
- Tato kolize ochozu s věžičkou vychází už z geometrie v2, křídlo ji nezpůsobuje.

## Možnosti

| | Podlaha křídla | Spojení | Háček |
|---|---|---|---|
| **A (doporučuji)** | +7,0 jako v 5a | dveře v zadní zdi rovně na ochoz u začátku podpory; podestu a dveře v čele zrušit | cesta z ochozu do věžičky (+8,3) zůstane otevřený bod |
| B | +8,3 | uvnitř křídla asi 7 stupňů dolů k dveřím s prahem +7,0 (délka asi 1,6 m) | mění půdorys; do věžičky se po ochozu dál nedojde |
| C | +8,3 | lávka +8,3 z čela křídla k nadstavbě | nové dveře v nadstavbě (zásah do věžičky); poloha a průchod pod lávkou neověřeny |
| D | +8,3 | zvednout SZ ochoz na +8,3 | mění ochoz i hradbu; cimbuří (+8,0) by nekrylo |

A drží bod „přímo na ochoz“ bez změny chráněných částí. Vstup do věžičky pak navrhuji řešit jako samostatný oddíl (designer): stupně +7,0 → +8,3 a podchod pod nadstavbou.

## Po rozhodnutí

Stačí v bodě 0 uvést výšku podlahy a způsob spojení; body 1–7 můžou zůstat. U A počítat s tím, že koruna horní zdi vyjde kolem +10,0 a výšku ochozu pod střechou ověří bod 5.
