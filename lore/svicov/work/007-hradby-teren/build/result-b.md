# 007b — úprava terénu u paty

[Otisky před](otisky-b.txt). Vychází z paty převzaté v briefu a. Podle [odpovědi mastera](answer-b.md) je na západě upravitelný pouze vnější doběh paty schodů; plná plocha a vnitřek zůstávají chráněné.

## P1 — analytická vrstva

`maps/nastroje/kopec.py`: lokální vrstva pouze v režimu `hill=1`, před priority flood. Severozápadní pás upravuje sklon zaobleným odkopem dvou ramen; západní maska deformuje hladiny vodorovně a vytrácí změnu nad korytem. Mimo masky se vrací původní pole. Ochrana koryta, prahů a provozních ploch je ověřovaná po priority flood, ne jen na vstupu. Přepínač `hradby_old=1` vrátí analytické pole před 007b, nikoli starší zdivo. Kontroly půdorysu po krocích viz P4 (samotná analytická vrstva půdorys netvoří).

## P2 — K05 a K06

Měření po plném odvodnění: všech 20 cílových profilů je ve třídě S v prvním metrovém okně. Podle [odpovědi b3](answer-b3.md) bylo v jedné iteraci odděleno pásmo kolem +10 od zbytku odkopu. Snížení výšky u +10 plynule mizí a nemůže hladinu překročit shora. Poloměr jejího přechodu K06/K07 je nyní 23,96 m místo 2,82 m z nepřijatého pokusu.

## P3 — rohy

Na K07/K08 je směr referenčního měření původní bisektor, jeho nula je na **nové** patě. Západní úprava nemění profil bisektoru; ostatní body posouvá vodorovnou deformací závislou na hladině. Inverze po výškách zamezuje přehazování sousedních vrstevnic. Vedlejší místa nebyla přetvarována: K03/K04 je v doběhu prahu G1 (pata ±0,75 m zasahuje do předhradí), konec vzorku +10 u K08/K09 je 0,16 m od chráněného srázu pod věží a R04/R03 leží v bezprostředním přechodu provozní hrany předhradí u stájí (cca 0,63–0,77 m od `BAILEY` v okně měření). Horní zlom u G1 nemění terénní vrstva; kresba je ověřovaná zvlášť.

## Stav při pauze

*Historický stav. Aktuální výstupy a snímky přepsal plný běh uvedený v P4.*

- **P1 hotový jako implementace:** lokální vrstva je před priority flood. První plný běh dal mimo masku, v `GARDEN`, `BAILEY`, `YARD` a v chráněných částech `PADS` rozdíl **0,000 kroku** na mřížce 331×481. S aktuálními parametry nutno plný běh zopakovat.
- **P2 předběžně ověřený:** cílové stanice K05/K06 v analytickém poli aktuálního pokusu vykazují nástup S v prvním metrovém okně; finální měření po odvodnění zatím není hotové. První varianta po vykreslení vykazovala příliš ostrý podélný přechod. V aktuálním pokusu je náběh na K05 delší.
- **P3 rozpracovaný, krok před pauzou:** poslední analytický pokus (`pokus-b/`, lokální změna přidaná k původní mřížce, ne nový priority flood) má R **7,56–7,93 m** pro +1 až +7 u K07/K08, avšak hustší kontrola po izoliniích stále našla nová ostrá místa mimo samotný bisektor. Příklady: +10 přibližně (−36,1; −268,9 j.), R 0,93 m v přechodu K06; +4 přibližně (−114,0; −98,1 j.), R 2,55 m v jižním doběhu západní masky. Kritérium 7 zatím nesplněno. Zbývá doladit plynulé doběhy a opakovat hustší kontrolu na finální mřížce.
- **P4 částečně:** `pred-b/{tabulka.md,stanice.csv,rohy.csv}` je bajtově shodné s `pred/`. `mer.py` má volitelný pracovní plán a SHA-256, měří od skutečné paty; pro výpočet překážek normalizuje drobný překryv v zaokrouhleném prstenci u RET. Starých šest SHA-256 je shodných ([log](regrese-b.log)). Původní `v1-b`–`v3-b` z prvního plného pokusu prošly `porovnej.py` bez změn mimo rozsah; nativní [výřez SZ a západu](b-SZ-zapad.png) a [výřez G1](b-G1.png) ukazují **tuto starší variantu**, ne aktuální parametry. G1 má shodný terén v chráněném okolí; tučná vrstevnice zůstává oříznutá starší kresbou paty. Výsledný PNG rozdílů, finální tabulka před/po, kontrola všech rohů a finální diff čekají.
- Při pauze už běžel **PID 412273**, proces `spust-b.py po`. Byl spuštěn **před poslední změnou parametrů v `kopec.py`**, proto má i po doběhnutí jeho `po/`, mřížka a `v?-b.excalidraw` stav starší varianty. Pro aktuální variantu spustit po doladění znovu; nerozmělnit oba pokusy do jednoho výsledku.

**Spuštěné příkazy a navázání** (z `/home/tomt/sandbox/ttrpg/lore/svicov`):

```sh
b=work/007-hradby-teren/build
py=~/.venvs/svicov/bin/python
# Před již doběhlo; po přepočítat po doladění:
"$py" -Bu "$b/spust-b.py" pred > "$b/teren-b-pred.log" 2>&1
"$py" -Bu "$b/spust-b.py" po > "$b/teren-b-po.log" 2>&1
"$py" -Bu "$b/zkontroluj-b.py" | tee "$b/kontrola-b.log"
"$py" -B "$b/porovnej.py" maps/svicov-plan-v1-jadro.excalidraw "$b/v1-b.excalidraw"
sha256sum -c <(tail -n +3 "$b/otisky-b.txt")
```

Hustší kontrola použitá v pokusu: bod po 3 j. délky každé izolinie, dva další body ±0,75 m, opsaná kružnice; kontrolován exteriér do 4 m od paty. Kandidát se přidal jako nový, pokud tentýž výškový stupeň neměl před úpravou ostrý bod do 10 j. Při navázání oddělit tento průběžný screening od měření bisektorů v `rohy.csv`. Odevzdané plány ani náhledy nepřepisovat. Bez commitu.

## P4 — výsledek po jediné iteraci b3

Nejdřív [analytický pokus nad původní mřížkou](ostrost-b3-pokus.log), potom jeden celý běh `po` s měřením po priority flood a přepočtem [v1](v1-b.excalidraw), [v2](v2-b.excalidraw), [v3](v3-b.excalidraw). Výstup [po/](po/), [pracovní terén](teren-b-po.excalidraw), výpisy [před](teren-b-pred.log) a [po](teren-b-po.log). SHA-256 měřeného v1: `757e120618a87417f113210bcf02c2870f23a267b3769e8bfec1521ee99bc2bd`. [Mapa rozdílů](teren-b-rozdil.png): modrá snížení, červená zvýšení, šedá okraj masky. Nativní Excalidraw otevřel všech 493 prvků [v1](v1-native-b.png); zkontrolovány [SZ a západ](b-SZ-zapad.png) a [G1](b-G1.png).

| Úsek, cílové stanice | První S před → po [m] | Max. plošina před → po [m] | Plošina >3 m před → po |
|---|---:|---:|---:|
| K05, 9 | 4,75–5,50 → 0,00 | 4,00 → 0,00 | 9 → 0 |
| K06, 11 | 3,50–6,25 → 0,00 | 5,50 → 0,00 | 11 → 0 |

| Roh, hladina | R před [m] | R po [m] |
|---|---:|---:|
| K05/K06, +5 | 20,34 | 21,56 |
| K05/K06, +6/+7/+8 | — | 26,34 / 40,26 / 32,32 |
| K06/K07, +10 | 25,92 | 23,96 |
| K07/K08, +1 | 2,13 | 12,56 |
| K07/K08, +2 | 1,97 | 8,31 |
| K07/K08, +3 | 1,87 | 6,70 |
| K07/K08, +4 | 1,88 | 7,12 |
| K07/K08, +5 | 1,88 | 7,37 |
| K07/K08, +6 | 1,83 | 6,66 |
| K07/K08, +7 | 1,90 | 6,98 |
| K08/K09, +9/+10 | 4,51 / 3,30 | 4,51 / 3,30 |
| K03/K04, +10 | 0,62 | 0,62 |
| R04/R03, +6 | 2,03 | 2,03 |

Pomlčka = bez průsečíku na měřeném bisektoru. Důvody ponechání vedlejších rohů jsou v P3. Průsečík +7 je **0,27 m** ven od nové paty K07/K08.

- **1–3 splněna:** otisky existují, původní měření bajtově shodné, K05/K06 a předepsaný roh K07/K08 splňují limity.
- **4–6 splněna:** mřížka 331×481; mimo masku, v zahradě, na nádvoří i v předhradí a chráněných částech `PADS` je max. změna **0,000 kroku**. Kontrolní výšky prahů, průběh cesty, most, koryto a hladina shodné; `downhill steps on path: []`. Viz [zkontroluj-b.py](zkontroluj-b.py) a [úplný log](kontrola-b.log).
- **7 splněno s výjimkami podle b3:** žádný nový ostrý roh na bisektorech. Hustší [kontrola](ostrost-b.py) našla šest nových vzorků s R 3,49–4,97 m do 4 m od paty; nejdelší souvislý úsek má konzervativně 0,72 m včetně vzorkovacího kroku (limit 3 m). [Úplný výpis](ostrost-b.log); souřadnice a R jsou ve výjimkách níže.
- **8 splněno:** `porovnej.py` hlásí u v1–v3 po 86 změněných ID proti odevzdaným, 47 proti a, **0 mimo rozsah**. Všech šest hashů po nové iteraci shodných ([regrese](regrese-b3.log)), všech devět otisků odevzdaných plánů a náhledů shodných. Nic necommitováno.

## Výjimky

**K13 / jižní ostění G1:** zachovat výšky předhradí a prahu. Přijatou výjimkou jsou místní plošiny a ořez +10 (délka ve výřezu **4,923 m před → 1,2 m po**); zlom se nevynucuje. Viz [odpověď mastera](answer-b2.md).

**Kritérium 7 / krátké doběhy:** R před je nejbližší výchozí vzorek téže hladiny, nikoli totožná souřadnice. R po je změřen v poloze uvedené v tabulce.

| Hladina | x [j.] | y [j.] | R před [m] | R po [m] |
|---:|---:|---:|---:|---:|
| +9 | 181,58 | −309,83 | ≈20,52 | 3,49 |
| +9 | 183,39 | −307,43 | ≈21,19 | 4,97 |
| +5 | −73,26 | −236,31 | ≈5,04 | 4,52 |
| +5 | −72,31 | −239,16 | ≈5,30 | 4,71 |
| +4 | −75,16 | −238,49 | ≈5,21 | 4,63 |
| +3 | −77,62 | −238,89 | ≈5,44 | 4,84 |

## Předání

P1–P4 hotové k převzetí; kritérium 7 splněno s měřenými výjimkami podle b3. [Vrácení b3](returned-b3.md) popisuje starší nepřijatý pokus, nikoli nynější výstupy.

## Nové předpoklady

- Výpočetní počátek terénní úpravy je odvozen ze zaměřené paty, 7,1 j. ven na K05 a 6,7 j. na K06; stanice měření se promítají na skutečnou nepravidelnou patu. Staničení je stejné jako K1, včetně krajních vzorků 10,982 / 18,622 m a 0,480 m (v briefu zaokrouhlené na desetiny).
- Západní vodorovná deformace má limit 3 j. (0,36 m); na bisektoru a mimo vnější masku je nulová. Výsledek se přejímá podle změřených R, nikoli podle parametru deformace. Sklon v patě se klasifikuje v prvním metrovém okně (pokud už je S, uvádí se 0,00 m).

## Poznámky mastera po revizi b-1 (2. 12. 2026)
- **Nález 1 a 2:** nový bod +9 (181,58; −309,83 j.), R 20,5 → 3,49 m, a pět dalších izolovaných vzorků R 3,49–4,97 m jsou přijaté výjimky podle `answer-b3.md` (R ≥ 3,0 m, max. souvislý úsek 0,72 m < 3 m). Zakončení masky K05 lze doladit později, nic z toho neblokuje.
- **Nález 3 (důsledek pro svět):** úprava terénu u paty se pohybuje od −1,30 do +1,47 kroku (≈ −1,3 až +1,5 m): odkop a navážka u paty při stavbě zesílené hradby. Provedla ji stavební huť hradby při výstavbě paty (zemní práce patří k stavbě, výkopový materiál se použil na navážku sousedních úseků). Je to pracovní vysvětlení, ne kánon.
- **Nález 4:** výjimka G1/K13 (vrstevnice +10 končí u jižního ostění) se zmíní v README generátoru a v legendě/poznámce plánu v briefu d.
- **Nález 5:** vedlejší rohy beze změny, důvody v P3.
