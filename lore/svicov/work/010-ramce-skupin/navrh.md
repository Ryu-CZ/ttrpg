# 010 — rámečky skupin náhledů ve v4 (návrh designéra)

Návrh, ne kánon. Výchozí stav: v4 po 009 (varianta A), sha `dd2b4d55f35b…`. Všechny souřadnice jsou v konečných jednotkách (SC = 4), stejně jako v 009.

## 1. Zdroje

### Ověřené (text jsem přečetl)

| # | Zdroj | Co v něm je |
|---|---|---|
| V1 | ISO 5457:1980 *Technical drawings — Sizes and layout of drawing sheets*, ukázka: https://cdn.standards.iteh.ai/samples/11505/a39b0eed90574bcc810a1a83d974e3e6/ISO-5457-1980.pdf | Čl. 6.3: rám vymezující kreslicí plochu má být „continuous lines of 0,5 mm minimum thickness“. Čl. 10: síť souřadnic „to permit easy location on the drawing of details“. Rám je tu rám **listu**, ne skupiny. |
| V2 | ISO 128-24:1999 *Lines on mechanical engineering drawings*, ukázka: https://cdn.standards.iteh.ai/samples/29095/b2e50c3f669649ae9387373c7a73346d/ISO-128-24-1999.pdf | Tab. 1: čára 01.1 (plná tenká) má použití .12 „framing of details“. Čára 05.1 (tenká čerchovaná se dvěma tečkami) má použití .8 „framing of particular fields/areas“. Čára 02.1 (čárkovaná tenká) má použití .1 „hidden edges“. Čl. 5: dvě tloušťky čar „should be 1:2“. Poznámka a: „use only one type of line on one drawing“. |
| Z1–Z4 | Zdroje z návrhu 009 (ISO 5456-2, NPÚ 2004, Castle Campbell, Crichton Castle) | Rámeček kolem skupiny pohledů v nich **není**. Ani jeden nemá nadpis vsazený do čáry. Skotské zprávy dávají každý obrázek na zvláštní stranu. |

### Nenalezeno

- **Nadpis přerušující čáru** (fieldset, „––––Etapa 4––––“) jsem v žádném ověřeném výkresovém zdroji nenašel. Je to zvyk z formulářů a webu (HTML `<fieldset>`/`<legend>`), ne z výkresových norem.
- **US NCS / UDS, Modul 2 (Sheet Organization):** dělí kreslicí plochu na moduly. K dispozici byly jen sekundární výtahy, primární text ne, proto se o něj neopírám.

### Co z toho vyvozuji (vlastní výklad)

1. **Rám náhledu a rám skupiny se musí lišit.** Náhledy už mají plnou tenkou čáru, což odpovídá 01.1.12 „framing of details“. Norma má pro orámování oblasti jinou čáru (05.1.8).
2. **Čáru 05.1 v Excalidraw udělat nejde.** Umí jen `solid`, `dashed` a `dotted`. Čárkovaná je podle V2 skrytá hrana a mapa ji tak používá (přes 130 čárkovaných čar, např. původní koruna). Tečkovaně se kreslí vyvýšený vstup (etapa 0, README nástrojů). Obojí by se pletlo.
3. **Proto plná čára, odlišená tónem a tloušťkou:** šedá #868e96 tloušťky 2 proti černé #1e1e1e tloušťky 1 u náhledů. Poměr tlouštěk 1 : 2 je podle V2 čl. 5. Šedou plnou čáru tloušťky 2 mapa nepoužívá.
4. **Nadpis v čáře** je volba uživatele a žádný zdroj mu neodporuje. Ušetří pruh nad skupinou a nadpis se nedá přiřadit špatné skupině. Doporučuji ho, i když norma pro něj žádný doklad nedává.

## 2. Zhodnocení variant

| Varianta | Verdikt | Důvod |
|---|---|---|
| **A. Plný rám #868e96, tl. 2, nadpis v horní čáře** | **doporučuji** | Liší se od rámů náhledů a od čar mapy. Nadpis je pevně u skupiny. Do 1 prvku čáry + přesunutý nadpis. |
| B. Čárkovaný rám | ne | Čárkovaná čára je v ISO 128-24 i v mapě skrytá hrana (V2 02.1). |
| C. Jen podklad #f8f9fa | ne | Zdroj jsem nenašel. Při černobílém tisku zmizí nebo udělá šedý pruh. Hlavně by musel ležet **pod** obsahem: nový prvek s indexem za `bQNVVVVZ` se kreslí navrch a zakryl by náhledy. Vložení na začátek pole by porušilo pravidlo indexů z 009. |
| D. Plný rám, nadpis nad rámem (bez přerušení) | záložní | Funguje, ale stojí další pruh asi 96 j. na skupinu a nadpis vypadá jako titulek prvního náhledu. |

## 3. Styl (varianta A)

- **Rám skupiny:** jedna čára `line`, `strokeColor` #868e96, `strokeWidth` 2, `strokeStyle` solid, `roughness` 0, `backgroundColor` transparent. Otevřený lomený tvar o 6 bodech, mezera v horní hraně je pro nadpis:
  `(xT + wT + 16, top) → (right, top) → (right, bottom) → (left, bottom) → (left, top) → (xT − 16, top)`.
- **Nadpis:** stávající texty `e4-skupina-{01,2,3,4}-t` (size 40, fontFamily 5, #1e1e1e, zarovnání vlevo) se **přesunou**, ne nahradí.
  - Svisle: střed výšky leží na horní čáře, tedy `y = top − h/2` (h = 50, takže `top − 25`).
  - Vodorovně: `xT = left + 48`.
  - Samostatné nadpisy nad skupinou tím zanikají.
- **Přerušení čáry dělá geometrie** (mezera 16 j. na každé straně textu), ne bílé pozadí textu. Na vykreslení pozadí textu v exportu nespoléhat.
- **Šířka textu `wT`:** builder ji vezme z prvku, který vrací `text_el`. Ve v4 je „Etapa 0–1“ 198 j., „Etapa 2/3/4“ 154 j.

## 4. Mapa jako pátá skupina: ano, „Půdorys“

- **Proč rámovat:** bez rámu by mapa byla jediné pole bez hranice a mezery by se měřily jednou k rámu, jednou k obalu čar.
- **Rám:** stejný styl a stejný odstup od obalu mapy jako u ostatních skupin.
- **Nadpis:** v čáře „Půdorys“, text `e4-skupina-m-t`. Vnitřní titulek `leg-titul` a legenda zůstávají beze změny.
- **Mapa se nehýbe.** Rám jen obalí obal mapy (−912, −1832)–(1720, 3524).

## 5. Odsazení a nové polohy

> **Nahrazeno oddílem 8.8** (P = 80, G = 128, nadpisy 64, sloučení a zmenšení rámů). Tabulky níže platí jen pro rámy skupin bez kroku 010a.

### Pravidla

- **P = 64**: vnitřní okraj, od obalu rámečků náhledů (u mapy od obalu všech jejích prvků) k čáře skupiny. Nadpis zasahuje 25 j. dovnitř a od obsahu zbývá 39 j.
- **G = 112**: mezera mezi čarami skupin, včetně rámu mapy. Nadpis vyčnívá 25 j. nad čáru, takže od nadpisu k sousednímu rámu zbývá nejméně 87 j. (≥ 80).
- **Posun skupin:** každá skupina se posouvá jedním vektorem vůči cílům 009. Uvnitř skupiny se nic nemění.

### Vektory skupin

| Skupina | Vektor (dx, dy) | Rám skupiny (čára) | Nadpis (x, y) |
|---|---|---|---|
| 0–1 | (0, −184) | (−976, −4424)–(216, −2008) | (−928, −4449) |
| 2 | (+184, −184) | (328, −4424)–(1964, −3216) | (376, −4449) |
| 3 | (+364, −184) | (2076, −4424)–(6840, 1992) | (2124, −4449) |
| 4 | (0, +88) | (−976, 3700)–(6280, 6884) | (−928, 3675) |
| Půdorys | (0, 0) | (−976, −1896)–(1784, 3588) | (−928, −1921) |

### Nové levé horní rohy rámečků náhledů

Vznikly jako cíl 009 + vektor skupiny.

| Rámeček | Skupina | Cíl 009 | Nový cíl |
|---|---|---|---|
| t-ramec | 0–1 | (−912, −4176) | (−912, −4360) |
| v-ramec | 2 | (208, −4176) | (392, −4360) |
| r-ramec | 3 | (1776, −4176) | (2140, −4360) |
| u-ramec | 3 | (1776, −3120) | (2140, −3304) |
| c-ramec | 3 | (1776, −1984) | (2140, −2168) |
| g-ramec | 3 | (1776, −688) | (2140, −872) |
| s-ramec | 3 | (3340, −4176) | (3704, −4360) |
| k-ramec | 3 | (3340, −3020) | (3704, −3204) |
| j-ramec | 3 | (3340, −1244) | (3704, −1428) |
| q-ramec | 3 | (4904, −4176) | (5268, −4360) |
| w-ramec | 3 | (4904, −2560) | (5268, −2744) |
| x-ramec | 3 | (4904, −1144) | (5268, −1328) |
| y-ramec | 3 | (4904, 952) | (5268, 768) |
| e4-p2-ramec | 4 | (−912, 3676) | (−912, 3764) |
| e4-c5-ramec | 4 | (224, 3676) | (224, 3764) |
| e4-t1-frame | 4 | (1600, 3676) | (1600, 3764) |
| e4-pohled-dvur-ramec | 4 | (3896, 3676) | (3896, 3764) |
| e4c-ramec | 4 | (−912, 5172) | (−912, 5260) |
| d-ramec | 4 | (783, 5172) | (783, 5260) |
| e4-pohled-predhradi-ramec | 4 | (2279, 5172) | (2279, 5260) |

### Kontrola (skriptem nad v4)

- **Mezery mezi rámy skupin:**
  - 0–1/2, 0–1/Půdorys, 2/3 a 4/Půdorys mají přesně 112.
  - 3/Půdorys má 292.
  - Ostatní dvojice mají přes 1000.
- **Nadpisy:** nejmenší odstup nadpisu od cizího rámu je 87 (nadpisy 4 a Půdorys).
- **Prvky mimo pole:** mimo mapu a mimo rámečky náhledů není žádný prvek kromě nadpisů skupin.
- **Obal plátna:**
  - Bude (−976, −4449)–(6840, 6884), tj. 7816 × 11 333 j., poměr 1,45.
  - Po 009 je (−912, −4272)–(6412, 6732), tj. 7324 × 11 004.
  - Šířka roste o 492 j. kvůli rámu skupiny 2 a mezeře u skupiny 3.

## 6. Pravidla pro buildera

> Pro krok 010a platí čísla z oddílu 8.8 a pravidla 8.9; níže zůstává obecný postup (hák, indexy, přiřazení prvků).

1. **Rozsah změn:**
   - Měnit jen `maps/nastroje/etapa4_rozlozeni.py` (hák `POST_LAYOUT`). `draw.py` už hák volá.
   - Soubory v1–v3 a jejich sha se nemění. Výkres se nekreslí ručně.
2. **Posun:**
   - Přidej `_E4_GROUP_SHIFT = {"01": (0, -184), "2": (184, -184), "3": (364, -184), "4": (0, 88)}`.
   - V `POST_LAYOUT` přičti vektor k cíli 009 (`tx + dx`, `ty + dy`, obojí × `scale`) při výpočtu `regions` i při umístění `e4c-ramec`.
   - Čísla v `_E4_LAYOUT` nech, jak jsou, ať jde 009 dohledat.
   - Přiřazení prvků k rámečkům zůstává podle skutečného obalu bodů (009, oddíl 8).
3. **Nadpisy:**
   - Čtyři stávající `e4-skupina-*-t` dostanou polohu podle oddílu 3.
   - `y` je horní čára rámu − 25, ne cíl − 96.
4. **Nové prvky:**
   - Přidej 5 rámů `e4-skupina-{01,2,3,4,m}-ramec` jako `line` podle oddílu 3.
   - Přidej 1 text `e4-skupina-m-t` „Půdorys“.
   - Rám se počítá z obalu cílových rámečků skupiny ± 64. U mapy je obal (−912, −1832)–(1720, 3524) ± 64.
5. **Indexy:**
   - Nové prvky přidávej až na konec, za stávající texty skupin.
   - Pořadí `e4c-ramec` = poslední + „V“, texty „W–Z“ zůstávají. Pak `e4-skupina-m-t`, pět rámů, s příponami navazujícími nad „Z“ (např. „ZV“, „ZW“, …).
   - Indexy musí zůstat vzestupně seřazené, assert v `draw.py` musí projít.
   - Nic nevkládej na začátek pole.
6. **Hotový výstup:**
   - Prvků bude 7022 + 6 = 7028.
   - Znovu vyrenderuj PNG v4 a aktualizuj sha v4 v `maps/nastroje/README.md`.
7. **Kontrola:**
   - Skriptem ověř mezery ≥ 112 mezi rámy skupin a ≥ 80 od nadpisů k cizím rámům.
   - Ověř, že žádný rámeček náhledu není blíž než 64 k čáře své skupiny.

## 7. Kontrolní seznam pro reviewera

- [ ] v1–v3 a jejich sha beze změny. Změna jen v `etapa4_rozlozeni.py` (+ README sha, PNG v4).
- [ ] Mapa (−912, −1832)–(1720, 3524) se nepohnula, `leg-titul` a legenda na místě.
- [ ] 20 rámečků náhledů na nových cílech z tabulky v oddíle 5, obsah každého se posunul s ním (počty prvků jako v 009, oddíl 8).
- [ ] 5 rámů skupin: #868e96, tl. 2, plné, roughness 0, průhledné. Přerušení v horní čáře sedí na šířku textu ± 16.
- [ ] Nadpisy „Etapa 0–1“, „Etapa 2“, „Etapa 3“, „Etapa 4“, „Půdorys“: size 40, fontFamily 5, #1e1e1e. Na čáře svého rámu, 48 j. od levého rohu.
- [ ] Mezery mezi rámy skupin ≥ 112 (≥ 80 v každém případě), nadpis k cizímu rámu ≥ 80, nic se nepřekrývá.
- [ ] Obal plátna (−976, −4449)–(6840, 6884), ± zaokrouhlení.
- [ ] Indexy vzestupné, 7028 prvků, žádný nový prvek pod obsahem ani přes obsah.
- [ ] V PNG je rám skupiny na první pohled jiný než rám náhledu. Rozhodne oko, ne norma.

## 8. Čitelnost a vedení oka (brief-2, včetně dodatků 1–3)

Vycházím z v4 po 009 (sha `dd2b4d55f35b…`), z náhledu `maps/svicov-plan-v4-etapa4-nahled.png` (4431 × 6639 px, RS = 0.6) a ze zvětšených výřezů (SZ křídlo, příčný řez; levý horní roh mapy).

### Jak převádím jednotky na pixely a milimetry

- **Náhled PNG:** 4431 px / 7324 j. = **0,605 px/j.**
- **Celý list na šířku obrazovky** (1920 px, plátno 7944 j.): asi 0,24 px/j.
- **Tisk celého listu na A0 na výšku** (1189 mm / 11 333 j.): 0,105 mm/j.

### 8.1 Zdroje k dodatkům 2 a 3

Bez blogů a fór. Stav u každého zdroje:
- **ověřeno**: text jsem četl;
- **sekundární**: o zdroji vím jen zprostředkovaně;
- **nenalezeno / nečteno**: zdroj jsem nenašel, nebo se nedal stáhnout.

| # | Zdroj | Stav | Konkrétní místo (citace) |
|---|---|---|---|
| S1 | ISO 5455:1979 *Technical drawings — Scales*, ukázka: https://cdn.standards.iteh.ai/samples/11500/dc0452907ab547f5aee36c22006aa275/ISO-5455-1979.pdf | ověřeno | Čl. 5.3: „Details that are too small for complete dimensioning in the main representation shall be shown adjacent to the main representation in a separate detail view (or section) which is drawn to a larger scale.“ Čl. 4.2: další měřítka se píšou „adjacent to … the reference letter of a detail view (or section)“. |
| S2 | ISO 128-30:2001 *Basic conventions for views*, ukázka: https://cdn.standards.iteh.ai/samples/3939/89f3a9b058fa4f7180c3e32444cb67b2/ISO-128-30-2001.pdf | ověřeno | Čl. 4: označený pohled má velké písmeno opakované u šipky směru pohledu a „The designated views may be located irrespective of the principal figure“. Čl. 5: „limit the number of views … to the minimum necessary“ a „avoid unnecessary repetition of a detail“. Čl. 6.1: rysy, které nezaslouží celý pohled („not meriting a full view“), lze ukázat částečným pohledem. |
| S3 | NPS: *Recording Historic Structures and Sites with HABS Measured Drawings*, prosinec 2008 (oddíl 5.9.3 aktualizován 2020): https://www.nps.gov/subjects/heritagedocumentation/upload/HABS-Guidelines-Measured-Drawings_508.pdf | ověřeno | viz rozpis pod tabulkou |
| S4 | NPÚ 2004 (Z2 z 009), s. 16, čl. 2.1.3 | ověřeno | „Základní zaměření stavby v měřítku 1 : 50 by mělo být doplněno zobrazením alespoň základních charakteristických či významných detailů ve větších měřítcích dle povahy detailu.“ |
| V1, V2 | ISO 5457, ISO 128-24 (oddíl 1) | ověřeno | rám listu; 01.1.12 „framing of details“, 05.1.8 „framing of particular fields/areas“ |
| Z3 | Kirkdale, Castle Campbell 2016 (stáhl jsem znovu, 4 strany) | ověřeno, k tématu nic | Každý obrázek a fotografie (Plate) má vlastní stranu a titulek. Detaily jsou fotografie („Fireplace 017 (detail of base)“). Výkresové pole s několika detaily tam není. |
| — | Historic England, *Understanding Historic Buildings* (HEAG099, 2016) a *Metric Survey Specifications* | nečteno (403) | Víme jen, že existují. Nic z nich nevyvozuji. |
| — | HAER a HALS Drawing Guidelines (NPS) | nečteno | Stejná řada jako S3; nestahoval jsem je. |
| — | Historic Environment Scotland, pravidla pro sestavu výkresového listu | nenalezeno | — |
| — | NPÚ pasporty a metodika SHP 2015, ČSN 01 3420 | nečteno | V 009 CAPTCHA, normu jsem nehledal. |
| — | US NCS / UDS (z oddílu 1) | jen sekundární | Vyřazuji, nesplňuje dodatek 3. |

**Co v S3 (HABS) stojí:**
- **2.1.4:** detaily „sketched separately … at a larger scale and referenced appropriately“.
- **3.6.1:** detaily musí být „clearly and systematically referenced to their appropriate location(s) on the plan, elevation, and section“.
- **Měřítka:**
  - 5.2.5: půdorysy a pohledy ve stejném měřítku, řezy všechny v jednom měřítku.
  - 5.2.8: „Avoid the use of too many different scales“.
- **Pořadí:**
  - 5.3.1: „Site Plan, Plans, Elevations, Sections, and Details“.
  - 5.3.3: nižší podlaží vpravo nebo pod vyšším.
  - 5.3.4: pohledy postupně ve směru nebo proti směru hodin.
  - 5.3.6: jediný půdorys „positioned below the elevation“.
- **Rozvržení listu:**
  - 5.4.1: „balanced, symmetrical layout“.
  - 5.4.2: „Avoid excessive amounts of white space … the blank areas may be filled with details and profiles appropriate to the section“.
  - 5.4.3: nepřeplňovat a list má zůstat „perfectly legible when reduced to 8 ½" x 11"“.
- **Písmo:**
  - 5.6.1: jeden font.
  - 5.6.2: titulky 1/4", ostatní text 1/8", tedy poměr 2 : 1.
- **Popis výkresů:**
  - 5.7.1: každý výkres na listu má titulek a měřítko.
  - 5.7.2: výkresy ve stejném měřítku na jednom listu sdílí jedno měřítko.

### 8.2 Co vidí čtenář dnes (měřeno)

1. **Vstupní bod.**
   - **Co oko chytí první:** největší tmavou plochu, tedy mapu se zdivem, barevnými vrstevnicemi a nápisem „věž“ (size 80 → 48 px v PNG). Nadpisy skupin mají size 40 → 24 px, polovinu.
   - **Kam pak:** podle čtení zleva doprava jde oko vlevo nahoru na „Etapa 0–1“, dál doprava přes etapu 2 do etapy 3.
   - **Pořadí 0–1 → 2 → 3 → 4 sedí.** Návrat z konce etapy 3 (vpravo dole na úrovni mapy) na začátek etapy 4 (vlevo dole) je jeden dlouhý skok, asi 7300 j. vodorovně. To je běžný návrat řádku a nevadí, pokud je etapa 4 zřetelně označená.
2. **Sloupce proti řadám.**
   - Etapa 3 se čte po sloupcích a sloupce jsou ve skutečnosti budovy: Knihovna (r, u, c, g), Věžička (s, k, j), SZ křídlo + Rychta (q, w | x, y).
   - Etapa 4 se čte po řadách a řady jsou celky: jádro a východní křídlo (p2, c5, T1, dvůr), předhradí a vjezd (e4c, d, předhradí).
   - **Nesjednocovat.** Sloupce sedí na stejně široké náhledy (1508 j.), řady na náhledy proměnlivé šířky a podobné výšky. Pravidlo pro čtenáře zní stejně v obou etapách: **podskupina po podskupině zleva doprava; uvnitř podskupiny půdorys → řez → pohled** (S3 5.3.1 a Z2 z 009).
   - **Co chybí:** podskupiny nejsou vidět. Mezi SZ křídlem a Rychtou je stejná mezera 56 j. jako mezi dvěma řezy knihovny.
3. **Hierarchie písma.**

   | Úroveň | size | PNG 4431 px | celý list na 1920 px | A0 (mm) |
   |---|---|---|---|---|
   | nadpis skupiny (dnes) | 40 | 24 px | 9,7 px | 4,2 |
   | titulek náhledu | 20–28 (většinou 24) | 12–17 px | 5–7 px | 2,1–2,9 |
   | podtitulek / popisky | 12,8–14,4 | 7,7–8,7 px | 3,1–3,5 px | 1,3–1,5 |
   | nejmenší popisky (e4c) | 9,6–11,2 | 5,8–6,8 px | 2,3–2,7 px | 1,0–1,2 |
   | „věž“ v mapě | 80 | 48 px | 19 px | 8,4 |

   - **Titulek a popisky** mají poměr 24 : 12,8 ≈ 1,9, což odpovídá HABS 5.6.2 (2 : 1).
   - **Nadpis skupiny a titulek** mají jen 1,7 : 1. Nadpis je navíc menší než popisy v mapě („věž“ 80, „brána“ 36–41). Při pohledu na celý list proto nadpisy etap nevedou.
   - **Tisk:** popisky v tisku celého listu nevyjdou, A0 dává 1,3 mm. List je obrazovkový a čte se ve dvou zoomech: celek, pak náhled. HABS 5.4.3 (čitelnost po zmenšení na Letter) tu nesplníme a nemá smysl to předstírat.
4. **Prázdnota a hustota.** Volné plochy po 009:
   - nad mapou pod etapou 2: 1508 × 1264 j.;
   - vpravo od mapy pod etapou 3: 4636 × 1468 j. Sloupce etapy 3 končí nestejně: Knihovna na +312, Věžička na −324, SZ+Rychta na +2112;
   - uvnitř náhledů nevyužité pravé okraje: předhradí 916 j. (35 % plochy rámu kresbou), dvůr 591, d 213 a dole 255, e4c dole 263, p2 vpravo 200;
   - g (jižní štít) má kresbou 17 % plochy.
5. **Vazba mapa ↔ náhledy.**
   - **Co je v mapě:** jen značky řezů **A** (knihovna, r) a **B** (SZ křídlo, q).
   - **C–C** (kuchyně) a **D–D** (vjezd) nemají stopu řezu v mapě ani ve výřezech p2 a e4c.
   - **E–E′** je jen ve výřezu půdorysu T1, což S2 čl. 4 připouští.
   - **Pohledy** (7: v, c, w, y, dvůr, předhradí, s) nemají v mapě šipku ani písmeno. S2 čl. 4 přitom volné umístění pohledu podmiňuje písmenem u šipky směru pohledu.
   - **Odkazy:** jediný slovní odkaz v mapě je `e2-vez-t` („viz pohled z nádvoří SZ křídlo, etapa 3“).
6. **Šum.**
   - **Velikosti písma:** v náhledech je 20 různých (9,6–28) a titulky mají 20, 24, 25,6 i 28.
   - **Titulky** mají tři různé formáty: „Knihovna, etapa 3: příčný řez“, „C–C | příčný řez kuchyní“, „D–D | Vjezd • etapa 4“. Slova „etapa 3/4“ v titulku opakují nadpis skupiny.
   - **Měřítko:** k (Věžička) nemá žádné, proti S3 5.7.1.
   - **Barvy:** mapa a některé náhledy nejsou černobílé (vrstevnice, řeka, cesta, oranžová trasa v s, hnědé dřevo v c5). Je to záměr dřívějších etap a v 010 to neřeším.
   - **Rámečky v rámečcích:** dnes nejsou. Po zavedení rámů skupin vzniknou dvě úrovně (skupina → náhled) a třetí už nepřidávat.

### 8.3 Podskupiny (dodatek 1)

**Doporučení:** podskupiny ano, ale bez vlastních rámečků a bez vlastních nadpisů. Vyznačit je:
- **mezerou:** 112 j. mezi podskupinami, 56 j. uvnitř. To je vlastní výklad (blízkost), žádný zdroj to nepředepisuje;
- **jménem objektu na začátku titulku** každého náhledu. Etapa 3 ho už většinou má („Knihovna, …“, „SZ křídlo, …“, „Rychta, …“).

Třetí úroveň rámů by byla šum (8.2 bod 6) a nic nového neřekne.

| Etapa | Podskupina (pořadí) | Náhledy |
|---|---|---|
| 3 | Knihovna | r, u, c (+ detail g) |
| 3 | Věžička | s, k (+ j jako část C) |
| 3 | SZ křídlo | q, w |
| 3 | Rychta | x, y |
| 4 | Jádro a východní křídlo | p2, c5, T1, dvůr |
| 4 | Předhradí a vjezd | e4c, d, předhradí |

Vjezd jako samostatnou podskupinu nedoporučuji. Je to jediný řez a stojí uprostřed řady předhradí v pořadí půdorys → řez → pohled.

### 8.4 Pravidlo: vlastní rám, detail bez rámu, nebo sloučení (dodatek 2)

Vlastní výklad, opřený o zdroje v závorce:

1. **Vlastní rám** dostane samostatný výkres (půdorys, řez, pohled) jednoho objektu, který čtenář hledá sám o sobě, nebo který má vlastní značku v mapě (S3 5.7.1 „each individual drawing“; S2 čl. 4).
2. **Detail bez rámu uvnitř rámu příbuzného výkresu** je nákres, který jen vysvětluje část jiného výkresu, často ve větším měřítku (S1 čl. 5.3 „adjacent to the main representation“; S3 5.4.2 „details … appropriate to the section“; S4 s. 16).
   - Dostane písmeno, krátký titulek ve velikosti podtitulku (14,4) a vlastní měřítko, pokud se liší (S1 čl. 4.2).
   - Hlavní výkres na něj má mít odkaz (S3 3.6.1).
3. **Sloučení do jednoho rámu** (části A, B, C jako dnes v k): víc výkresů téhož objektu, které se čtou spolu (S3 5.3.6, 5.4.1).
4. **Rám = obsah + 56 j.** (vlastní výklad, S3 5.4.2 proti zbytečné bílé ploše). Výjimka: sloupce etapy 3 drží šířku 1508, aby lícovaly.
5. **Neslučovat**, když nákres má vlastní stopu řezu (A–A … E–E′), nebo když by se vzdálil od svého hlavního výkresu.

**K příkladu z dodatku 2:** jižní štít knihovny je `g-ramec` (140 prvků, kresba 17 % plochy). `j-ramec` (46 prvků) je „Řez schodištěm věžičky“. Řeším oba.

| Náhled | Rozhodnutí | Rozměr před → po | Jak (cena) |
|---|---|---|---|
| t Věž | vlastní rám (řez nad půdorysem, S3 5.3.6) | 1064×2288 → beze změny | — |
| v Knihovna e2 | vlastní rám | 1508×1080 → beze změny | — |
| r Knihovna A–A | vlastní rám | 1508×1000 → beze změny | — |
| u Knihovna, za sev. štítem | vlastní rám | 1508×1080 → beze změny | — |
| c Knihovna, pohled z nádvoří | vlastní rám, **pojme detail g** | 1508×1240 → 1508×2296 | Prodloužit body rámu c dolů. |
| g Jižní štít, svislý řez | **detail bez rámu v c** | 1508×1000 → 0 (obsah 961×944 zůstane) | Obsah jen vektorem (stojí už pod c). Rám g ve v4 vypustit, titulek → „Detail: jižní štít, svislý řez“ size 14,4. Do 010b: značka v c a kontrola měřítka. |
| s Věžička, podélný náčrt | vlastní rám | 1508×1100 → beze změny | — |
| k Věžička z ochozu | vlastní rám, **pojme j jako část C** | 1508×1720 → 1508×2696 | Prodloužit body rámu. Chybí měřítko (do 010b). |
| j Řez schodištěm věžičky | **část C v k** | 1508×920 → 0 (obsah 1430×804) | Obsah vektorem (stojí pod k). Rám j vypustit, titulek → „C. Řez schodištěm věžičky“ size 14,4. Měřítko 1 m zůstává u části C. |
| q SZ křídlo B–B | vlastní rám (stopa B v mapě) | beze změny | — |
| w SZ křídlo, pohled | vlastní rám | beze změny | — |
| x Rychta, řez | vlastní rám | beze změny | — |
| y Rychta, pohled | vlastní rám | beze změny | — |
| p2 2. patro nad jádrem | vlastní rám, zmenšit | 1080×1360 → 936×1324 | Jen body rámu. |
| c5 C–C | vlastní rám (stopa C chybí, 010b) | 1320×920 → beze změny | — |
| T1 (půdorys, E–E′, detail parapetu) | vlastní rám. Detail parapetu už je bez rámu (pravidlo 2 splněno). | 2240×1440 → beze změny | — |
| dvůr, pohled | vlastní rám, zmenšit | 2320×840 → 1785×840 | Jen body rámu. |
| e4c předhradí (2 půdorysy) | vlastní rám (sloučení už je) | 1639×1270 → 1639×1063 | Jen body rámu. Pořadí přízemí vlevo, patra vpravo je proti S3 5.3.3 (nižší vpravo/dole). Neměním, české čtení zleva doprava od přízemí je srozumitelné. |
| d D–D + detail stájí | vlastní rám. Detail je bez rámu (pravidlo 2 splněno). | 1440×1560 → 1283×1361 | Jen body rámu. |
| předhradí, pohled | vlastní rám, zmenšit | 2280×840 → 1420×804 | Jen body rámu. |

**Výsledek a dopad na plátno:**
- Z 20 náhledů zůstane **18 rámů** a z toho 2 sloučené. Ubudou 2 rámy a 2 velké titulky.
- **Sloučení plochu nešetří**, protože g a j stojí přímo pod c a k. Šetří rámy a titulky a ukazuje vztah hlavní výkres → detail.
- **Zmenšení v etapě 4** zúží řady: řada 1 ze 7128 na 6449 j., řada 2 z 5471 na 4454 j. Výšku etapy 4 sníží o 199 j. (d určuje výšku řady 2). Větší nadpisy a okraje (8.5) to vyrovnají, takže list zůstane 11 333 j. vysoký.
- Další sloučení nedoporučuji:
  - c5 a T1 mají vlastní řezy C–C a E–E′;
  - dvůr a předhradí jsou pohledy na různé budovy;
  - u a r jsou dva řezy knihovny v různých místech, oba plné.

### 8.5 Orientační pomůcky

| Pomůcka | Cena | Přínos | Doporučení |
|---|---|---|---|
| Nadpis skupiny větší: size 40 → 64 (na celém listu 1920 px: 9,7 → 15 px; poměr k titulku 2,7 : 1) | 0 nových prvků; P 64 → 80, G 112 → 128 (8.8) | vysoký: nadpisy vedou i při pohledu na celek | **ano, 010a** |
| Číslo náhledu v titulku (0.1, 2.1, 3.1–3.9, 4.1–4.7), bez „etapa N“, jednotný tvar „3.6 SZ křídlo: příčný řez B–B“, titulky size 24 | 0 nových prvků, úprava 18 textů v háku | vysoký: dá se odkazovat z mapy, mezi agenty i ve hře | **ano, 010a** |
| Stopy řezů C–C a D–D v půdoryse (mapa nebo výřezy p2 / e4c) | asi 2 × 3 prvky; poloha řezu z briefů 006 | vysoký: dnes chybí vazba dvou řezů (8.2 bod 5) | **ano, 010b** |
| Šipky pohledů s písmenem v mapě (7 pohledů, S2 čl. 4) | asi 14 prvků v mapě | střední | **ano, 010b** |
| Odkaz na detail g v pohledu c (písmeno u místa řezu) a měřítko u k | 2–4 prvky | střední | **010b** |
| Popisky e4c 9,6–11,2 → ≥ 12,8 | úprava asi 30 textů; nutná kontrola kolizí | střední | **010b** |
| Rejstřík náhledů (jeden víceřádkový text, size 16, asi 900×1100) ve volném poli nad mapou | 1–2 prvky | střední, až když existují čísla a značky | volitelně, po 010b |
| Čtecí klíč (miniatura rozložení se šipkou) | asi 12 prvků, 600×800 | nízký: rámy, velké nadpisy a čísla řeknou totéž | **ne** (šum) |
| Odkaz z mapy na etapy | — | legenda mapy už etapy rozlišuje šrafou | **ne** |

### 8.6 Doporučení seřazená podle přínosu a ceny

1. **Rámy skupin s nadpisem v čáře** (oddíly 2–5), nadpis 64. *010a*
2. **Čísla a jednotné titulky** náhledů. *010a*
3. **Mezera 112 mezi podskupinami** (SZ křídlo | Rychta, řada 1 | řada 2 etapy 4). *010a*
4. **Sloučení g → c (detail) a j → k (část C).** *010a*
5. **Zmenšení rámů** p2, dvůr, e4c, d, předhradí na obsah + 56. *010a*
6. **Stopy řezů C–C, D–D, šipky pohledů, odkaz na detail g, měřítko k.** *010b*: samostatná práce, mění obsah výkresu (etapa 3/4) a potřebuje polohy řezů.
7. **Popisky e4c ≥ 12,8.** *010b*
8. **Rejstřík náhledů.** Volitelně po 010b.
9. **Varianta A2 „dva pásy“** (na rozhodnutí uživatele, nepočítáno přesně):
   - Etapa 3 by šla do 4 sloupců podle podskupin (výšky 4488 / 3852 / 2976 / 3256) a etapa 4 vpravo od mapy pod ni.
   - List by vyšel asi 9800 × 8400 j., naležato, bez velké díry vpravo od mapy.
   - Mění ale potvrzenou variantu A, proto ji jen uvádím.

### 8.7 Cesta oka po 010a

- **Vstup:** mapa se svým rámem „Půdorys“, hned vlevo nahoře „Etapa 0–1“ (64).
- **Horní řada:** doprava 0.1 → 2.1 → Etapa 3. Ta se čte po sloupcích: Knihovna 3.1–3.3, Věžička 3.4–3.5, SZ křídlo 3.6–3.7, mezera, Rychta 3.8–3.9.
- **Návrat:** pod mapu na „Etapa 4“, řada 1 (4.1–4.4), mezera, řada 2 (4.5–4.7).
- **Pořadí čísel** se shoduje s pořadím čtení, takže čtenář ho nemusí odhadovat.

### 8.8 Polohy pro 010a (nahrazují oddíl 5)

**Pravidla:**
- **Nadpisy skupin:** size 64, výška asi 80. Leží na horní čáře rámu, takže 40 j. vyčnívají nad čáru a 40 j. dovnitř.
- **Odsazení:**
  - P = 80 (vnitřní okraj);
  - G = 128 mezi rámy skupin;
  - 56 mezi náhledy;
  - 112 mezi podskupinami.
- **Mapa se nehýbe.**

Ověřeno skriptem:
- nejmenší mezera mezi rámy skupin je 128, mezi náhledy 56;
- nadpis má k cizímu rámu aspoň 88 (nadpisy „Etapa 4“ a „Půdorys“);
- nic se nepřekrývá.

| Rámeček (levý horní roh) | Cíl 009 | Cíl 010a | Rozměr 010a |
|---|---|---|---|
| t | (−912, −4176) | (−912, −4408) | 1064×2288 |
| v | (208, −4176) | (440, −4408) | 1508×1080 |
| r | (1776, −4176) | (2236, −4408) | 1508×1000 |
| u | (1776, −3120) | (2236, −3352) | 1508×1080 |
| c (+ g) | (1776, −1984) | (2236, −2216) | 1508×2296 |
| g → detail v c | (1776, −688) | obsah na (2236, −920) | — |
| s | (3340, −4176) | (3800, −4408) | 1508×1100 |
| k (+ j) | (3340, −3020) | (3800, −3252) | 1508×2696 |
| j → část C v k | (3340, −1244) | obsah na (3800, −1476) | — |
| q | (4904, −4176) | (5364, −4408) | 1508×1560 |
| w | (4904, −2560) | (5364, −2792) | 1508×1360 |
| x | (4904, −1144) | (5364, −1320) | 1508×2040 |
| y | (4904, 952) | (5364, 776) | 1508×1160 |
| e4-p2 | (−912, 3676) | (−912, 3812) | 936×1324 |
| e4-c5 | (224, 3676) | (80, 3812) | 1320×920 |
| e4-t1 | (1600, 3676) | (1456, 3812) | 2240×1440 |
| dvůr | (3896, 3676) | (3752, 3812) | 1785×840 |
| e4c | (−912, 5172) | (−912, 5364) | 1639×1063 |
| d | (783, 5172) | (783, 5364) | 1283×1361 |
| předhradí | (2279, 5172) | (2122, 5364) | 1420×804 |

| Rám skupiny (čára) | Souřadnice | Nadpis (x, y horní hrana) |
|---|---|---|
| 0–1 | (−992, −4488)–(232, −2040) | (−944, −4528) |
| 2 | (360, −4488)–(2028, −3248) | (408, −4528) |
| 3 | (2156, −4488)–(6952, 2016) | (2204, −4528) |
| 4 | (−992, 3732)–(5617, 6805) | (−944, 3692) |
| Půdorys | (−992, −1912)–(1800, 3604) | (−944, −1952) |

**Obal plátna:** (−992, −4528)–(6952, 6805), tj. **7944 × 11 333 j.**, poměr 1,43 (A4 1,41).

Zůstávají tři volná pole:
- nad mapou: 1668 × 1336 (místo pro rejstřík);
- vpravo od mapy mezi etapami 3 a 4: 4796 × 1716;
- vpravo dole vedle řady 2: x 3600–6952, y 5300–6805, asi 3350 × 1500, z části uvnitř rámu etapy 4.

Úplně je zaplní jen varianta A2.

### 8.9 Pravidla pro buildera (010a)

1. **Kde se mění:**
   - Jen hák `POST_LAYOUT` v `maps/nastroje/etapa4_rozlozeni.py`.
   - v1–v3 a jejich sha beze změny.
   - Přiřazení prvků k rámečkům podle skutečného obalu bodů, jako v 009.
2. **Posuny:**
   - Cíle z tabulky 8.8 zapiš jako nové hodnoty, nebo jako vektor ke stávajícím.
   - Oblasti g a j se posunou na „obsah na“ z tabulky. Svislý odstup od c a k se nemění: o 1296 pod horní roh c, o 1776 pod horní roh k.
3. **Rámy náhledů:**
   - c a k: prodloužit body rámu na výšku 2296 a 2696.
   - p2, dvůr, e4c, d, předhradí: zkrátit body rámu na rozměr z tabulky. Levý horní roh drží cíl.
   - `g-ramec` a `j-ramec` vypustit z výstupu v4. Nic jiného se nevypouští.
4. **Titulky:**
   - g → „Detail: jižní štít, svislý řez“, size 14,4.
   - j → „C. Řez schodištěm věžičky“, size 14,4.
   - Ostatní titulky: číslo podle 8.7, bez „, etapa 3“ a „• etapa 4“, size 24, fontFamily 5. Šířku textu přepočítat přes `text_el`.
   - Podtitulky se nemění.
5. **Skupiny:**
   - 5 rámů a nadpisy podle oddílu 3, ale nadpis size 64. Rám mapy a „Půdorys“ size 64 jsou nové.
   - Mezera v čáře: šířka textu ± 16.
6. **Prvky a indexy:**
   - Prvků bude 7022 + 6 (5 rámů skupin + nadpis „Půdorys“) − 2 (g, j) = **7026**.
   - Indexy jen přidávat na konec a ponechat vzestupné, jak popisuje oddíl 6.
7. **Kontrola:**
   - Skript ověří mezery a počty.
   - Rerender PNG v4, sha v4 do `maps/nastroje/README.md`.

### 8.10 Kontrolní seznam pro reviewera (010a)

- [ ] Polohy a rozměry náhledů podle 8.8, mapa na místě, v1–v3 beze změny.
- [ ] Nadpisy skupin size 64 na čáře rámu. Mezery rámů skupin ≥ 128, nadpis k cizímu rámu ≥ 80.
- [ ] g a j nemají vlastní rám a jejich obsah je celý uvnitř rámu c a k. Titulky detailu a části C jsou size 14,4.
- [ ] Titulky očíslované 0.1 … 4.7 v pořadí čtení, bez „etapa N“, všechny size 24.
- [ ] Zmenšené rámy nepřetínají žádný prvek svého obsahu (obsah + 56).
- [ ] 7026 prvků, indexy vzestupné.
- [ ] **Zrakem v PNG:**
  - na celku jsou čitelné nadpisy etap;
  - podskupiny jsou oddělené mezerou;
  - nikde nejsou tři rámy v sobě.

## Otevřené otázky

1. **Odstín rámu:** stačí šedá #868e96, nebo černá #1e1e1e tl. 2? Černá by splývala se zdmi mapy (tl. 2–3).
2. **Nadpis mapy:** stačí „Půdorys“, nebo zvolit delší „Půdorys a legenda“?
3. Pokud se nadpis v čáře v PNG neosvědčí, záložní je varianta D. Ta stojí asi 96 j. výšky na každou řadu skupin.
4. 010a podle oddílu 8: schválit sloučení g → c a j → k, nadpisy 64 a číslování náhledů?
5. Krok 010b (stopy řezů C–C a D–D, šipky pohledů, odkaz na detail g, měřítko k, popisky e4c): zadat jako samostatný úkol?
6. Varianta A2 „dva pásy“ (list naležato, asi 9800 × 8400 j.): má ji designér propočítat?
