# 005 · Most pod věží

## Podklady a lícování

Uživatel schválil most na JZ, cestu po plošině pod věží a sráz místo starého příchodu na JV. Platí od etapy 1 a promítne se do plánů v1–v3. Osa a referenční hladina řeky se přebírají z dnešního modelu. [Rozhodnutí 005](../DECISIONS.md#005--most-pod-věží-na-jz-uživatel-1-12-2026) · [Náčrt](uzivatel-nacrt-most-pod-vezi.png)

Pro pixel `(u,v)` vychází `x = (u−563.94)/2.88754`, `y = (v−165.97)/2.88754`. Počátek pixelů je vlevo nahoře. Souřadnice jsou před `SCALE=4`, 1 j. = 0,12 m, x na východ, y na jih. Lícování bez rotace používá střed věže `(30.9,36.7) → (653,271.5)`, osu cesty u brány `(195.4,74.8) → (1128,382)` a ohyb řeky `J0 = (−74.9,190) → (348,715)`. Chyba RMS je 0,42 px, maximum 0,52 px. Tři další body západního toku se odchylují nejvýš o 1,5 px (0,06 m). Ruční tah může mít větší odchylku.

## Most a cesta · návrhové hodnoty

Most křižuje osu toku v `B = (−79.62,178.70)`. Místní úsek toku od `(−83.1,170)` k `(−79.1,180)` má směr `(0.4,1)`. Kolmá jednotková osa od Voskovic k hradu je `(0.92848,−0.37139)`, azimut 68,2°. Středy konců mostovky leží v `AV = (−136.26,201.35)` a `AN = (−36.91,161.62)`. Délka je **12,84 m**, celková šířka z bílých hran přibližně **4,4 m**. Hladina u B je `Z = −7.00`, vodorovná mostovka `Z = +1.25`, tedy **8,25 m nad referenční hladinou**.

Opěry patří v ose příčného řezu bezprostředně za konce mostovky. U AN je to skalní rameno nad žlabem (dnešní terén v ose `Z ≈ +1.42`, po šířce konce asi +1,1 až +2,0). U AV je to předpokládaná skála pod vnitřním okrajem protější terasy (`Z ≈ +0.26` na povrchu). Na hradní straně vznikne malé zahloubené sedlo, u Voskovic vyrovná rozdíl asi 1 m opěra a krátká rampa po terase. Skutečné podloží, rozměry základů a volná výška pod konstrukcí zůstávají otevřené.

Cesta od AN ke stávajícímu `G = (195.4,74.8)` měří po obloucích **32,88 m**. Lomové body a poloměry tečných oblouků jsou v jednotkách náčrtu.

```text
ROAD_VIA = [((-10,150.86),42), ((13,149.5),55), ((72,158.7),85),
            ((105,156.3),60), ((145,145.5),35), ((157,136.5),30),
            ((168,121),45), ((182,97.3),35), ((193.8,84.6),30)]
```

Profil od AN stoupá o **2,61 m**, průměrně **7,9 %**, nejvýš **18 %**. Pro staničení v metrech měň sklon lineárně mezi dvojicemi `(s; %)` = `(0;0), (2;18), (10;18), (12;1), (24;1), (26;6.70), (L−3;6.70), (L;16.29)`. Poslední hodnoty váž na skutečné `L` a práh `Z = 3.862`. Výška trasy po plošině mezi 12. a 24. m je +3,06 až +3,18. Průjezd široký 2,64 m se u brány stáhne na 2,5 m. V dnešním modelu vychází výkop do 1,8 m v ose a 2,1 m u vnitřní krajnice v prvních 12 m. Dál vychází nanejvýš asi 1 m výkopu a 0,5 m násypu. Na opačném břehu stačí `AV → ((−154,208.45), R=40) → (−201,238)`, asi 9 m, s vyrovnáním +1,25 na dnešních +0,11. Šipka míří po posledním úseku k Voskovicím.

## Sráz na JV a stará cesta

Horní a spodní bílá čára vymezují nový svah. Druhá bílá čára vede zlom pod jeho strmým horním pásem. Na západě se svah připojí ke stávající skalní hraně nad řekou, na východě se výškově spojí s dnešním svahem. Body jsou od západu k východu.

| Hrana | Vodicí body |
|---|---|
| Koruna | `(39,210) (73,206) (117,183) (143,172) (196,163) (221,156) (250,135)` |
| Zlom pod korunou | `(43,223) (73,221) (101,210) (127,192) (149,183) (176,178) (210,175) (233,164) (253,149)` |
| Pata | `(61,243) (70,258) (110,257) (149,253) (175,247) (215,226) (244,204) (269,175)` |

Pracovně má koruna na hlavním úseku kolem `Z = +2 až +2.5`, zlom kolem `Z = 0` a pata zhruba −2,5 až −4,5 podle napojení. Použij mezilehlé bílé tahy jako vodítko pro zhuštění vrstevnic. V místě starého hradního nástupu převeď pozůstatek rampy do tohoto svahu. Odstraň starý JV most a oba jeho přístupy z kresby i z terénních korekcí. `BRIDGE_KEEP` u starého pole zaniká. U nového pole fixuj lokálně sedla opěr, což zachová volný žlab mezi nimi.

## Kroky buildera

1. **Sráz · `sraz.py` (8 min).** Rozšiř oblast řešení přes celý bývalý JV nástup, vlož korunu, zlom a patu. Výřez JV přes bývalou cestu má ukázat hustší vrstevnice a spojení s dnešní skalní hranou. Korunu u zdiva věže ponech podle 003.
2. **Most · `jih.py` (7 min).** Přidej geometrii 005 pro režim `hill=1`. V exportu `u` míří od hradu k Voskovicím. Původní B slouží dál jako referenční bod osy a hladiny řeky a kotva starého režimu bez `hill=1`. V příčném řezu JZ zkontroluj kolmici, obě sedla a odstup od hladiny.
3. **Terénní stopy · `kopec.py` (8 min).** V režimu 005 zruš ochranu starého pole i korekce staré vnější cesty na obou březích. V řezu přes JV nástup a na půdorysném výřezu ověř souvislý svah a návaznost na protější terasu.
4. **Cesta · `sraz.py` (10 min).** Doplň osu, profil, napojení od Voskovic a export jedné geometrie mostu a obou přístupů. V půdorysu a podélném řezu AN → G ověř plynulý průjezd a výšky prahu. Vnitřní cestu a průchody v `walls.py` a `draw.py` ponech.
5. **Popisky · `etapa0.py` (5 min).** Přesuň „most“ a „Voskovice“ k JZ přechodu. Ve výřezu obou břehů zkontroluj čitelnost a zakrytí řeky pod novou mostovkou.
6. **Společná regenerace (≤10 min).** Z jednoho terénu vytvoř v1–v3 a jejich náhledy, aktualizuj vedené kopie. Porovnej stejný výřez JZ, brány a JV ve všech třech verzích.
7. **Otisky · `maps/nastroje/README.md` (3 min).** Zapiš nové SHA-256 a ověř je proti odevzdaným souborům.

**Předpoklady.** Svislé měřítko je 1 krok ≈ 1 m. Zemní práce jsou odhad ze vzorků dnešní mřížky `hill=1`. Poloha hran je odečet náčrtu a založení opěr je návrh.
