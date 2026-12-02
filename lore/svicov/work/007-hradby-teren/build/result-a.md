# 007a — Z0–Z3: vnější pata hradby v pracovních plánech

- [Otisky před](otisky-a.txt): HEAD `e2fc1da` a všech devět souborů v1–v3 (plány a světlé/tmavé náhledy); po Z0 všech devět stále shodných.
- Beze změny `mereni/mer.py --vse` znovu naměřil 175 profilů na 18 úsecích. Všechny tři soubory v [pred/](pred/) sedí bajtově; tabulka je totožná s tabulkou v [K1](../result.md). Reprodukce současné v1 prošla ([log](mereni-pred.log)).
- [porovnej.py](porovnej.py) na odevzdané v1 proti ní samé: **0 změn, 0 mimo rozsah**. Hlásí rozdíly podle ID, ne mechanické přečíslování indexů; kontroluje vzájemné pořadí chráněných prvků.
- Bez `ETAPY` vyšel očekávaný SHA-256 `62e0f5e0…6748`; historické režimy s `ETAPY` nesedí už na výchozím HEAD. Navíc při započtení plně modelovaného pásu vnitřní cesty nevyjde požadovaná vůle u G1. Z0 proto skončil vrácením ([returned-a.md](returned-a.md)). Pokračování se řídí [odpovědí mastera](answer-a.md): vůle od plně modelovaného pásu, povolený náběh u G1, regrese vůči výchozímu HEAD.

## Tloušťka před a sousedství

Nominály z `draw.py`, vnější a vnitřní líc po transformacích etapy 0 měřeny po normálách K1 ([skript](pred/lic.py), [výpis](pred/lic.txt)). Kde normála protíná styk, napojení nebo jiné těleso, jde o délku průniku, nikoli o běžnou tloušťku hradby. Hodnota 3,00 m znamená, že normála v limitu nedošla na druhý líc.

| Úsek | Nominál [j.] | Průnik [m] | Vnější sousedství / styky |
|---|---:|---:|---|
| K01 | 7,0 | 0,85–3,00 | Severní ostění G1, vnitřní cesta, RET |
| K02 | — | ≥3,00 | Krátký lom na styku RET a severní hradby, bez samostatné tloušťky |
| K03 | — | ≥3,00 | Druhý krátký lom na styku RET a severní hradby, bez samostatné tloušťky |
| K04 | 8,0 | 0,93–3,00 | RET u východního konce; přechod do severního líce K05 |
| K05 | 9,5 | 1,05–1,18 | Severní svah, ne příchod k mostu |
| K06 | 9,5 | 1,07–1,18 | Severozápadní svah |
| K07 | 9,5 | 1,22–1,28 | Západní svah nad korytem |
| K08 | 9,5 | 1,18–1,33 | Západní svah; nad ním prevét od v2 |
| K09 | 9,5 | 0,94–1,21 | Západní napojení věže a svah nad příchodem k mostu |
| K10 | 8,0 | 0,97–3,00 | Východní napojení věže a ENTR; GATEB navazuje na ENTR, ne přímo na K10 |
| K11 | 8,0 | 0,91–2,32 | Styk s ENTR u jihu, skalní hrana u severního konce |
| K12 | 8,0 | 0,85–0,91 | Zahrada, její skalní hrana, dvířka z kuchyně od v2 |
| K13 | 7,0 | 0,79–0,87 | Jižní ostění G1, vnitřní cesta, konec skalní hrany |

STAB je samostatné těleso v předhradí; nepřiléhá k měřeným lícům K01–K13. Příchod k mostu je samostatná vnější trasa, nikoli vnitřní cesta přes G1.

## Z1 — sever a západ

Pracovní generátor přidává patu vně skutečného líce jednotlivých ramen; původní zdivo zůstává zdrojem koruny a vnitřních rozměrů. První geometrická zkouška oddělené etapy 0: vnitřní prstenec 0,000 j.; 0,000 m² průnik s nezměněnými sousedními tělesy. Úplný diff podle ID běží až nad regenerovaným terénem v Z3.

## Z2 — jih a východ, napojení

- Spojení s věží, RET a ENTR bylo zkontrolováno v plánu: tělesa se dotýkají (0,000 m odstup) bez plošného překryvu. GATEB, STAB, mostovka i pásy obou cest mají nulový plošný překryv. Nejmenší vůle od pásu vnitřní cesty **0,501 m**, od vnější cesty/příchodu k mostu **4,931 m**; od mostovky **17,605 m**. Vůle je mezi přírůstkem a okrajem pásu.
- G1: osou i celým pásem **2,00 m** průchodu, včetně prodlouženého úseku, neprochází nové zdivo. Náběhy u obou ostění zachovaly původní světlost a výchozí líc v ústí. Dvířka do zahrady od v2: původní otvor 0,84 m vedený plnou patou; kontrola pásu 0,8388 m (s tolerancí u hran) dala průnik 0 m².
- Prevét od v2 je v jiné výškové rovině, jeho půdorysný překryv nad novou patou je úmyslný. Minimální vodorovná vůle čela: **0,377 m** (pata), **0,730 m** (římsa +2,5), **1,081 m** (římsa +5,0). Vůle pod 0,30 m nenalezena.
- Geometrická kontrola: vnitřní prstenec **0,000 j.** ve všech verzích; diffs Z2/Z3: **0 mimo rozsah** ve všech verzích.

## Z3 — značení, kontrola a předání

[Pracovní v1](v1-a.excalidraw), [v2](v2-a.excalidraw), [v3](v3-a.excalidraw), [vstupní terén](teren.excalidraw). Výstupy vznikly z `maps/nastroje/etapa0.py` (jen pro `hill=1`), původní nepřepsány. Koruna je tenkou přerušovanou čarou, v legendě „líc koruny hradby (nad římsami)“. Vyřezaná pata je až poslední krok hlavního plánu, takže horní patra, výřezy a řezy dál používají původní korunu; výškové římsy řeší brief c.

1. Před: tři soubory v `pred/` bajtově shodné s opakovaným měřením.
2. Vnitřní prstenec: **0,000 j.** (limit 0,01 j.). Vnitřní stavby beze změn.
3. **113 ze 126 stanic K01–K13**: 1,827–1,993 m. Níže všechny zbývající stanice na stycích/nábězích; průnik přes roh nebo cizí rameno není kolmá tloušťka samostatné zdi. Hloubka 3,00 m = limit měřicího paprsku, nikoli určená tloušťka.
4. Překryvy a vůle: viz Z2; limit 0,50 m splněn.
5. G1 2,00 m a zahradní otvor 0,84 m ověřeny v geometrii.
6. Vůle prevétu změřena v 101 bodech na čele; viz Z2.
7. `porovnej.py`: [v1](v1-a-diff.log), [v2](v2-a-diff.log), [v3](v3-a-diff.log); vždy **51 změněných ID, 0 mimo rozsah** (hlavně ořez vrstevnic novou patou, líc koruny a legenda). Původní v1–v3 a všechny jejich náhledy sedí na [otisky Z0](otisky-a.txt).
8. [Regrese](regrese-a.log): všech šest výstupů shodných s otisky před (bez `ETAPY`, `terrain.py` bez voleb, OLD v1/v2 a OLD south v1/v2). Poznámka k historickým hashům v `maps/nastroje/README.md`.

| Výjimka | Stanice [m] | Průnik [m] | Důvod |
|---|---:|---:|---|
| K01 | 0,461 | 1,306 | Náběh G1 |
| K01/K02/K03/K04 | 2,305 / 0,147 / 0,158 / 0,488 | ≥3,00 | Styk s RET; nepřidáno |
| K04/K05 | 7,323 / 18,623 | 2,276 / 2,025 | Spoj ramen u lomu, paprsek přes rohové zdivo |
| K08 | 0,470 | 2,007 | Spoj ramen K07/K08, paprsek u lomu |
| K10 | 0,473 / 6,143 | 3,880 / 2,849 | Napojení věže / roh u ENTR |
| K11 | 0,470 / 1,411 | 2,317 / 0,940 | Styk ENTR a výběh ze styku |
| K13 | 3,471 | 0,871 | Náběh G1, limit pásu cesty |
| Rohy hradby (vzorky z revize 1) | — | 2,07–2,08 | Přijatá výjimka: zalomení odsazení paty |

[Nativní kontrola v Excalidraw](v1-native.png): import všech 498 prvků, prohlédnutý [severozápad](v1-native-SZ.png), [G1/RET](v1-native-G1.png) a [napojení věže](v1-native-vez.png). [Měření v1](v1-a-mereni.log), [v2](v2-a-mereni.log), [v3](v3-a-mereni.log); skript [zkontroluj-a.py](zkontroluj-a.py) bere soubor etapy a pracovní terén vedle něj. Reprodukce plánu z `maps/nastroje`: `ETAPY=etapa0.py ~/.venvs/svicov/bin/python -B draw.py ../../work/007-hradby-teren/build/teren.excalidraw ../../work/007-hradby-teren/build/v1-a.excalidraw`. Pro v2/v3 zaměnit soubor etapy za `etapy_vez.py` / `etapa3.py` a změnit jméno výstupu.

## Nové předpoklady

- Přibližně 45° náběhy u volných konců G1, případně oříznuté podle bezpečné vzdálenosti od pásu. Tloušťka ≥1,80 m dosažena 0,98 m (K01) a 0,95 m (K13) od ústí; návrat na ≥1,89 m po **1,21 m** a **1,08 m**. Rezerva 1 mm v odstupu eliminuje numerickou chybu při polygonové aproximaci pásu.
- Pro kontrolu vnější cesty se bere plná konstrukční pološířka 1,32 m (`sraz.ROAD_HALF`); zúžení u hlavní brány by vůli jen zvětšilo. Žádná nová čísla nepatří do kánonu.

## Opravy po revizi 1

- **SV roh:** pata je ukončena u RET; průnik s RET i plocha za jeho východním lícem **0 m²**, délka kontaktu **1,120 m**. Korunová čára nepřechází za líc. [Detail v Excalidraw](a1-SV.png).
- **Legenda:** znak a text koruny ve sloupci **x −800 / −688 px**, rozteč položek **48 px**, měřítko je na následujícím řádku. Ověřeno ve v1–v3. [Detail v Excalidraw](a1-legenda.png).
- **Úlomky:** prstenec po obkroužení výběžku RET ani degenerovaný otvor u věže se už nekreslí; zůstal skutečný vnitřní prstenec, po přečíslování používá u v1 ID `zdivo-lic-2-1`. Z ENTR odpadla jen vlásečnice spáry (0,0135 m², max. šířka 0,018 m; pod tloušťkou kreslené čáry). Původní viditelná tělesa včetně ENTR, RET a vnitřku věže se neměnila.
- Náběh K13 ponechán. Terénní nález zůstává pro brief b.

**Kontrola a1:** vnitřní prstenec **0,000 j.**, G1 **2,00 m**, vůle k pásu cesty **0,501 m** ve všech třech verzích; `porovnej.py` hlásí **61 změněných ID, 0 mimo rozsah** v každé verzi. Všech šest [regresních otisků](regrese-a1.log) je shodných s výchozí sadou. [Geometrická kontrola](a1-kontrola.log), měření [v1](v1-a1-mereni.log), [v2](v2-a1-mereni.log), [v3](v3-a1-mereni.log), diff [v1](v1-a1-diff.log), [v2](v2-a1-diff.log), [v3](v3-a1-diff.log). V Excalidraw načteno **493 prvků** v1, oba PNG jsou výřezy z nativního zobrazení. Otisky všech devíti odevzdaných plánů a náhledů zůstaly shodné.

## Poznámka mastera po revizi a-2 (2. 12. 2026)
- Měřítko (`m-meritko*`, 15 prvků) je posunuté o 48 px dolů kvůli řádku legendy `leg-koruna`; nic nepřekrývá. Přijato. Brief a přijat masterem po revizi a-2 (0 nálezů kromě tohoto zápisu).
