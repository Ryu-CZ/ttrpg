# Generátor plánu Svícova

Skripty převádějí ruční náčrt `../svicov-tom-plan.excalidraw` na čistopis `../svicov-tom-plan-teren.excalidraw`: vrstevnice, zdivo se dvěma líci, šrafy mladšího zdiva, skalní hranu a legendu. Výstup je pro stejný vstup vždy stejný.

## Klíčové verze

Verze 1–3 vznikly z jednoho generátoru. Každá verze spouští soubor své etapy a ten nejdřív soubor etapy předchozí. Věci, které patří do dřívější etapy, jsou proto i v dřívějších verzích (zpětné doplnění, uživatel 30. 11. 2026).

| Soubor | Stav | sha256 |
|---|---|---|
| `../svicov-plan-v1-jadro.excalidraw` + `-nahled.png` | v1, etapa 0: původní tvrz, předhradí se stájemi, brány, zahrada, přírodní kopec se strmým západním srázem, skalní sráz pod věží nad řekou, dravá řeka kolem jihu, most pod věží s příchodem ohnutým podél hradby, protější terasa klesající s údolím, směr do Voskovic, věž varianty B s vyvýšeným vstupem, studna z ruiny, kolmé průchody bran, cesta, měřítko, severka. [Úkol 007](../../work/007-hradby-teren/build-brief-d.md) doplnil vnější zesílení paty a místně upravil přilehlý terén. `ETAPY=etapa0.py` | `4a8362e64e3fe180d0429887621811d773013fee03d5a708e06f6146bd6e4856` |
| `../svicov-plan-v2-etapa1-2.excalidraw` + `-nahled.png` | v2: v1 + etapy 1–2 (kuchyně se síní, Igorova dílna, dřevěné schody podél západní hradby a dřevěný ochoz ke dveřím věže, rumpál, prevét, gotická knihovna se schodišťovou věžičkou), výřez patra knihovny a pohled zvenčí, výřez věže (řez s dřevěnou nadstavbou a šindelovou stanovou střechou, vstupní podlaží s ochozem a dřevěnými schody). `ETAPY=etapy_vez.py` | `26d021220ce620ce3c1a851c5a1c463379881322c77268d6bc6ef57cd7c7f987` |
| `../svicov-plan-v3-etapa3.excalidraw` + `-nahled.png` | v3: pracovní návrh etapy 3. `ETAPY=etapa3.py` | `e1f6de7323c7d88eefd7c2e10263c7bc586a05ab9d87cd23b650fc7b5c511b79` |
| [`svicov-plan-v4-etapa4.excalidraw`](../svicov-plan-v4-etapa4.excalidraw) + [světlý PNG](../svicov-plan-v4-etapa4-nahled.png) / [tmavý PNG](../svicov-plan-v4-etapa4-nahled-dark.png) | v4 (revize e2, sloučeno): východní křídlo s T1, dvoupodlažní čítárna, řezy a dva pohledy. Skupiny mají rámy s nadpisy v čáře, náhledy jsou číslované 0.1–4.7 a detaily g a j jsou sloučené do c a k. `ETAPY=etapa4.py`, terén `teren-s`; soubor v `maps/` je tato revize. | `2d8e395655cdf036bd8aed2fa196ed4716f7a06a9335d3e8800989f2965b1ba0` |

Původní podoba v1 a v2 je v git tazích `svicov-plan-v1` a `svicov-plan-v2`. Bývalá samostatná v3 (v2 s výřezem věže) je v tagu `svicov-plan-v3`; uživatel ji 30. 11. 2026 sloučil do v2. Původní v1 vyrobí i dnešní `draw.py` bez `ETAPY` s terénem `t=0.6 gdrop=1.0` (sha256 `62e0f5e0d3625287ed28fa12502a76030669a4b41247d8df48a0387540f86748`).

| Verze | SHA-256 světlého PNG | SHA-256 tmavého PNG |
|---|---|---|
| v1 | `68c8587d04aa0350b627da263cbd354c5fac6239232584dbab6864a4796ae07b` | `7c0b5d22ecf3942d6aa25860c4c01e3109e3748587f7e28a10710a6e9bc42c40` |
| v2 | `a773222d99e6cc7e08c76740ce7fc51af4b9bcd15e10e24a91b0e635abd89ef9` | `154ac212ef60fb8479a68f46c651bd58825722c42abdc630394f61b92927cccd` |
| v3 | `a51b4679f17ab250885dac8f6957cf9c486722a992d7d4bef6a4b178839c824b` | `f69b2de16eac44987179d4ed1f43d34a265991eb0853c728f2e3cc1f11b7c1d4` |

Dne 2. 12. 2026 se v popiscích v3 zpětně přejmenovala Přijímna na Rychta; geometrie kresby zůstala stejná.

Historické hashe režimů OLD níže už po změnách titulků a popisků neplatí; regrese 007 se měří proti výchozím otiskům v `work/007-hradby-teren/build/`. Hash původní v1 bez `ETAPY` zůstává shodný.

Stav před skalním srázem pod věží a přeložením mostu (úkol 003, oprava 1d) je v commitu `d9f8527`: v1 `181db253…b662`, v2 `a8a3e949…884a`.

Stav v1 a v2 před přírodním kopcem (úkol 001) je v commitu `59a84bf`. Historické otisky pro režim `south=1` bez `hill=1`: v1 `b7ddb75434a8594d812f95781f16ac019639c1514e60cc7f2ac61de2a12c052b`, v2 `1da82cedc0ee6ad7e4c67bc5fa10173f9bd7f44ff10c8a35b118fa679972e643`.

Stav v1 a v2 před jižní řekou (potok odtéká na západ) je v commitu `207ae83`. Historické otisky pro režim bez `south=1`: v1 `5fa2cb8d463c62f68bcc9c0a0f839f1636c56763a2bc5fe6fe1d4370bcc6b5dc`, v2 `cbf448f3ccbc8948d0381ec2379ad9c999994d05a66a907902ad6a0e591b728a`.

Klíčové verze se nepřepisují. Výjimka (uživatel 30. 11. 2026): doladěná věc, která patří do dřívější etapy, se smí zpětně doplnit i do dřívějších verzí. Kontrolní sha256 v tabulce se pak aktualizuje. Dnešní `../svicov-plan-v3-etapa3.excalidraw` není historický tag v3.

## Spuštění

`draw.py` potřebuje knihovnu `shapely`. Virtuální prostředí stačí vytvořit jednou, mimo projekt:

```bash
python3 -m venv ~/.venvs/svicov && ~/.venvs/svicov/bin/pip install shapely
```

Terén klíčových verzí (v úkolu 007 asi 6–7 minut). Do výstupu uloží osu řeky (`svicov_river`), most a vnější cestu (`svicov_south`) a zemní profily výřezů (`svicov_hill`):

```bash
cd maps/nastroje
python3 terrain.py ../svicov-tom-plan.excalidraw /tmp/svicov-teren.excalidraw t=0.6 gdrop=1.0 west=3 river=1 lmin=-7 kfar=0.2 kbank=0.4 south=1 hill=1
```

Klíčové verze (soubor etap se spustí uvnitř `draw.py`):

```bash
ETAPY=etapa0.py ~/.venvs/svicov/bin/python draw.py /tmp/svicov-teren.excalidraw ../svicov-plan-v1-jadro.excalidraw
ETAPY=etapy_vez.py ~/.venvs/svicov/bin/python draw.py /tmp/svicov-teren.excalidraw ../svicov-plan-v2-etapa1-2.excalidraw
ETAPY=etapa3.py ~/.venvs/svicov/bin/python draw.py /tmp/svicov-teren.excalidraw ../svicov-plan-v3-etapa3.excalidraw
```

`../svicov-tom-plan-teren.excalidraw` je kopie v1, `../navrhy/svicov-zastavba-etapa1-2.excalidraw` kopie v2, `../navrhy/svicov-zastavba-etapa1-2-nahled.png` a `-nahled-dark.png` kopie příslušných náhledů v2 (po generování je zkopíruj přes `cp`). Kontrola cesty: se `SVICOV_DEBUG=1` vypíše v2, zda cesta nekříží zdivo, a její vzdálenost od studny.

Náhled bez Excalidraw (zapíše SVG vedle zadaného PNG):

```bash
RS=0.6 python3 render.py ../svicov-plan-v1-jadro.excalidraw /tmp/nahled.png
rsvg-convert /tmp/nahled.svg -o ../svicov-plan-v1-jadro-nahled.png
RS=0.6 python3 render.py ../svicov-plan-v2-etapa1-2.excalidraw /tmp/nahled.png
rsvg-convert /tmp/nahled.svg -o ../svicov-plan-v2-etapa1-2-nahled.png
cp ../svicov-plan-v2-etapa1-2-nahled.png ../navrhy/svicov-zastavba-etapa1-2-nahled.png
RS=0.6 python3 render.py ../svicov-plan-v3-etapa3.excalidraw /tmp/nahled.png
rsvg-convert /tmp/nahled.svg -o ../svicov-plan-v3-etapa3-nahled.png
```

Tmavý náhled (volba `--dark`; barvy se převádějí stejně jako v tmavém režimu Excalidraw, včetně pozadí z `viewBackgroundColor`; PNG ze SVG dělá opět `rsvg-convert`). Ukládá se do samostatných souborů `*-dark.png`, světlé náhledy zůstávají:

```bash
RS=0.6 python3 render.py ../svicov-plan-v1-jadro.excalidraw /tmp/nahled-dark.png --dark
rsvg-convert /tmp/nahled-dark.svg -o ../svicov-plan-v1-jadro-nahled-dark.png
RS=0.6 python3 render.py ../svicov-plan-v2-etapa1-2.excalidraw /tmp/nahled-dark.png --dark
rsvg-convert /tmp/nahled-dark.svg -o ../svicov-plan-v2-etapa1-2-nahled-dark.png
cp ../svicov-plan-v2-etapa1-2-nahled-dark.png ../navrhy/svicov-zastavba-etapa1-2-nahled-dark.png
RS=0.6 python3 render.py ../svicov-plan-v3-etapa3.excalidraw /tmp/nahled-dark.png --dark
rsvg-convert /tmp/nahled-dark.svg -o ../svicov-plan-v3-etapa3-nahled-dark.png
```

Náhled je jen přibližný (jiné písmo, tečkovaná cesta vypadá plná). Skutečný vzhled ověří Excalidraw.

Kontrola regrese a reprodukovatelnosti (staré režimy proti referenčním hashům, nové v1/v2 dvakrát a proti odevzdaným souborům, v úkolu 007 asi 7 minut):

```bash
work/003-prirozeny-kopec/overeni/overeni.sh      # z kořene projektu
```

Starší `work/001-potok-jih/overeni/overeni.sh` porovnává odevzdané soubory se stavem 001, takže jeho řádky „odevzdaná“ a „kopie“ nyní hlásí chybu.

Naposledy použito: Python 3.14.10, shapely 2.2.0 (GEOS 3.14.1), rsvg-convert 2.63.4. Vodorovné rozměry terénu: mřížka x −230…430, y −460…500 (bez `south=1` do 340), `lmin=-7`.

## Jižní řeka, most a terasa (`south=1`)

Návrh kresby podle `work/001-potok-jih/build-brief.md`, ne kánon. Souřadnice jsou v jednotkách náčrtu (1 = 0,12 m). Výšky jsou ve vrstevnicových krocích; převod 1 krok ≈ 1 m je jen **pracovní odhad**, takže výška mostu nad vodou, sklony a převýšení terasy v metrech nejsou potvrzené.

- Řeka: západní trasovaná osa beze změny až po J0 (−74,9; 190), dál zaoblená osa J1–J8 kolem jihu na jihovýchod (`jih.py`). Referenční hladina je na západě −7, od J0 klesá o 0,001 na jednotku (u mostu −7,25, na konci −7,58). Kreslí se jedna modrá osa bez dalšího vyhlazení; šířka toku není určená.
- Dno modelu v ose: −7,104 na celém západě a dál po proudu, dokud hladina neklesne pod tuto hodnotu; pak sleduje hladinu. Po proudu nikde nestoupá a z obou stran na osu navazuje bez skoku. Kvůli tomu je upravené úzké západní koryto (`CH_W` = 8 jednotek ≈ 1 m od osy). Na protější straně se navíc dorovnávají prohlubně pod dnem (do 10,7 j. v kresleném rozsahu). Na severním okraji mřížky (y < −430, mimo ořez nebo na jeho hraně), kde dosavadní terén padal až k −12,9, se dorovnává šířeji (`CH_FILL`).
- Most: střed (131,45; 320), mostovka 0,00, 14 × 3 m, kolmo na řeku. Materiál, stáří ani konstrukce nejsou určené. Vrstevnice a voda se pod mostovkou nekreslí; výšková kresba v `H()` pod mostem zůstává roklí.
- Vnější cesta: G → most → (98; 448) ze stejných dat jako terén. Od brány k mostu je terén v pruhu cesty srovnaný na plynulé klesání (z náčrtu se vynechá čára `JyG4CKFoosnM7-KCvsXS0`). Za mostem je zelená šipka „Voskovice“.
- Protější strana: strmý břeh do 45 jednotek od osy, za ním terasa se sklonem asi 1,5 %.
- Hradní strana se mění jen v úzkém západním korytě (a v dorovnání na severním okraji mřížky), podél jižní řeky (břehový zářez, dorovnání prohlubní pod hladinou) a v pruhu cesty; `South.allowed()` tuto oblast vymezuje, mimo ni je terén stejný jako bez `south=1`.
- List: legenda je ukotvená na (−200; 565), výřez knihovny posunutý o +252 jednotek na východ, ořez vrstevnic doplněný na jih. Víceřádkové popisky mají rámeček na všechny řádky (bez toho Excalidraw ukáže jen první); popisky „knihovna (etapa 2)“ a „studna“ jsou kvůli tomu mírně posunuté. Popisky „brána“ a „vnitřní brána“ jsou posunuté na volná místa vedle bran, aby jimi neprocházela žádná čára (`LABEL_MOVE` v `etapa0.py`; „vnitřní brána“ je na jednom řádku, dva řádky se vedle brány nevejdou). Ve výřezech v2 jsou posunuté i „gotické nadezdění“ (nad římsu, kreslí se nad střechou) a „horní patro, střílny“ (vpravo od schodů).

`terrain.py` vypíše výšky podél cesty a řádek `downhill steps on path`. Prázdný seznam znamená, že cesta nikde neklesá.

## Přírodní kopec a odvodněné údolí (`hill=1`)

Návrh kresby podle `work/003-prirozeny-kopec/build-brief.md`, ne kánon. Vyžaduje `south=1 river=1`, jinak skript skončí chybou. Pole z `south=1` je vstup (H0). Osa řeky, hladiny, dno, most a XY cest se nemění. Konstanty jsou na začátku `kopec.py`.

Vrstvy v pořadí výpočtu:

| Vrstva | Co dělá | Hlavní konstanty |
|---|---|---|
| Přírodní kopec | temeno S (43; −52) = 12,6, boky ohnuté dolů za rho 0,70 podpůrné elipsy; nezávisí na zdech ani věži | `WIDTH=200`, `K_SOUTH`, `SUP_*`, `FLANK_*` |
| Údolí na hradní straně | spodní obálka nad hladinou, nízká niva u stájí | `ENV_*`, `NIVA_*` |
| Západní skála a břehy | do 8 j. od osy je H = H0; za 8 j. smí terén ležet pod hladinou nejvýš o 0,105 kroku, jen kde H0 na hranici 8 j. už pod ní leží, a do 12 j. vystoupá (`CH_RAMP`, dočasné); 8–20 j. přechod do kopce | `ROCK_*`, `BLEND_D`, `CH_*` |
| Provozní plochy (H0) | dvůr u studny, předhradí, zahrada, vnější cesta, prahy | `YARD_*`, `BAILEY_FADE`, `PADS` |
| Protější terasa | klesá po proudu i od řeky, drobné zvlnění | `M_*`, `CROSS_*`, `WAVE_*` |
| Vnitřní cesta | nikdy neklesá k hradu, od H0 nejvýše 0,14 | `ROAD_*` |
| Terén u paty (007) | místní odkop u K05/K06 a vodorovné zaoblení vrstevnic K07/K08, bez změny koryta ani provozních ploch | `hradby_old=1` vypne pouze tuto vrstvu |
| Prohlubně | priority-flood jen zvedá terén; v pásu cesty se neuplatní | `EPS`, `REFINE` |

V `etapa0.py` se s `svicov_hill` vykreslí širší vnější pata jádra a čárkovaný líc původní koruny. Vnitřní líc hradby zůstává stejný. Výřezy v2/v3 berou zemní čáru u skutečné paty z výškového pole `svicov_hill` a odečítají `Z_REF` (výška u studny, 11,9044). Hradba v dotčených řezech a vnějších pohledech ustupuje na římsách +2,5 a +5,0 m; pod okny knihovny je horní římsa +4,5 m.

**Terén u paty (007).** Rozdíl ≈ −1,3 až +1,5 m odpovídá odkopu a navážce při stavbě paty (pracovní vysvětlení, ne kánon). Výjimka G1/K13: příjezd k bráně zůstává rovný; předhradí a práh se nemění, u jižního ostění zůstává krátká plošina a končí zde vrstevnice +10 (viditelný úsek ve výřezu 4,923 → 1,2 m).

Přijaté krátké doběhy v kritériu 7: šest vzorků do 4 m od paty, nejdelší souvislý úsek 0,72 m. R před je nejbližší výchozí vzorek téže hladiny. Důvody, proč zůstaly beze změny vedlejší rohy, jsou v [briefu b](../../work/007-hradby-teren/build/result-b.md#p3--rohy).

| Hladina | x [j.] | y [j.] | R před [m] | R po [m] |
|---:|---:|---:|---:|---:|
| +9 | 181,58 | −309,83 | ≈20,52 | 3,49 |
| +9 | 183,39 | −307,43 | ≈21,19 | 4,97 |
| +5 | −73,26 | −236,31 | ≈5,04 | 4,52 |
| +5 | −72,31 | −239,16 | ≈5,30 | 4,71 |
| +4 | −75,16 | −238,49 | ≈5,21 | 4,63 |
| +3 | −77,62 | −238,89 | ≈5,44 | 4,84 |

Odtok se zkontroloval jen vizuálně na náhledech (rozhodnutí uživatele 30. 11. 2026). Změřené hodnoty a odchylky od zadání jsou v `work/003-prirozeny-kopec/result.md`.

## Co který skript dělá

| Skript | Úloha |
|---|---|
| `terrain.py` | Výškový model a vrstevnice. Vrchol na konci cesty u věže, hřbet pod cestou, rovné předhradí s opěrnou zdí, zahrada na skalním výstupku. Výšky jsou bez jednotek, 1 = 1 vrstevnice. Volitelně `west=` (strmější západní svah, na plánech 3) a `river=1` (dravý potok v rokli: trasa se hledá podél paty západního svahu, `rlev` hladina, `kbank` strmost břehů, `kfar` protější svah, `rmea` zákruty). S `south=1` upraví jih přes `jih.py`, s `hill=1` přepočítá kopec přes `kopec.py`. Bez těchto voleb je výstup bajtově stejný jako dřív. |
| `jih.py` | Jen s `south=1`: společná geometrie jižní řeky, mostu, vnější cesty a šipky, úprava terénu podél nich a v úzkém západním korytě. `terrain.py` ji spočítá a uloží do souboru terénu, `etapa0.py` kreslí z uložených hodnot. |
| `kopec.py` | Jen s `hill=1`: přírodní kopec, údolí, terasa, profil vnitřní cesty, lokální terén u paty před odvodněním a výšková dlaždice pro řezy. |
| `walls.py` | Knihovna geometrie zdí (osa, tloušťka, napojení v rozích). `draw.py` z ní načítá funkce. Samostatné spuštění vyrobí starší styl s plnými zdmi. |
| `draw.py` | Čistopis: tělesa zdiva, průchody bran podle cesty, šrafy, skalní hrana, ořez vrstevnic pod zdmi, legenda, zvětšení 4× (`SCALE=4`). Háčky pro soubory etap: `ETAPY`, `DROP_EXTRA`, `LABEL_MOVE` (posun popisků z náčrtu), `CONTOUR_KEYS`, `FINISH_PLAN`, `VRCHOL`, `PLAN_TITLE`, `TOP_TEXT` (popisky kreslené nad čarami). |
| `render.py` | Hrubý náhled do SVG. |
| `etapa0.py` | Etapa 0 (v1). Věž varianty B (průměr 14,5 m, zdi 3 m, stejný střed) s prodloužením hradeb, vyvýšený vstup z ochozu (tečkovaně). Studna z ruiny (`WELL_C`). Kolmé průchody bran: vnitřní 2 m (`_gate`), hlavní 2,5 m (nový `GATEB`); `draw.py` je řeže šikmo podle cesty. Zaoblená cesta od hlavní brány k vrcholu (`ROAD`, Chaikinovo zaoblení; čáry cesty z náčrtu vynechá přes `DROP_EXTRA`). Dravá řeka (`RIVER`, vyjme z terénu `svicov_river`); s `svicov_south` navíc most, vnější cesta, směr toku, šipka „Voskovice“ a posunutá legenda (`LEGEND_ANCHOR`). Bez něj kreslí původní dravý potok. S `svicov_hill` zkontroluje, že se body `ROAD` shodují s `kopec.ROAD_CTL`, a připraví zemní profily (`ground`). Při dokončení vykreslí vnější patu, čárkovanou korunu a poznámku k terénu 007. Severka vlevo nahoře (`NORTH_DEG`: otočení po směru hodin, `NA_C`: poloha). Pomocné funkce (`L`, `rect`, `circle`, `UNIT_M`) pro další etapy. `FINISH_PLAN()` nakonec umístí čárové řádky legendy a měřítko pod řádky `EXTRA_LEGEND`. |
| `etapy_zastavby.py` | Etapy 1–2 (v2), spustí nejdřív `etapa0.py`. Etapa 1: kuchyně a Igorův přístřešek, dřevěné schody podél západní hradby a dřevěný ochoz od schodů ke dveřím věže (`GALLERY`, +7 m), rumpál studny, prevét na západní hradbě (`PREVET`). Etapa 2: gotická knihovna u západní hradby se schodišťovou věžičkou (dřevěná nadstavba). Hlavní plán ukazuje přízemí. Výřez vpravo dole ukazuje patro knihovny (natočené o 28° tak, aby knihovna stála svisle, strany jsou jako v plánu) a pohled zvenčí na hradbu s knihovnou. Výšky v pohledu jsou odhad (`H_*`). |
| `etapy_vez.py` | Klíčová verze v2, spustí nejdřív `etapy_zastavby.py` (ta sama klíčovou verzí není). Výřez vpravo nahoře: řez věží (dřevěná nadstavba s ochozem, šindelová stanová střecha) a vstupní podlaží (+7 m) s ochozem, dřevěná schodiště podél vnitřní strany zdi (`FLIGHTS`: výšky a úhly ramen od dveří). Výšky podlaží jsou v `H_*`. |
| `etapa3.py` | Pracovní v3 (úkol 004, zatím ne klíčová verze), spustí nejdřív `etapy_vez.py`. Oproti v2: kuchyně prodloužená k severu, sklad k osamělé zdi u vnitřní brány, kamenné čelo Igorovy dílny, Rychta u západní hradby a půdorys patra knihovny (obrys, osy pilířů, zesílení) a jeho příčný řez A–A v samostatném rámečku pod výřezem knihovny. Patro končí severním štítem před zvýšenou věžičkou; pod řezem je podélný náčrt severního konce a pod ním pohled z nádvoří na dvorní fasádu s patrem. SZ křídlo: obrys patra +7 m od věžičky k SZ cípu hradby, vnitřní podpora u hradby, otevřené podloubí s pilíři a dveře v zadní zdi na ochoz (+7 m); vpravo od okének knihovny příčný řez B–B a pohled z nádvoří. Příkaz a měření jsou ve `work/004-etapa-3/result.md`. |
| `varianty_goticke.py` | Starší hrubé varianty A a B zástavby (barevné obrysy přes v1). |

## Kde se mění obsah

- Souřadnice zdí jsou přepsané z náčrtu přímo v `draw.py` (funkce `run(...)`). Když se v náčrtu posune zeď, musí se upravit i tam.
- Rozdělení na původní a mladší zdivo: `BODIES` v `draw.py`. Mladší zdivo (šrafované) je brána, vstupní zeď, stáje a opěrná zeď.
- Trasa cesty: `PATH` ve `walls.py` a `terrain.py` (výškový model, průchody v `draw.py`); kreslená vnitřní cesta je `ROAD` v `etapa0.py` a její kopie `ROAD_CTL` v `kopec.py` (musí se shodovat), vnější cesta za hlavní branou je v `jih.py`.
- Přírodní kopec: konstanty na začátku `kopec.py`. Prahy a pata schodů: `PADS`. Linie zemních profilů výřezů: `WEST_FACE`, `LIB_O`, `LIB_T`, `TOWER_RD` (kopie geometrie z etap).
- Jižní řeka, most, terasa: konstanty na začátku `jih.py`. Souřadnice platí pro uvedené parametry terénu (J0 musí být bodem trasované západní osy).
- Zahrada: `GARDEN`, `HG` (výška) a `K_GARDEN` (strmost hrany) v `terrain.py`.
- Etapy zástavby: `etapy_zastavby.py`. Knihovna se kreslí v souřadnicích `u` (podél západní hradby od severozápadního rohu) a `v` (do nádvoří), rozpětí polí je v `BAYS`. Kuchyně a dílna jsou v souřadnicích náčrtu. Měřítko je `UNIT_M = 0.12` (metrů na jednotku náčrtu), podle něj se kreslí měřítka v plánu.

## Známá omezení

- Skripty nečtou geometrii zdí z náčrtu automaticky. Souřadnice jsou zapsané ručně.
- Tvar terénu je návrh, ne měření. Výšky nemají jednotky; sjízdná cesta odpovídá asi 1 m na vrstevnici (odhad v ARCHITECTURE.md u studny). Sever je nahoře (`NORTH_DEG` v `etapa0.py`).
- Bez `south=1` má západní osa řeky v modelu nerovné dno (od −9,0 do −6,9, místní protispády do asi 2 kroků). Se `south=1` je dno srovnané, na západě a v prvních asi 12 m za J0 je ale vodorovné; spád tam model neurčuje.
- Bez `hill=1` zůstává na východním svahu terén pod úrovní referenční hladiny a jsou tam drobné skoky výšky.
- S `hill=1` zůstává u brány G1 krátký strmý úsek vnitřní cesty (asi 1 krok na 1 m), převzatý z H0.
- S `hill=1` jsou na vrstevnicích ostré zlomy na severovýchodě mezi bokem kopce a údolní obálkou, u rohu hradby u G1 a východně od hradní opěry mostu.
- S `hill=1` vrstevnice nově víc protínají popisek „prevét“ na západním srázu.
- Excalidraw nevykreslí vestavěnou výplň `hachure` u uzavřených čar. Šrafy jsou proto samostatné krátké čáry. Po ručním posunu zdi v Excalidraw se šrafy neposunou.

### Severní svah u paty (008, pouze `hill=1`)

`sever.py` přidává po stávajícím výpočtu terénu lokální odkop mělkého ramene u K05/K06. Profil vychází ze zaoblené obálky obou líců, na východě se doběh stáčí ven ze zdi do svahu a práh G1, K13, cesty a koryto se nemění. Ořez vrstevnic ani zdivo se nemění. Terén obsahuje dlaždici `svicov_hill.north_ground` pro D–D; se starým vstupem řez dál používá mřížku 007b.

Příkazy pro v1–v3 se nemění; v4 ze stejného terénu: `ETAPY=etapa4.py ~/.venvs/svicov/bin/python draw.py /tmp/svicov-teren.excalidraw ../svicov-plan-v4-etapa4.excalidraw`. Otisky a kontrola: [008](../../work/008-teren-sever/build/result.md).

### Etapa 4: moduly generátoru

`etapa4.py` skládá moduly podle `E4_MODULES` (výchozí `jadro,predhradi,jadro_patro,predhradi_patro,rezy_c,rezy_d,t1,pohledy`): `etapa4_rezy_c.py` (řez C–C kuchyní, K5), `etapa4_rezy_d.py` (řez D–D vjezdem a stájemi, K6), `etapa4_t1.py` (věž T1, K7), `etapa4_pohledy.py` (rozvinutý dvorní a západní pohled z předhradí, dokončení popisků a odtoku jen ve v4; K8–K9). Ochoz za kuchyní je v místě řezu C–C jen 0,56 m široký (úzké místo, průchod, ne bojové stanoviště; výjimka v `work/DECISIONS.md`). Rozmístění náhledů ve v4 dělá hák `POST_LAYOUT` v `etapa4_rozlozeni.py` (po škálování; draw.py ho volá jen když je definován, v1–v3 beze změny). Hák přidává rámy skupin s nadpisy v čáře, čísluje náhledy 0.1–4.7 a slučuje detaily g a j do c a k. 010b: titulky s písmeny pohledů, odkazy přes čísla náhledů, stopy řezů C–C, D–D a šipky pohledů F–M v půdorysu, rejstřík náhledů. Od 012 je půdorys je ve větším měřítku (viz úsečka), náhledy mají vlastní měřítka; terén kolem půdorysu je oříznutý, etapa 4 je vpravo pod etapou 3.
