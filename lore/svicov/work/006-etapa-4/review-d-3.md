# Revize d-3 (kolo 3): oprava d4 — řez T1 E–E′, detail JV/JZ

Reviewer: Claude (nativní). Nic neopraveno. Kontrolováno `maps/svicov-plan-v4-etapa4.excalidraw` sha256 `57fd96f4…`, shodný s `build/d4/v4-d4.excalidraw`. Výřezy renderovány zblízka (render.py + rsvg, RS 1,6 řez / 6 schody / 1,8 detail), plus `build/d4/native-t1.png` (skutečný Excalidraw, patrné písmo Excalidrawu, celý výřez T1). Čísla z `elements` (1 m = 33,33 px).

## Co sedí
- (regrese) `bash work/006-etapa-4/build/regrese-a.sh`: **exit 0**. Duplicitní id 0, `index` seřazené, bez koncové 0.
- (ostatní výřezy) Proti d3 (commit 3b4d265): změněno 41, přidáno 19, odebráno 2 prvky, **všechny `e4-t1-*`**; žádné prvky C–C, D–D, c1/c2 ani hlavního plánu nezměněny (kromě `index`). Shoda s `kontrola.log` (62 prvků).
- (1) Popisky E–E′: vlastní kontrola `overlaps.py` na v4: 24 textů × 49 prvků, překryvy 0. Vizuálně „vjezd“, „G2“, „3,00 m“, „6,00 m“, „2,85 m“, „sev. dveře“, „strážnice“ čitelné, mimo okna, kóty i střechu; „vjezd“ a „G2“ mají odkazové čárky.
- (2) Schody: polyline `e4-t1-sec-schody` začíná (9285,2; 9193,3) = podlaha +3,80 a končí (9351,5; 9086,7) = horní hrana desky +7,00 u okraje otvoru (kus desky začíná x 9351,5). 15 výšek (7,11 px = 0,213 m), převýšení 106,6 px = 3,20 m, průmět 66,3 px = 1,99 m. Světlost 2,21 m: 3. nášlapu (y 9172,0) po podhled desky (y 9098,3) = 73,7 px = 2,21 m, s vynášecími čarami. Úhel 56° odpovídá sklonu stupňů v průmětu (7,11/4,74 px), skutečných 47° souhlasí s 0,2133/0,20.
- (3) Detail JV/JZ: kóta +7,00 → +6,40 má vynášecí čáry i svislou kótu s ryskami (80 px = 0,6 m při 4×); zeď 66,7 px = 0,50 m = měřítko 66,7 px; spodek zdi uzavřen (polyline se vrací do počátku); štítek „0,50 m“ nedotýká zdi.
- (4) Nativní Excalidraw: `native-t1.png` prohlédnut, shodný s mým renderem. Měření (D–D 4,2015 / 4,0163 / 2,7241 m, ochoz 0,5587 m, výhledy T1 8,931 / 2,616 / 2,890 m) beze změny podle `mereni-t1.log`.

## Nálezy
1. [minor] Úhlová značka „56° v řezu“ — `e4-t1-sec-schody`, výřez schodů: 56° je sklon jednoho stupně, celý symbol (nosy dolní→horní) stoupá 3,20 / 1,99 m = 58°. Čtenář, který přiloží úhloměr, naměří 58°. Stačí doplnit „stupně“ nebo opravit na 58°.
2. [minor] Dolní vynášecí čára světlosti 2,21 m (`e4-t1-sec-svetla-schody-spodek`) prochází levou svislou zdí řezu až ke 3. nášlapu; střed na zeď neskončí. Čitelnost to nekazí.
3. [minor] Štítek „0,50 m“ (`e4-t1-splay-meritko-t`) je 21 px vpravo a 28 px nad měřítkovou úsečkou, vypadá oddělen; zeď i měřítko jsou správně.
4. [minor] Půdorys T1 získal novou hnědou čáru osy schodu (`e4-t1-osa-schodu`, 2,8 m); builder to uvádí v `kontrola.log`, ale `result-d4.md` mluví jen o „šikmém průseku“. Půdorys je tedy proti d3 změněn, v rozsahu zadání d4 (schody) přijatelné; jen poznamenat.

## Shrnutí
4 nálezy: 0 blocking, 0 hurts, 4 minor. Všechny body d4 (popisky, schody, detail JV/JZ, nativní kontrola) splněny, regrese exit 0.
