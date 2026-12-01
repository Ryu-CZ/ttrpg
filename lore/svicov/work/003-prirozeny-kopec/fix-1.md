# 003 — oprava 1 (master, 1. 12. 2026)

> Nahrazeno menšími částmi fix-1a až fix-1d (master, 1. 12. 2026). Konflikt pásu koryta rozhodnut v `work/DECISIONS.md`.

Podklady: `review-1.md`, `brief.md` bod 6, `build-brief.md`, `work/DECISIONS.md` (oddíl „003 — strmější sráz pod věží“). Kritérium 11 zůstává prominuté podle DECISIONS.

Než začneš, ulož do `kontrola/pred-opravou-1/` kopii `maps/nastroje` a obou výstupních JSON/PNG. Proti ní měř všechny změny opravy.

## Nálezy review 1

1. **[blocking] Ochranný pás koryta.** Do d < 8 od osy řeky vrať přesně H0 (výšky před úkolem 003). Žádná změna terénu v tomto pásu.
2. **[blocking] Knihovní výřez.** Prvek `pohled-hradba-lic-0-0` ve v2 vrať na −2,50 m. Oprav kontrolu shody (`etapy_zastavby.py` ~L234, `mereni/shoda.txt`), aby zdivo výřezu nevyřazovala jako terénní masku. Po opravě musí kontrola shody projít bez výjimky pro tento prvek.
3. **[blocking] Pracovní plocha předbraní.** Mimo vnitřní cestu nesmí terén předbraní změnit výšku o víc než 0,15 kroku proti H0. Výplň tam omez nebo přesuň.
4. **[blocking] Profil terasy.** Udělej profil přesně podle `build-brief.md` L66: spojitý podélný spád, příčný koeficient podle zadání. Na celé horní ploše spád ≥ 0,4 %; podíl plochy pod 0,5 % změř a uveď.
5. **[hurts] Severovýchodní roh předbraní** (235; −247): zjemni ohyb vrstevnic aspoň na původních ~89°.
6. **[hurts] Popisek „prevét z ochozu“ ve v2:** nejvýš tolik vrstevnic přes popisek jako před úkolem (6). Smíš posunout jen popisek.
7. **[minor] Vzorky H0:** ulož nezávislé vzorky výšek před úkolem (mřížka nebo body použité v kontrolách) do `kontrola/`.

## Brief bod 6 — skalní sráz pod věží

Podle `uzivatel-nacrt-sraz-u-veze.png`: jižní a jihozápadní svah pod věží výrazně strmější. Níž přechází v zaoblený výběžek k jihu.

- Vrstevnice smí končit jen na téměř svislé skalní stěně. Stěnu kresli stejnou značkou skalní hrany jako u zahrady (legenda „skalní hrana“). Jinde se vrstevnice slévají nebo běží těsně u sebe.
- Řeka, most a přijatý břeh z úkolu 001 beze změny (viz nález 1).
- Cesta a příchod k bráně bez protispádu, sklon nejvýš 20,63 %. Změř a uveď maximum i průměr.
- Věž stojí na skále; terén nesmí mít pod věží jezírko ani uzavřenou prohlubeň.
- Uveď v `result.md`, kde stěna začíná a končí a jakou má výšku v krocích.

## Kontrola a předání

- Regeneruj v1 i v2, náhledy PNG a řezy. Ulož zvětšené snímky: kout věž–západní zeď, sráz pod věží, předbraní, popisek prevétu, brána a cesta.
- Ověř, že na kopci nevznikla uzavřená prohlubeň (jezírko). Uveď počet nalezených.
- Do `result.md` přidej oddíl „Oprava 1“: co se změnilo, naměřené hodnoty, stav nálezů 1–7 a bodu 6.
- Pokud některý požadavek koliduje s jiným, nevymýšlej kompromis. Napiš konflikt do `result.md` a skonči.
