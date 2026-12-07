# 013 — hmotový 3D model Svícova, poslední etapa (builder)

Zadání uživatele (7. 12.): z plánů **poslední etapy (v4, po etapě 4)** udělat 3D model hradu, bez materiálů a detailů; hlavní požadavek: **rychlé smyčky, kterými se vizuální výstup ověřuje**.

## Zdroje a pravidla
- `maps/nastroje/*.py` (generátor), `maps/svicov-plan-v4-etapa4.excalidraw` + náhledy (řezy 0.1–4.6, pohledy F–M), `work/ASSUMPTIONS.md`, `work/DECISIONS.md`. 1 j. = 0,12 m; 0,00 = nádvoří u studny.
- Generátor, `maps/` a frozen v1–v3 se **nemění**. Nové věci jen v `model3d/` a `work/013-3d-model/`.
- Geometrii ber z generátoru / z prvků excalidraw programově (podle ID), ne obkreslováním od oka. Výšky a střechy v jedné tabulce `model3d/vysky.py`, u každé hodnoty zdroj (soubor/konstanta nebo číslo náhledu), odhad označ `ODHAD`.
- Rozpor mezi výkresy nebo nezakreslená část: neřeš potichu; zapiš do `model3d/ROZPORY.md` (co, kde, co jsi zvolil).
- Šedé hmoty; nejvýš pár odstínů pro terén / zdivo / střechy / vodu. Model v metrech, Z nahoru, sever = +Y. Objekty pojmenované česky a v kolekcích po stavbách.

## Smyčka ověřování (postav ji PRVNÍ)
Jeden příkaz `model3d/make.sh [--jen pohled…]`: export dat (venv `~/.venvs/svicov/bin/python`, `-B`) → stavba v `blender -b --factory-startup` (Blender 5.3, Workbench ≈1 s na snímek, funguje i bez displeje) → rendry → kontroly. Cíl: celé kolo do 60 s, jeden pohled do 15 s. Výstupy v `model3d/out/`:
1. **Kontaktní list** `prehled.png`: 4 izometrie od světových stran, pohled shora, 2 pohledy z výšky očí (nádvoří, od mostu).
2. **Překryvy se 2D** `prekryv-*.png`: ortografický rendr ve stejném měřítku a výřezu jako výkres, hrany modelu barevně přes 2D kresbu: půdorys shora a pohledy F, G, H, J, K, L, M (kde pohled skrývá bližší stavby, i v modelu skryj), aspoň řezy A–A, B–B, C–C, D–D (řez rovinou).
3. **Čísla** `kontroly.txt`: pro půdorys shoda obrysů (IoU a největší odchylka v m po stavbách), kóty (hřebeny, okapy, koruny: model × výkres, tolerance 0,1 m), neuzavřené / nemanifoldní sítě, tělesa visící ve vzduchu, nechtěné průniky střech a zdí, hradby proti terénu (nikde mezera pod patou). Nenulový rc při porušení.

## Fáze
1. Smyčka + terén se skálou, řeka, most, hradby (pata nad příkopem, krytí koruny, cimbuří), věž. **Po fázi 1 napiš `herdr agent prompt master 'builder: fáze 1 hotová …'` a pokračuj bez čekání.**
2. Knihovna s věžičkou a opěráky, SZ křídlo s podloubím, Rychta, východní křídlo (kuchyně, sklad, dílna), T1, brány, čítárna, stáje, studna, zahradní zeď; střechy, komíny, hlavní okna a dveře.
Vnitřní podlaží a schody NE (jen venkovní schody a vše viditelné zvenku).

## Výstupy
`model3d/svicov.blend` (negitovat, přidej do `model3d/.gitignore`), `model3d/svicov.glb`, `model3d/out/*.png`, `kontroly.txt`, `model3d/README.md` (příkazy, jak otevřít a otáčet), `ROZPORY.md`, `work/013-3d-model/result.md` (změřené časy smyčky, co není modelováno).

## Přijetí
1. `make.sh` rc 0, opakovaně stejná geometrie. 2. Časy smyčky splněny. 3. Půdorys: odchylka obrysů ≤0,2 m. 4. Kóty ≤0,1 m. 5. Každý pohled F–M má překryv a ty jsi ho **sám prohlédl** a popsal zbývající rozdíly. 6. GLB se otevře (ověř importem). 7. `git status` neukáže změny v `maps/`.
Necommituj. Na konci `herdr agent prompt master 'builder: 013 hotovo, work/013-3d-model/result.md'`.
