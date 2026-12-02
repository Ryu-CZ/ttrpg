# Výsledek builderu c1: 2. patro +3,8 nad jádrem a ochoz (K3a–K3c)

Změněné soubory: `maps/nastroje/etapa4_jadro_patro.py` (nový), `work/006-etapa-4/build/c1/`, tento soubor. `etapa4.py`, `maps/svicov-plan-v4*` a moduly c2 nedotčeny.

## Výstupy
- Výřez: x 1740…2010 j., y −48…292 j. (vpravo od posledního sloupce; posun plánu x+1690, y+304; neotočeno, sever nahoře). Místo viz `c1/misto.txt`.
- `c1/v4-jadro-patro.excalidraw` (= `c1-1.excalidraw`, moduly `jadro,predhradi,jadro_patro`), `c1/spolecne-*.excalidraw` (se `predhradi_patro`), náhled `c1/vyrez-patro.png`, detail `c1/detail-s1-k3.png`, import `c1/native-c1.png`.
- Spuštění: `ETAPY=etapa4.py E4_MODULES=jadro,predhradi,jadro_patro python draw.py <terén> <out>` z `maps/nastroje`.

## Co výřez ukazuje
- K3a: dvorní čelo rovnoběžné s líci přízemí, převis 0,45 m, zlom kuchyně/sklad zachován; zadní zeď 0,5 m na přizdívce a podporách K1b/K1c; přízemí čárkovaně (šedě).
- K3b: hrázděná dvorní stěna (dvojitá čára 0,2 m + vzpěry), zděná zadní stěna, požární zeď K3 s jedněmi dveřmi (0,9 m), komín kuchyně v jižní zdi, zeď G2 s dveřmi do trojúhelníku.
- K3c: popisky ložnice, jizba, chodba, knihy (sklad), knihy (vjezd), knihy v trojúhelníku; dveře ze S1 do ubytování a do knih (každé na jedné straně K3); výstup schodů z kuchyně; schody 3,2 m z trojúhelníku na +7,0; ochoz na koruně hradby a T1 (strážnice +7,0 nad trojúhelníkem); 5 m měřítko.

## Rozměry a plochy (světlé, m², z geometrie plánu; 1 j. = 0,12 m)
| Prostor | m² | Zdroj |
|---|---|---|
| ubytování celkem (nad kuchyní, bez S1) | 85,8 | polygon patra |
| ložnice | 54,7 | zbytek |
| chodba u K3 (včetně otvoru schodů 2,0) | 17,1 | rameno schodů b1 + 0,3 m |
| jizba u komína | 13,4 | hloubka 2,0 m |
| knihy nad skladem | 46,9 | polygon |
| knihy nad vjezdem (včetně pásu osamělé zdi) | 56,3 | polygon |
| knihy v trojúhelníku | 28,1 (25,6 bez schodů do T1) | navrh.md odhad ≈ 30 |

Výšky: podlaha +3,8 m od ±0 dvora; schody trojúhelník → +7,0: výška 3,2 m, 15 stupňů po 0,2133 m, 14 nášlapů po 0,20 m, délka 2,8 m, šířka 0,9 m; dvorní stěna 0,2 m, zadní 0,5 m, převis 0,45 m (006-A3/A4, navrh.md § 3).

## Nové předpoklady
1. Hlavice schodů z kuchyně je u K3 (sever), proto je chodba u K3 a jizba u komína (navrh říká „z jizby“); chodba hluboká rameno + 0,3 m (≈17 m², ne 10+3), jizba 2,0 m.
2. Dveře v příčkách 0,8 m, dveře ze S1 0,7 m (poloha ve středu úseku věžičky přiléhajícího k podlaze), dveře K3/G2/T1 0,9 m.
3. G2 je v patře uzavřená zdí s dveřmi; průchod G1 je v patře uzavřen zdí na straně T1 (plán brief přímo neurčuje).
4. Obrys T1 = vnitřní líce trojúhelníku (strážnice leží nad trojúhelníkem); samostatně nekreslen.
5. Schody trojúhelníku vedou podél východního líce G2L (rect x 182–189,5; y −233,1…−209,8).
6. Osamělá zeď v patře není příčka; sklad/vjezd se dělí podél ní, její pás patří vjezdu.
7. Ochoz: koruna hradby je ve výřezu ořezaná oknem (x ≥ 70, y ≤ −50). Oba řezy jsou čárkované a popsané („pokračuje k SZ křídlu“, „pokračuje k dílně, mimo výřez“); konec není slepý, jen mimo výřez (oprava původního tvrzení).
8. Komín v patře 0,96 × 0,62 m (dva průduchy: krb a athanor); přízemní komín se nemění.
9. Jižní dveře T1 (0,9 m) jsou ve zdi mezi SV zdí a G1 (9 j. od východního rohu); křídlo do trojúhelníku, ochoz za nimi pokračuje k G1.

## Opravy po revizi c-1 (nálezy 1, 4, 5, 6, 7; DECISIONS.md konec)
- **1 (blocking):** hrázděná dvorní stěna s převisem 0,45 m a vzpěrami nyní pokračuje nad vjezdem až k severní hradbě (dřív byl segment nulové délky, protože paprsek začínal na západním konci osamělé zdi). Vjezd z 50,4 na 54,4 m² (tabulka 56), sklad 46,9 m². Místnost už není otevřená do nádvoří.
- **4 (plochy):** odchylky od tabulky navrh § 3 jsou ve v4 přípustné (rozhodnutí), zde důvody: ložnice 54,7 m² místo 63 (tabulka počítala 10 m² chodby a jizbu 10 m²; chodba 17 m² je delší, protože hlavice schodů z kuchyně je u K3 a rameno 7,5 j. + 0,3 m; jizba 13 m²). Při 5 m² na lůžko (004-A2) tu je 10 lůžek, při 4,5 m² 12; kánon „obvykle 7, nejvýš 12“ vyhovuje (10 lůžek = běžná plná obsazenost). Ubytování celkem 85,8 m² = tabulka (86). Vjezd 54,4 vs. 56 (−3 %, osamělá zeď a zeď G2). Sklad 46,9 vs. 45 (+4 %, pás převisu). Trojúhelník 28,1 m² (25,6 bez schodů) vs. 30.
- **5 (popisky):** „chodba 17 m²“ přesunuta vedle schodů; „knihy v trojúhelníku“ odsunuta od zdi G2; „převis 0,45 m“ uvnitř rámu; „věžička S1“ stojí u věžičky; „ochoz na koruně hradby“ těsně nad korunu.
- **6 (T1, ochoz):** přidány jižní dveře T1; oba konce ochozu označeny (viz předpoklad 7 a 9).
- **7 (komín):** 0,72 × 0,54 m → 0,96 × 0,62 m.

## Oprava po revizi c-2 (nález 1: převis nad vjezdem)
- Líc přízemí pro čelo nad vjezdem teď vede západním lícem dvorních pilířů (x 118,5 j. při y = −272), ne východněji; paprsek k severní hradbě jde z (117,2; −231,5) tímto směrem. Hrázdění (`e4-p2-hrazda-v-8`) leží na y = −272 na x ≈ 114,8 j., tedy 3,7 j. = 0,45 m před pilířem (dřív 0,15 m). Vjezd 54,4 → 56,3 m² (tabulka 56). Ostatní místnosti beze změny.
- Nic za vnějším lícem hradby (0 z 868 vrcholů), zdivo × starší zdivo 0,0 m², zdivo v G1/G2 a podlaha nad G1/G2 beze změny (3,14 / 1,82 / 3,06 m²).

## Kontroly
- v1–v3 otisky + Rychta (`regrese-a.sh`): OK, v4 přízemí v `maps/` beze změny.
- SHA-256 (`c1/hashe-c1.txt`): `jadro,predhradi,jadro_patro` 4eab5cd8…, se všemi moduly cd86d7de… (po opravách; dva běhy každého shodné); žádné chyby, žádné duplicitní id, indexy seřazené; oproti základu jen přidáno 445 prvků, nic odebráno.
- Excalidraw import: `c1/native-c1.log` = 6384 prvků (všechny, celé v4 se všemi moduly).
- Nic za vnějším lícem hradby: 0 z 868 vrcholů; nové zdivo ani podlaha se nepřekrývá se starým zdivem (0,0 m²).

## Známé problémy
- Podlaha patra (+3,8) leží v půdoryse nad průchody G1 (1,8 m²) a G2 (3,1 m²), nové zdivo zdí uzávěrů 3,1 m²: je to nad průjezdem, ne v něm; je třeba ověřit světlou výšku průchodů ≥ 3,8 m minus strop. Rozhodnutí na masterovi.
- Dveře ze S1 jsou jen symbolické (věžička je většinou před lícem); popisky jsou drobné.
