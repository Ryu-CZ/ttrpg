# review-b-1 (kolo 1, reviewer)

Ověřeno nezávisle: v1–v3 (excalidraw + PNG) shodné s `otisky-a.txt` (`regrese-a.sh`, 9/9 OK); v4 vygenerována 2× do scratchpadu, sha256 shodný navzájem i s `maps/svicov-plan-v4-etapa4.excalidraw` (86595bcc…); ve v4 žádné duplicitní id (5428 prvků), obsahuje `e4-s1*` (35), `e4-kuch*` (24) i prvky předhradí. Vizuálně prohlédnuty výřezy sklad/věžička/kuchyně a předhradí (čítárna, požární zeď, stáje).

## Nálezy
1. [hurts] Schody z kuchyně: 20 stupňů × 0,20 m, nášlap jen ≈0,115 m (sklon 60°, plocha ≈2,8 m²) — `etapa4_jadro.py` (E4_KUCH_*) — to je žebřík, ne schody; v brief povoleno („jako půdní schody“), ale mělo by být výslovně uvedeno v `result-b1.md` a potvrzeno designerem/masterem, zda 60° stačí k trvalé cestě kuchyně → jizba.
2. [minor] Popisky „(předpoklad)“ v plánu (věžička, schody do jizby, schody strážce, krb) — brief to pro nové předpoklady výslovně dovoluje, ale jde o pracovní značku; před finální podobou zvážit odstranění.
3. [minor] Světlá výška stáje pod ramenem (2,724 m ≥ 2,40) a nulový překryv s G1/G2/cestou jsem nepřepočítal vlastním skriptem, jen přečetl `result-b2.md`/`overeni.py`; přepočet zbývá do kola 2.
4. [minor] Nezměřeno: tečnost věžičky ke dvorním lícům (R 1,25, zeď 0,4), schody strážce 16 × 0,20, zeď 0,78, y ≈ −12 — vizuálně sedí, číselně do kola 2.

Blokující nálezy: žádné. Zub u G2 nekontrolován (výřez vjezdu nevykreslen) — kolo 2.
