Builder: claude sonnet, effort medium — krátké kroky do 10 minut s měřením. Pro kroky H1b, H1d a H2b-1 smí master zvolit effort high, protože je v nich provázaná geometrie po revizi.

# Etapa 3 · hrubý tvar R2 a opravy po revizi 1

Verze 2 (designer, 1. 12. 2026). Nahrazuje verzi 1. Podklad: `navrh-r2.md`. Délky jsou v jednotkách náčrtu (1 j. = 0,12 m), výšky v metrech nad nádvořím. Výchozí stav je commit `0f91615`. Kóty jsou návrh a builder je ověří proti geometrii.

## Pravidla pro všechny kroky

- **Jeden krok = jedna věc, nejvýš asi 10 minut.** Pokud se krok nevejde, zastav se, zapiš stav a kolizi do `returned.md` a předej masterovi. Nerozšiřuj ho.
- **Úprava kódu a regenerace jsou oddělené.** Kroky „kód“ jen upravují `maps/nastroje/etapa3.py`, a to každý pouze svůj oddíl. Mezivýsledek ověř rychlým spuštěním do dočasné cesty (`$T`), výstupy v `maps/` nepřepisuj. Kroky „R“ (integrace, regenerace v3, výřezy, měření) dělá vždy **jen jeden builder** a nic nepřidává.
- **Paralelní běh:** kódové kroky ze stejné vlny mohou běžet souběžně, každý v samostatném git worktree. Odevzdávají patch jen svého oddílu (`work/004-etapa-3/patches/<krok>.patch`). Krok R je aplikuje v uvedeném pořadí.
- **Neměň** terén, vrstevnice, `sraz.py`, `terrain.py` (běží oprava 003/fix-3a), podkladový náčrt, v1/v2 a jejich náhledy, starší skripty, README ani kánon. Regeneruj jen v3 a její světlý PNG postupem z oddílu 0 v `result.md`. Vstupní terén má SHA-256 `1985da25…d4bd`, dokud master nepustí krok T.
- Výsledky zapisuj do `result.md`: měření, cesty k výřezům v `kontrola/r2-<krok>/` a výsledek kontroly. Necommituj.

## Krok 0 · rozhodnutí (master a uživatel, ne builder)

Před vlnou H potvrdit: variantu Přijímny (doporučeno V2), výšku podloubí (doporučeno 2a-A), posun dveří dílny a náhradu schodů z etapy 1. Kroky níže počítají s **V2 a 2a-A**. Při jiné volbě je potřeba přepsat H1d, H2b a R1-1c, R1-2 a R1-3 (viz poznámky u kroků).

## Vlna H · hrubý tvar

### H-kód (paralelně, každý jen svůj oddíl)

| Krok | Co (jedna věc) | Oddíl `etapa3.py` | Závisí na | Paralelně s |
|---|---|---|---|---|
| H1a | Zrušit malou Přijímnu: těleso `etapa3-prijimna`, její dveře, okno, odtok a popisek. | 3 | krok 0 | H1e, H2a, H2b-1, H2b-2, R1-4, R1-7, R1-8 |
| H1b | Obrys domu: oblast mezi rovinou u = E_GABLE, hradbou, věží a lícem dílny. Nová čelní zeď u 132,9–139,4, od v = 58 (nárožní opěrák) k lící dílny. Výplň jako zdivo etapy 3. | 3 | H1a (stejný oddíl, sériově) | jako H1a |
| H1c | Příčný štít hlavního domu na v = 109 (0,6 m, od čela k hradbě) a hranice přístavku. Hlavní dveře v čele v 80–89 a dveře přístavku v 148–157. Obě dveře se otevírají dovnitř. | 3 | H1b | jako H1a |
| H1d | Schodiště V2 v klínu v soustavě `_sp` dřevěných schodů: 1. rameno s 8→40, `_sp`-v 0,6→8,93, stoupá od ±0 k severu na +3,8 (16 stupňů); podesta s 40→49; 2. rameno s 40→12, `_sp`-v 8,93→17,3, stoupá na +7,0 (14 stupňů). Ve v3 nahradí těleso `etapa1-schody`. Chodbu +7,0 (pás ochozu podél hradby po v = 109) a lávku k PD kresli čárkovaně nad řezem. Prevét se nemění. | 3 | H1c | jako H1a |
| H1e | Dílna: dveře 0,9 m se středem u ≈ 127, okno se středem u ≈ 116,5 (`D3_T`, `W3_T` přepočítat na skutečný líc). | 2 | krok 0 | H1a, H2a, H2b |
| H1f | Popisky domu (Přijímna, podlaží, „lávka do věže +7“, „dveře do sálu +3,8“) a řádek legendy. Bez neveřejných údajů. | 3 | H1d | R1-4, R1-7, R1-8 |
| H2a | Opěráky SZ křídla na osách `LW_AX`: blok 8 × 8 j. a příložka 7,5 × 5 j. do dvora (−`LW_CN`). P1 přizdít k nároží knihovny, P5 k severní hradbě (vyplnit kapsy 0,36 a 0,69 m). | 5a | krok 0 | H1a–H1e, H2b |
| H2b-1 | Řez B–B: oblouky `LQ_SPR/LQ_APX` 4,5/6,2 změnit na 2,0/3,3. Klenba patka +2,0, vrchol +3,4, podlaha +3,8 (trámy 3,4–3,8), opěrák za řezem čárkovaně. Okno mezipatra 0,7 m (+4,8 / 5,8 / 6,3). Při 2a-B tento krok přepsat. | 5b, řez | H2a | H1a–H1e |
| H2b-2 | Pohled `w` ze dvora: nižší oblouky, opěráky (hlavy +6,2/7,0 a +5,4 jako v pohledu 4c), řada oken mezipatra nad každým polem. | 5b, pohled | H2a | H2b-1 (jiný blok kódu) |
| H3 | Nový výřez: příčný řez Přijímnou na v ≈ 85 podle `kontrola/navrh-r2/prijimna-rezy.png` (V2). Podlahy ±0 / +3,8 / +7,0, okap +10,0, sedlo 50°, nadezdění hradby, chodba +7,0. Rámeček umísti mimo ostatní okénka. | nový | H1c | H2a, H2b |

### H-R (jeden builder)

| Krok | Co | Závisí na |
|---|---|---|
| HR-1 | Aplikovat patche v pořadí H1a → H1f, H1e, H2a, H2b-1, H2b-2, H3. Jedna regenerace v3 a světlého PNG. | všechny H-kód |
| HR-2 | Výřezy: dům (půdorys), řez domem, SZ křídlo s opěráky, řez B–B, pohled `w`. | HR-1 |
| HR-3 | Měření do `result.md`: plocha domu a čistá plocha podlaží (návrh 107,3 a 96,5 m²); šířka obou ramen a podest; podchozí výška pod chodbou +7,0 nad 1. ramenem (≥2,0 m); průchody metodou oddílu 6 (brána → studna, sklad, hlavní dveře domu, dveře dílny, dveře věžička–dvůr; návrh 5,08 / 5,08 / 5,08 / 4,90 / 2,09 m); kapsy u P1 a P5 (cíl 0). | HR-2 |

**Stop:** master zkontroluje náhled hrubého tvaru. Detaily R1 začnou až po jeho souhlasu.

## Vlna R1 · detaily po revizi 1

Pokud není uvedeno jinak, kód je v oddílu 5a/5b nebo u věžičky (fix 4b). Nová dispozice domu tyto kroky nemění. Ruší jen dřívější nález 5.

| Krok | Co (jedna věc) | Závisí na | Paralelně s | Změna proti verzi 1 |
|---|---|---|---|---|
| R1-1a-1 | Otvor 0,90 × 2,05 m z ochozu +7,00 do dříku věžičky v ose dnešního příchodu, práh +7,00, nadpraží +9,05. Jen půdorys a otvor. | HR-3 | R1-4, R1-6a, R1-7, R1-8 | rozděleno |
| R1-1a-2 | Výměny: přerušit trám +8,00–8,30 a podlahu +8,30 v šířce otvoru a schodišťového otvoru, uložit do zdravých úseků a ostění. Venkovní část mimo volný profil ochozu. | R1-1a-1 | jako výše | rozděleno |
| R1-1a-3 | Sedm stupňů od +7,00 do +8,30 (každý 1,30/7 m) kolem vřetene `TUR_C`, poloměr 1,6 j. Nášlap na výstupní čáře ≥0,22 m, šířka ≥0,90 m. Lokální řez s prahem, výměnou a podestou. | R1-1a-2 | jako výše | rozděleno |
| R1-1b-1 | Nadpraží: dveře křídla +7,00 → +9,05, dveře ve štítu +8,60 → +10,65, výstup z věžičky +8,30 → +10,35. Prahy, osy a šířky se nemění. | R1-1a-3 | R1-2 | rozděleno |
| R1-1b-2 | Trasa v půdorysu a v podélném náčrtu: patro křídla → ochoz → věžička → lávka +8,45 → knihovna +8,60. Odlišit viditelné a skryté hrany. | R1-1b-1 | R1-2, R1-3a | rozděleno; při 2a-B přepsat (patro +7,0 nebude) |
| R1-1c | **Nový:** dveře z dříku věžičky do mezipatra +3,8 (0,9 m, nadpraží +5,85) naproti dveřím do sálu. Průchod 1 m pod čelem. | HR-3 | R1-1a-x | nový (2a-A) |
| R1-2 | Uzavřené čelo SZ křídla: lehké výplně 0,50 m (`LW_WT`) v obou mezerách 0,93 a 0,87 m. **Nově od +3,8** (mezipatro), ne až od +7,0. Výseč dveří s vůlí ≥0,01 m, ochoz ≥1,00 m. | R1-1c | R1-1b-x, R1-3x | rozsah upraven (2a-A); při 2a-B přepsat |
| R1-3a | Řez B–B: horní okno `w-okno-1` jako průnik pětiúhelníku (0,70 m; +8,00 / 9,00 / 9,50) přes `lq_td(_nwq(LQ_S, n))` na obou lících, odečíst z `rez5b-zed-dvur`. | HR-3 | R1-2, R1-3b | beze změny |
| R1-3b | **Nový:** totéž pro okno mezipatra (0,70 m; +4,80 / 5,80 / 6,30) ve stejném poli. | R1-3a (stejný blok kódu) | R1-2 | nový (2a-A) |
| R1-4 | Neutrální popisky v3: `e0-studna-t` → „studna“, `t-p2-t` → „světnice“, `t-p3-t` → „pracovna“. Původní znění přesunout pod **DM — neveřejné** v `result.md`. | — | kdykoli, i během vlny H | beze změny |
| R1-6a | Nižší pult za severním štítem: půdorys pásu u 0 → `LF_U0` jen nad spodním sálem, bez tělesa věžičky (asi 14,4 m²). | HR-3 | R1-1a-x, R1-3x | rozděleno |
| R1-6b | Totéž v řezu a podélném náčrtu: spád od +9,15 k +8,65, snížený oplechovaný pás pod lávkou (+8,29 → +8,09), boční lemy mimo průchozí profil. | R1-6a, R1-1b-1 | R1-3x | rozděleno |
| R1-6c | Totéž v pohledu `c` a vyústění žlabu mimo ochoz a věžičku. | R1-6b | R1-3x | rozděleno |
| R1-7 | Popisky a odkazové čáry u severního štítu: okénko `v` (588; 219) a `c` (781; 1129–1189). Odstupy ≥4 a ≥3 j., žádné křížení. | — | kdykoli | beze změny |
| R1-8 | Text `e2-vez-t`: „schodišťová věžička / viz pohled z nádvoří / SZ křídlo, etapa 3“. Titulek starého okénka: „stav etapy 2“. | — | kdykoli | beze změny |
| ~~R1-5~~ | Nástup na dřevěné schody. **Zrušeno**, schody nahrazuje H1d (V2). Ve V1 by se řešilo stočením spodních stupňů do síně. | — | — | zrušeno |

### R1-R (jeden builder)

| Krok | Co | Závisí na |
|---|---|---|
| R1R-1 | Aplikovat patche R1 v pořadí tabulky, jedna regenerace v3 a PNG. | všechny R1 kódové kroky |
| R1R-2 | Výřezy podle verze 1 (`pudorys.png`, `rez-schody.png`, `trasa-*.png`, `celo-*.png`, `okno-q/w.png`, `studna.png`, `okno-t.png`, `pult-*.png`, `okno-v/c.png`, `odkaz-plan.png`, `cil-w.png`, `pohled-etapa2.png`). Každý výřez stačí uložit, popsat a změřit zvlášť. | R1R-1 |
| R1R-3 | Měření podle kontrol z verze 1: světlá šířka a výška trasy ≥0,90 × 2,00 m, na ochozu ≥1,00 m; mezery čela 0 m; průniky oken +8,00/+9,50 a +4,80/+6,30; vůle pult–lávka; odstupy popisků. | R1R-2 |
| R1R-4 | Dvakrát vygenerovat v3 a PNG do `$T`, porovnat SHA-256 obou dvojic a ověřit čtyři zmrazené otisky v1/v2. | R1R-3 |

## Krok T · nový terén (master spustí po commitu 003/fix-3a)

Jeden builder: přepnout vstupní terén na nový, regenerovat v3 a zkontrolovat paty opěráků SZ křídla, práh hlavních dveří domu a dveří dílny proti vrstevnicím. Geometrii neměnit. Zjištěné kolize zapsat do `returned.md`.

## Vlny v čase

1. Krok 0 (rozhodnutí).
2. Souběžně: H1a→H1b→H1c→H1d→H1f (jedna větev, oddíl 3) ‖ H1e ‖ H2a→H2b-1/H2b-2 ‖ H3 ‖ R1-4 ‖ R1-7 ‖ R1-8.
3. HR-1 až HR-3 (jeden builder) → kontrola mastera.
4. Souběžně: R1-1a-1→2→3→R1-1b-1→R1-1b-2 ‖ R1-1c→R1-2 ‖ R1-3a→R1-3b ‖ R1-6a→6b→6c.
5. R1R-1 až R1R-4 (jeden builder) → revize.
6. Krok T, když bude terén z 003 commitnutý.
