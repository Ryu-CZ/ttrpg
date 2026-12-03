# Review 010b-1 — titulky, odkazy, stopy řezů, šipky pohledů, rejstřík (v4)

Výstup: `work/010-ramce-skupin/review-b1.md` (blocking/hurts/minor), pak `herdr agent prompt master 'reviewer: review-b1 hotová, N blocking, N hurts, N minor'`. Nic neopravuj; nečti úvahy buildera.
Zadání: `build-brief-b.md` (B1–B6 včetně kontrolního seznamu na konci). Stav: `maps/svicov-plan-v4-etapa4.excalidraw` sha `44636bb0…2771`, HEAD, hook `maps/nastroje/etapa4_rozlozeni.py`.
1. Kontrolní seznam z `build-brief-b.md` celý, nezávislým skriptem (počty 7110, ID, indexy, mapa 1567 prvků beze změny, mezery skupin ≥128 / podskupin 112 / náhledů 56, každý prvek v jednom rámu, rejstřík mimo rámy).
2. Texty: všechny titulky a odkazy z B1/B2 přesně podle tabulek; žádný odkaz na neexistující číslo/písmeno; písmena pohledů F–M a řezů A–D jednoznačná (žádná kolize s částmi a)–d) ani s kótou h).
3. Značky v mapě: každá stopa/šipka míří na správný náhled a správným směrem (ověř geometricky proti poloze řezu v náhledu: C–C y −544, D–D x 600; šipky pohledů proti směru pohledu v titulku), čísla „C/4.2“ apod. sedí s číslováním 0.1–4.7; kolize s texty a silnými čarami mapy; builder uvádí odchylky (F přes řeku, H přes vrstevnice, M u zelené čáry, severní D u vrstevnice): posuď, zda ruší čitelnost.
4. Znovu vygeneruj v4, sha; `regrese-a.sh` rc 0; rerender PNG; README (hash, řádek 190).
5. Zrakem RS=1,2: mapa sever i jih, 3.5 (měřítka a–d), 4.3, 4.5 (31 zvětšených textů), 4.6/4.7 (posun +97), rejstřík. Hledej překryvy, ořezy, popisek přes hranu rámu, dvojí význam písmen. Tmavý režim aspoň celek a mapa.
6. Čtenářský test: najdi podle značky v mapě cestu k náhledu pro C–C, D–D, F, L, M bez hádání.
