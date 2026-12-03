# Revize d-2 (kolo 2): řezy C–C, D–D, věž T1 po d3

Reviewer: Claude (nativní). Nic neopraveno. Kontrolováno: `maps/svicov-plan-v4-etapa4.excalidraw` sha256 `2d971565…`, shodný s `build/d3/v4-d3.excalidraw` i s novým během generátoru (terén 008, dva běhy shodné). Výřezy renderovány zblízka (RS 1,2–4, render.py + rsvg); v nativním Excalidrawu **nekontrolováno** (builder také ne). Čísla z `elements` (1 m = 33,33 px).

## Co sedí
- (3) `bash work/006-etapa-4/build/regrese-a.sh` z kořene projektu: **exit 0**, 9/9 OK. Duplicitní id 0, indexy seřazené, bez koncové 0.
- (3) Proti kolu 1 (commit 7e38a14): změněno jen e4-t1 (139 změn, +45/−21 prvků), `e4-c5-kota-vazny(-text)`, `d-strecha-t`, `d-meritko`, `d-vyska/odk` a posuny `index`. c1/c2 a prvky výřezů C/D beze změny (u `leg-e4`, `d-staje`, `d-k` jen `index`). Půdorys T1 (+7) beze změny.
- (1) E–E′: osa vede po delší ose (JZ→SV). Vnější šířka řezu 270,5 px = 8,11 m, světlá 6,92 m; v půdorysu osa uvnitř trojúhelníku ≈ 8,2 m. Střecha: JZ rozpětí 5,06 m / výška 3,00 m = 31°, SV 3,10 m = 44–45°; vrchol +13,00 (y 8886,7), koruna +10,00, podlaha +7,00, knihy +3,80. Kóty 3,00 / 6,00 / 2,85 m odpovídají souřadnicím (100 / 200 / 95 px). Okno JZ 2,10 m (sokl 0,30, horní hrana +9,40 = 2,40 m nad podlahou) sedí s textem. SV zeď 0,50 m. Skutečné sklony 38° / 45° z result-d3 jsou konzistentní (cos 39° mezi osou a normálou JZ stěny). Dveře 0,80 × 2,00 (výška y 9020–9086,7 = 2,0 m), okna G2/vjezd v pohledu, popsáno.
- (2) C–C: odkaz „+7,05 vazný trám“ je teď krátká svislá čárka u trámu, střechu neprotíná. D–D: odkazové čáry vlevo jsou, měřítko „0 … 5 m“ s popsanými konci. Detail JV/JZ: měřítko 0,50 m (68 px při 4× = správně), výška od +7,00 k líci +6,40 odpovídá 4× měřítku.
- Měření nezhoršena: ochoz C–C 0,56 m, D–D 4,20 / 4,02 / 2,72 m, výhled T1 beze změny.
- (4) Nález 2 z kola 1 vyřešen (exit 0). Nález 3: README ř. 189 uvádí `etapa4_rezy_c/rezy_d/t1.py` i úzké místo 0,56 m.

## Nálezy (nejzávažnější první)
1. [hurts] Texty v řezu E–E′ se kryjí s prvky nebo mezi sebou – `e4-t1-sec-*` (výřez T1 vpravo): „vjezd“ překrývá horní hranu okna vjezdu a kótu „3,00 m“; „3,00 m“ leží přes svislou kótu, okno a dveře; „sev. dveře“ leží přes obdélník okna vjezdu i dveří; „strážnice“ protíná svislá kóta 6,00 m; „6,00 m“ sedí na čáře střechy; „2,85 m“ na podpoře/kótě. Překryvy textů a prvků mají být nulové (zadání review) a čitelnost řezu, který je jádrem opravy, tím trpí. Přesun popisků mimo okna/kóty.
2. [hurts] Schody v řezu „plavou“ – `e4-t1-sec-schody` (x 9304,9–9347,6, y 9115,1–9143,6 px): symbol stoupá jen 0,86 m na 1,28 m délky, ale půdorys říká 15 stupňů / 3,2 m. Dolní konec je 1,5 m nad podlahou knih (+3,80, y 9193,3), horní 0,5 m pod deskou +7,00 (y 9086,7) – nedotýká se ani jedné. Řez má ukazovat schody; teď neověřuje ani vstup do strážnice, ani světlou výšku 2,21 m u 3. nášlapu (uvedena jen v textu). Buď řezat schody celé (výška 3,2 m, šikmý průsek), nebo je označit jako schematické a spojit s podlahou i otvorem.
3. [minor] Detail JV/JZ: výškové kóty jsou jen popisky bez kótovacích čar (zadání d3 „měřítko a kóty“ splněno napůl); štítek „0,50 m“ se dotýká svislé čáry zdi; dolní konec zdi otevřený. Titulek „(4×)“ nyní platí.
4. [minor] Kontrola v nativním Excalidrawu stále chybí (jen SVG/PNG náhled; definice hotovosti ji vyžaduje). Doporučuji otevřít výřez T1 (x 9200–10480, y 8440–9840 px) před uzavřením.

## Shrnutí
4 nálezy: 0 blocking, 2 hurts, 2 minor. Nález 1 z kola 1 (řez věží) vyřešen věcně správně (měřítko, sklon, kóty); zbývá čitelnost popisků (1) a kresba schodů (2). Regrese v pořádku, c1/c2 a výřezy C/D beze změny.
