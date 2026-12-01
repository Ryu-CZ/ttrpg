# 005 — návrh: most pod věží na JZ (master → designer, 1. 12. 2026)

Rozhodnutí uživatele: `work/DECISIONS.md`, oddíl „005 — most pod věží na JZ“. Náčrt: `uzivatel-nacrt-most-pod-vezi.png` (uživatel kreslil do tmavého náhledu v3, bílé čáry = jeho návrh). Dnešní stav mostu a cesty: `work/003-prirozeny-kopec/most.md` (varianta A, ta se ruší), kód `maps/nastroje/jih.py` (AN, AV, ROAD_G), `sraz.py` (ROAD_VIA, CROWN, FOOT, FACES), `kopec.py` (BRIDGE_KEEP), `walls.py`, `draw.py`.

Úkol: **jen návrh, kód neměň.** Max ~15 min. Výstup `navrh.md` (≤2 strany) v této složce:

1. **Převod náčrtu na souřadnice** (jednotky náčrtu, 1 j. = 0,12 m, x na východ, y na jih). Lícuj podle bodů známých v obou (střed věže, brána, ohyb řeky). Uveď transformaci a chybu lícování.
2. **Nový most:** body obou konců mostovky, osa, délka, výška mostovky nad hladinou, kde opěry sedí na skále. Most kolmo k toku v místě podle náčrtu.
3. **Cesta most → brána:** lomené body a poloměry (formát jako `ROAD_VIA`), sklon (průměr, max), převýšení; vede po plošině pod věží a nahoru k bráně podle zelené čáry náčrtu. Kde je potřeba násyp/výkop (hrubě, m).
4. **Sráz místo starého mostu:** koruna a pata (body) na JV podle bílých čar náčrtu; co se stane s dnešní cestou (zaniká) a s `BRIDGE_KEEP`.
5. **Řeka** zůstává, pokud náčrt neukazuje jinak.
6. **Rozdělení na kroky buildera** po ≤10 min, každý na jeden soubor nebo jednu věc, v pořadí (velké → malé): co mění, čím se ověří (výřez). Regenerace v1–v3 je společná, otisky v README se změní (uživatel souhlasí).
7. Fakta vs. předpoklady oddělit. Bez odvodnění a jemného ladění.

Odpověz jen krátkým shrnutím.
