# 016 v3 – hrubý návrh trasy most → brána (9. 12. 2026)

Terén: `varianty/teren_bez_cest.npy` (float32, 231×281, Z[j,i] = výška v bodě x = −130 + i, y = −170 + j, krok 1 m; skála ano, zemní práce cest 014/015 ne; uvnitř hradu x −20…66, y > −14 ponechán 014b). Výroba: `teren_bez_cest.py` (kopie model3d, originál needitován).
Trasy: surové lomené čáry z hledání A* (mřížka 3 m, bez vyhlazení), `varianty/V1–V3.json`, obrázek `trasa.png` (půdorys + profil). Mostovka −78. Násyp a výkop měřeny na hraně lavice (±2 m od osy).

| | obraty | délka | max násyp | max výkop |
|---|---|---|---|---|
| V1 | 1 na svahu (141, −6) + ohyb 135° těsně před F | 395 m | 21,0 m | 15,9 m |
| V2 | 2 na jižním svahu (−12, −45), (72, −36) + ohyb u F | 412 m | 22,9 m | 15,8 m |
| V3 | 3, cik-cak pod bránou (12, −33), (54, −24) | 462 m (sklon 16 %) | 19,0 m | 15,8 m |

Závěr: u všech tří leží největší násyp (17–23 m) na posledních 60–110 m před F. Terén do 20–30 m od F padá na −25 až −38, cesta v 17,5 % klesne jen o 4–5 m. Víc obratů násyp nezmenší (V3 jen o 2–4 m). Hledání s násypem ≤ 18 m nenašlo nic (K 10 i 13).
Pro uživatele: konec trasy před branou bude vždy terasa s opěrnými zdmi nebo most na pilířích 15–20 m vysoký. Volba je hlavně mezi V1 (dlouhé rameno na východ, 1 obrat) a V3 (kratší násyp, 3 obraty pod hradbou).
Neověřeno: vyhlazení oblouků (r ≥ 6,5 m), sklon obratů 8 %, pohled z věže. `build-brief.md` je z v2 a neplatí.
