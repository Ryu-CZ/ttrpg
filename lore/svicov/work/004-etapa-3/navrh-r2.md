# 004 · návrh R2: Přijímna přes celé průčelí, opěráky a nižší podloubí SZ křídla

Designer, 1. 12. 2026. Pro mastera. **Návrh, ne kánon.** Čísla jsou návrhová, kapacity jsou hrubé odhady. Souřadnice jsou v jednotkách náčrtu (1 j. = 0,12 m). Soustava (u, v) je stejná jako v `etapy_zastavby.py`: u podél západní hradby k věži, v do nádvoří. Výšky jsou v metrech nad nádvořím.

Zdroj geometrie: generátor z commitu `0f91615`, spuštěný v kopii mimo repozitář. Terén byl vzat z HEAD. Půdorysy na terénu nezávisí. Výšky terénu u domu jsem neověřoval, protože oprava 003/fix-3a ještě běží. Červené čáry ve vizi mají souřadnice ve výstupu ×4, po přepočtu sedí na generátor.

## Doporučení v kostce

| Téma | Doporučeno | Alternativy |
|---|---|---|
| Přijímna | **V2:** hlavní dům o třech podlažích ±0 / +3,8 / +7,0, okap +10,0. Za lávkou do věže navazuje nízký přístavek. | V1 přízemí a patro +7,0; V3 vyšší s podkrovím |
| Opěráky SZ křídla | Tvar knihovny v3 na osách P2–P4. P1 a P5 přizdít k rohu knihovny a k hradbě. | Jen blok 0,96 m bez příložky |
| Nižší podloubí | **2a-A:** podloubí s klenbou do +3,4, mezipatro +3,8, patro +7,0. Vnější obal zůstává. | 2a-B: vysoký sál +3,8 až římsa +8,6, řez jako knihovna |

Náčrty jsou v `kontrola/navrh-r2/`: `prijimna-pudorys-V2.png`, `prijimna-rezy.png`, `szk-operaky-pudorys.png`, `szk-rez-A.png` a `szk-rez-B.png`.

## 1. Přijímna

### 1.1 Půdorys z vize (všechny varianty)

Červená čára vize vede od jižního konce knihovny k Igorově dílně. Ve skutečnosti je to prodloužená rovina jižního štítu knihovny **u = E_GABLE = 132,9**. Odchylka je nejvýš 5 j. (0,6 m) na konci u dílny. Končí přesně u dnešních dveří dílny (u ≈ 133, v ≈ 183). Proto platí:

- **Severní stěna** je pro v 0–58 dnešní jižní štít knihovny. Dům k němu přiléhá. Od nárožního opěráku (v = 58) vede k dílně **nová čelní zeď do nádvoří** na u = 132,9–139,4 (0,78 m, tloušťka WK jako ostatní zdivo etapy 3). Délka je 14,2 m, končí na lící dílny (v ≈ 180).
- **Jih a západ** tvoří hradba od zlomu (−90; −124) přes ohyb (−71,5; −52,7) k věži a dál oblouk věže k dílně.
- **Východ** tvoří čelní zeď dílny z etapy 3 v úseku u 132,9–156. Dům se k ní přizdí.
- **Plocha:** hrubě 107,3 m², bez nové čelní zdi 96,5 m² na podlaží. Hloubka roste v klínu u štítu knihovny od 0 do 6,3 m. V hlavní části je 6,3–7,1 m a podél věže klesá k dílně na 2,6 m.
- **Členění podle vstupu do věže** (PD = (−9,0; −8,7), v = 126): hlavní dům sahá od knihovny po štít na **v = 109** (asi 61 m² čistého). Mezi štítem a věží vede **odnímatelná lávka +7,0** dlouhá asi 2 m, stejně jako dnešní volný úsek ochozu. Od lávky k dílně stojí **přístavek** (v 109–180, asi 36 m²).

### 1.2 Co musí fungovat a jak (V2; V1 a V3 viz tabulku)

| Prvek | Řešení |
|---|---|
| Příchod od brány | Hlavní dveře v čelní zdi, v 80–89, proti vrcholu. Kruh, který projde od brány, má průměr 5,08 m. Omezují ho opěráky SZ křídla, ne dům. |
| Dřevěné schody k ochozu (etapa 1) | V2 je **nahradí** dvouramenným schodištěm v klínu u štítu. Rameno je 1,0 m široké. První rameno vede od ±0 do +3,8 (16 stupňů po ≈0,24 m, podél hradby k severu). Po podestě u štítu jde druhé rameno od +3,8 do +7,0 (14 stupňů po ≈0,23 m, zpět k jihu). Tím zaniká nález 5 revize, tedy nástup 0,18 m u knihovny. |
| Vstup do věže +7,0 | Dřevěný ochoz se mění na **vnitřní chodbu +7,0** (1,2 m) podél hradby od hlavy schodů ke štítu na v = 109. Odtud vede odnímatelná lávka asi 2 m k úzkým dveřím věže se závorou. Věž zůstává samostatně uzavíratelná, přístup je stejný jako v etapě 1, jen krytý. |
| Prevét | Zůstává. Vstupuje se do něj z podesty +7,0 dřevěnou pavlačí nad prvním ramenem asi 3 m a dveřmi v nadezdění hradby. Podchozí výška nad podestou +3,8 je ≈2,9 m. |
| Jižní konec knihovny | Jižní dveře v přízemí (v 36–45) budou vnitřní dveře domu. **Okno ve štítu** (v 21,5–31,5) se změní na **dveře z patra +3,8 přímo do sálu**: parapet se sníží z +4,8 na +3,8, lomený záklenek zůstane. Nárožní opěrák zůstane, čelní zeď se k němu přizdí. Dvorní opěráky knihovny se nemění. |
| Dílna a kuchyně | Dnešní dveře dílny leží na lící nové čelní zdi. **Dveře dílny se posunou asi o 1 m k severu**: šířka 0,9 m, střed u ≈ 127. **Okno** se posune na u ≈ 116,5. Kruh k novým dveřím má průměr 4,90 m, k dnešním by měl 2,51 m a dveře by narážely do zdi. Kuchyně se nemění. |

### 1.3 Varianty výšky a provozu

| | V1 přízemí + patro +7,0 | **V2 ±0 / +3,8 / +7,0** | V3 vyšší s podkrovím |
|---|---|---|---|
| Podlaží hlavního domu | Přízemí 0–6,6 jako vysoká síň, nad skladem dřevěná půda +3,4; patro +7,0 | Přízemí 0–3,4; patro +3,8 (2,8 m); patro +7,0 (3,0 m) | Jako V2 a navíc podkroví +10,4 |
| Okap / hřeben (sedlo 50°) | +10,0 / ≈+14,7 | +10,0 / ≈+14,7 | +11,4 / ≈+16,1 |
| Schody | Schody z etapy 1 zůstanou (±0 → +7,0), spodní 3–4 stupně se stočí do síně | Nové dvouramenné v klínu | Jako V2 a navíc žebříkové schody do podkroví |
| Příjem / sklad | Síň, sklad v klínu a přístavku | Přízemí: síň (příjem) asi 25 m², sklad v klínu a přístavku asi 45 m² | Jako V2 |
| Ubytování | Patro +7,0 | Patra +3,8 a +7,0 | +3,8, +7,0 a podkroví |
| Lůžka (odhad 5 m²/lůžko) | 7–8 | **14–16** | 19–21 |
| Spojení s knihovnou | Okno štítu zůstane oknem do síně | Dveře +3,8 přímo do sálu | Jako V2 |
| Okno věže +11 (12,2–13,6) | Valba na východním konci, výhled přes střechu od ≈4 m | Stejně jako V1 | **Kolize:** valba jen 0,8 m pod parapetem, střecha ve výhledu hned za oknem |
| Proti dnešku mění | Malou Přijímnu, ochoz (krytý), dveře dílny | Navíc nahrazuje schody z etapy 1 | Navíc dominuje vůči patru knihovny |

Kanonická potřeba je běžně 7 osob a krátkodobě až 12 (`ARCHITECTURE.md`, `LORE.md`). V1 pokryje jen běžný stav. V2 pokryje i nejvyšší stav a má rezervu, dokud knihy nezaberou další místa. V3 je zásoba pro pozdější etapu.

**Doporučení V2.** Používá stejný vnější obal jako V1, tedy okap +10,0 jako SZ křídlo. Podlaží jsou ale ve výškách, které už stavba má: +3,8 je podlaha sálu knihovny, +7,0 je ochoz a vstup do věže. Z ložnic se jde suchou nohou do sálu. Kapacita odpovídá kánonu. Proti V3 nekoliduje s oknem Ramonovy světnice.

### 1.4 Střecha a styky (V2, platí i pro V1)

- **Hradba** se stejně jako u knihovny (gotické nadezdění na +8,6) nadezdí z +7,0 na +10,0 jako vnější zeď domu. Sedlová střecha 50° má okap na průčelí i na nadezdění. Voda ze západní plochy odtéká přes hradbu do rokle, tak jako ze západní plochy knihovny.
- **Knihovna:** nad klínem (v 0–58) pokračuje jen jižní plocha střechy jako pult s vysokou hranou u štítu knihovny. Ve štítu bude kamenná okapnice nad přiléhající krytinou. Severní plocha končí na nárožním opěráku krátkou valbou. Úžlabí ústí do nádvoří vedle opěráku. Tento styk je nejcitlivější detail a ověří se v řezu.
- **Věž:** hlavní dům končí štítem na v = 109 s dveřmi na lávku +7,0. Horní část štítu se zavalbí kvůli oknu věže na +12,2. Přístavek má pultovou střechu přiléhající k věži. Její vysoká hrana je nejvýš +5,5, tedy nejméně 1,5 m pod lávkou a prahem věže. Voda odtéká od věže do nádvoří a ve zdivu věže bude oplechování.

### 1.5 Historické obdoby (rešerše 004, `research.md`)

- **Kaltenštejn:** věž s vyvýšeným vstupem asi 6 m a palác při hradbě. Autoři jako možnosti přístupu uvádějí schodiště nebo dřevěný most z úrovně patra. Je to jen dílčí obdoba lávky z patra domu, spojení není doložené.
- **Mokřice:** budova přiléhá dvěma stěnami k jihozápadní hradbě, má zdivo 1,2–1,4 m a nejméně jedno patro. Je to obdoba domu, který využívá hradbu jako stěnu. Naše čelní zeď 0,78 m je proti ní tenká, k ověření.
- **Bezděz, purkrabský palác u velké věže:** jen vizuální orientace.
- `ARCHITECTURE.md` (rešerše 30. 11.): ke vstupu do věže vede schodiště nebo lávka z jiné části hradu, před dveřmi bývá podest.
- **Chybí:** přesná obdoba vstupního domu, který obestaví vyvýšený vstup věže, a doklad odvodnění styku střechy se štítem. Navrhuji krátkou rešerši (codex, effort medium): české a německé hrady, kde palác nebo dům přiléhá k bergfritu a do věže se vchází z jeho patra, s rozměry.

### 1.6 Rozpory a otevřené body

- `LORE.md` (neveřejné počátky) uvádí, že se z kuchyně „postupně stanou hlavní ubikace s kuchyní“. Uživatel 1. 12. určil Přijímnu jako hlavní ubytování etapy 3. Platí poslední rozhodnutí. Master by měl LORE upravit, například „etapy 1–2 v kuchyni, od etapy 3 v Přijímně“, nebo se zeptat uživatele.
- Topení: kánon zná jediný otevřený oheň kromě věže, a to v kuchyni. Zda bude Přijímna vytápěná (krb, kachlová kamna), musí rozhodnout uživatel. Návrh komín nekreslí.
- Jméno: pracovně Přijímna (`DECISIONS.md`).

## 2. SZ křídlo: opěráky

**Tvar** převzatý z knihovny v3 (`LIB_SHELL` + `LF_PAD_Y`): blok 8 × 8 j. (0,96 × 0,96 m) s hlavou +6,2 až +7,0, před ním příložka 7,5 × 5 j. (0,90 × 0,60 m) s hlavou +5,4. Celkem sahá 13 j. = **1,56 m do dvora**. Osy leží na osách pilířů P1–P5, `LW_AX`, rozteč 3,05 m. Volno mezi opěráky je 2,09 m.

| Průchod (průměr kruhu, metoda oddílu 6) | v3 | s opěráky P1–P5 | jen bloky 0,96 m |
|---|---|---|---|
| Brána → studna | 6,64 | **5,08** | 5,68 |
| Brána → dveře skladu | 6,64 | 5,08 | 5,68 |
| Brána → pod věží / dílna | 5,47 | 5,08 | 5,47 |
| Brána → dveře věžička–dvůr (vede polem P1–P2) | 2,45 | **2,09** (bez P1: 2,27) | — |
| Opěrák – studna (nejblíž P1) | — | 7,16 | — |
| Opěrák – sklad (nejblíž P4) | — | 5,32 | — |

Kalibrace: hodnoty pro v3 počítané mou metodou souhlasí s `result.md` (6,64 / 5,47 / 2,45).

**Kolize:**
1. **P1** je 0,36 m od rohu knihovny a vznikla by mezi nimi úzká kapsa. Opěrák navrhuji přizdít k nároží knihovny (spojit). Křídlo dveří z věžičky do dvora by mělo k závěsu 3,37 m, bez kolize.
2. **P5** je 0,69 m od severní hradby a 0,20 m od podpory. Navrhuji přizdít ho jako nárožní opěrák až k hradbě.
3. Nejužší místo trasy od brány leží stejně jako dosud u (97; −254) mezi řadou pilířů a severní hradbou nebo skladem. Klesne o celou hloubku opěráku na 5,08 m, to je pořád dost.
4. Opěráky stojí ve dvoře na terénu. Jejich paty je nutné po opravě 003/fix-3a ověřit proti vrstevnicím.

## 2a. Nižší podloubí ve stylu knihovny

### Společné pro obě varianty (z generátoru knihovny)

- **Rytmus os:** pilíře P1–P5 zůstávají, rozteč je 3,05 m. Odpovídá severním polím knihovny (`BAYS` 5 → 30,25 → 55,5, tj. 3,03 m). Pilíř 0,6 m, světlost pole 2,45 m.
- **Oblouky:** lomené, stlačené. Patka +2,0, vrchol +3,3, vzepětí 1,3 m na 2,45 m. Pod patkou je průchod vysoký 2,0 m.
- **Klenba:** v každém poli podloubí obdélná křížová klenba, osa 3,05 m × 5,3 m. Vrchol +3,4 je stejný jako klenba přízemí knihovny (oddíl 4b: patka +1,8, vrchol +3,4). Patka je o 0,2 m výš kvůli průchodu.
- **Podlaha nad podloubím +3,8** je stejná jako podlaha sálu knihovny. Z věžičky se do ní vstoupí stejně jako do sálu, nové dveře jsou v dříku na +3,8.
- **Opěráky** podle oddílu 2 (tvar knihovny). Teď mají i konstrukční důvod, protože roznášejí tah kleneb podloubí.

### Varianta 2a-A (doporučená): mezipatro +3,8 a patro +7,0, obal beze změny

Náčrt `szk-rez-A.png`.

- Podloubí 0–3,4. Mezipatro +3,8 až trámy +6,6 (světlá výška 2,8 m). Patro +7,0 až koruna +10,0 (3,0 m, jako dnes). Pult 30° s vrcholem ≈+13,9, jako dnes.
- **Okna:** v mezipatře lomená okna tvaru horního patra knihovny, 0,7 m široká: parapet **+4,8** (v jedné linii s parapety oken sálu knihovny), patka +5,8, hrot +6,3. Okna patra se nemění (0,7 m; +8,0 / 9,0 / 9,5). Jedno okno na pole nad sebou, v ose pole.
- **Ochoz +7,0:** zamykací dveře z patra zůstávají. Kroky R1-1b, R1-2 a R1-3 platí dál, jen se rozšíří o mezipatro.
- **Výhoda:** dvě podlaží místo jednoho (sklad knih a studovna) a žádné nové schody. Střecha ani návaznost na ochoz se nemění.
- **Nevýhoda:** fasáda do dvora má tři pásma (podloubí a dvě řady malých oken). S lodí knihovny se shoduje v detailu, ne v proporci.

### Varianta 2a-B: vysoký sál +3,8 až římsa +8,6, řez jako loď knihovny

Náčrt `szk-rez-B.png`.

- Podloubí 0–3,4. Sál od +3,8 po římsu **+8,6** (4,8 m), stejně vysoký jako sál knihovny. Římsa obíhá od knihovny přes roh na křídlo. Pult 30° s vrcholem ≈+12,5, o 1,4 m níž než dnes.
- **Okna** jsou okna sálu knihovny: 1,08 m se sloupkem, parapet +4,8, patka +7,1, hrot +7,9, jedno na pole.
- **Ochoz +7,0:** křídlo nemá podlaží na +7,0. Na ochoz se jde věžičkou (výstup R1-1a), případně vnitřními dřevěnými schody k dnešním zamykacím dveřím v zadní stěně (3,2 m, asi 14 stupňů). Ochoz zůstává na koruně za zadní stěnou.
- **Výhoda:** nejvěrnější kopie lodi knihovny, nižší hmota u nástavby věžičky, sál jako „křídlo knihovny“ z vize.
- **Nevýhoda:** jedno podlaží místo dvou. Ruší podlahu +7,0, takže se mění kroky R1-1b (trasa z patra křídla), R1-2 (čelo +3,8 až střecha) a R1-3 (jiné okno v řezu B–B). Chybí přímý vstup na ochoz.

**Doporučení 2a-A.** Styl knihovny (oblouky, klenby, opěráky, tvar oken) splňuje a přidá podlahovou plochu. Dosavadní práce na R1 zůstane platná. 2a-B volit, pokud uživatel chce, aby křídlo četlo jako druhá loď knihovny se stejnou římsou.

## 3. Úprava `fix-r1.md`

Přepsáno na kroky do 10 minut s uvedenými závislostmi a paralelními větvemi (bod 4 zadání). Pořadí: rozhodnutí uživatele → hrubý tvar (H) → integrace a regenerace → kontrola mastera → detaily R1. Kroky, které nová dispozice mění, jsou označené. Terén se nemění.

## 4. K rozhodnutí uživatele

1. Přijímna: V1, **V2** nebo V3?
2. Podloubí SZ křídla: dnešní výška 6,2 m, **2a-A** nebo 2a-B?
3. Posun dveří a okna dílny asi o 1 m (nutný pro V1–V3)?
4. Nahrazení dřevěných schodů z etapy 1 vnitřním schodištěm (V2, V3)? Ve V1 schody zůstanou.
5. Má být Přijímna vytápěná? Jde o nový oheň v kánonu.
