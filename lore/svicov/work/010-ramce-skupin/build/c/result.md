# 010b — titulky, odkazy, značky a měřítka

[Výkres](po.excalidraw) · [světlý náhled](po-nahled.png) · [tmavý náhled](po-nahled-dark.png) (RS=0,6; 4870 × 6836 px).

Splněno B1–B5 a přidán volitelný rejstřík B6: 18 řádků mimo rámy, volná místa uvnitř skupiny 3 zůstala prázdná. Změny jsou v [hooku](etapa4_rozlozeni.py), použitém v dočasné sestavě. Do `maps/` jsem nic nekopíroval ani jsem nevytvářel commit.

## Ověření

- [Diff po prvcích](overeni.py) a [log](overeni.log): **7026 + 84 = 7110** prvků (1 podtitulek, 52 prvků značek a odkazů v mapě, 12 prvků měřítek, 19 prvků rejstříku). ID jsou unikátní, indexy přísně vzestupné bez koncové nuly; nové prvky jsou až za rámy. Všech 1567 původních prvků mapy a legendy je beze změny. Ze 252 změněných stávajících prvků se 198 posunulo s náhledy 4.6/4.7 o +97 j.; další rozdíly odpovídají B1–B5 a korekcím níže. `e2-vez-t`: 3 → 2 řádky, výška 60 → 40.
- Nejmenší mezera skupin je 128 j., podskupin 112 j., náhledů 56 j. V řadě 2 jsou obě mezery 56 j. a pravý okraj je x = 3639. V 4.5 je zvětšeno 31 textů, minimální velikost je 12,8 a odstup textových boxů od rámu nejméně 24 j. Zvětšené štítky a poznámky byly zkontrolovány ve výřezu.
- Měřítka a)–c) mají 100, 87 a 150 j./m (b) zaokrouhleno z 86,67); d) zůstalo beze změny. Výškový rozdíl +7,0 až +8,3 odpovídá 130 j. v a) a 195 j. v c).
- [Regrese](regrese.log): rc 0, všech devět souborů v1–v3 se shoduje bajtově i podle referenčních otisků. Dvě sestavení v4 byla bajtově shodná, SHA-256 `44636bb0e5f9f065fc6bb06b21be3b967a2e91c2871b0f391920d46b97f62771`.

## Výřezy RS=1,2

[Mapa sever](vyrez-mapa-sever.png) · [Mapa jih](vyrez-mapa-jih.png) · [3.5 – čtyři měřítka](vyrez-vezicka-3-5.png) · [4.3 – titulky](vyrez-titulky-4-3.png) · [4.5 – předhradí](vyrez-predhradi-4-5.png) · [4.6 – kóta h a stáje](vyrez-vjezd-4-6.png) · [Rejstřík](vyrez-rejstrik.png).

## Korekce a odchylky

- Korekce po kontrole v rsvg, jako (Δx, Δy) vůči tabulkám briefu: C západ (0, −16), C východ (−13, −8), D sever (−2, +10), D jih (+12, 0), F (−10, 0), H (+12, 0), J (0, −12), M (+14, +7); u těchto značek se písmeno a číslo posunuly společně. Samostatně A západ `/3.1` (0, −16) a `e4c-b-okna` (+4, 0) na x=234.
- Odstup 8 j. není všude dosažen: popisek H je mezi hustými vrstevnicemi, M těsně u zelené čáry, východní C blízko vlastního hrotu. Předepsané šipky a stopy jsem nepřemísťoval: F protíná čáru řeky, H vrstevnice, M zelenou čáru a severní D se dotýká vrstevnice. Zdi ani stávající nápisy nové značky nepřekrývají.
- Jižní konec D–D je podle tabulky na y=−730, mimo štítky u y=−880. Rozdíl vůči konci zobrazeného řezu je tedy **150 j.**, nikoli 36 j. uvedených v prose briefu; 36 j. měří samotný koncový tah stopy (−730 až −766).
- Pohledy 4.4 a 4.7 zůstaly zrcadlené vůči označenému směru; oprava je mimo 010b. Šipky L a M odpovídají titulkům.
