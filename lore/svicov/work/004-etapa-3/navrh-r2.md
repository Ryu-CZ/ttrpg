# 004 · návrh R2: Přijímna přes celé průčelí, opěráky a nižší podloubí SZ křídla

Designer, 1. 12. 2026. Pro mastera. **Návrh, ne kánon.** Čísla jsou návrhová, kapacity jsou hrubé odhady. Souřadnice jsou v jednotkách náčrtu (1 j. = 0,12 m). Soustava (u, v) je stejná jako v `etapy_zastavby.py`: u podél západní hradby k věži, v do nádvoří. Výšky jsou v metrech nad nádvořím.

Zdroj geometrie: generátor z commitu `0f91615`, spuštěný v kopii mimo repozitář. Terén byl vzat z HEAD. Půdorysy na terénu nezávisí. Výšky terénu u domu jsem neověřoval, protože oprava 003/fix-3a ještě běží. Červené čáry ve vizi mají souřadnice ve výstupu ×4, po přepočtu sedí na generátor.

**Stav po rozhodnutí uživatele (1. 12. 2026):** Přijímna V2 v nižším provedení **N2** (okap +9,1), SZ křídlo **2a-A**, kachlová kamna. Dopracování je v oddílu 5. Oddíly 1–4 zůstávají jako podklad k volbě.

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

## 5. R2b: dopracování po rozhodnutí uživatele

Náčrty: `kontrola/navrh-r2/prijimna-rezy-nizsi.png` (N1, N2 a konec u věže) a `kontrola/navrh-r2/prijimna-pudorys-V2.png` (upraveno: síň, jizba, kamna, komín, pavlač k prevétu). Původní `prijimna-rezy.png` zůstává pro srovnání. Terén z opravy 003/fix-3a je commitnutý (57300d3). Půdorys domu na něm nezávisí.

### 5.1 Nižší obal Přijímny

Úrovně podlaží ±0 / +3,8 / +7,0 zůstávají. Nižší je jen obal: horní podlaží +7,0 je zčásti v krovu nad nadezdívkou. Střecha je sedlová, 50° jako u patra knihovny, s okapem na průčelí i na nadezděné hradbě.

| | N1: okap +8,6 (= knihovna) | **N2: okap +9,1** | V2 z R2 (pro srovnání) |
|---|---|---|---|
| Nadezdívka nad +7,0 | 1,6 m | **2,1 m** | 3,0 m (plné podlaží) |
| Hřeben | ≈+13,3 | **≈+13,8** | ≈+14,7 |
| Užitná plocha ≥2,0 m na +7,0 | 5,20 z 5,87 m šířky (88 %). U obou okapových zdí pás 0,34 m nižší než 2,0 m | **celá šířka 5,87 m** (2,1 m už u zdi) | celá |
| Chodba +7,0 podél hradby (1,2 m) | Musí se odsunout 0,35 m od hradby | Beze změny | Beze změny |
| Pavlač k prevétu nad 1. ramenem | **Kolize:** mezi zdí a otvorem 2. ramene zbývá 0,73 m s výškou ≥2,0 m (cíl 0,9 m) | V pořádku: u zdi 2,2 m | V pořádku |
| Dveře v nadezdění (prevét) | Jen s vikýřem | Dveře 0,7 × 1,8 m pod pozednicí, bez vikýře | Bez omezení |
| Styk s knihovnou | Okap na průčelí navazuje na římsu knihovny +8,6. Hřeben je 1,3 m pod vrcholem štítu knihovny +14,6. | Okap je o 0,5 m výš než římsa knihovny, na nároží je předěl nárožním opěrákem. Hřeben je 0,8 m pod vrcholem štítu knihovny. | Hřeben je téměř u vrcholu štítu |
| Kapacita (odhad 004-A2) | 13–15 | **14–16** | 14–16 |

**Doporučení N2.** Hřeben je o 0,9 m nižší než ve V2 z R2 a celé horní podlaží má podchozí výšku aspoň 2,0 m. Chodba i pavlač k prevétu zůstávají v dosavadních polohách bez vikýřů. N1 drží okap knihovny, ale potřebuje vikýř nad dveřmi prevétu a užší pavlač, nebo přesun prevétu. Jinou výhodu nemá.

**Styk se střechou knihovny (N2).** Dům přiléhá k jižnímu štítu knihovny, střechy se navzájem nedotýkají. Nad klínem stoupá od hradby zlom–ohyb šikmá valba. Podél štítu knihovny je lemování s kamennou okapnicí, od zlomu až k hřebeni. Ten štít dosáhne asi 5 m od zlomu. Na v ≈ 44–58 je krátký úžlabní žlab podél štítu (≈+8,2), vyústěný do nádvoří u nárožního opěráku. Dveře v bývalém okně štítu mají záklenek ≈+5,9, jsou tedy pod žlabem. Jižní konec patra knihovny z etapy 3 stojí 0,7 m za lícem štítu, na druhé straně. Případná okna v něm hledí přes dům, to se ověří v pohledu.

**Konec u věže a okno +12,2 (N2).** Východní konec hlavního domu (v = 109) je **polovalba**: štít do +11,0 s dveřmi 0,9 × 2,05 m na lávku, nad ním valba k hřebeni +13,8. Štít je 1,2 m pod parapetem okna věže. Valba se v úrovni parapetu nachází asi 3,2 m od okna. Okno tak má výhled na oblohu nad střechou, výhled dolů zakrývá střecha (výškový úhel k hřebeni asi 21°). Plná valba by nedovolila dveře na lávku bez vikýře.

### 5.2 Schodiště a souvislá trasa

Dům nahrazuje dřevěné schody z etapy 1. Trasa (souřadnice s, v soustavy `_sp` dřevěných schodů; s = 0 u ohybu hradby):

1. Nádvoří → hlavní dveře v čele, v 70–79 (posunuto kvůli nárožnímu opěráku knihovny, který sahá do v ≈ 66) → **síň**.
2. **1. rameno** ±0 → +3,8: s 8 → 40, 16 stupňů po 0,24 m, nášlap ≈0,26 m, šířka 1,0 m. Stropní otvor v podlaze +3,8 nad ramenem je v úseku s 20–40, podchozí výška ≥2,0 m.
3. **Podesta +3,8** (s 40–49) u štítu knihovny → dveře do sálu knihovny (bývalé okno štítu) a do ložnic +3,8.
4. **2. rameno** +3,8 → +7,0: s 40 → 12, 14 stupňů po 0,23 m. Otvor v podlaze +7,0 je v úseku s 12–33. Nad ramenem je krov, u hlavy schodů podchozí výška ≈2,9 m.
5. **Horní podlaží +7,0** (ložnice) a **chodba +7,0** (1,2 m) podél hradby od hlavy schodů po štít v = 109, asi 6,8 m. U komína se chodba na délce asi 1,5 m posune o 0,6 m do domu, šířka zůstává 1,2 m.
6. **Lávka** asi 2,2 m, odnímatelná, k úzkým dveřím věže se závorou. Od hlavy schodů ke dveřím věže je to asi 9 m, stejně jako v etapě 1.
7. **Prevét:** z hlavy schodů pavlačí +7,0 nad 1. ramenem asi 2,9 m (s 12 → 36), šířka 1,0 m, výška ≥2,2 m (N2). Dveře v nadezdění 0,7 × 1,8 m. Prevét zůstává na místě z etapy 1.

Trasa je souvislá: nádvoří → +3,8 → +7,0 → věž, a z +7,0 k prevétu. Na každém úseku je šířka ≥0,9 m (schody a pavlač 1,0 m, chodba 1,2 m). Podchozí výška ≥2,0 m s jedinou výjimkou: dveře prevétu mají 1,8 m (u latríny přijatelné). Ochoz SZ hradby je dál dostupný věžičkou (R1-1a). Přijímna obsluhuje +7,0 jen na JZ hradbě.

### 5.3 Kachlová kamna (etapa 3, v další etapě se odstraní)

- **Dispozice přízemí:** příčná zeď na v ≈ 86 dělí **síň** (západ, se vstupem a schodištěm, v ≈ 50–86) od **jizby** (východ, v 86–109, asi 18 m², vytápěná denní místnost). Patra +3,8 a +7,0 jsou ložnice, prohřívá je těleso komína.
- **Kamna** stojí v jizbě u hradby hned za příčnou zdí, půdorys asi 1,1 × 1,1 m, výška asi 1,9 m, na kamenné podezdívce. **Přikládá se ze síně** otvorem v příčné zdi, takže jizba zůstává bez kouře.
- **Komín** stojí na straně síně u hradby (v ≈ 79,5–85,7), průřez asi 0,75 × 0,6 m. Vede podlažími +3,8 a +7,0 výměnami trámů a střechou v rámu u okapu jižní plochy. Hlava je ≈+14,4, tedy 0,6 m nad hřebenem.
- **Pozdější odstranění:** komín stojí samostatně na vlastním základu, přisazený k hradbě, ne provázaný s ní ani s nadezděním. Rozebere se shora dolů, otvory ve stropech a ve střeše se zaplátují a hradba zůstane nedotčena.
- **Odstup od knih:** od jižních dveří knihovny asi 8–9 m, od štítu knihovny nejméně asi 6 m, mezi nimi je příčná zeď a síň. Skladem knih ani podestou u štítu komín neprochází.
- **Riziko:** hlava komína je asi 5,4 m od dveří věže a 0,8 m nad horní hranou okna věže +13,6. Při severozápadním větru může kouř táhnout k oknu Ramonovy světnice. Pokud to bude vadit, posunout komín k příčné zdi dál od věže (v ≈ 70).
- **Historický doklad:** kachlová kamna jsou na českých hradech obecně doložena nálezy kachlů. Konkrétní obdobu s přikládáním ze síně jsem neověřoval, je to úkol pro rešerši.

### 5.4 Okna Přijímny (návrh pro řezy a pohled)

- Do nádvoří (čelo v 58–109): přízemí jen dveře a jedno malé okno jizby 0,5 × 0,9 m, parapet +1,5. Podlaží +3,8: dvě lomená okna 0,7 m (+4,8 / 5,8 / 6,3), jedno nad síní a jedno nad jizbou. Podlaží +7,0: dvě okna 0,7 m (+7,9 / 8,4 / 8,8), hrot je 0,3 m pod okapem.
- Přístavek: jedno malé okno 0,5 × 0,9 m.
- Klín u štítu: světlo shora ze schodiště a z podesty. Volitelně jedno úzké okno 0,3 m v nadezdění hradby nad srázem.

### 5.5 SZ křídlo 2a-A

Beze změny proti oddílu 2a: nižší podloubí s oblouky +2,0 / +3,3 a křížovou klenbou do +3,4, mezipatro +3,8 (okna 0,7 m: +4,8 / 5,8 / 6,3), patro +7,0 a obal jako dnes. Opěráky mají tvar knihovny (1,56 m), P1 a P5 jsou přizděné. Do mezipatra se vchází nově dveřmi z dříku věžičky na +3,8 (R1-1c). Náčrt `szk-rez-A.png`.

### 5.6 Otevřené

- Výška pozednice N2 (+9,1) a sklon 50° jsou návrh. Při jiném sklonu se hřeben posune (40° → ≈+12,5).
- Statika čelní zdi 0,78 m pro tři podlaží (004-A4) a založení komína nejsou ověřené.
