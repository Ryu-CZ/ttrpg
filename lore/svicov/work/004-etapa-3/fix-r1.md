Builder: claude sonnet, effort medium — krátké kroky do 10 minut s měřením. Pro kroky H1b, H1d a S1 smí master zvolit effort high, protože je v nich provázaná geometrie po revizi.

# Etapa 3 · Přijímna V2-nižší, SZ křídlo 2a-A a opravy po revizi 1

Verze 3 (designer, 1. 12. 2026). Nahrazuje verze 1 a 2. Zvolené varianty (`DECISIONS.md`, oddíl „004 — Přijímna, SZ křídlo, topení“): **Přijímna V2 s nižším obalem N2**, **SZ křídlo 2a-A**, **kachlová kamna**. Čísla a náčrty jsou v `navrh-r2.md`, oddíly 1, 2, 2a a 5, a v `kontrola/navrh-r2/`. Délky jsou v jednotkách náčrtu (1 j. = 0,12 m), výšky v metrech nad nádvořím. Soustavy: (u, v) jako v `etapy_zastavby.py`; (s, v) jako `_sp` dřevěných schodů; `_gp` jako ochoz. Kóty jsou návrh a builder je ověří proti geometrii.

## Pravidla pro všechny kroky

- **Jeden krok = jedna věc, nejvýš asi 10 minut.** Pokud se krok nevejde, zastav se, zapiš stav a kolizi do `returned.md` a předej masterovi. Nerozšiřuj ho.
- **Kód a regenerace jsou oddělené.** Kódový krok upravuje jen svůj oddíl `maps/nastroje/etapa3.py`. Mezivýsledek ověří rychlým během do dočasné cesty `$T`, výstupy v `maps/` nepřepisuje. Kroky „R“ (aplikace patchů, regenerace v3 a světlého PNG, výřezy, měření) dělá vždy **jen jeden builder**.
- **Paralelní běh:** kódové kroky téže vlny smějí běžet souběžně, každý v samostatném git worktree. Odevzdávají patch `work/004-etapa-3/patches/<krok>.patch`. Kroky, které mění stejný oddíl, jsou v jedné větvi za sebou (značka →).
- **Vstupní terén:** commit `57300d3` (003/fix-3a). Krok HR-0 ho jednou vygeneruje a zapíše SHA-256. Tento terén pak používají všechny regenerace. Oprava 3b mění jen `sraz.py` západně od věže. Pokud během práce přibude její commit, terén nepřepínej, rozhodne master.
- **Neměň** terén, vrstevnice, `sraz.py`, `terrain.py`, podkladový náčrt, v1/v2 a jejich náhledy, starší skripty, README ani kánon.
- Výsledky zapisuj do `result.md`: měření, cesty k výřezům `kontrola/r3-<krok>/` a výsledek kontroly. Necommituj.

## Vlna H · hrubý tvar v půdorysu

| Krok | Co (jedna věc) | Oddíl | Závisí na | Paralelně s |
|---|---|---|---|---|
| H1a | Zrušit malou Přijímnu: těleso `etapa3-prijimna`, její dveře, okno, odtok a popisek. | 3 | — | H1e, H2a, R1-4, R1-7, R1-8 |
| H1b | → Obrys domu: oblast mezi rovinou u = E_GABLE, hradbou, věží a lícem dílny. Nová čelní zeď u 132,9–139,4 od v = 58 (nárožní opěrák zůstane, zeď se k němu přizdí) k lící dílny. Kontrola: plocha ≈107,3 m², bez nové zdi ≈96,5 m². | 3 | H1a | jako H1a |
| H1c | → Štít hlavního domu na v = 109 (0,6 m, od čela k hradbě), dveře na lávku v ose ochozu, přístavek v 109 až dílna. Hlavní dveře v čele v 70–79, dveře přístavku v 148–157, obě otevírané dovnitř. | 3 | H1b | jako H1a |
| H1d | → Schodiště v klínu místo `etapa1-schody` (jen ve v3). 1. rameno s 8→40, `_sp`-v 0,6→8,93, ±0→+3,8, 16 stupňů. Podesta s 40→49. 2. rameno s 40→12, `_sp`-v 8,93→17,3, +3,8→+7,0, 14 stupňů. Šipky výstupu. | 3 | H1c | jako H1a |
| H1e | Dílna: dveře 0,9 m se středem u ≈ 127, okno se středem u ≈ 116,5 (`D3_T`, `W3_T` přepočítat na skutečný líc). | 2 | — | H1a–H1d, H2a |
| H1f | → Úroveň +7,0 čárkovaně (nad řezem): chodba 1,2 m podél hradby od hlavy schodů po štít v = 109, u komína posunutá o 0,6 m na délce ≈1,5 m. Pavlač 1,0 m nad 1. ramenem s 12→36 k prevétu. Lávka ≈2,2 m ke dveřím věže PD. Prevét se nemění. | 3 | H1d, H1g | jako H1a |
| H1g | → Kamna a komín: příčná zeď síň / jizba na v ≈ 86 (0,5 m, přízemí). Komín 0,75 × 0,6 m u hradby na straně síně (v ≈ 79,5–85,7), samostatně, bez provázání s hradbou. Kamna 1,1 × 1,1 m v jizbě u hradby hned za příčnou zdí. Přikládací otvor ve zdi ze síně. Značka komína do legendy. | 3 | H1d | jako H1a |
| H1h | → Popisky domu (Přijímna, síň, jizba, kamna, „lávka do věže +7“, „dveře do sálu +3,8“) a řádek legendy. Bez neveřejných údajů. | 3 | H1f | R1-4, R1-7, R1-8 |
| H2a | Opěráky SZ křídla na osách `LW_AX`: blok 8 × 8 j. a příložka 7,5 × 5 j. do dvora (−`LW_CN`). P1 přizdít k nároží knihovny, P5 k severní hradbě (kapsy 0,36 a 0,69 m mají cíl 0). | 5a | — | celá vlna H |

**HR · jeden builder**

| Krok | Co | Závisí na |
|---|---|---|
| HR-0 | Vygenerovat terén z commitu `57300d3` postupem `result.md`, oddíl 0 (asi 4 min) a zapsat jeho SHA-256. | — (lze hned na začátku) |
| HR-1 | Aplikovat patche v pořadí H1a → H1b → H1c → H1d → H1g → H1f → H1h, potom H1e a H2a. Jedna regenerace v3 a světlého PNG. | HR-0, vlna H |
| HR-2 | Výřezy: Přijímna (půdorys), dílna, SZ křídlo s opěráky. | HR-1 |
| HR-3 | Měření: plochy domu; šířka ramen, podesty, chodby a pavlače; průchody metodou oddílu 6 (brána → studna, sklad, hlavní dveře, dveře dílny, dveře věžička–dvůr; návrh 5,08 / 5,08 / 5,08 / 4,90 / 2,09 m); kapsy u P1 a P5; odstup komína od jižních dveří knihovny (≈8–9 m); paty opěráků, práh hlavních dveří a dveří dílny proti vrstevnicím nového terénu. | HR-2 |

**Stop:** master zkontroluje náhled hrubého tvaru.

## Vlna S · řezy a pohledy

| Krok | Co (jedna věc) | Oddíl | Závisí na | Paralelně s |
|---|---|---|---|---|
| S1 | Řez B–B (2a-A): oblouky `LQ_SPR/LQ_APX` 4,5/6,2 → 2,0/3,3; klenba s patkou +2,0 a vrcholem +3,4; podlaha +3,8 (trámy 3,4–3,8); opěrák za řezem čárkovaně. Okno mezipatra zatím jen obrysem. Podle `szk-rez-A.png`. | 5b řez | HR-3 | S3, S5a |
| S2 | → Pohled `w` ze dvora: nižší oblouky, opěráky (hlavy +6,2/7,0 a +5,4 jako v pohledu 4c), řada oken mezipatra 0,7 m (+4,8 / 5,8 / 6,3) nad každým polem. | 5b pohled | S1 (stejný oddíl) | S3–S5 |
| S3 | Nový výřez: příčný řez Přijímnou na v ≈ 90 podle `prijimna-rezy-nizsi.png` (N2). Podlahy ±0 / +3,8 / +7,0, okap +9,1, sedlo 50° (hřeben ≈+13,8), nadezdění hradby, komín, kamna, chodba. Rámeček umístit mimo ostatní okénka. | nový | HR-3 | S1, S2 |
| S4 | → Do výřezu S3 přidat malý řez konce u věže podél chodby: štít do +11,0 s dveřmi 0,9 × 2,05, polovalba, lávka +7,0, okno věže +12,2–13,6. | nový | S3 | S1, S2 |
| S5a | Nový výřez: pohled na průčelí Přijímny z nádvoří. Obrys hlavního domu a přístavku, střechy (polovalba, pult přístavku ≤ +5,5), štít knihovny a nárožní opěrák, věž za domem. | nový | HR-3 | S1–S3 |
| S5b | → Okna a dveře v pohledu S5a podle `navrh-r2.md` 5.4; hlava komína +14,4. | nový | S5a | S1–S4 |

**SR · jeden builder:** aplikovat S1 → S2, S3 → S4, S5a → S5b. Jedna regenerace. Výřezy `rez-bb.png`, `pohled-w.png`, `rez-prijimna.png`, `pohled-prijimna.png`. Měření: výšky z řezů proti `navrh-r2.md`; podchozí výška ≥2,0 m na +7,0 po celé šířce; štít +11,0 pod parapetem okna věže; hřeben domu pod vrcholem štítu knihovny +14,6. **Stop:** kontrola mastera.

## Vlna R1 · detaily po revizi 1

| Krok | Co (jedna věc) | Závisí na | Paralelně s | Proti revizi 1 |
|---|---|---|---|---|
| R1-1a-1 | Otvor 0,90 × 2,05 m z ochozu +7,00 do dříku věžičky v ose dnešního příchodu, práh +7,00, nadpraží +9,05. | SR | R1-1c, R1-3a, R1-6a | rozděleno |
| R1-1a-2 | → Výměny: přerušit trám +8,00–8,30 a podlahu +8,30 v šířce otvoru a schodišťového otvoru, uložit do zdravých úseků a ostění. Venkovní část mimo profil ochozu. | R1-1a-1 | jako výše | rozděleno |
| R1-1a-3 | → Sedm stupňů +7,00 → +8,30 (každý 1,30/7 m) kolem vřetene `TUR_C`, poloměr 1,6 j. Nášlap ≥0,22 m, šířka ≥0,90 m. Lokální řez. | R1-1a-2 | jako výše | rozděleno |
| R1-1b-1 | → Nadpraží: dveře křídla +7,00 → +9,05, dveře ve štítu +8,60 → +10,65, výstup z věžičky +8,30 → +10,35. Prahy, osy a šířky se nemění. | R1-1a-3 | R1-2, R1-3x | rozděleno |
| R1-1b-2 | → Trasa v půdorysu a v podélném náčrtu: patro křídla +7,0 → ochoz → věžička → lávka +8,45 → knihovna +8,60. Viditelné a skryté hrany. | R1-1b-1 | R1-2, R1-3x | rozděleno |
| R1-1c | **Nový:** dveře z dříku věžičky do mezipatra +3,8 (0,9 m, nadpraží +5,85), průchod pod čelem asi 1 m. | SR | R1-1a-x | nový (2a-A) |
| R1-2 | → Uzavřené čelo SZ křídla: lehké výplně 0,50 m (`LW_WT`) v mezerách 0,93 a 0,87 m, **od +3,8** do spodku střechy. Vůle výseče dveří ≥0,01 m, ochoz ≥1,00 m. | R1-1c | R1-1b-x, R1-3x | rozsah od +3,8 místo od +7,0 |
| R1-3a | Řez B–B: horní okno `w-okno-1` jako průnik pětiúhelníku (0,70 m; +8,00 / 9,00 / 9,50) přes `lq_td(_nwq(LQ_S, n))` na obou lících, odečíst z `rez5b-zed-dvur`. | SR | R1-1x, R1-2 | beze změny |
| R1-3b | → Totéž pro okno mezipatra (0,70 m; +4,80 / 5,80 / 6,30) v tomtéž poli. | R1-3a | R1-1x, R1-2 | nový (2a-A) |
| R1-4 | Neutrální popisky v3: `e0-studna-t` → „studna“, `t-p2-t` → „světnice“, `t-p3-t` → „pracovna“. Původní znění pod **DM — neveřejné** v `result.md`. | — | kdykoli, i ve vlně H | beze změny |
| R1-6a | Nižší pult za severním štítem: půdorys pásu u 0 → `LF_U0` jen nad spodním sálem, bez věžičky (≈14,4 m²). | SR | R1-1x, R1-3x | rozděleno |
| R1-6b | → Řez a podélný náčrt: spád +9,15 → +8,65, snížený oplechovaný pás pod lávkou (+8,29 → +8,09), boční lemy mimo průchozí profil. | R1-6a, R1-1b-1 | R1-3x | rozděleno |
| R1-6c | → Pohled `c` a vyústění žlabu mimo ochoz a věžičku. | R1-6b | R1-3x | rozděleno |
| R1-7 | Popisky a odkazové čáry u severního štítu (okénko `v` (588; 219), `c` (781; 1129–1189)). Odstupy ≥4 a ≥3 j., žádné křížení. | — | kdykoli | beze změny |
| R1-8 | `e2-vez-t`: „schodišťová věžička / viz pohled z nádvoří / SZ křídlo, etapa 3“. Titulek starého okénka: „stav etapy 2“. | — | kdykoli | beze změny |

**Zrušeno nebo nahrazeno:**
- **R1-5** (nástup na dřevěné schody, nález 5) se ruší. Schody z etapy 1 nahrazuje H1d. Kontrola nástupu je v HR-3.
- Trasa „ochoz–věžička–knihovna“ (R1-1a, R1-1b) se díky 2a-A nemění. Přibývá R1-1c.
- R1-2 se rozšiřuje na mezipatro.
- R1-3 se dělí na horní okno a okno mezipatra.

**R1R · jeden builder:**

| Krok | Co | Závisí na |
|---|---|---|
| R1R-1 | Aplikovat patche R1 v pořadí tabulky, jedna regenerace v3 a PNG. | všechny kódové kroky R1 |
| R1R-2 | Výřezy podle revize 1 (`pudorys.png`, `rez-schody.png`, `trasa-*.png`, `celo-*.png`, `okno-q/w.png`, `studna.png`, `okno-t.png`, `pult-*.png`, `okno-v/c.png`, `odkaz-plan.png`, `cil-w.png`, `pohled-etapa2.png`) a nový `mezipatro-dvere.png`. | R1R-1 |
| R1R-3 | Měření: trasa ≥0,90 × 2,00 m, na ochozu ≥1,00 m; mezery čela 0 m; průniky oken +8,00/+9,50 a +4,80/+6,30; vůle pult–lávka; odstupy popisků. | R1R-2 |
| R1R-4 | Dvakrát vygenerovat v3 a PNG do `$T`, porovnat SHA-256 obou dvojic a ověřit čtyři zmrazené otisky v1/v2. | R1R-3 |

## Pořadí vln

1. Souběžně: HR-0 ‖ větev oddílu 3 (H1a → H1b → H1c → H1d → H1g → H1f → H1h) ‖ H1e ‖ H2a ‖ R1-4 ‖ R1-7 ‖ R1-8.
2. HR-1 až HR-3 (jeden builder) → kontrola mastera.
3. Souběžně: S1 → S2 (oddíl 5b, jedna větev) ‖ S3 → S4 ‖ S5a → S5b.
4. SR (jeden builder) → kontrola mastera.
5. Souběžně: R1-1a-1 → 1a-2 → 1a-3 → 1b-1 → 1b-2 ‖ R1-1c → R1-2 ‖ R1-3a → R1-3b ‖ R1-6a → 6b → 6c. R1-2 a R1-3 mění oddíl 5b na jiných místech, při konfliktu patchů rozhoduje pořadí v R1R-1.
6. R1R-1 až R1R-4 (jeden builder) → revize.
