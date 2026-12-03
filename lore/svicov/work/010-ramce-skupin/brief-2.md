# 010 — doplněk: čitelnost celého listu a vedení oka (designer)

Uživatel: „obecně se zamysli nad čitelností celého vizuálu a o tom, jak cestují oči po ploše, aby nebylo čtení namáhavé, ale zároveň logicky seřazené.“

Rámečky skupin z `navrh.md` jsou jen jedna část. Posuď celý list v4 (po 009, varianta A potvrzená uživatelem; mapa se nehýbe) jako čtenář, který ho otevře poprvé, a navrhni úpravy. Přidej do `navrh.md` nový oddíl „Čitelnost a vedení oka“ a případně uprav oddíl 5 (polohy), pokud to rozložení vyžaduje.

Zkoumej (každé zjištění podlož číslem nebo pohledem na `maps/svicov-plan-v4-etapa4-nahled.png`, RS=0.6 a zvětšený výřez):
1. **Vstupní bod a pořadí.** Kam oko padne první, kudy jde dál (Z-vzor / po sloupcích / po řádcích). Sedí to s pořadím etap 0–1 → 2 → 3 → 4? Etapa 3 se čte po sloupcích, etapa 4 po řádcích: nepleť to oko? Nemá se sjednotit?
2. **Hierarchie.** Nadpis etapy → titulek náhledu → popisky. Poměr velikostí písma při pohledu z dálky i zblízka (kolik px má titulek při celkovém náhledu 4431 px široký).
3. **Prázdnota a hustota.** Volné pásy kolem mapy (~1260 j. nad ní, pravý dolní roh) vs. husté sloupce etapy 3. Dá se něco rozumně přesunout/zarovnat, bez přesunu mapy? Např. společný zarovnaný okraj, stejné šířky sloupců, stejné výšky řad.
4. **Orientační pomůcky.** Je užitečné: číslování skupin, malý „čtecí klíč“ (miniatura rozložení se šipkou pořadí), odkaz u mapy na etapy, rejstřík náhledů v prázdném místě? Navrhni jen to, co se vejde do černobílého stylu výkresu a nepřidá šum. U každé pomůcky uveď cenu (počet prvků, místo) a zda je nutná.
5. **Vazba mapa ↔ náhledy.** Jak čtenář najde, kde v půdorysu leží řez/pohled (popisky řezů, značky řezů v mapě se shodným označením)? Co chybí?
6. **Šum.** Co ubírá čitelnosti (příliš mnoho rámečků do sebe, příliš silné čáry, příliš malé písmo v pohledech).

Výstup: oddíl v `navrh.md`, doporučení seřazené podle přínosu/ceny, a které z nich patří do jednoho builder kroku (010a) a co by byla samostatná práce. Nic nestav. Po dokončení: herdr agent prompt master 'designer: 010 čitelnost hotovo'.

## Dodatek (uživatel, později)
7. **Podskupiny a slučování.** „Můžou existovat podgrupy, nebo můžou být některé jednodušší nákresy sloučeny?“ Posuď:
   - **Podskupiny uvnitř etapy** (např. Etapa 3: Knihovna / Věžička a schodiště / SZ křídlo / Rychta; Etapa 4: Východní křídlo / Předhradí / Vjezd). Navrhni členění podle obsahu, jejich pořadí a zda mají mít vlastní rámeček (jemnější než rámeček etapy) nebo jen titulek. Hlídej, aby se nehromadily rámečky v rámečcích (viz šum).
   - **Slučování malých nákresů** do jednoho společného náhledu (např. malé detaily jako parapet T1, detail stájí, měřítka, jednoduché pohledy z 009 tabulky). U každého kandidáta uveď rozměr, zda se dá sloučit bez změny měřítka a čitelnosti, a co by to stálo (přesun prvků = jen vektor, nebo přepracování rámečku). Nic nesluč, pokud se tím zhorší vazba na svou mapu/řez.
   Doporuč: ano/ne + konkrétní seznam, včetně dopadu na plátno.

## Dodatek 2 (uživatel)
8. **Ne každý nákres musí mít vlastní plný rámeček a velikost.** Příklad od uživatele: „jižní štít knihovny“ (`j-ramec`, 46 prvků) nemusí být samostatný velký rám, může být menší, nebo se sloučit s příbuzným náhledem. Nejdřív **dohledej zdroje, jak to lidé dělají**: sady výkresů historických staveb (HABS/HAER sheet layout, Historic England recording guidance, NPÚ pasporty a stavebněhistorické průzkumy, skotské zprávy Z3–Z4), konvence „detail na stejném listu jako hlavní řez“, vložené detaily bez rámečku s vlastním měřítkem a označením (např. „Detail A“), sdružování malých výkresů do jednoho pole. U každého zdroje cituj konkrétní místo a odděl fakta od vlastního výkladu; pokud nic nenajdeš, napiš to. Z toho odvoď pravidlo „kdy nákres dostane vlastní rámeček, kdy jen titulek a mez, kdy se vloží do rámečku příbuzného nákresu“ a použij ho na všech 20 náhledů (tabulka: náhled → vlastní rám / bez rámu / sloučit s čím, rozměr před a po).

## Dodatek 3 (uživatel)
Zdroje musí být **kvalitní**: normy (ISO/ČSN), oficiální instituce (NPÚ, Historic England, Historic Environment Scotland, Library of Congress HABS/HAER, National Park Service), odborné publikace a skutečné publikované dokumentace hradů či zámků. Žádné blogy, fóra ani generické „jak kreslit výkresy“ weby. Každý zdroj označ: ověřeno (četl jsem text) / jen sekundární / nenalezeno. Co nelze doložit kvalitním zdrojem, uveď výslovně jako vlastní výklad.
