# 001 — výsledek stavby: jižní řeka, vyšší most (A) a terasa

30. 11. 2026 · builder → reviewer. Zadání: [build-brief.md](build-brief.md). Opraveno po [review-1.md](review-1.md) podle [fix-1.md](fix-1.md) (oddíl „Oprava 1“) a po [review-2.md](review-2.md) podle [fix-2.md](fix-2.md) (oddíl „Oprava 2“). Bez commitu, pushe a změn tagů.

## Stav

Po opravě 2 builder hodnotí všech 14 kritérií jako splněná (1 a 6 s odchylkou schválenou masterem; opravu 2 nezávislé review ještě nevidělo). Dočasné volby k potvrzení jsou v oddílech „Oprava 1“ a „Oprava 2“.

## Výstupy

Cesty od kořene projektu.

| Soubor | sha256 |
|---|---|
| `maps/svicov-plan-v1-jadro.excalidraw` = `maps/svicov-tom-plan-teren.excalidraw` | `b7ddb75434a8594d812f95781f16ac019639c1514e60cc7f2ac61de2a12c052b` |
| `maps/svicov-plan-v2-etapa1-2.excalidraw` = `maps/navrhy/svicov-zastavba-etapa1-2.excalidraw` | `1da82cedc0ee6ad7e4c67bc5fa10173f9bd7f44ff10c8a35b118fa679972e643` |
| `maps/svicov-plan-v1-jadro-nahled.png` | `2bd5cf654c6a3b6febc46bdabee4bafcd5af4f9792f712b059dce0ac8a94a1df` |
| `maps/svicov-plan-v2-etapa1-2-nahled.png` = `maps/navrhy/svicov-zastavba-etapa1-2-nahled.png` | `833478702f53487ab1c6579f983df022771262d69e1810af8180422b55bf4c49` |

Změněný generátor v `maps/nastroje/`: **nový `jih.py` (v gitu zatím nesledovaný, do commitu patří)**, `terrain.py` (volba `south=1`, Y1 = 500, ořez na jih, `noise_term`), `etapa0.py` (kresba, legenda), `draw.py` (kotva legendy, rámeček víceřádkového textu), `etapy_zastavby.py` (posun výřezu a dvou popisků), `etapy_vez.py` (oprava 1: dva popisky), `README.md`.

Doklady pod `work/001-potok-jih/`:

- `overeni/`: `overeni.sh` (regrese, determinismus), `model.py`, `mereni.py`, `shoda.py`, `rezy.py`, `zmeny.py`, `excalidraw.mjs`
- `mereni/`: `mereni.txt`, `shoda.txt`, `chranene-soubory.txt`, `zmenene-oblasti.png` (přehled změněných oblastí)
- `rezy/`: řezy A–E (`.svg`, `.png`, `.csv`) a `poloha.png`
- `kontrola/`: snímky z Excalidraw, jejich záznamy a [kontrola/README.md](kontrola/README.md)
- `baseline/`: kopie `maps/` před úpravou, `manifest-pred.sha256`, `git-pred.txt`
- `pred-opravou-1/`: stav posouzený v review 1 (`maps/`, `result.md`, doklady, manifest); `mereni.py` proti němu porovnává
- `pred-opravou-2/`: stav posouzený v review 2 (totéž)

`work/` je vyloučené z gitu (`.git/info/exclude`), takže doklady a baseline existují jen na disku. Stav `maps/` před úpravou drží i commit `207ae83`.

## Konečné příkazy

```bash
cd maps/nastroje
python3 terrain.py ../svicov-tom-plan.excalidraw /tmp/svicov-teren.excalidraw t=0.6 gdrop=1.0 west=3 river=1 lmin=-7 kfar=0.2 kbank=0.4 south=1
ETAPY=etapa0.py ~/.venvs/svicov/bin/python draw.py /tmp/svicov-teren.excalidraw ../svicov-plan-v1-jadro.excalidraw
ETAPY=etapy_vez.py ~/.venvs/svicov/bin/python draw.py /tmp/svicov-teren.excalidraw ../svicov-plan-v2-etapa1-2.excalidraw
```

Náhledy a kopie jsou v README generátoru. Prostředí: Python 3.14.10, shapely 2.2.0 (GEOS 3.14.1), rsvg-convert 2.63.4. `kfar=0.2` u `south=1` ovlivní jen trasování a starý model, protější stranu nahrazuje terasa. `lmin=-7` beze změny.

Ověření: `work/001-potok-jih/overeni/overeni.sh`, pak `~/.venvs/svicov/bin/python -B work/001-potok-jih/overeni/{mereni,rezy,zmeny,shoda}.py` (`shoda.py` potřebuje záznamy z `excalidraw.mjs`).

## Měření

Vodorovně 1 j. = 0,12 m. Svisle kroky; metry jen při pracovním převodu 1 krok ≈ 1 m.

| Veličina | Hodnota |
|---|---|
| Délka jižní osy J0–J8 / J0–B | 577,36 j. = 69,28 m / 254,48 j. = 30,54 m |
| Referenční hladina J0 / B / J8 | −7,0000 / −7,2545 / −7,5774 |
| Model dna na ose J0 / B / J8 | −7,1043 / −7,2545 / −7,5774 |
| Most (z exportu): délka × šířka | 13,9992 × 3,0005 m, úhel k řece 89,999° |
| Odchylka středu / konců | 0,0012 / 0,0038 j. |
| Mostovka nad hladinou u B | 7,25 kroku |
| G–Aₙ: délka, spád | 23,408 m; 3,862 → 0,000 |
| G–Aₙ: průměrný / největší místní sklon | 16,50 % / 20,62 % na 0,12 m, 20,48 % na 0,50 m, 1,1–1,6 m od G |
| Za Aᵥ k (98; 448) | 8,88 m, −0,133 kroku, 1,50 % |
| Horní terasa (souvislá, d ≥ 46 j.) | 2 220 m² (v ořezu 1 634 m²), krok 0,24 m, sklon 1,31 / 1,50 / 1,80 % |
| Terasa: výška, nad hladinou | −0,35 až 0,14; 6,75–7,60 kroku; u Aᵥ 0,000 |
| Protější břeh, jižní úsek | sklon min 16 / medián 160 / max 212 % |
| Hradní strana: změna > 0,5 kroku | 870 m² (zvýšeno 801, sníženo 70), nejblíž 3,49 m od hradních polygonů, nejvýše +25,6 kroku |
| Hradní břeh u jižní osy (do 12 j.) | největší sklon 333 %, medián maxim 294 % |
| Suchá zem pod hladinou, jižně y ≥ 220 | 1 922 → 0 m² |

## Kritéria

1. **Rozsah a ochrana — splněno (s odchylkou schválenou masterem, viz „Oprava 1“; popisky bran viz „Oprava 2“).** `mereni/chranene-soubory.txt`: ze 146 souborů změněno 15, z toho 13 povolených v `maps/`, k tomu `work/DECISIONS.md` a `work/ASSUMPTIONS.md` (změnily se během stavby a opravy mimo builder; builder je neupravoval); nový je `jih.py`. `shoda.txt`: v1 277 a v2 573 prvků mimo legendu a výřez má odchylku 0 a stejný styl; legenda a výřez po odečtení posunu také 0; výjimkou jsou posunuté popisky (dva ze stavby, dva z opravy 1) a velikost víceřádkových rámečků. Zmizely jen starý potok, jeho popisky a `JyG4…`. Cesty neprotínají žádnou lícní čáru (nejblíž 0,99 m uvnitř, 1,29 m venku). Žádný dům, pole, tajemství ani historie; HEAD, refs a tagy beze změny.
2. **Společná osa — splněno.** 64 západních bodů do J0 shodných; zrušeny 4 body na západ. B na ose 0,000000 j.; kresba proti ose 0,006 j.; v1 = v2. Zaoblení se od lomené řídicí čáry odchyluje nejvýš o 2,05 j. Západní čára se od starého grafického vyhlazení liší nejvýš o 0,87 j. (0,10 m), medián 0,06 j.
3. **Hladina a dno — splněno (po opravě 1).** Celá osa od severního konce modelu po J8: dno po proudu nikde nestoupá (numerický šum 7·10⁻¹⁵) a nikde není nad referenční hladinou; pod mostem je rokle (B −7,25). Volná výška pod konstrukcí není určená. `mereni.txt` oddíly 3, 3b, 3c, řezy A a C.
4. **Most — splněno.** Viz tabulka; obě opěry mají terén 0,000, osa cesty se lomí nejvýš o 0,14°. `mereni.txt` oddíl 4.
5. **Cesta — splněno.** Vzorky po 0,012 m včetně spojů: žádný výstup od brány, žádný schod na G, Aₙ, B, Aᵥ. Nad mostem se bere mostovka. Pruh cesty (plná váha ±14 j.) je srovnaný na rovnoměrný spád s vyrovnáním na posledních 3,6 m; u brány přechází do nezměněného terénu, odtud místní maximum 20,6 %. Sjízdnost ověřená není. Řez C, `mereni.txt` oddíl 5.
6. **Terasa a svah — splněno, s poznámkou a odchylkou schválenou masterem (dorovnání za korytem).** Mimo `South.allowed()` rozdíl do 2·10⁻¹⁵; areál + 15 j., vnitřní cesta ± 15 j. a studna beze změny; profil y = −140 na hradní straně beze změny od 8 j. od osy (v korytě nejvýš 0,67 kroku). Terasa v cílových sklonech. Jižní prohlubně pod hladinou 0 m². Na ose žádná nespojitost; nově vytvořené švy 0. 74 skoků dosavadního modelu zůstává daleko na východě (x 322–357, y 42–154, nejméně 216 j. od řeky). Poznámka: na východě severně od y = 220 zůstává 529 m² pod úrovní hladiny (dřív 638), nejblíž 24,7 m od řeky.
7. **Řezy — splněno.** A západní rokle y = −140, B jižní břeh u J3, C G–Aₙ–B–Aᵥ–konec, D terasa kolmo na řeku, E terasa napříč cestou. Stejné vodorovné i svislé měřítko, výšky podmíněné, dno pod mostem označené jako model.
8. **Texty a značky — splněno.** „dravá řeka“, legenda „dravá řeka — schematická osa, šířka nezobrazena“, „most“, „směr toku řeky“ se šipkou, „Voskovice“ za mostem; „potok“ v textech není; materiál ani stáří mostu nejsou. Šipka „Voskovice“ leží na posledním úseku cesty jako značka, druhá cesta nevzniká. V legendě nemá řádek, vysvětluje ji nápis a README. `shoda.txt` oddíl 8.
9. **Rozvržení — splněno (po opravě 2).** Mřížka do y = 500, kotva (−200; 565), nadpis 537, legenda do y = 713,2, výřez knihovny +252 (177 prvků; jediná odchylka posunutý popisek `p-nadezd-t`), věžový výřez beze změny kromě popisku `t-p4-t`, žádný obsah hlavní mapy pod rámem, měřítka 9,9996 / 5,0004 / 5,0004 m. „brána“ a „vnitřní brána“ jsou posunuté a ověřené zvětšeně: neprochází jimi vrstevnice ani jiná čára. Ostatní starší popisky se kvůli vrstevnicím neposouvaly.
10. **Formát — splněno, s poznámkou.** JSON se načte, ID unikátní, indexy seřazené bez koncové 0, šrafy jako úsečky, žádný rastr, skupiny zachované. Ve v2 jsou 3 samoprotínající výplně knihovny, tytéž jako v baseline. `shoda.txt` oddíl 10.
11. **Kompatibilita a determinismus — splněno.** `overeni.sh`: bez `ETAPY` `62e0f5e0…`, v1 `5fa2cb8d…`, v2 `cbf448f3…` shodné; nové v1/v2 dvakrát shodné a rovné odevzdaným. README uvádělo u `62e0f5e0…` „výchozí terén“; hash ve skutečnosti patří k `t=0.6 gdrop=1.0` (úplně výchozí parametry dávají `3d8d270d…` i před úpravou). Opraveno v README.
12. **Výstupy a README — splněno.** Všechny soubory existují, kopie bajtově shodné, příkazy z README spuštěné doslova daly stejné hashe včetně náhledů.
13. **Vizuální a cílová kontrola — splněno.** Oba plány otevřené v Excalidraw (excalidraw.com v headless Chromiu, ne ručně v uživatelově prohlížeči), celý list i požadované detaily. [kontrola/README.md](kontrola/README.md).
14. **Předání — splněno.** Tento soubor. Dvě kola nezávislého review teprve čekají.

## Odchylky od zadání a volby implementace

- Víceřádkové popisky byly v Excalidraw oříznuté na první řádek (i v baseline). V režimu `south=1` mají rámeček na všechny řádky.
- Kvůli tomu posunuty popisky „knihovna (etapa 2)“ o 10 j. na západ a „studna“ o 6 j. na sever.
- Pod „dravá řeka“ a „most“ jsou přerušené vrstevnice.
- Šipka toku je na hradní straně řeky, protější břeh má husté vrstevnice.
- Terasa: spád 1,5 % od řeky; podél řeky vodorovná po proudu od mostu, proti proudu o 0,12 kroku výš (náběh na 150 j.). Spád po proudu dělal u mostu hrot vrstevnice.
- Břeh: protější 45 j.; hradní strana ponechává `kbank=0.4`.
- Dorovnání hradní strany: dno nivy hladina + 0,25 až 1,15; účinek slábne k hradu (nic blíž než 16 j. k polygonům).
- Za J8 pokračuje údolí jen ve výpočtu vzdálenosti (o trojnásobek posledního úseku), kreslená řeka končí v J8.

## Známé problémy

- Hradní břeh pod mostem je nesouměrný: od Aₙ k 15 j. před osou leží terén jen 0 až 1,3 kroku pod mostovkou, pak spadá strmě (až 333 %) do dna. Rokle je u hradní opěry užší než 14 m mostovky.
- Vrstevnice 0 prochází oběma konci mostu a čte se jako příčná čára.
- Západní osa je v kresbě hranatější (bez druhého vyhlazení, podle zadání).
- Východní údolí je po dorovnání ploché a v plánu téměř bez vrstevnic; stejně tak protější terasa.

## K rozhodnutí (designer / master)

Body 1–2 z prvního předání: západní dno rozhodl master (opraveno, viz níže); východ zůstává otevřený.

1. Východ: stačí dorovnání jen podél jižní řeky (zbývá 529 m² pod hladinou daleko od vody), nebo upravit i východní svah? Zvýšení až o 26 kroků na jihovýchodě také potvrdit.
2. Dočasné volby opravy 1, viz níže.

## Oprava 1 (30. 11. 2026, po review 1)

Nálezy 1–4 podle [fix-1.md](fix-1.md). Horní západní terasa se neměnila. Bod 5 („protější břeh neměnit“) ale **dodržen nebyl**: pás d 8–44 j. od osy se za korytem dorovnává (`CH_FILL`; v rozsahu y ≥ −430 jde o 82 bodů mřížky, největší zvýšení asi 0,53 kroku). Master to 30. 11. 2026 po review 2 schválil jako odchylku (`work/DECISIONS.md`).

**1. Západní dno** (`jih.py`: `west_channel`, `far_height`, `fill`). Dno je na celé západní ose −7,1043 (hodnota u J0), referenční hladina zůstává −7. V korytě `CH_W` = 8 j. (0,96 m) od osy povrch plynule přechází z dna do dosavadního tvaru; mezi s = 0 a 16 j. za J0 přechází do jižního břehového zářezu.

| Kontrola | Výsledek |
|---|---|
| Vzestup dna po proudu / protispádová hrázka, celá osa (13 363 vzorků) | 6·10⁻¹⁵ / 7·10⁻¹⁵ kroku (dřív hrázky až 2,13) |
| Dno − hladina, západ | −0,104 kroku |
| Nejnižší povrch − dno v příčných řezech do 45 j. | 0,00 |
| Hradní strana, y ≥ −430: změny za 8 j. od osy | žádné |
| Profil y = −140 | změna jen d < 7,99 j., nejvýš 0,67 kroku; mimo koryto 0 |
| Horní terasa (d ≥ 45), jižní řeka od s = 16, hradní strana od d = 44 | proti stavu před opravou 0 |

**2. Nespojitosti.** Příčina: `H_old` volí stranu podle znaménka vektorového součinu a na ose se přepíná zaokrouhlením; protější strana navíc brala hodnotu z nejbližšího bodu osy. Nově má hradní strana v korytě vlastní spojitou větev (`castle_old`) a obě strany dávají na ose `bed(s)`. Sken celé osy (13 284 míst po 0,1 j., vrcholy v 16 směrech, posun 10⁻⁵ j.): před opravou 1 792 míst s rozdílem nad 0,01 kroku (největší 6,06), po opravě **0** (největší 4·10⁻⁶). Tři body z review dávají −7,104306 na ose i vedle.

**3. Popisky** (jen `south=1`; ostatní prvky mimo vrstevnice se proti stavu před opravou neliší).

- `p-nadezd-t`: o 3,3 j. výš, mezi římsu a první řadu šindelů, a kreslí se nad střechou (nová volba `TOP_TEXT` v `draw.py`).
- `t-p4-t`: o 10 j. vpravo, od schodů.
- „brána“, „vnitřní brána“: v opravě 1 neposunuto s tvrzením, že čára písmeny neprochází. To bylo chybné (procházely vrstevnice); opraveno v opravě 2.

**4. Řezy.** Vysvětlivky se zalamují na 85 znaků (všechny řezy, nejen D); měřítko grafů beze změny. Opravena poznámka řezu A, která po úpravě koryta neplatila.

**Ověření.** `overeni.sh`: staré režimy shodné s baseline, nové v1/v2 dvakrát shodné a rovné odevzdaným. Příkazy z README dávají tytéž plány i náhledy. Excalidraw: v1 445/445, v2 931/931 prvků beze změny po uložení. Vrstevnic ubylo (103 → 99, 106 → 102 prvků). HEAD, refs a tagy beze změny. `work/ASSUMPTIONS.md` se během opravy změnil mimo builder; builder ho neupravoval. `mereni/chranene-soubory.txt` má oddíl proti oběma stavům.

**Dočasné volby a odchylky (potvrdit):**

- Dno je vodorovné (západ a prvních 12,5 m za J0). Mírný spád jako na jihu zadání dovoluje, ale znamenal by větší zásah do koryta; zvolena nejjednodušší varianta.
- (Schváleno masterem po review 2.) Protější západní břeh se v korytě (d < 8 j.) změnil, protože navazuje na nové dno. Za 8 j. jsou v rozsahu y ≥ −430 dorovnané prohlubně pod dnem: 82 bodů mřížky 1 j., d ≤ 10,7 j., o 0,004–0,53 kroku. Jinde za 8 j. beze změny.
- Severní okraj (y < −430, mimo kreslenou řeku, ořez vrstevnic jen částečně): dosavadní terén padal až k −12,9, takže dorovnání tam sahá dál (v mřížce do 17,8 j., nejvýš +2,9 kroku), nad rámec „úzkého koryta“.
- „gotické nadezdění“ teď leží na ploše střechy těsně nad šedým pásem. Pokud se čte jako popisek střechy, jiná poloha je vpravo od pásu nad cimbuřím.

## Oprava 2 (30. 11. 2026, po review 2)

Podle [fix-2.md](fix-2.md).

**1. Dorovnání za korytem.** Model beze změny. Opraveno tvrzení v oddílu „Oprava 1“ a doplněny stavy kritérií 1 a 6.

**2. Popisky bran** (jen `south=1`; nová volba `LABEL_MOVE` v `draw.py`, hodnoty v `etapa0.py`). Stejné v obou plánech. Poloha je levý horní roh v náčrtových jednotkách.

| Popisek | Dřív: poloha, úhel | Nyní: poloha, úhel | Kde | Nejbližší čára od textu |
|---|---|---|---|---|
| brána | (147; 60), 12° | (175,75; 29,56), 15° | severně od brány, západně od cesty | 1,5 j. = 0,18 m (cesta) |
| vnitřní brána | (192,59; −264,57), 319° | (136,29; −261,74), 10° | západně od vnitřní brány, mezi vrstevnicí a cestou | 1,2 j. = 0,14 m (zeď) |

Vzdálenosti jsou od obdélníku textu (skutečná šířka písma, výška bez okrajů řádku), po odečtení poloviny tloušťky čáry, na výsledných souborech.

**Ověření.** Zvětšené snímky z Excalidraw `kontrola/v?-popisek-brana.png` a `v?-popisek-vnitrni-brana.png` (výřezy v `excalidraw.mjs` přesunuté za popisky): písmeny ani mezi nimi nic neprochází. `shoda.txt`: žádný text mimo vrstevnice neprotíná kresba, žádný překryv textů; oba popisky hlásí jako odlišné od baseline (záměr). `overeni.sh`: staré režimy shodné s baseline, v1/v2 dvakrát shodné a rovné odevzdaným, kopie shodné. Excalidraw: v1 445/445, v2 931/931 beze změny po uložení. Řezy a `mereni.txt` se proti stavu před opravou 2 nezměnily. `chranene-soubory.txt` má oddíl „Oprava 2“. HEAD a tagy beze změny.

**Dočasné volby (potvrdit):**

- „vnitřní brána“ je nově na **jednom řádku**. Dvouřádkový blok se v prohledaném okolí vešel bez průniku čar jen za zdí, asi 37 j. (4,4 m) od brány, kde by popisoval jiný prostor.
- Oba popisky jsou kousek od původního místa; stavební kresba, vrstevnice a ostatní prvky se nezměnily (proti stavu před opravou 2 se liší jen tyto dva prvky).
