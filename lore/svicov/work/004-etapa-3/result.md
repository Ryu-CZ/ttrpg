# Etapa 3 · výsledky buildera

## 0. Založení v3

Hotovo 1. 12. 2026. v3 má geometrii v2, žádné nové stavby ani odtoky. Necommitováno.

### Změněné soubory

- nový `maps/nastroje/etapa3.py`: spustí `etapy_vez.py` a přepíše jen `PLAN_TITLE`
- `maps/nastroje/README.md`: jeden řádek v tabulce skriptů (ř. 11, 12 a 16 beze změny)
- nový `maps/svicov-plan-v3-etapa3.excalidraw`
- nový `maps/svicov-plan-v3-etapa3-nahled.png` (světlý)
- tento `work/004-etapa-3/result.md`

### Příkaz jen pro v3

Z kořene projektu, v bash nebo zsh. Skript etap uvnitř sám načte předchozí etapy, soubory v1 a v2 se nezapisují.

```bash
cd maps/nastroje
T=$(mktemp -d)
python3 terrain.py ../svicov-tom-plan.excalidraw "$T/teren.excalidraw" t=0.6 gdrop=1.0 west=3 river=1 lmin=-7 kfar=0.2 kbank=0.4 south=1 hill=1   # asi 4 min
ETAPY=etapa3.py ~/.venvs/svicov/bin/python draw.py "$T/teren.excalidraw" ../svicov-plan-v3-etapa3.excalidraw
RS=0.6 python3 render.py ../svicov-plan-v3-etapa3.excalidraw "$T/v3.png"
rsvg-convert "$T/v3.svg" -o ../svicov-plan-v3-etapa3-nahled.png
```

Hotový terén se stejným hashem jako níže lze použít znovu; pak stačí poslední tři příkazy. Pro kontrolní výstup nahraď cíle v `maps/` cestou v `$T`. Soubor `/tmp/svicov-teren.excalidraw`, který na PC zůstal z 30. 11. (sha256 `8ac34a91…908c`), má jiný hash, nepoužívat bez nového vygenerování.

### Otisky (sha256)

v1, v2 a jejich PNG: nově vygenerované do dočasného adresáře po zásahu i soubory v `maps/` souhlasí s `maps/nastroje/README.md` (ř. 11, 12, 16).

| Soubor | sha256 |
|---|---|
| v1 `.excalidraw` | `1f89ce5b750e1b1b214d9bc9acc610ad191d04da29c0462b839da363289fca06` |
| v1 náhled | `9424e6b096b2e31ca4dc0d5877c247648c045539712701d871f9b2681c4b30bb` |
| v2 `.excalidraw` | `c90013b5ccaed8483d3dab4dd06892eb6db24320220878a20a2da8e7d6c52d86` |
| v2 náhled | `5b836c746bc0550d580c0df94d0f8807b92a14e4f3480018da4dcbb97ec365c8` |
| v3 `.excalidraw` | `47396834ccf178589cc3ec1ecb5743d531328ac52e612824103fc9909be6140f` |
| v3 náhled | `b5dd317ba7c781b0052c3cd4c84d167d5db87ab63640715a884cfe791e209b7b` |
| vstupní náčrt `maps/svicov-tom-plan.excalidraw` | `a99485a796457b85d5dd8d4035a4ea156c882de349a1abdf6915db202aa6b2c3` |
| vstupní terén (vygenerovaný, mimo projekt) | `1985da2578f5e30b32e7bdc4c8fc9f53f6c6ad799dc5032853d1e26b7e2ed4bd` |
| `work/004-etapa-3/uzivatel-vize-etapa3.png` | `a7ce06c190aa5beaabb9da28633e5db0a803e5f23ba144100a734961f2dcdd41` |
| `maps/svicov-plan-etapa3-vize.excalidraw` | `7e7dddb99ed109aca5bbcceadd58ec758727f15f84f575f89ea9cf71b0d63946` |

Druhé generování v3 ze stejného terénu dalo stejný `.excalidraw` i PNG.

### Porovnání v3 s v2

- 1012 a 1012 prvků, stejná id ve stejném pořadí
- `appState`, `files`, `source`, `type`, `version` shodné
- liší se jen prvek `leg-titul`: `text`, `originalText` a z textu odvozená `width` (1425,6 → 1267,2); jeho poloha je stejná
- všechny ostatní prvky shodné ve všech polích, tedy i souřadnice, půdorysy, výškové popisky a výšky 110 prvků s `vyska`
- SVG náhledu se liší jediným řádkem (titulek)
- výpis generátoru pro v2 a v3 je shodný

Název souboru je nový, titulek zní „Svícov – návrh půdorysu v3: etapa 3 (1 jednotka náčrtu = 0,12 m)“. Další metadata etapy nepřibyla. Legenda a výřezy jsou zatím z v2.

Pro kontroly dalších oddílů (hradba, věž, brány, studna, cesta, vrstevnice) je tedy výchozím stavem přímo v2.

### Neověřeno

- Zobrazení ve skutečném Excalidraw (zkontrolován jen PNG náhled).
- `work/003-prirozeny-kopec/overeni/overeni.sh` (staré režimy) se nespouštěl; sdílené skripty se neměnily.

Poznámka pro mastera: git tag `svicov-plan-v3` už patří bývalé samostatné v3 (README, ř. 14).

## 1. Kuchyně a sklad

Hotovo 1. 12. 2026. Návrh kresby, ne kánon. Necommitováno.

### Co je nakresleno

- **Kuchyně** pokračuje rovně k severu k novému čelu. Staré severní čelo jsem vyboural, takže je to jedna místnost (**můj výklad „prodloužit“, k potvrzení**). Dnešní dveře do dvora, obě okna, dveře do dílny a `GARDEN_DOOR` jsou beze změny. Nové okno do dvora a dveře do skladu jsou jen v novém zdivu.
- **Sklad**: nová je jen dvorní zeď. Jih tvoří nové čelo kuchyně (plná zeď až na dveře), sever osamělá zeď, východ románská hradba. Vstup ze dvora, vysoký větrací otvor. Oboje dveře se otevírají do skladu.
- **Odtok**: jedna šipka spádu obou střech, vyústění do dvora u styku kuchyně a skladu. Popisek „sklad (etapa 3)“, nová položka legendy (křížová šrafa).
- Popisek studny je posunutý pod studnu, na jeho místě teď stojí prodloužení.

### Souřadnice (jednotky náčrtu)

| Bod | Dvorní strana | U hradby |
|---|---|---|
| Nové čelo kuchyně, vnější líc | (112,0; −176,2) | (165,5; −164,9) |
| Nové čelo, vnitřní líc kuchyně | (116,4; −168,6) | (163,4; −158,7) |
| Sklad, vnitřní jižní rohy | (118,4; −174,8) | (165,5; −164,9) |
| Sklad, vnitřní severní rohy | (123,7; −230,6) | (173,6; −224,7) |

Sklad má na východě ještě lom hradby (175,3; −194,8). Vnější severozápadní roh jeho dvorní zdi je (117,2; −231,5), skica udává směr na (117; −229). Středy otvorů: okno (111,5; −160,5), dveře kuchyně–sklad (140,7; −166,8), dveře dvůr–sklad (117,5; −199,7), větrání (120,3; −217,0).

### Světlé rozměry

| | Kuchyně | Sklad |
|---|---|---|
| Šířka | 5,7–5,8 m | 5,8 m u čela, 6,0 m u osamělé zdi, nejvíc asi 6,7 m |
| Délka | 13,1 m podél dvorní zdi (z toho nově 3,7 m; podél hradby +4,3 m) | 6,7 m podél dvorní zdi, 7,4 m podél hradby |
| Plocha | 48,9 → 71,9 m² | 43,5 m² |

Nové zdi 0,78 m. Dveře kuchyně–sklad 0,96 m, dvůr–sklad 1,08 m. Okno vně 0,38 m, větrání vně 0,24 m.

### Cesta proti v2

| Místo | v2 | v3 |
|---|---|---|
| Průchod vnitřní brány, světlá šířka | 2,00 m | 2,00 m |
| Mezi branou a osamělou zdí, nejmenší šířka zeď–zeď | 7,30 m | 7,30 m |
| Od západního konce osamělé zdi k dvoru, nejmenší šířka (u studny) | 6,49 m | 6,49 m |
| Nejbližší překážka od osy cesty (západní konec osamělé zdi) | 1,46 m | 1,46 m |

- Nové zdivo skladu je od osy cesty nejméně 1,74 m, tedy dál než konec osamělé zdi. Dveře skladu jsou od osy 3,9 m.
- Stopa skladu nepřesahuje na sever za osamělou zeď (0,0 m²).
- Studna k nejbližšímu zdivu kuchyně nebo skladu: 1,71 m ve v2 i v3.

### Další kontroly

- Nová dveřní křídla nezasahují do zdiva ani do sebe. Dvířka do zahrady se dotýkají zdiva o 0,03 m² (geometrie z v2, neměněno).
- Vyústění (hrot šipky) je 1,05 m před dvorním lícem, 1,4 m od nového okna, 3,0 m od dveří skladu, 4,7 m od osy cesty a **2,3 m od obruby studny**.
- Hradba, věž, studna, cesta a zachované otvory se shodují s v2. Nové zdivo nezasahuje do staré stopy kuchyně.
- Prvky v2 → v3: ubylo 7 (šrafy starého čela), přibylo 129, změnilo se 73 (zdivo kuchyně, posun legendy a měřítka, titulek, popisek studny). Vrstevnice beze změny.

### Příkazy a otisky (sha256)

Generování příkazem z oddílu 0. Terén jsem znovu nepočítal, použil jsem kopii hotového souboru se shodným hashem `1985da25…d4bd`. Měření (z kořene projektu): `~/.venvs/svicov/bin/python work/004-etapa-3/kontrola/oddil-1/mereni.py <teren> <prázdný dočasný adresář>`. Zvětšený výřez: `work/004-etapa-3/kontrola/oddil-1/kuchyne-sklad.png`.

v1, v2 a jejich světlé PNG: nově vygenerované do dočasného adresáře i soubory v `maps/` souhlasí s README. Tmavé PNG, vstupní náčrt a obě vize mají beze změny soubory (u tmavých PNG jen kontrola, že je git nehlásí jako změněné).

| Soubor | sha256 |
|---|---|
| v1 `.excalidraw` | `1f89ce5b750e1b1b214d9bc9acc610ad191d04da29c0462b839da363289fca06` |
| v1 náhled | `9424e6b096b2e31ca4dc0d5877c247648c045539712701d871f9b2681c4b30bb` |
| v2 `.excalidraw` | `c90013b5ccaed8483d3dab4dd06892eb6db24320220878a20a2da8e7d6c52d86` |
| v2 náhled | `5b836c746bc0550d580c0df94d0f8807b92a14e4f3480018da4dcbb97ec365c8` |
| v3 `.excalidraw` | `4eda02e2bad688a17f55e2c1530416a4c6f0877fe56cc034f1ea5a9a7fb6ec6c` |
| v3 náhled | `fe206d10230c500cec17e8b1a97f5b9536a96fcc9edd369cc7fb5cbf8d6e9cf3` |

Druhé generování v3 dalo stejné hashe.

### Neověřeno a otevřené

- Zobrazení ve skutečném Excalidraw (zkontrolován jen PNG).
- Odtok po terénu (podle pokynu), včetně toho, zda voda neteče ke studni.
- Osamělá zeď je tenká (asi 0,35 m). Zda vysoká a únosná dost pro severní stranu skladu a jeho střechu, je třeba ověřit; totéž založení nových zdí.
- Vyvýšené rošty na zásoby z návrhu designera nejsou kreslené.

## 2. Igorova dílna

Hotovo 1. 12. 2026. Návrh kresby, ne kánon. Necommitováno.

### Co je nakresleno

- Dřevěné čelo nahradila kamenná zeď 0,78 m (křížová šrafa, `NEW_BODIES` `etapa3-dilna`). Dvorní líc vede od jižního rohu dvorního líce kuchyně k věži, tloušťka jde dovnitř dílny. Zeď tak navazuje na kuchyň bez odskoku a nezabírá dvůr; líc je asi 0,16 m dál od dvora než vnější líc dřevěného čela (**můj výklad „stejné polohy“**).
- Dveře do dvora ve středu starého čela, otevírají se dovnitř, závěs na straně kuchyně jako dřív, nyní na vnitřním líci.
- Jedno vysoké okno mezi kuchyní a dveřmi (sklo čárkovaně, nad rovinou řezu).
- Jedna šipka spádu, hrot ve dvoře na straně věže od dveří. Bez kroužku a popisku.
- Popisek „Igorova dílna (etapa 3)“, legenda „etapa 3: nové zdivo (prodloužení kuchyně, sklad, dílna)“.
- Dveře `dv-dilna`, krb, digestoř, komín, athanor a kouřovod jsou shodné s v2. `etapy_zastavby.py` se neměnil. Změněno: `etapa3.py`, jeden řádek `maps/nastroje/README.md`, v3 a její světlý PNG.

### Souřadnice (jednotky náčrtu)

| Konec zdi | Dvorní líc | Vnitřní líc |
|---|---|---|
| U kuchyně | (78,0; −58,0) | (85,3; −58,0) |
| U věže | (58,1; −17,8) | (63,6; −14,2) |

Délka 5,38 m po dvorním a 5,87 m po vnitřním líci. Střed dveří (68,2; −38,2), střed okna (74,4; −50,8) na dvorním líci.

### Rozměry

| | v2 | v3 |
|---|---|---|
| Světlá plocha dílny bez zdiva čela | 81,1 m² | 77,6 m² (−3,5 m²) |
| Dveře do dvora, světlá šířka | asi 1,08 m (kruhový výřez) | 1,08 m |
| Okno, vně / uvnitř | žádné | 0,48 / 0,71 m |

Plocha zahrnuje i stopu athanoru. Výpis generátoru `dilna vnitrek 81.9` počítá k ose starého čela a ve v3 zůstává z v2; nová hodnota je ve výpisu `dilna bez zdi m2 77.6`.

### Kontroly

- Zeď se kuchyně i věže dotýká (mezera 0 m, překryv 0 m²) a nevystupuje z původní stopy `WORKSHOP`. `MAIN` (hradba a věž), `WORKSHOP` a studna shodné s v2. Vrstevnice se proti stavu po oddílu 1 nezměnily.
- Pracovní plochu jsem zvolil před athanorem, kolem (106; −31); není to prvek mapy. Cesta ze dvora 5,7 m, z kuchyně 5,6 m; osa je od překážky nejméně 0,54 m a 0,48 m (poloviny šířek dveří).
- Obě dveřní výseče jsou mimo zdivo, od sebe 4,5 m, od athanoru 0,97 m a víc.
- Mezi vnitřní špaletou okna a dveřmi zbývá 0,66 m zdiva.
- Hrot šipky: 1,2 m před dvorním lícem, 1,65 m od venkovních dveří, 1,23 m od věže, 4,0 m od osy cesty.
- Výřez `kontrola/oddil-2/dilna.png`; `dilna-cesty.png` má navíc vyznačený původní komín a obě cesty (jen v obrázku). Měření: `~/.venvs/svicov/bin/python work/004-etapa-3/kontrola/oddil-2/mereni.py <teren> <prázdný dočasný adresář>`.

### Otisky (sha256)

Generování příkazem z oddílu 0, terén z kopie se shodným hashem `1985da25…d4bd`. v1, v2 a jejich světlé PNG: nově vygenerované i soubory v `maps/` souhlasí s README. Vstupní náčrt a obě vize mají hashe shodné s oddílem 0; tmavé PNG git nehlásí jako změněné.

| Soubor | sha256 |
|---|---|
| v1 `.excalidraw` | `1f89ce5b750e1b1b214d9bc9acc610ad191d04da29c0462b839da363289fca06` |
| v1 náhled | `9424e6b096b2e31ca4dc0d5877c247648c045539712701d871f9b2681c4b30bb` |
| v2 `.excalidraw` | `c90013b5ccaed8483d3dab4dd06892eb6db24320220878a20a2da8e7d6c52d86` |
| v2 náhled | `5b836c746bc0550d580c0df94d0f8807b92a14e4f3480018da4dcbb97ec365c8` |
| v3 `.excalidraw` | `df4fbc9e6dd83bd63e9c484b93791bc610e2c7df0944a4fe0d7e18bdeac0ff4c` |
| v3 náhled | `5a622d3c655c776aeb0cc8c2b479a08ac5dc2a65806209f7eb1cc40693046dfa` |

Druhé generování v3 dalo stejné hashe.

### Neověřeno a otevřené

- Zobrazení ve skutečném Excalidraw (zkontrolován jen PNG).
- Legenda z v2 dál uvádí v řádku „etapa 1: dřevo“ i „Igorův přístřešek“; podle zadání jsem ji jen rozšířil v řádku etapy 3. K rozhodnutí.
- Nové podpory střechy (bod 2 plného zadání) nejsou kreslené, oddíl TEĎ je neuvádí.
- Založení nové zdi u paty věže, výška okna a odtok po terénu.

## 3. Přijímna

Hotovo 1. 12. 2026. Návrh kresby, ne kánon; jméno **Přijímna** je pracovní. Necommitováno.

### Co je nakresleno

- Přízemní dům pod ochozem mezi horní podestou schodů a věží, podél `_ga0→_ga1`. Nové jsou čelo a obě boční zdi 0,78 m (`NEW_BODIES` `etapa3-prijimna`, křížová šrafa). Zadní stranu tvoří líc hradby (**můj výklad, k potvrzení**).
- Dveře a okno do dvora, dveře se otevírají dovnitř. Jedna šipka spádu pultové střechy, hrot ve dvoře na straně věže od dveří.
- Popisek „Přijímna (etapa 3)“, v legendě doplněná „Přijímna“. Vrstevnice `vrst-12-42` je pod domem oříznutá.
- **Poslední volný úsek ochozu:** generátor ho nedefinuje. Pracovně 2,0 m ochozu před stykem líce s věží (`H_SEG`).
- Změněno: `etapa3.py`, jeden řádek `maps/nastroje/README.md`, v3 a její světlý PNG.

### Souřadnice (jednotky náčrtu)

| Roh | Vnější | Vnitřní |
|---|---|---|
| Sever, dvorní strana | (−53,8; −71,9) | (−51,8; −63,0) |
| Jih (u věže), dvorní strana | (−17,6; −48,7) | (−26,6; −46,7) |
| Jih, u hradby | (−30,8; −28,2) | (−36,3; −31,7) |
| Sever, u hradby | (−67,6; −50,4) | (−62,0; −47,2) |

Střed dveří (−41,2; −63,8), střed okna (−29,4; −56,3) na dvorním líci.

### Rozměry a mezery

- Vně 5,16 m podél hradby, 2,93–3,03 m od líce. Světle 3,6 × asi 2,15 m, **světlá plocha 7,9 m²**.
- Dveře 1,08 m, okno vně 0,48 m a uvnitř 0,59 m, pilíř mezi nimi 0,84 m.
- **Vodorovná mezera k poslednímu úseku ochozu: 1,62 m** (požadováno ≥ 1,5 m). K věži i ke dveřím věže 3,5 m.
- Ochoz leží nad 6,4 m² půdorysu domu.
- Pata schodů: dům 6,1 m, dveře 7,2 m. Hlava schodů: severní roh domu je 0,16 m od schodů, bez překryvu.
- Část schodů níž než +4,6 m je od domu vodorovně aspoň 1,95 m, níž než +5,6 m aspoň 1,2 m.
- Jižní dveře knihovny 3,6 m. Hrot šipky: 1,08 m před lícem, 2,05 m od dveří, 4,0 m od hradby a věže, 7,5 m od cesty.

### Výšky (odhad, nad nádvořím, bez řezu)

| | Výška | Svisle pod ochozem a dveřmi věže (+7 m) |
|---|---|---|
| Okap pultu (dvorní strana) | asi +2,6 m | 4,4 m |
| Hřeben u hradby | asi +3,6 m | 3,4 m |

Rozdíl k ochozu platí k pochozí úrovni; trámy a vzpěry sahají níž. Sklon z těchto čísel vychází asi 18°.

### Kontroly a otisky (sha256)

`MAIN` (hradba a věž), `STAIR`, `GALLERY` a `SOUTH_DOOR` shodné s v2. Proti oddílu 2: ubylo 0 prvků, přibylo 56 (jen Přijímna), změněny 2 (text legendy, `vrst-12-42`). Dveřní výseč je mimo zdivo.

Generování příkazem z oddílu 0, terén z kopie se shodným hashem `1985da25…d4bd`. Měření: `~/.venvs/svicov/bin/python work/004-etapa-3/kontrola/oddil-3/mereni.py <teren> <prázdný dočasný adresář>`. Výřez: `kontrola/oddil-3/prijimna.png`.

v1, v2 a jejich světlé PNG: nově vygenerované i soubory v `maps/` souhlasí s README. Vstupní náčrt a obě vize mají hashe shodné s oddílem 0.

| Soubor | sha256 |
|---|---|
| v1 `.excalidraw` | `1f89ce5b750e1b1b214d9bc9acc610ad191d04da29c0462b839da363289fca06` |
| v1 náhled | `9424e6b096b2e31ca4dc0d5877c247648c045539712701d871f9b2681c4b30bb` |
| v2 `.excalidraw` | `c90013b5ccaed8483d3dab4dd06892eb6db24320220878a20a2da8e7d6c52d86` |
| v2 náhled | `5b836c746bc0550d580c0df94d0f8807b92a14e4f3480018da4dcbb97ec365c8` |
| v3 `.excalidraw` | `a2fd8dba4f757614e5c9907fb7cea94c9f73298b61a35892963bdd73c33a9ab2` |
| v3 náhled | `1aad493ca872c71b500757f0696e7389116dd24ab7d67cbf533e1019547d64f8` |

Druhé generování v3 dalo stejné hashe.

### Neověřeno a otevřené

- Délka posledního úseku ochozu (pracovních 2,0 m).
- **Přístup k patě schodů:** dům ho nezužuje, ale už ve v2 je před prvním stupněm ke knihovně jen 0,2–0,5 m. Nastupuje se z boku; 1,2 m v přímém směru tam není. Schody jsem neměnil.
- Vlastní nosná stěna nebo podpory střechy u hradby nejsou kreslené (oddíl TEĎ je neuvádí). Přizdívka 0,78 m by zmenšila světlou hloubku asi na 1,4 m.
- Sklon asi 18° je na šindel malý; krytinu nebo výšky prověřit. Prověřit i vzpěry ochozu nad střechou a přesah okapu.
- Odtok po terénu, založení zdí, zobrazení ve skutečném Excalidraw (zkontrolován jen PNG).

## 4a. Patro knihovny – půdorys

Hotovo 1. 12. 2026. Návrh kresby, ne kánon, bez statického výpočtu. Necommitováno.

### Co je nakresleno

- **Obrys patra** tlustě čárkovaně, v hlavním plánu i ve výřezu sálu. Na severu končí u linie severního štítu (u=0) bez ústupu a dosedá na věžičku (**můj výklad**, zadání sever neuvádí).
- **Osy pilířů** (tenká čára s kroužkem vně budovy): 4 dvorní, 4 západní, v obou pohledech.
- **Zesílení** (`etapa3-priloz-dvur`, `etapa3-priloz-zapad`, křížová šrafa) jen v hlavním plánu, tedy v přízemí.
- Popisek „patro knihovny +8,6 m (etapa 3)“ (v plánu i ve výřezu), nový řádek legendy „patro knihovny (etapa 3), obrys“, v řádku etapy 3 doplněno „zesílení knihovny“. Popisek „knihovna (etapa 2)“ je posunutý, kryla ho čtvrtá dvorní osa.
- Změněno: `etapa3.py`, jeden řádek `maps/nastroje/README.md`, v3 a její světlý PNG. `etapy_zastavby.py` beze změny.

### Obrys a ústupy

| Strana | Ústup | Poloha |
|---|---|---|
| Dvůr | 0,70 m od líce v=62 | v=56,17 |
| Západ | 0,40 m od vnějšího líce hradby (přímka proložená kresleným lícem, skutečně 0,37–0,42 m) | v=−5,42 (u=0) až −10,36 (u=127,05) |
| Jih | 0,70 m za čelem štítu (u=132,88) | u=127,05 |

Rohy (jednotky náčrtu): SZ (−31,8; −243,6), SV (22,5; −214,4), JZ (−96,4; −134,0), JV (−37,8; −102,5).

**Jižní štítové okno:** zasklení (u=128,4) leží 0,16 m před obrysem a podlaha patra (+8,6 m) nad okny sálu. V půdorysu ale obrys přechází přes vnitřní špaletu (sahá 0,48 m severněji). Jižní stěna patra se tak opírá o štít jen 0,38 m, a to nad oknem. Úplné odsazení za špaletu by ji dostalo nad prostor sálu bez opory. **K ověření v 4b:** výška vrcholu štítového okna (generátor ji neurčuje) a nadpraží.

### Osy pilířů

u se měří od severozápadního rohu knihovny podél hradby. Vzdálenost „zesílení → ostění“ je od hrany stopy.

| Strana | Osa | u (j.) | u (m) | Osa → ostění (m) | Zesílení → ostění (m) | Od líce patra k vnitřnímu líci zdi pod ním (m) |
|---|---|---|---|---|---|---|
| Dvůr | 1 | 30,25 | 3,63 | 0,61 | 0,52 | 0,38 |
| Dvůr | 2 | 55,50 | 6,66 | 0,47 | 0,38 | 0,38 |
| Dvůr | 3 | 78,29 | 9,40 | 0,47 | 0,38 | 0,38 |
| Dvůr | 4 | 101,09 | 12,13 | 0,47 | 0,38 | 0,38 |
| Západ | 1 | 33,10 | 3,97 | 0,31 | **0,01** | 0,84 |
| Západ | 2 | 55,50 | 6,66 | 0,56 | 0,26 | 0,86 |
| Západ | 3 | 78,29 | 9,40 | 0,58 | 0,28 | 0,87 |
| Západ | 4 | 101,09 | 12,13 | 0,65 | 0,35 | 0,85 |

Ostění je včetně vnitřní špalety: na dvoře okna sálu (přízemní štěrbiny jsou dál), na západě okna hradby.

Rozteče od vnitřního líce severního štítu (u=5) k vnitřnímu líci jižního (u=123,88): dvůr 3,03 / 3,03 / 2,74 / 2,74 / 2,74 m, západ 3,37 / 2,69 / 2,74 / 2,74 / 2,74 m.

**Proč ne u=34:** od špalety druhého okna je jen 0,20 m. Podmínku 0,3 m pro osu splňuje u=31,88–33,18; vzal jsem 33,10 (nejbližší k 34, zaokrouhleno dolů). Stopa zesílení se tam špalety téměř dotýká. Střed plného pole u=32,45 by dal osu 0,37 m a hranu asi 0,07 m od ostění.

### Zesílení (pracovní rozměr)

| Strana | Podél zdi × vyložení | Poloha |
|---|---|---|
| Dvůr | 0,9 × 0,6 m před čelem opěráku | v=70–75 |
| Západ | 0,6 × 0,9 m od vnitřního líce hradby dovnitř | od líce v=+0,29 / −0,43 / −1,19 / −2,27 (osy 1–4) |

Na dvoře jsem rozměr otočil, aby seděl na šířku opěráku (0,96 m) a méně zabíral dvůr. Na západě širší zesílení do plného pole prvního okna nevejde.

Dvorní zesílení: od cesty 4,06 m, od studny 5,78 m. Dveřní výseče jsou volné, nejblíž dveře věžička–sál (0,67 m od zesílení). Se zdivem `MAIN` se nepřekrývají.

### Kontroly a otisky (sha256)

`MAIN`, `LIB_GROUND`, `LIB_UPPER`, `STAIR`, `GALLERY` a stará hradba ve výřezu (`wall_old`) shodné s v2. Proti oddílu 3: přibylo 101 prvků, ubylo 0, změnilo se 36 (legenda a měřítko o řádek níž, popisek knihovny, ořez vrstevnic `vrst-11-28`, `vrst-12-42`).

Generování příkazem z oddílu 0, terén z kopie se shodným hashem `1985da25…d4bd`. Měření: `~/.venvs/svicov/bin/python work/004-etapa-3/kontrola/oddil-4a/mereni.py <teren> <prázdný dočasný adresář>`. Výřezy v `kontrola/oddil-4a/`: `knihovna.png`, `knihovna-sal.png`, `jizni-stit-sal.png`, `jizni-stit-prizemi.png`, `osa-dvur.png`, `osa-zapad.png`.

v1, v2 a jejich světlé PNG: nově vygenerované i soubory v `maps/` souhlasí s README. Vstupní náčrt a obě vize mají hashe shodné s oddílem 0; tmavé PNG git nehlásí jako změněné.

| Soubor | sha256 |
|---|---|
| v1 `.excalidraw` | `1f89ce5b750e1b1b214d9bc9acc610ad191d04da29c0462b839da363289fca06` |
| v1 náhled | `9424e6b096b2e31ca4dc0d5877c247648c045539712701d871f9b2681c4b30bb` |
| v2 `.excalidraw` | `c90013b5ccaed8483d3dab4dd06892eb6db24320220878a20a2da8e7d6c52d86` |
| v2 náhled | `5b836c746bc0550d580c0df94d0f8807b92a14e4f3480018da4dcbb97ec365c8` |
| v3 `.excalidraw` | `bdae858c83a6456016d7cadfc7739d419177f9b5bff25ee36f6d6a24c5838d7f` |
| v3 náhled | `0c6124396160d68fd6bcc844e00bbc2f2c900560aee052bbe01ef99f1a5ae371` |

Druhé generování v3 dalo stejné hashe.

### Neověřeno a otevřené (pro 4b a mastera)

- **Dvorní uložení je úzké:** při ústupu 0,7 m zbývá na zdi 1,08 m jen 0,38 m. Opěráky a zesílení stojí vně, pod patou pilíře je tedy neprodlužují dovnitř. Ověřit tloušťku horní zdi a přenos do opěráku.
- **Sál:** západní zesílení musí pokračovat i úrovní sálu a tam by krylo části pultů u všech čtyř os (0,21–0,44 m²). Pulty ani sál jsem neměnil a ve výřezu sálu zesílení nekreslím. K rozhodnutí.
- Založení zesílení a opěráků, šířka koruny hradby, návaznost severního konce na věžičku, zobrazení ve skutečném Excalidraw (zkontrolován jen PNG).

## 4b. Patro knihovny – příčný řez

Hotovo 1. 12. 2026. Návrh kresby, ne kánon, bez statického výpočtu. Necommitováno. Pohled zvenčí zbývá na 4c, odvodnění nekresleno.

### Co je nakresleno

- Nový rámeček „Knihovna, etapa 3 (návrh): příčný řez“ pod výřezem knihovny etapy 2, stejné měřítko (`Rv(v,h)`, obdoba `Ev`), vlastní měřítko 5 m. Okénka ani mapu nepřekrývá.
- Řez: přízemí s klenbou, sál, okna sálu za řezem čárkovaně (+4,8 / +7,1 / +7,9), hradba a gotické nadezdění, nová podlaha +8,6 s trámem, horní zdi, paty pilířů, zesílení až k čárkované linii založení, krov (krokve, hambalek, sloupek, vazný trám), kóty.
- V mapě značka **A–A**: úseky vně budovy a šipky k severu. Kvůli ní je popisek „knihovna (etapa 2)“ o 2,5 j. východněji.
- Změněno: `etapa3.py`, řádek v `maps/nastroje/README.md`, v3 a světlý PNG. `etapy_zastavby.py` beze změny.

### Zvolená osa

**4. osa, u=101,09 j. (12,13 m od SZ rohu)**, pohled k severu (hradba vlevo, nádvoří vpravo, jako ve výřezu sálu). Dvorní a západní osa tu leží ve stejném u, na obou stranách je plné zdivo a západní odstup od ostění je největší (0,65 m; osy 2 a 3: 0,56 a 0,58, osa 1 má dvůr a západ v různém u). Na dvoře 0,47 m jako u os 2 a 3. Dveře jsou dál než 3,5 m.

### Kóty (m nad nádvořím)

| Prvek | Výška | Zdroj |
|---|---|---|
| Založení pod hradbou / dvorní zdí (kreslené) | −2,5 / −1,0 | `H_FOOT` / předpoklad |
| Terén u vnějšího líce hradby | −1,64 | generátor |
| Nádvoří | ±0 | |
| Klenba: pata / vrchol líce | +1,8 / +3,4 | předpoklad |
| Podlaha sálu | +3,8 | kóta v2 |
| Okno sálu: parapet / patka / hrot | +4,8 / +7,1 / +7,9 | generátor (pro dvorní okna převzato) |
| Koruna hradby (nižší koruna) | +7,0 | `H_WALL` |
| Rozšíření dvorní koruny, spodek | +7,95 až +8,1 | předpoklad |
| Stropní trám | +8,2 až +8,5 (0,3 m nad hrotem) | předpoklad |
| Podlaha patra = koruna knihovní zdi | +8,6 | `H_EAVE` |
| Opěrák etapy 2 (hlava) / dvorní příložka | +6,2 až +7,0 / +5,4 až +6,0 | předpoklad |
| Pilíře patra: dřík do / hlava | +10,9 / +11,3 | předpoklad |
| Okap (přesah 0,4 m) | +11,37 | z výchozích hodnot |
| Koruna horní zdi | +11,6 | světlá výška 3,0 |
| Vazný trám | +11,6 až +11,85 | předpoklad |
| Hambalek | +14,66 | předpoklad |
| Hřeben v řezu | +16,53 | sklon 50° |

Dosavadní hřeben knihovny (+14,6) v řezu není. Při stálém sklonu hřeben mírně stoupá k jihu (+16,25 u severního štítu, +16,61 u jižního), protože se patro rozšiřuje.

### Předpoklady (návrh)

Horní zeď 0,6 m, světlá výška 3,0 m, sklon 50° (šindel), přesah střechy 0,4 m. Vyložení pilíře: dvůr 0,5 m, západ 0,25 m nahoře. **Vnější líc gotického nadezdění** generátor neurčuje; kreslím ho v líci horní zdi, tedy 0,42 m za lícem hradby, takže na koruně +7,0 zbývá lavice pro západní patu. Neurčené jsou i tvar klenby, výška opěráku a založení.

### Šířky uložení (napříč zdí, v ose 4)

| Pata | Uložení | Pod ní |
|---|---|---|
| Dvorní, koruna +8,6 | **0,88 m** na koruně široké 1,08 m (horní zeď 0,38 + pilíř 0,5); vně volných 0,2 m | zeď 1,08 m až k založení; před ní opěrák a příložka 0,6 m |
| Západní, koruna +7,0 | **0,42 m** stupňovaná pata (0,42 do +7,7; 0,32 do +8,5; 0,25 od +8,6) | hradba 1,27 m (nadezdění 0,85 m, horní zeď na něm 0,6 m celá); zesílení 0,9 m uvnitř od −2,5 do +7,0 |
| Stropní trám | západ 0,25 m, dvůr 0,35 m (0,13 v původní zdi) | rozpětí mezi vnitřními líci 6,63 m |

### Kontrola kolize (jen zápis, nic neměněno)

- **Věžička koliduje.** Nadstavba (+8,3 až +13,2, střecha do +15,8, tyč makovice +16,8) sahá podél u do 15,4 j., patro začíná na u=0: společný pás **1,84 m** (s okapem nadstavby 2,26 m). Nad osou věžičky vychází nová střecha kolem +14,3, tedy v úrovni její střechy. Půdorysně se obrys patra překrývá s osmibokou věžičkou na 4,58 m²; zděný dřík končí v +8,0, kolize je tedy s nadstavbou a střechou nad ním. Rozměr nadstavby napříč generátor neurčuje.
- **Převýšení:** hřeben je o 0,45–0,81 m nad vrcholem věžičky (+15,8), přesahuje ho jen makovice s tyčí (do +16,8). Věžička tak přestává být nad hřebenem (ARCHITECTURE.md) a nová střecha ji z jihu zastíní.
- Vstup z nadstavby na ochoz (podlaha +8,3) je 0,3 m pod novou podlahou.
- **Ochoz a schody** u západní hradby: bez kolize. Schody 0,89 m a ochoz 5,75 m vodorovně od obrysu patra, nejvýš +7,0; okap +11,4.
- Obrys patra překrývá 0,12 m² kresleného úseku severozápadní hradby u věžičky (její ochoz +7, podlaha patra +8,6).

### Kontroly a otisky (sha256)

`MAIN`, `LIB_GROUND`, `LIB_UPPER`, `STAIR`, `GALLERY`, `wall_old`, `ROM_E`, `GOT_E` shodné s v2. Proti 4a: přibylo 271 prvků (rámeček a značka A–A), ubylo 0, změnil se 1 (`e2-knihovna-t`). Měření: `~/.venvs/svicov/bin/python work/004-etapa-3/kontrola/oddil-4b/mereni.py <teren> <prázdný dočasný adresář>`. Výřezy v `kontrola/oddil-4b/`: `rez.png`, `pata-zapad.png`, `pata-dvur.png`, `znacka-A-mapa.png`.

v1, v2 a jejich světlé PNG: nově vygenerované i soubory v `maps/` souhlasí s README. Náčrt a obě vize mají hashe shodné s oddílem 0. Terén shodný (`1985da25…d4bd`).

| Soubor | sha256 |
|---|---|
| v1 `.excalidraw` | `1f89ce5b750e1b1b214d9bc9acc610ad191d04da29c0462b839da363289fca06` |
| v1 náhled | `9424e6b096b2e31ca4dc0d5877c247648c045539712701d871f9b2681c4b30bb` |
| v2 `.excalidraw` | `c90013b5ccaed8483d3dab4dd06892eb6db24320220878a20a2da8e7d6c52d86` |
| v2 náhled | `5b836c746bc0550d580c0df94d0f8807b92a14e4f3480018da4dcbb97ec365c8` |
| v3 `.excalidraw` | `69f39a23a700447e39822829bb38a5782a5c46da24695b7a87ba17948cc71d39` |
| v3 náhled | `757f44ad07184b0ed942aa9b8f80cd9a434c8f6bd540cd9506e203bed1548982` |

Druhé generování v3 dalo stejné hashe.

### K rozhodnutí a neověřeno

- **Dvorní uložení:** horní zeď přesahuje vnitřní líc o 0,22 m. Doplnil jsem **rozšíření koruny dovnitř** (nový prvek nad zadání i 4a, spodek jen 0,05 m nad hrotem oken). Těžiště nového zdiva leží jen 0,08 m od původního vnitřního líce mezi pilíři a 0,31 m v ose pilíře (hrubě, bez střechy). Prověřit, případně zmenšit ústup 0,7 m.
- Líc gotického nadezdění (viz předpoklady): pokud je v líci hradby, západní pata na +7,0 nemá volnou korunu.
- Západní zesílení prochází sálem (kolize s pulty z 4a).
- Kolize s věžičkou: řešit před 4c.
- Založení, tvar klenby, výška opěráku, vrchol jižního štítového okna (otevřené z 4a), zobrazení ve skutečném Excalidraw (zkontrolován jen PNG).

## Oprava 4b

Hotovo 1. 12. 2026. Návrh kresby, ne kánon, bez statického výpočtu. Necommitováno.

### Změny

- `etapa3.py`: konec patra, severní štít, dveře a podesta (v plánu i ve výřezu sálu, čárkovaně), zvýšená věžička v řezu A–A, nový rámeček „podélný náčrt“ pod řezem. Dál řádek v `maps/nastroje/README.md`, v3 a světlý PNG.
- Beze změny: v1, v2, `etapy_zastavby.py`, sál, okna, hradba, Přijímna, věž, schody, ochoz, dřík, osy a rozteče pilířů, hřeben (sklon, výšky).
- Okénko etapy 2 dál ukazuje starou věžičku (+15,8), je to stav v2.

### Konec patra

| Veličina | Hodnota |
|---|---|
| Vnější líc severního štítu | u=21,4 j. = **2,57 m** (dřív u=0) |
| Zeď štítu | 0,6 m (vnitřní líc u=26,4) |
| Délka patra | 12,68 m, jižní konec u=127,05 beze změny |
| Štít → okap nadstavby | **0,31 m** |
| Štít → těleso nadstavby | 0,73 m |
| Obrys → osmiboký dřík v půdorysu | 0,91 m |

Střecha nemá přes severní štít přesah (**moje volba**); boční okapy končí v líci štítu. S přesahem 0,4 m by se štít musel posunout o dalších 0,4 m.

### Osy pilířů u nového štítu

Žádná osa není do 0,3 m od štítu, nic se neposouvalo.

| Osa 1 | Od vnitřního / vnějšího líce štítu | Hrana zesílení od vnitřního líce |
|---|---|---|
| Dvůr, u=30,25 | 0,46 / 1,06 m | **0,01 m** (prakticky se dotýká) |
| Západ, u=33,10 | 0,80 / 1,40 m | 0,50 m |

První rozteč od štítu: dvůr 0,46 m, západ 0,80 m (dřív 3,03 a 3,37 m od starého). Další rozteče beze změny.

### Věžička

- Prodloužené jsou stěny nadstavby o **1,9 m**: +8,3 až **+15,1** (dřív +13,2). Tvar střechy je stejný, zlom +15,55.
- Vrchol střechy **+17,7** (dřív +15,8), tyč s makovicí do +18,7.
- Nad hřebenem: **1,09 m** nad nejvyšším bodem (+16,61, jižní konec), 1,17 m v řezu A–A (+16,54), 1,39 m u štítu (+16,31).

### Dveře do patra

- Ve štítu, 0,9 × 1,9 m, +8,6 až +10,5. Střed na ose věžičky v=11,5 (v=7,75–15,25), v náčrtu asi (−27,0; −216,7).
- Spoj s nadstavbou: podesta dlouhá 0,73 m ve výšce +8,45, u obou dveří stupeň 0,15 m (podlaha nadstavby +8,3).
- Dveře věžička–sál a na ochoz beze změny.

### Zbylé kolize a otevřené body

- **Štít nemá pod sebou zeď:** nad zdivem knihovny a hradby leží jen asi 14 % jeho stopy (konce u bočních stěn). Zbytek stojí nad sálem. Potřebuje příčný pas nebo průvlak, nebo lehký (hrázděný) štít. K rozhodnutí.
- **Pruh sálu severně od štítu** (délka 2,57 m, 14,4 m² mimo osmiúhelník) nemá v etapě 3 zastřešení. Nekreslil jsem ho. K rozhodnutí.
- Podesta: uložení neřešeno; okap nadstavby ji kryje jen zčásti, před štítem zbývá 0,31 m.
- Příčný rozměr nadstavby generátor neurčuje; v řezu je převzatý z podélného (předpoklad). Nadstavba má nově stěny 6,8 m (dřív 4,9 m): konstrukce, mezipodlaží a okna neověřeny.
- Ve výřezu sálu se čárkovaná podesta překrývá s obloukem dveří věžička–sál (jiné podlaží).
- Obrys patra už nepřekrývá věžičku ani severozápadní hradbu (obojí 0 m²). Ostatní otevřené body ze 4b trvají. Skutečný Excalidraw nezkontrolován (jen PNG).

### Kontroly a otisky (sha256)

`MAIN`, `LIB_GROUND`, `LIB_UPPER`, `STAIR`, `GALLERY`, `wall_old`, `ROM_E`, `GOT_E` shodné s v2. Proti 4b (3185179) přibyly nové prvky a změnil se obrys patra (dvě části v každém pohledu nahradila jedna). Nové prvky jsou uvnitř svých rámečků. Měření: `~/.venvs/svicov/bin/python work/004-etapa-3/kontrola/oprava-4b/mereni.py <teren> <prázdný dočasný adresář>`. Výřezy v `kontrola/oprava-4b/`: `sever-pudorys.png`, `sever-sal.png`, `podelny-nacrt.png`, `rez.png`.

v1, v2 a jejich světlé PNG: nově vygenerované i soubory v `maps/` souhlasí s README. Náčrt, obě vize a terén (`1985da25…d4bd`) mají hashe shodné s oddílem 0.

| Soubor | sha256 |
|---|---|
| v1 `.excalidraw` | `1f89ce5b750e1b1b214d9bc9acc610ad191d04da29c0462b839da363289fca06` |
| v1 náhled | `9424e6b096b2e31ca4dc0d5877c247648c045539712701d871f9b2681c4b30bb` |
| v2 `.excalidraw` | `c90013b5ccaed8483d3dab4dd06892eb6db24320220878a20a2da8e7d6c52d86` |
| v2 náhled | `5b836c746bc0550d580c0df94d0f8807b92a14e4f3480018da4dcbb97ec365c8` |
| v3 `.excalidraw` | `219329f35d83979ec6bc742afd8f047fded7672b8a57edb04c316cf256b717d2` |
| v3 náhled | `39c843fce4be84ed7d4e8c9befa36073b0ca2e1d04a9bc05296bdb28c8aa182d` |

Druhé generování v3 dalo stejné hashe.

## 4c. Patro knihovny – pohled

Hotovo 1. 12. 2026. Návrh kresby, ne kánon, bez statického výpočtu. Necommitováno. Odvodnění nekresleno.

### Co je nakresleno

- Nový rámeček „Knihovna, etapa 3 (návrh): pohled z nádvoří“ pod podélným náčrtem (`Cv(u,h)`, měřítko 1,5× řezu, vlastní měřítko 2 m). Pohled z nádvoří: **vlevo jih, vpravo sever** (zrcadlově k pohledu zvenčí).
- Etapa 2: dvorní zeď do +8,6, pět lomených oken sálu (šířka 1,08 m podle půdorysu), opěráky v osách `BAYS[1:-1]` a nárožní opěrák. Před nimi příložky ze 4a/4b.
- Patro: ustoupená horní zeď +8,6 až po okap, čtyři pilíře v osách 4a, čtyři menší lomená okna nad okny sálu 2–5 (u=42,9 / 66,9 / 89,7 / 112,5), sedlová střecha s hřebenem a okapem ze 4b, koruna +11,6 čárkovaně (skrytá za okapem).
- Jih: patro končí 0,70 m za čelem štítu. Jižní štítové okno je z boku, čárkovaně pod podlahou patra; zasklení leží 0,16 m před koncem patra (jako ve 4a).
- Změněno: `etapa3.py`, řádek v `maps/nastroje/README.md`, v3 a světlý PNG. `etapy_zastavby.py` beze změny.

### Napojení na věžičku (hodnoty z opravy 4b)

- Patro na věžičku nedosedá: štít u=21,4 (2,57 m), mezera od okapu nadstavby 0,31 m (v souřadnicích 0,305 m).
- Nadstavba do +15,1, vrchol +17,7, tyč s makovicí do +18,7. Dřík, trám a košník jsou vidět jen tam, kde je nekryje dvorní zeď.
- Dveře 0,9 × 1,9 m ve štítu (+8,6 až +10,5) jsou z boku, čárkovaně v tloušťce štítu. Podesta +8,45 a stupně 0,15 m (+8,3 → +8,45 → +8,6) jsou za dvorní zdí, čárkovaně.
- Severně od štítu nad +8,6 patro není. Pruh sálu zůstává bez zastřešení (otevřený bod z opravy 4b); pohled tam žádnou střechu nekreslí.

### Tabulka shody

Hodnoty jsou přečtené zpět z nakreslených prvků v3. Výšky v m nad nádvořím, u v m od severozápadního rohu. Řádek „hřeben u jižního konce“ se porovnává s funkcí `lf_ridge`.

| Prvek | Zdroj | 4a/4b (m) | 4c (m) | Rozdíl (m) |
|---|---|---|---|---|
| podlaha patra | 4b řez | 8,60 | 8,60 | 0,00 |
| římsa / koruna knihovní zdi | 4b řez | 8,60 | 8,60 | 0,00 |
| koruna horní zdi (skrytá) | 4b řez | 11,60 | 11,60 | 0,00 |
| okap | 4b řez | 11,37 | 11,37 | 0,00 |
| hřeben v ose 4 | 4b řez | 16,53 | 16,54 | 0,00 |
| hřeben u severního štítu | oprava 4b náčrt | 16,31 | 16,31 | 0,00 |
| hřeben u jižního konce | oprava 4b (výpočet) | 16,61 | 16,61 | 0,00 |
| parapet okna sálu | 4b řez | 4,80 | 4,80 | 0,00 |
| hrot okna sálu | 4b řez | 7,90 | 7,90 | 0,00 |
| patka okna sálu | 4b řez | 7,10 | 7,10 | 0,00 |
| podlaha sálu (kóta) | 4b řez | 3,80 | 3,80 | 0,00 |
| opěrák u zdi | 4b řez | 7,00 | 7,00 | 0,00 |
| opěrák na vnějším líci | 4b řez | 6,20 | 6,20 | 0,00 |
| příložka u opěráku | 4b řez | 6,00 | 6,00 | 0,00 |
| příložka na vnějším líci | 4b řez | 5,40 | 5,40 | 0,00 |
| pilíř u zdi | 4b řez | 11,30 | 11,30 | 0,00 |
| pilíř na vnějším líci | 4b řez | 10,90 | 10,90 | 0,00 |
| vrchol věžičky (řez) | 4b řez | 17,70 | 17,70 | 0,00 |
| vrchol věžičky (náčrt) | oprava 4b náčrt | 17,70 | 17,70 | 0,00 |
| stěny nadstavby nahoře | oprava 4b náčrt | 15,10 | 15,10 | 0,00 |
| dveře: spodek | oprava 4b náčrt | 8,60 | 8,60 | 0,00 |
| dveře: vrch | oprava 4b náčrt | 10,50 | 10,50 | 0,00 |
| dveře: sever (u) | oprava 4b náčrt | 2,57 | 2,57 | 0,00 |
| dveře: jih (u) | oprava 4b náčrt | 3,17 | 3,17 | 0,00 |
| podesta: spodek | oprava 4b náčrt | 8,30 | 8,30 | 0,00 |
| podesta: vrch | oprava 4b náčrt | 8,45 | 8,45 | 0,00 |
| podesta: sever (u) | oprava 4b náčrt | 1,84 | 1,84 | 0,00 |
| podesta: jih (u) | oprava 4b náčrt | 2,57 | 2,57 | 0,00 |
| mezera okap nadstavby → štít | oprava 4b náčrt | 0,30 | 0,30 | 0,00 |
| vnější líc severního štítu (u) | 4a půdorys | 2,57 | 2,57 | 0,00 |
| jižní konec patra (u) | 4a půdorys | 15,25 | 15,25 | 0,00 |
| délka patra | 4a půdorys | 12,68 | 12,68 | 0,00 |
| osa pilíře 1 (u) | 4a půdorys | 3,63 | 3,63 | 0,00 |
| osa pilíře 2 (u) | 4a půdorys | 6,66 | 6,66 | 0,00 |
| osa pilíře 3 (u) | 4a půdorys | 9,40 | 9,40 | 0,00 |
| osa pilíře 4 (u) | 4a půdorys | 12,13 | 12,13 | 0,00 |

Žádný rozdíl nad 0,05 m, **bez nálezu**.

### Předpoklady pohledu (nové, k potvrzení)

- Šířka pilířů 0,6 m (4a ji pro dvorní stranu neurčuje; převzato ze západních pilířů v podélném náčrtu).
- Okna patra: parapet +9,5, patka +10,5, hrot +11,1 (0,27 m pod okapem, 0,5 m pod korunou); od pilířů nejméně 0,72 m.
- Dvorní okna sálu a jižní štítové okno ve výškách oken v hradbě (+4,8 / +7,1 / +7,9). Nárožní opěrák ve výšce ostatních (+6,2 až +7,0).

### Nekresleno a neověřeno

- Přízemní štěrbiny (generátor neurčuje výšky), severozápadní hradba a dveře do věžičky před jejím dříkem (pohled je tam neúplný), okna nadstavby po zvýšení.
- Skutečný Excalidraw nezkontrolován (jen PNG). Otevřené body ze 4b a opravy 4b trvají.

### Kontroly a otisky (sha256)

`MAIN`, `LIB_GROUND`, `LIB_UPPER`, `STAIR`, `GALLERY`, `wall_old`, `ROM_E`, `GOT_E` shodné s v2. Proti opravě 4b (68961eb): přibylo 754 prvků, všechny z pohledu 4c, ubylo 0, změnilo se 0 (bez ohledu na `index`, `seed`, `versionNonce`). Všechny nové prvky jsou uvnitř rámečku a žádný cizí do něj nezasahuje. Měření: `~/.venvs/svicov/bin/python work/004-etapa-3/kontrola/oddil-4c/mereni.py <teren> <prázdný dočasný adresář>`. Výřezy v `kontrola/oddil-4c/`: `pohled.png`, `vezicka.png`, `jizni-stit.png`.

v1, v2 a jejich světlé PNG: nově vygenerované i soubory v `maps/` souhlasí s README. Náčrt, obě vize a terén (`1985da25…d4bd`, kopie hotového souboru) mají hashe shodné s oddílem 0.

| Soubor | sha256 |
|---|---|
| v1 `.excalidraw` | `1f89ce5b750e1b1b214d9bc9acc610ad191d04da29c0462b839da363289fca06` |
| v1 náhled | `9424e6b096b2e31ca4dc0d5877c247648c045539712701d871f9b2681c4b30bb` |
| v2 `.excalidraw` | `c90013b5ccaed8483d3dab4dd06892eb6db24320220878a20a2da8e7d6c52d86` |
| v2 náhled | `5b836c746bc0550d580c0df94d0f8807b92a14e4f3480018da4dcbb97ec365c8` |
| v3 `.excalidraw` | `5425a1cf5c6bee735f741360d181a873245dec07b2a8cfabca470631d63f6e99` |
| v3 náhled | `e38667460dbba523c9c79094a00dbc7be05e94dd3aff652309c5766835c71067` |

Druhé generování v3 dalo stejné hashe.

## 5a. SZ křídlo – půdorys

Hotovo 1. 12. 2026. Návrh kresby, ne kánon, bez statického výpočtu. Necommitováno. Přízemí: **otevřené podloubí** (doporučení designera, uživatel nerozhodl). Řez a pohled přijdou v 5b, odvodnění nekresleno.

### Co je nakresleno

- Obrys patra +7 m tlustě čárkovaně, nový řádek legendy „SZ křídlo (etapa 3), patro +7 m, obrys“.
- Souvislá vnitřní podpora u SZ a severní hradby (`etapa3-szk-podpora`, `cross`) a 5 pilířů (`etapa3-szk-pilire`, `cross`).
- Čelo k věžičce s dveřmi (čárkovaně, nad řezem), křídlo dveří se otvírá do křídla; podesta k dříku věžičky.
- Popisek „SZ křídlo, podloubí (etapa 3)“. Popisek schodišťové věžičky posunut pod pilíře, kryl by je. V řádku legendy etapy 3 je „SZ křídlo“.
- Změněno: `etapa3.py`, řádek v `maps/nastroje/README.md`, v3 a světlý PNG. `etapy_zastavby.py` beze změny.

### Obrys a konec křídla

| Roh | Náčrt (j.) | m |
|---|---|---|
| konec: dvorní hrana × severní hradba | (103,0; −299,0) | (12,36; −35,88) |
| SZ cíp (lom hradby) | (45,3; −307,5) | (5,44; −36,90) |
| líc SZ hradby u věžičky | (−8,4; −257,5) | (−1,00; −30,90) |
| roh volného prostoru kolem nadstavby | (2,4; −251,7) | (0,28; −30,21) |
| čelo s dveřmi, druhý konec | (7,7; −234,0) | (0,92; −28,08) |
| u severní zdi knihovny | (4,3; −227,6) | (0,51; −27,32) |
| začátek dvorní hrany | (22,5; −216,5) | (2,70; −25,98) |

- **Konec určen takto:** lom hradby (cíp) je průsečík přímek proložených kresleným dvorním lícem SZ a severní hradby. Křídlo se v něm láme podle červené linie vize, jde po severní hradbě na východ a končí tam, kde dvorní hrana z vize protne její líc. Dvorní hrana se od bodů (22; −216) a (102; −298) liší o 0,09 a 0,17 m. Konec je klín se špičkou zhruba 54°.
- **Délky:** líc SZ hradby pod křídlem 8,81 m, líc severní hradby 6,98 m, dvorní hrana 13,83 m.
- **Šířka** (od líce hradby k dvorní hraně, včetně podpory a pilíře): u SZ hradby 5,7–6,1 m; podél severní se zužuje z asi 9 m u cípu k nule na konci. Plocha obrysu 66,5 m².
- **U knihovny:** hranice je severní líc zbylé příčné zdi; od patra knihovny je křídlo 2,80 m.
- **U věžičky:** obrys obchází osmiúhelník 0,30 m vně okapu nadstavby (**moje volba**, stejný odstup jako severní štít patra). Předpokládá, že nadstavba je osmiboká nebo se do něj vejde; generátor její příčný rozměr neurčuje a 4b ho v řezu bral jako rovný podélnému.

### Koruna a uložení

| Úsek | Šířka koruny min / průměr / max (m) |
|---|---|
| SZ hradba | 1,07 / 1,10 / 1,14 |
| Severní hradba | 1,05 / 1,06 / 1,09 |

Měřeno kolmo na líc po 0,12 m, bez 1,3 m kolem lomu a bez úseku u věžičky mimo křídlo.

**Zvolena vnitřní podpora.** Po ochozu 1,0 m zbývá na koruně jen 0,05–0,14 m, to na uložení zdi nestačí. Souvislá podpora šířky **0,5 m** (návrh) stojí vedle hradby na vlastním založení (hloubka neověřena) a nese zeď křídla u hradby. Koruna zůstává celá volná: obrys, podpora, pilíře i podesta se zdivem `MAIN` mají průnik 0 m². Podpora začíná u volného prostoru kolem nadstavby (asi 2,8 m od osy věžičky) a je v jednom kuse.

### Pilíře

5 pilířů 0,6 × 0,6 m, vnější líc na dvorní hraně, **4 pole osově 3,05 m, světle 2,45 m**. Sál knihovny má rozteče 3,03 a 2,74 m; počet polí je zaokrouhlený podle jejich průměru.

| Pilíř | Střed (m) | Ověření krajních |
|---|---|---|
| P1 | (2,69; −26,41) | 0,08 m od příčné zdi, 0,11 m od zdiva knihovny; 2,08 m od dveří věžička–dvůr |
| P2 | (4,82; −28,59) | |
| P3 | (6,95; −30,77) | |
| P4 | (9,07; −32,95) | 2,47 m od podpory |
| P5 | (11,20; −35,13) | **dosedá na podporu** (0 m), 0,49 m od líce severní hradby |

Schody ve věžičce jsou uvnitř dříku, pilíře se jich netýkají. Západní schody k ochozu jsou na druhé straně knihovny.

### Světlé šířky

| Místo (náčrt j.) | m |
|---|---|
| Kolmo za pilíři P1–P4 k podpoře nebo zdivu | 3,96 / 4,86 / 4,71 / 4,21 |
| **Nejužší průchod:** mezi dříkem věžičky (−9; −247) a čelem podpory (−4,5; −255) | **1,14** |
| Dveře věžička–dvůr (křídlo a oblouk) → podpora | 1,65 |
| Dveře věžička–dvůr → pilíře (P1) | 2,08 |
| Pole mezi pilíři | 2,45 |
| Severní konec: P5 a podpora | 0, za P5 se podél hradby neprojde |
| P1 → obruba studny (i rumpál), od (22,5; −216,5) k (71,4; −162,7) | 8,72 |
| Osa cesty od brány → obrys patra, (67,1; −262,2) | 4,96 |
| Osa cesty → pilíře, (61,4; −256,4) | 4,99 |
| Osa cesty → podpora | 6,10 |

- Místo 1,14 m je slepý kout mezi věžičkou a začátkem podpory, hlavní cesta od dveří do dvora jím nevede.
- Pro srovnání: v místě cesty (96,6; −233,3), nejblíž křídlu, je ve v2 nejbližší stavba 2,44 m daleko, křídlo tam je 4,96 m od osy.

### Dveře a podesta

- Dveře 0,9 m v šikmém čele proti věžičce, střed (0,60; −29,14) m; zeď čela 0,5 m (návrh).
- Podesta +7,0: délka **1,10 m**, šířka 0,9 m, od čela k líci dříku. Leží nad dveřmi věžička–dvůr.
- Ostatní dvě krátké strany volného prostoru kolem nadstavby mají jen obrys, zeď v nich nakreslená není.

### Kolize a otevřené body (nic neopraveno)

- **Napojení v +7 se na dnešní věžičku nedá postavit beze změny:** dřík v tom místě nemá otvor, nadstavba začíná trámem v +8,0 a podlahu má v +8,3. Pod jejím přesahem (0,30 m) zbývá nad podestou 1,0 m. Pro 5b rozhodnout: otvor v dříku (zásah do věžičky a kolize s přesahem), nebo stupně 1,3 m na úroveň nadstavby (potřebují asi 1,5 m délky, tedy posunout čelo). Podesta v půdorysu je proto jen záměr spojení.
- Ochoz: koruna má 1,05–1,14 m, tedy těsně nad 1,0 m. Průchod přes věžičku a přístup z +7 na ochoz (+8,3) generátor nekreslí.
- Jestli střecha a horní zeď křídla nechají nad ochozem volný pruh a výhled, ukáže až řez.
- Založení podpory a pilířů, uložení patra na zbylé příčné zdi (její výšku generátor neurčuje), styk s knihovnou a zobrazení ve skutečném Excalidraw neověřeny (zkontrolován jen PNG).

### Kontroly a otisky (sha256)

`MAIN`, `LIB_GROUND`, `LIB_UPPER`, `STAIR`, `GALLERY`, `WELL`, `wall_old`, `ROM_E`, `GOT_E` a cesta shodné s v2. Proti 4c (b57f298): přibylo 111 prvků, ubylo 0, změnilo se 31 (popisek věžičky, legenda a měřítko o řádek níž). Měření: `~/.venvs/svicov/bin/python work/004-etapa-3/kontrola/oddil-5a/mereni.py <teren> <prázdný dočasný adresář>`. Výřezy v `kontrola/oddil-5a/`: `kridlo.png`, `vezicka.png`, `sz-cip.png`, `studna-pilir.png`.

v1, v2 a jejich světlé PNG: nově vygenerované i soubory v `maps/` souhlasí s README. Náčrt, obě vize a terén (`1985da25…d4bd`, kopie hotového souboru) mají hashe shodné s oddílem 0.

| Soubor | sha256 |
|---|---|
| v1 `.excalidraw` | `1f89ce5b750e1b1b214d9bc9acc610ad191d04da29c0462b839da363289fca06` |
| v1 náhled | `9424e6b096b2e31ca4dc0d5877c247648c045539712701d871f9b2681c4b30bb` |
| v2 `.excalidraw` | `c90013b5ccaed8483d3dab4dd06892eb6db24320220878a20a2da8e7d6c52d86` |
| v2 náhled | `5b836c746bc0550d580c0df94d0f8807b92a14e4f3480018da4dcbb97ec365c8` |
| v3 `.excalidraw` | `f51bba6b9ea83d603cffef70897a28e9322844fab6e7f7b6ce11130638a583dc` |
| v3 náhled | `a4ce7b1a4bc2938620016aaa65f7ed3a0766e68162f3406e6cd4e0095a3db373` |

Druhé generování v3 dalo stejné hashe.

## 5b. SZ křídlo – řez a pohled

Hotovo 1. 12. 2026. Návrh kresby, ne kánon, bez statického výpočtu. Necommitováno. Změněno: `etapa3.py`, řádek v `maps/nastroje/README.md`, v3 a světlý PNG. `etapy_zastavby.py` beze změny.

### Výška patra a dveře (bod 0)

- Podlaha patra **+7,0 = koruna hradby = ochoz** (rozhodnutí mastera, varianta A; předpoklad).
- Z půdorysu odstraněna podesta a dveře v čele; čelo je teď jedna plná zeď.
- Uzamykatelné dveře **0,9 × 1,9 m** v zadní zdi (na vnitřní podpoře), práh +7,0 rovně na ochoz, křídlo do křídla (čárkovaně, nad řezem).
- Poloha: 3,16–4,06 m po SZ hradbě (od počátku proložené přímky líce), střed (−0,30; −31,56) m. Od začátku podpory ostění **0,35 m** (předpoklad; při 0,30 m křídlo dveří zavadilo o roh čela).
- Cesta z ochozu do věžičky (+8,3) se neřešila, zůstává otevřený bod z v2. Věžička beze změny.

### Řez B–B: poloha

- Kolmo na SZ hradbu v ose pole **mezi P2 a P3**: t = 4,87 m po řadě pilířů, 6,85 m po hradbě, bod na ose pilířů (49,0; −247,3) j.
- Proč tam: 1,21 m od nejbližšího pilíře, 2,79 m od dveří (zadní zeď je v řezu plná), 4,69 m od knihovny, mimo věžičku i cíp; značka v mapě nekříží popisky.
- Pohled k severovýchodu (hradba vlevo jako v A–A). Dveře a věžička jsou tím za zády; jsou v půdorysu a v pohledu.

### Střecha

**Pultová, 30°, šindel, spád do nádvoří.** Jedna rovina, vysoká hrana nad zadní zdí bez přesahu, takže ochoz nepřekrývá. Sedlová by měla jeden spád k ochozu. U severovýchodního konce je okap v půdorysu seříznutý lícem hradby.

### Kóty (m nad nádvořím)

| Úroveň | m | Původ |
|---|---|---|
| nádvoří | ±0 | generátor |
| pata / vrchol oblouku | +4,5 / +6,2 | návrh |
| trám podlahy | +6,6 až +6,9 | návrh |
| podlaha patra, práh dveří | +7,0 | rozhodnutí mastera |
| koruna hradby = ochoz | +7,0 | `H_WALL` |
| cimbuří | +8,0 | pohled v2; na SZ hradbě v řezu jen čárkovaně, tloušťka neurčená |
| parapet / pata / hrot oken patra | +8,0 / +9,0 / +9,5 | návrh |
| nadpraží dveří | +8,9 | návrh |
| koruna dvorní zdi (spodek vazného trámu) | +10,0 | světlá výška 3,0 |
| vazný trám nahoře | +10,25 | návrh |
| okap | +10,02 | přesah 0,4 m |
| horní hrana střechy v řezu | +13,65 | sklon 30° |
| horní hrana střechy nejvýš (u věžičky) | +13,76 | |
| dřík věžičky / vrchol věžičky | +8,0 / +17,7 | generátor, oprava 4b |
| hradba dole (kreslená pata) | −2,5 | `H_FOOT` |
| nové založení (kreslené) | −1,0 | neověřeno |

Tloušťky a šířky: hradba v řezu 1,11 m; podpora 0,5 m (5a); zadní zeď **0,5 m** (návrh, aby neležela na koruně); dvorní zeď a pilíře 0,6 m; světlá šířka patra a podloubí za pilíři v řezu 4,79 m.

### Kontrola (jen zápis, nic neopravováno)

| Co | Výsledek |
|---|---|
| Podchozí výška podloubí | pod vrcholem oblouku 6,2 m, u pilíře 4,5 m, pod trámy 6,6 m; 4 oblouky po 2,45 m |
| Koruna před dveřmi | 1,12–1,14 m (bez odečtu cimbuří) |
| Volno po ochozu od ostění dveří k věžičce | 1,15 m k trámu nadstavby (1,28 m k tělesu); dál jen **1,0 m výšky (nález, už z v2)** |
| Nad dveřmi | k vaznému trámu 1,10 m; ke střeše uvnitř 4,54–4,56 m; zadní zeď nad nadpražím u hradby 4,83–4,85 m |
| Křídlo dveří | celé v obrysu patra, otevřené 0,01 m od čela (**těsné**) |
| Výška ochozu pod střechou křídla | střecha ochoz nepřekrývá (průnik 0 m²), volná výška neomezená, splňuje ≥ 2,0 m |
| Střecha × věžička | vodorovně 0,30 m od okapu nadstavby, 0,72 m od tělesa, 1,02 m od dříku; vrch 13,76 pod okapem 15,1; bez kolize |
| Střecha × patro knihovny | 2,70 m od obrysu patra; bez kolize |
| Střecha × spodní zdivo knihovny | v půdorysu se dotýkají, okap 10,02 je nad nadezděním 8,6; výšku zbylé příčné zdi generátor neurčuje |

**Nálezy a otevřené body**

- **Patro je u věžičky otevřené:** dvě krátké strany nemají v půdorysu zeď (0,93 m od podpory k čelu, 0,87 m od čela ke knihovně; stav z 5a). Zamykací dveře nedávají smysl, dokud se neuzavřou. Pohled je kreslí uzavřené (předpoklad).
- Zadní zeď stojí hned vedle ochozu až do +13,65 (6,65 m nad ním); výhled a obrana z ochozu do nádvoří tu zanikají.
- Tloušťka cimbuří není určená; podle ní se zúží ochoz 1,11 m.
- Neověřeno: statika, založení, rozpětí trámů a krov v širší části u cípu, terén vně SZ hradby (nekreslen), zobrazení ve skutečném Excalidraw.
- Pohled nekreslí knihovnu před patou věžičky, vnitřek podloubí, podporu za oblouky ani dveře věžička–dvůr. Plný pruh vpravo od P5 zastupuje ustupující podporu, neleží v rovině fasády.
- Odvodnění nekresleno.
- `kontrola/oddil-5a/mereni.py` s novým kódem neběží (čte zrušenou podestu); platí pro commit 345fc35.

### Shoda pohledu s půdorysem 5a

| Prvek (t po řadě pilířů, m) | Půdorys | Pohled | Rozdíl |
|---|---|---|---|
| P1 osa | 0.300 | 0.300 | 0.000 |
| P1 šířka | 0.600 | 0.600 | 0.000 |
| P2 osa | 3.346 | 3.346 | 0.000 |
| P2 šířka | 0.600 | 0.600 | 0.000 |
| P3 osa | 6.391 | 6.391 | 0.000 |
| P3 šířka | 0.600 | 0.600 | 0.000 |
| P4 osa | 9.437 | 9.437 | 0.000 |
| P4 šířka | 0.600 | 0.600 | 0.000 |
| P5 osa | 12.482 | 12.482 | 0.000 |
| P5 šířka | 0.600 | 0.600 | 0.000 |
| pole 1 světlost | 2.446 | 2.446 | 0.000 |
| okno 1 osa / osa pole | 1.823 | 1.823 | 0.000 |
| pole 2 světlost | 2.446 | 2.446 | 0.000 |
| okno 2 osa / osa pole | 4.868 | 4.868 | 0.000 |
| pole 3 světlost | 2.446 | 2.446 | 0.000 |
| okno 3 osa / osa pole | 7.914 | 7.914 | 0.000 |
| pole 4 světlost | 2.446 | 2.446 | 0.000 |
| okno 4 osa / osa pole | 10.959 | 10.960 | 0.000 |
| dveře levé ostění | 1.450 | 1.450 | 0.000 |
| dveře pravé ostění | 2.349 | 2.349 | 0.000 |
| konec křídla | 13.832 | 13.832 | 0.000 |

4 oblouky a 5 pilířů v obou. Žádný rozdíl nad 0,05 m.

### Kontroly a otisky (sha256)

`MAIN`, `LIB_GROUND`, `LIB_UPPER`, `STAIR`, `GALLERY`, `WELL`, `wall_old`, `ROM_E`, `GOT_E` a cesta shodné s v2. Proti 345fc35: přibylo 846 prvků (řez, pohled, značka B–B, čelo, otvor dveří a popisek), ubyly 3 (dvě části čela, podesta), změnily se 2 (křídlo a oblouk dveří). Měření: `~/.venvs/svicov/bin/python work/004-etapa-3/kontrola/oddil-5b/mereni.py <teren> <prázdný dočasný adresář>`. Výřezy v `kontrola/oddil-5b/`: `rez.png`, `ulozeni.png`, `pohled.png`, `vezicka.png`, `znacka-mapa.png`.

v1, v2 a jejich světlé PNG: nově vygenerované i soubory v `maps/` souhlasí s README.

| Soubor | sha256 |
|---|---|
| v1 `.excalidraw` | `1f89ce5b750e1b1b214d9bc9acc610ad191d04da29c0462b839da363289fca06` |
| v1 náhled | `9424e6b096b2e31ca4dc0d5877c247648c045539712701d871f9b2681c4b30bb` |
| v2 `.excalidraw` | `c90013b5ccaed8483d3dab4dd06892eb6db24320220878a20a2da8e7d6c52d86` |
| v2 náhled | `5b836c746bc0550d580c0df94d0f8807b92a14e4f3480018da4dcbb97ec365c8` |
| v3 `.excalidraw` | `8172a3dcfc13a04e20e8f8a1473c3d0713b104f07b38b1eff65c87b9a3c4f8c7` |
| v3 náhled | `51ee0ccbaf8b7323b4063251b56bfa65b145df64a6550ade2eec2f200c7ea766` |

Druhé generování v3 dalo stejné hashe.

## 6. Společná kontrola

Hotovo 1. 12. 2026. Jen měření a zápis, **geometrie ani popisky se neměnily** (ani kosmetická oprava). v1, v2, `etapy_zastavby.py` a `etapa3.py` beze změny. Necommitováno.

### Pracovní volby (čekají na uživatele)

| Volba | Pracovně | Stav |
|---|---|---|
| Vstupní dům | **Přijímna** (i název je pracovní) | doporučení designera, uživatel nerozhodl |
| Přízemí SZ křídla | **otevřené podloubí** | doporučení designera, uživatel nerozhodl |
| Most (úkol 003) | **varianta A** | čeká na uživatele |

### Příkaz a vstupy

Příkaz jako v oddílu 0: `terrain.py ../svicov-tom-plan.excalidraw <teren> t=0.6 gdrop=1.0 west=3 river=1 lmin=-7 kfar=0.2 kbank=0.4 south=1 hill=1`, pak `ETAPY=etapa3.py … draw.py <teren> <v3>`, `RS=0.6 render.py`, `rsvg-convert`. Měření oddílu 6 (z kořene projektu): `~/.venvs/svicov/bin/python work/004-etapa-3/kontrola/oddil-6/mereni.py <teren> <prázdný dočasný adresář>`; výpis je v `kontrola/oddil-6/vystup.txt` (písmo pro odhad textů bere PIL ze systémového `python3`).

| Soubor | sha256 |
|---|---|
| vstupní náčrt `maps/svicov-tom-plan.excalidraw` | `a99485a796457b85d5dd8d4035a4ea156c882de349a1abdf6915db202aa6b2c3` |
| terén (nově vygenerovaný od nuly) | `1985da2578f5e30b32e7bdc4c8fc9f53f6c6ad799dc5032853d1e26b7e2ed4bd` |
| `uzivatel-vize-etapa3.png` | `a7ce06c190aa5beaabb9da28633e5db0a803e5f23ba144100a734961f2dcdd41` |
| `maps/svicov-plan-etapa3-vize.excalidraw` | `7e7dddb99ed109aca5bbcceadd58ec758727f15f84f575f89ea9cf71b0d63946` |
| v1 `.excalidraw` | `1f89ce5b750e1b1b214d9bc9acc610ad191d04da29c0462b839da363289fca06` |
| v1 náhled | `9424e6b096b2e31ca4dc0d5877c247648c045539712701d871f9b2681c4b30bb` |
| v2 `.excalidraw` | `c90013b5ccaed8483d3dab4dd06892eb6db24320220878a20a2da8e7d6c52d86` |
| v2 náhled | `5b836c746bc0550d580c0df94d0f8807b92a14e4f3480018da4dcbb97ec365c8` |
| v3 `.excalidraw` | `8172a3dcfc13a04e20e8f8a1473c3d0713b104f07b38b1eff65c87b9a3c4f8c7` |
| v3 náhled | `51ee0ccbaf8b7323b4063251b56bfa65b145df64a6550ade2eec2f200c7ea766` |

### 1. Průchody ve dvoře (m)

U tras: průměr největšího kruhu, který projde od bodu 1,9 m za vnitřní branou k cíli, tedy nejužší místo nejvolnější trasy. Překážky jsou přízemní stavby, studna s rumpálem a otevřené křídlo věžička–dvůr (jediné, které se otevírá do dvora; nová přízemní křídla jdou dovnitř, dveře SZ křídla jsou v patře). Souřadnice v jednotkách náčrtu. **N** = pod 1,5 m.

| Místo | v2 | v3 | Rozdíl | Kde, čím omezeno (v3) |
|---|---|---|---|---|
| Průchody G1 a G2 vnitřní brány | 2,00 | 2,00 | 0,00 | beze změny (hlavní brána 2,50) |
| Brána → studna | 7,34 ¹ | 6,64 | −0,70 | (97; −254) severní hradba / SZ pilíře |
| Za západním koncem osamělé zdi, kolmo k cestě ² | 6,49 | 5,88 | −0,61 | (57; −166) |
| Studna s rumpálem – kuchyně | 0,94 | **0,90 N** | −0,04 | (100; −151) u kliky; obruba bez rumpálu 1,71 |
| Studna – sklad / knihovna / hradba | — / 6,07 / 7,42 | 3,19 / 6,07 / 7,42 | — / 0 / 0 | |
| Studna – dvorní příložky / SZ pilíře | — | 5,47 / 8,72 | — | |
| Studna s rumpálem – osa cesty (od osy, ne šířka) | 1,20 | 1,20 | 0,00 | obruba bez rumpálu 1,62 |
| Brána → konec cesty pod věží | 6,07 | 5,47 | −0,60 | (44; −167) studna / příložky |
| Schody na ochoz / ochoz / dveře věže (šířka) | 1,00 / 1,20 / 1,00 **N** | totéž | 0,00 | dřevěný přístup k věži z v2 |
| Brána → pata schodů, z boku | **1,30 N** | **1,30 N** | 0,00 | (−77; −112) schody / knihovna |
| Brána → pata schodů, zepředu | **0,18 N** | **0,18 N** | 0,00 | čelo 1. stupně – knihovna 0,19–0,88 |
| Brána → dveře Přijímny (ve v2 totéž místo) | 6,07 | 3,32 | −2,75 | u dveří, Přijímna / schody |
| Volná hloubka před dveřmi Přijímny | 33,24 | 6,93 | −26,30 | k příložce |
| Spára schody – Přijímna | — | **0,16 N** | — | (−62; −60) u hlavy schodů, není to průchod |
| Brána → dveře skladu (ve v2 totéž místo) | 7,34 ¹ | 6,64 | −0,70 | jako ke studni |
| Líc skladu – studna / před dveřmi skladu | 3,19 / 10,49 | 3,19 / 10,49 | 0,00 | |
| Brána → dveře dílny | 6,07 | 5,47 | −0,60 | (44; −167) |
| Volná hloubka před dílnou / kuchyní | 13,08 / 11,70 | 13,36 / 11,09 | +0,27 / −0,61 | |
| Brána → jižní dveře knihovny | 3,50 | 2,61 | −0,88 | (−42; −77) knihovna / Přijímna |
| Brána → dveře věžička–dvůr | 2,84 | 2,45 | −0,39 | vede polem P1–P2 |
| Podloubí: pole mezi pilíři | — | 2,45 (4×) | — | |
| Podloubí: kolmo za P1 / P2 / P3 / P4 | — | 3,97 / 4,85 / 4,71 / 4,22 | — | |
| Podloubí: za P5 | — | **0 N** | — | P5 dosedá na podporu |
| P1 – příčná zeď / knihovna | — | **0,08 / 0,11 N** | — | (20; −219) spára |
| P5 – severní hradba | — | **0,49 N** | — | (94; −298) |
| Kout dřík věžičky – čelo podpory | — | **1,14 N** | — | (−7; −251) slepý kout |
| Výseč dveří věžička–dvůr – podpora / P1 | — | 1,65 / 2,08 | — | otevřené křídlo 2,70 / 2,05 |
| Otevřené křídlo věžička–dvůr – hradba | **0,25 N** | **0,25 N** | 0,00 | u pantu, geometrie z v2 |

¹ Omezeno už u začátku trasy, dál žádné užší místo. ² Měřeno `oddil-1/mereni.py` (v v3 po oddílu 1 vyšlo 6,49; zúžení přišlo s pozdějšími oddíly).

Žádná z měřených hlavních tras ke studni, k přízemním dveřím a podloubím není pod 1,5 m. Přístup na schody je pod 1,5 m už ve v2.

### 2. Kolize v půdorysu (překryv m²)

Pás cesty je pracovně 2 m (1 m od osy).

| Nová stavba | Pás cesty | Studna | Průchody bran | K ose cesty m | Překryv se starou stavbou |
|---|---|---|---|---|---|
| prodloužení kuchyně | 0 | 0 | 0 | 5,57 | 0 |
| sklad (stopa a zeď) | 0 | 0 | 0 | 1,74 | 0 |
| zeď dílny | 0 | 0 | 0 | 4,08 | 4,39 ve staré stopě dílny (záměr, nahrazuje dřevo) |
| Přijímna | 0 | 0 | 0 | 7,33 | 6,42 pod ochozem +7 (záměr, jiná úroveň) |
| příložky dvůr | 0 | 0 | 0 | 4,06 | 0 |
| příložky západ | 0 | 0 | 0 | 12,12 | 1,88 uvnitř stopy knihovny (záměr; v sále by kryly pulty, viz 4a) |
| SZ podpora | 0 | 0 | 0 | 6,10 | 0 |
| SZ pilíře | 0 | 0 | 0 | 4,99 | 0 |

- Nové mezi sebou: překryv **0** (jen dotyk kuchyně–sklad a podpora–P5). Se zdivem `MAIN` všude 0.
- Nad terénem: patro knihovny, patro i střecha SZ křídla mají 0 s průchody bran i pásem cesty (k ose 6,22 / 4,96 / 4,56 m) a navzájem s knihovnou. Patro knihovny leží 10,82 m² nad korunou hradby (záměr).
- `MAIN`, `LIB_GROUND`, `LIB_UPPER`, `STAIR`, `GALLERY`, `WELL`, `WORKSHOP`, `wall_old`, `ROM_E`, `GOT_E`, cesta a řezy bran shodné s v2.

### 3. Odtok (bez ověření po terénu, nic nekresleno)

| Střecha | Spád | Okap a dveře |
|---|---|---|
| prodloužená kuchyně | do dvora (společná šipka se skladem) | okap po dvorním líci vede **nad starými dveřmi a novým oknem**; hrot šipky 1,4 m od okna, 8,4 m od dveří |
| sklad | do dvora | okap **nad dveřmi skladu**; hrot 3,5 m od jejich středu (3,0 m od ostění), 2,3 m od studny |
| Igorova dílna | do dvora | okap **nad dveřmi dílny**; hrot 2,06 m od středu dveří |
| Přijímna (pultová) | do dvora | okap **nad dveřmi**; hrot 2,52 m od středu dveří |
| patro knihovny, dvorní polovina | do dvora | okap +11,4 je **0,30 m dovnitř od líce spodní zdi**: voda padá na korunu +8,6, ne do dvora |
| patro knihovny, západní polovina | **jinam, na západ** | okap v líci hradby (±0,02 m), voda na hranu koruny a ven; požadavek zadání 4 svést ji do dvora **není vyřešen** |
| pruh sálu severně od štítu | — | nemá střechu |
| nadstavba věžičky (stanová) | všemi směry | **dveře věžička–dvůr leží pod půdorysem okapu**; okapní hrana 0,66 m před nimi protíná výseč křídla (půdorys okapu stejný jako ve v2) |
| SZ křídlo (pultová) | do dvora | okap 0,4 m před pilíři **nad všemi čtyřmi poli podloubí**; dveře na ochoz pod vysokou hranou bez přesahu |

Vyústění šipek míjejí prahy. Žlaby ani jiné odvedení od okapů nad dveřmi nakreslené nejsou.

### 4. Reprodukovatelnost

- v3 dvakrát do dočasného adresáře: `.excalidraw` i PNG **shodné** navzájem, se soubory v `maps/` i s hashi z 5b.
- v1, v2 a jejich světlé PNG: nově vygenerované i soubory v `maps/` **souhlasí s README**. Tmavé PNG git nehlásí jako změněné.
- Terén nově vygenerovaný od nuly má stejný hash jako dřív.
- Staré skripty jsem spouštěl v klonu v dočasném adresáři s kopií `work/` (adresář je mimo git), aby nepřepsaly uložené výřezy.
  - **Na commitu svého oddílu běží všech 9** (`de82c3d`, `e43a1e4`, `b870d2f`, `a187517`, `3185179`, `68961eb`, `b57f298`, `345fc35`, `0f91615`). Hashe v3 `.excalidraw`, které vyrobily, souhlasí s `result.md` (u 5a a 5b i všech šest hashů; skripty 1–4c PNG nevyrábějí). Tabulky 4c a 5b souhlasí strojově, ostatní vypsané hodnoty jsem porovnal čtením, bez rozdílu.
  - **Na dnešním `0f91615` neběží `oddil-5a/mereni.py`** (`KeyError: 'LW_LANDP'`, zrušená podesta).
  - Ostatní na dnešním stavu doběhnou, ale pozdější oddíly mění: počty prvků a diffy; `oddil-1` šířku 6,49 → 5,88; `oddil-4a` severní hranu obrysu u 0 → 21,4; `oddil-4b` překryv s věžičkou 4,58 → 0 a se SZ hradbou 0,12 → 0 m². `oddil-5b` patří k dnešnímu commitu.

### 5. Čitelnost

Výřezy v `kontrola/oddil-6/`: `cela-mapa.png`, `dvur.png`, `okno-t` (věž), `okno-v` (knihovna etapy 2), `okno-r` (řez A–A), `okno-s` (podélný náčrt), `okno-c` (pohled na knihovnu), `okno-q` (řez B–B), `okno-w` (pohled na SZ křídlo). Posouzeno jen na PNG náhledu, ve skutečném Excalidraw ne. Překryv textu s textem jsem nenašel.

| Kde (náčrt j.) | Co |
|---|---|
| `okno-v` (588; 219) | **„severní štít patra, dveře z věžičky“** zasahuje do pilíře a zdi sálu, částečně pod výplní (`v-e3-stit-t`) |
| `okno-c` (781; 1129–1189) | odkazové čáry u „dveře ve štítu“, „podesta“ a „štít 2,57 m“ vbíhají do prvních písmen; čáry „štít“ a „podesta“ se kříží a vedou přes fasádu |
| mapa (4; −126) | závorka v „knihovna (etapa 2)“ se dotýká cesty (hraniční) |
| mapa (−107; −176) | písmeno „A“ značky řezu leží na vrstevnici |
| mapa, dvůr | šipky odtoku procházejí zdmi (u Přijímny i čárou ochozu); u severního konce knihovny se hustě kříží čárkované obrysy, osy, klenby a podesta |
| `okno-w` | čárkované skryté dveře protínají první okno, skrytý ochoz vede přes fasádu, odkaz na dveře přes střechu |

Zastaralé texty (ne překryv): legenda „etapa 1: dřevo (Igorův přístřešek, …)“; okénko etapy 2 ukazuje starou věžičku a popisek „viz pohled vpravo dole“ na ni dál odkazuje.

### 6. Veřejnost mapy

Všech 201 popisků se značkami je v `kontrola/oddil-6/popisky.md`. Zařazení je ruční proti `LORE.md`, k potvrzení. Nic nesmazáno.

- **Zakázaný archiv, jeskyně ani lichství žádný popisek neuvádí.**
- **R (3):** `t-p2-t` „Ramonova světnice s krbem“ (jediný výskyt jména, už ve v2); `t-p3-t` „pracovna, první knihy“ (neveřejné počátky); `e0-studna-t` „… prohloubená v etapě 1“ (vodítko k jeskyni).
- **N (41), neveřejné prostory a údaje:**
  - vnitřek věže: titul a popisky okénka (přízemí, patra, nadstavba, komín, schody, poklop);
  - vnitřek knihovny: sál, pulty, patro, dveře z věžičky v plánu, řezu A–A, náčrtu a pohledu;
  - provoz a bydlení: kuchyně, krb, Igorova dílna, athanor, sklad, větrání, patro SZ křídla;
  - přístup a obrana: dvířka do zahrady, schody a ochoz, vstup do věže, vstup na ochoz, zamykací dveře.
- Neoznačené, k posouzení: „zahrada“, „prevét“, „Přijímna“. Pro hráčskou verzi nestačí skrýt popisky: vnitřní uspořádání ukazují i okénka řezů a půdorysů.

### Otevřené předpoklady o uložení a založení (4a–5b)

| Odkud | K ověření |
|---|---|
| 4a, 4b | dvorní horní zeď leží na staré zdi jen 0,38 m; rozšíření koruny dovnitř o 0,22 m je návrh (těžiště 0,08 / 0,31 m od líce) |
| 4b | líc gotického nadezdění (je-li v líci hradby, západní pata na +7 nemá volnou korunu); uložení trámu 0,25 / 0,35 m; tvar klenby, výška opěráku, horní zeď 0,6 m, krov 50° |
| 4a, 4b | založení příložek, opěráků a hradby; šířka koruny; západní zesílení prochází sálem a kryje pulty (0,21–0,44 m²); zesílení první západní osy 0,01 m od ostění |
| 4a, 4c | jižní konec patra nad štítovým oknem (uložení 0,38 m, vrchol a nadpraží okna); šířka pilířů 0,6 m a výšky oken jsou převzaté nebo zvolené |
| oprava 4b | pod severním štítem je zdivo jen pod 14 % stopy (pas, průvlak nebo lehký štít); uložení podesty; zvýšené stěny nadstavby 6,8 m a její příčný rozměr |
| 5a | založení vnitřní podpory 0,5 m a pilířů; uložení patra na zbylé příčné zdi (výška neurčená); styk s knihovnou |
| 5b | zadní zeď 0,5 m na podpoře; trámy, krov 30° a rozpětí v širší části u cípu; tloušťka cimbuří; terén vně SZ hradby; statika |
| 5b (funkce) | patro je u věžičky otevřené (0,93 a 0,87 m), pohled ho kreslí zavřené; po ochozu k věžičce za 1,15 m jen 1,0 m výšky a cesta na +8,3 není vyřešená; zadní zeď bere výhled z ochozu do dvora; křídlo dveří 0,01 m od čela |
