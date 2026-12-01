# 004 — revize 1 (master, 1. 12. 2026)

Nezávisle zkontroluj etapu 3 (v3). Stav je v gitu, commity d8b08e4 (0) až 0f91615 (5b, HEAD). Zadání: `build-brief.md` oddíly 0–6. Popis a čísla: `result.md`. Výstupy: `maps/svicov-plan-v3-etapa3.excalidraw`, `maps/svicov-plan-v3-etapa3-nahled.png`, výřezy v `kontrola/oddil-*/`. Vize uživatele: `uzivatel-vize-etapa3.png`.

**Rozsah (uživatel, 1. 12. 2026):** jen zjevné vady. Odtok vody a jemné ladění čísel neposuzuj. Pracovní volby, dokud uživatel nerozhodne: Přijímna, otevřené podloubí SZ křídla.

Zkontroluj:
1. Souhlasí v3 s vizí uživatele (kuchyně+sklad, dílna, vstupní dům, patro knihovny, SZ křídlo)? Co chybí nebo je jinde?
2. Funguje provoz ve dvoře: brána–studna–věž–schody na ochoz–Přijímna–dílna–sklad–podloubí? Ověř tabulku průchodů z oddílu 6 na náhledu.
3. Souhlasí řezy a pohledy (A–A knihovna 4b, pohled 4c, B–B SZ křídlo 5b, pohled 5b) s půdorysem a mezi sebou (výšky, osy, počty oken a pilířů)?
4. Je přístup na patro knihovny a SZ křídla a do schodišťové věžičky proveditelný (výšky +7,0 ochoz, +8,3 nástavba věžičky, +8,6 patro knihovny)? Hlas jen skutečně neprůchodné.
5. Zjevné vizuální vady: překryvy popisků, čáry přes text, okénka přes mapu.
6. Reprodukce: `python3` generátor podle `maps/nastroje/README.md`; hashe v1/v2 proti README; dvě generace v3 shodné.
7. Veřejná mapa nesmí prozradit tajemství Ramona ani zakázaného archivu.

Známé a přijaté (nehlas znovu): viz „Známé výhrady“ níže — sráz ~62°, pás +0,31 u cesty, mezera ≤0,21 m, popisek prevétu bez odkazu (z 003); věžička zvýšena na +17,7 (oprava 4b); nástavba věžičky otevřená ze dvou stran (5b); zadní zeď SZ křídla bere výhled z ochozu do dvora (5b); velikosti zesílení a podpor jsou návrh bez statiky.

Nic neopravuj. Výstup `review-1.md`: nálezy od nejzávažnějšího (blocking / hurts / minor) s místem a měřením, nebo „bez nálezů“.

Pozn. mastera: terén jižně od věže (sraz, `sraz.py`) se teď mění opravou 003/fix-3a. Terén a vrstevnice nehodnoť, hodnoť stav v commitu 0f91615 (`git show 0f91615:…` pro výstupy, pokud se pracovní kopie mezitím změní).
