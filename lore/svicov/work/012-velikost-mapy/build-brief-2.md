# 012-2 — opravy po review-1 (builder)

Základ HEAD, v4 sha `617f0b3f…ce5c`. Nálezy `review-1.md`. Python v `maps/nastroje/`; výstup `work/012-velikost-mapy/build/b/` (jako minule). v4 do `maps/` nekopíruj, necommituj; README smíš upravit jen podle bodu 5.
1. **H1:** tvrzení o 2× je nepravdivé. Titul legendy: „… (půdorys ≙ 1 : 100; řezy a pohledy mají vlastní měřítka)“; nadpis skupiny jen „Půdorys“ (rám a mezera čáry podle nové šířky).
2. **H2:** vzorky šraf zdiva v legendě ve stejné rozteči jako v mapě (2×), hlavně „mladší zdivo“ musí být odlišné od „hrázdění“; vzorky nesmí přetéct svůj obdélník.
3. **M1:** smaž útržek vrstevnice `vrst--3-10-0` (první úsek u horního okraje).
4. **Rejstřík náhledů** přesuň na začátek čtení: do volné plochy vpravo od Etapy 2 (mezi x ≈ 2156 a 3568, y od −4488), mimo rámy skupin (mezery ≥128 k rámům), se samostatným nadpisem „Rejstřík náhledů“; zvětši písmo tak, jak se vejde (aspoň 24, titul 40), řádky s odstupem a rozdělené po etapách. Zda je rejstřík ve vlastním tenkém šedém rámu stejného stylu jako skupiny, rozhodni podle vzhledu a napiš.
5. **M6:** v `maps/nastroje/README.md` odstraň zastaralou větu „mapa se nehýbe … dole etapa 4“ a „2× větší než náhledy“ nahraď „půdorys ≙ 1 : 100, náhledy mají vlastní měřítka“.
M2–M5 jinak neřeš.
Kritéria: regrese rc 0, dvakrát stejný sha, ID/indexy, náhledy beze změny, žádné kolize; výřezy RS=1.2 (legenda, rejstřík, horní okraj ořezu, nadpisy). `herdr agent prompt master 'builder: …'`.
