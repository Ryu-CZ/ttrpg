# Revize 1 — Přirozený kopec

1. [blocking] Výška terénu se mění uvnitř původního ochranného pásu koryta (bod 8). V bodě (−29; −438) ve vzdálenosti 7,861 j. od osy vychází z konečného modelu H − H0 = +0,04130 kroku při toleranci 0,000001. Nový model zachovává H0 do 6 j., původní pás sahá do 8 j. Kontrola suchého terénu přitom vynechává celý pás do 8 j., takže zvýšení uvnitř něj pro splnění bodu 10 není nutné. [Výsledek a rozsah změny](result.md#naměřené-hodnoty) · [Vymezení kontroly hladiny](overeni/hladina.py#L2)

2. [blocking] Ve výřezu knihovny přibylo zdivo pod původní spodní hranou (body 7, 14 a 16). Prvek `pohled-hradba-lic-0-0` sahá v nové mapě v2 do −2,71 m místo původních −2,50 m. Rozdíl 0,21 m mění chráněný stavební obrys. Kontrola shody prvek vyřadila jako terénní masku, a tím prodloužení v souhrnu změn zdiva nezachytila. [Generátor výřezu](../../maps/nastroje/etapy_zastavby.py#L234) · [Rozpis shody](mereni/shoda.txt#L17)

3. [blocking] Výplň mění chráněnou provozní plochu předhradí (bod 7 a požadavek na provozní plochy). V bodě (177,5; −195,5) mimo cestu jsem ověřil růst z H0 = 10,67126 na H = 11,16160 kroku. Podle měření stavby přesahuje změna 0,15 kroku na 5 m². Povolená úprava do 0,15 kroku se týká vnitřní cesty. Na provozní ploše tak zůstává změna výšek vyhrazených k zachování. [Zadání](build-brief.md#L58) · [Výsledek](result.md#L96)

4. [blocking] Terasa používá jiný podélný i příčný profil, než předepisuje zadání (bod 12). Podélný spád vychází z pevných hodnot podle úseku a příčný koeficient za přechodem klesá z 0,0018 na 0,0003. Na západním profilu 70 j. od osy má jeden z pěti úseků sestup 0,37 % proti cílovému základu alespoň 0,4 %. Současně má 8,9 % vyhodnocené horní plochy sklon pod 0,5 %. [Předpis](build-brief.md#L66) · [Parametry modelu](../../maps/nastroje/kopec.py#L57) · [Naměřené sklony](result.md#L109)

5. [hurts] U severovýchodního rohu předhradí se zostřil dřívější lom vrstevnic (bod 3). Před a po je na vnější straně rohu vidět sevřenější ohyb. Největší změna směru v severním a severozápadním kontrolním výřezu vzrostla z 88,7° na 111,6° a leží nyní u (235; −247). Přírodní bok tam stále opticky navazuje na roh hradby. [Před](kontrola/sever-pred-se-zdmi.png) · [Po](kontrola/sever-po-se-zdmi.png) · [Měření](result.md#L73)

6. [hurts] Vrstevnice více zasahují do popisku „prevét z ochozu“ v mapě v2 (bod 17). Obdélník popisku protíná devět čar oproti šesti v referenční mapě 001. Čtení víceřádkového popisku je tím obtížnější. [Měření](mereni/popisky.txt#L4)

7. [minor] Referenční balíček postrádá samostatné vzorky výšek uložené před implementací (bod 1). H0 lze rekonstruovat ze zachovaného generátoru a odečíst z dodaných CSV řezů. K ověření proti skutečně uloženému stavu před změnou však chybí nezávislý výškový záznam. [Zadání](build-brief.md#L80) · [Obsah balíčku](result.md#L63)

Kritérium 11 je podle posledního rozhodnutí uživatele vynechané. [Rozhodnutí](../DECISIONS.md#L24)
