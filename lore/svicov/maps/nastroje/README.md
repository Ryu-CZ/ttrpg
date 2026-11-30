# Generátor plánu Svícova

Skripty převádějí ruční náčrt `../svicov-tom-plan.excalidraw` na čistopis `../svicov-tom-plan-teren.excalidraw`: vrstevnice, zdivo se dvěma líci, šrafy mladšího zdiva, skalní hranu a legendu. Výstup je pro stejný vstup vždy stejný.

## Klíčové verze

Klíčové verze 1–2 vznikly z jednoho generátoru. Každá verze spouští soubor své etapy a ten nejdřív soubor etapy předchozí. Věci, které patří do dřívější etapy, jsou proto i v dřívějších verzích (zpětné doplnění, uživatel 30. 11. 2026).

| Soubor | Stav | sha256 |
|---|---|---|
| `../svicov-plan-v1-jadro.excalidraw` + `-nahled.png` | v1, etapa 0: původní tvrz, předhradí se stájemi, brány, zahrada, terén se strmým západním srázem a dravým potokem, věž varianty B s vyvýšeným vstupem, studna z ruiny, kolmé průchody bran, cesta, měřítko, severka. `ETAPY=etapa0.py` | `5fa2cb8d…` |
| `../svicov-plan-v2-etapa1-2.excalidraw` + `-nahled.png` | v2: v1 + etapy 1–2 (kuchyně se síní, Igorova dílna, dřevěné schody podél západní hradby k dřevěnému ochozu kolem nádvorní strany věže, rumpál, prevét, gotická knihovna se schodišťovou věžičkou), výřez patra knihovny a pohled zvenčí, výřez věže (řez s dřevěnou nadstavbou a šindelovou stanovou střechou, vstupní podlaží s ochozem a dřevěnými schody). `ETAPY=etapy_vez.py` | `52a0b3e9…` |

Původní podoba v1 a v2 je v git tazích `svicov-plan-v1` a `svicov-plan-v2`. Bývalá samostatná v3 (v2 s výřezem věže) je v tagu `svicov-plan-v3`; uživatel ji 30. 11. 2026 sloučil do v2. Původní v1 vyrobí i dnešní `draw.py` bez `ETAPY` s výchozím terénem (sha256 `62e0f5e0…`).

Klíčové verze se nepřepisují. Výjimka (uživatel 30. 11. 2026): doladěná věc, která patří do dřívější etapy, se smí zpětně doplnit i do dřívějších verzí. Kontrolní sha256 v tabulce se pak aktualizuje. Další stav se uloží jako nový soubor `svicov-plan-v3-….excalidraw`.

## Spuštění

`draw.py` potřebuje knihovnu `shapely`. Virtuální prostředí stačí vytvořit jednou, mimo projekt:

```bash
python3 -m venv ~/.venvs/svicov && ~/.venvs/svicov/bin/pip install shapely
```

Terén (strmý západní sráz a dravý potok; trasu potoka uloží do výstupu jako `svicov_river`):

```bash
cd maps/nastroje
python3 terrain.py ../svicov-tom-plan.excalidraw /tmp/svicov-teren.excalidraw t=0.6 gdrop=1.0 west=3 river=1 lmin=-7 kfar=0.2 kbank=0.4
```

Klíčové verze (soubor etap se spustí uvnitř `draw.py`):

```bash
ETAPY=etapa0.py ~/.venvs/svicov/bin/python draw.py /tmp/svicov-teren.excalidraw ../svicov-plan-v1-jadro.excalidraw
ETAPY=etapy_vez.py ~/.venvs/svicov/bin/python draw.py /tmp/svicov-teren.excalidraw ../svicov-plan-v2-etapa1-2.excalidraw
```

`../svicov-tom-plan-teren.excalidraw` je kopie v1, `../navrhy/svicov-zastavba-etapa1-2.excalidraw` kopie v2. Kontrola cesty: se `SVICOV_DEBUG=1` vypíše v2, zda cesta nekříží zdivo, a její vzdálenost od studny.

Náhled bez Excalidraw (zapíše SVG vedle zadaného PNG):

```bash
RS=0.6 python3 render.py ../svicov-plan-v1-jadro.excalidraw /tmp/nahled.png
rsvg-convert /tmp/nahled.svg -o /tmp/nahled.png
```

`terrain.py` vypíše výšky podél cesty a řádek `downhill steps on path`. Prázdný seznam znamená, že cesta nikde neklesá.

## Co který skript dělá

| Skript | Úloha |
|---|---|
| `terrain.py` | Výškový model a vrstevnice. Vrchol na konci cesty u věže, hřbet pod cestou, rovné předhradí s opěrnou zdí, zahrada na skalním výstupku. Výšky jsou bez jednotek, 1 = 1 vrstevnice. Volitelně `west=` (strmější západní svah, na plánech 3) a `river=1` (dravý potok v rokli: trasa se hledá podél paty západního svahu, `rlev` hladina, `kbank` strmost břehů, `kfar` protější svah, `rmea` zákruty). Bez nich je výstup bajtově stejný jako dřív. |
| `walls.py` | Knihovna geometrie zdí (osa, tloušťka, napojení v rozích). `draw.py` z ní načítá funkce. Samostatné spuštění vyrobí starší styl s plnými zdmi. |
| `draw.py` | Čistopis: tělesa zdiva, průchody bran podle cesty, šrafy, skalní hrana, ořez vrstevnic pod zdmi, legenda, zvětšení 4× (`SCALE=4`). Háčky pro soubory etap: `ETAPY`, `DROP_EXTRA`, `CONTOUR_KEYS`, `FINISH_PLAN`, `VRCHOL`, `PLAN_TITLE`. |
| `render.py` | Hrubý náhled do SVG. |
| `etapa0.py` | Etapa 0 (v1). Věž varianty B (průměr 14,5 m, zdi 3 m, stejný střed) s prodloužením hradeb, vyvýšený vstup z ochozu (tečkovaně). Studna z ruiny (`WELL_C`). Kolmé průchody bran: vnitřní 2 m (`_gate`), hlavní 2,5 m (nový `GATEB`); `draw.py` je řeže šikmo podle cesty. Zaoblená cesta od hlavní brány k vrcholu (`ROAD`, Chaikinovo zaoblení; čáry cesty z náčrtu vynechá přes `DROP_EXTRA`). Dravý potok (`RIVER`, vyjme z terénu `svicov_river`). Severka vlevo nahoře (`NORTH_DEG`: otočení po směru hodin, `NA_C`: poloha). Pomocné funkce (`L`, `rect`, `circle`, `UNIT_M`) pro další etapy. `FINISH_PLAN()` nakonec umístí čárové řádky legendy a měřítko pod řádky `EXTRA_LEGEND`. |
| `etapy_zastavby.py` | Etapy 1–2 (v2), spustí nejdřív `etapa0.py`. Etapa 1: kuchyně a Igorův přístřešek, dřevěné schody podél západní hradby a dřevěný ochoz kolem nádvorní strany věže (`GALLERY`, +7 m), rumpál studny, prevét na západní hradbě (`PREVET`). Etapa 2: gotická knihovna u západní hradby se schodišťovou věžičkou (dřevěná nadstavba). Hlavní plán ukazuje přízemí. Výřez vpravo dole ukazuje patro knihovny (natočené o 28° tak, aby knihovna stála svisle, strany jsou jako v plánu) a pohled zvenčí na hradbu s knihovnou. Výšky v pohledu jsou odhad (`H_*`). |
| `etapy_vez.py` | Klíčová verze v2, spustí nejdřív `etapy_zastavby.py` (ta sama klíčovou verzí není). Výřez vpravo nahoře: řez věží (dřevěná nadstavba s ochozem, šindelová stanová střecha) a vstupní podlaží (+7 m) s ochozem, dřevěná schodiště podél vnitřní strany zdi (`FLIGHTS`: výšky a úhly ramen od dveří). Výšky podlaží jsou v `H_*`. |
| `varianty_goticke.py` | Starší hrubé varianty A a B zástavby (barevné obrysy přes v1). |

## Kde se mění obsah

- Souřadnice zdí jsou přepsané z náčrtu přímo v `draw.py` (funkce `run(...)`). Když se v náčrtu posune zeď, musí se upravit i tam.
- Rozdělení na původní a mladší zdivo: `BODIES` v `draw.py`. Mladší zdivo (šrafované) je brána, vstupní zeď, stáje a opěrná zeď.
- Trasa cesty: `PATH` ve `walls.py` a `terrain.py` (výškový model, průchody v `draw.py`); kreslená cesta je `ROAD` v `etapa0.py`.
- Zahrada: `GARDEN`, `HG` (výška) a `K_GARDEN` (strmost hrany) v `terrain.py`.
- Etapy zástavby: `etapy_zastavby.py`. Knihovna se kreslí v souřadnicích `u` (podél západní hradby od severozápadního rohu) a `v` (do nádvoří), rozpětí polí je v `BAYS`. Kuchyně a dílna jsou v souřadnicích náčrtu. Měřítko je `UNIT_M = 0.12` (metrů na jednotku náčrtu), podle něj se kreslí měřítka v plánu.

## Známá omezení

- Skripty nečtou geometrii zdí z náčrtu automaticky. Souřadnice jsou zapsané ručně.
- Tvar terénu je návrh, ne měření. Výšky nemají jednotky; sjízdná cesta odpovídá asi 1 m na vrstevnici (odhad v ARCHITECTURE.md u studny). Sever je nahoře (`NORTH_DEG` v `etapa0.py`).
- Excalidraw nevykreslí vestavěnou výplň `hachure` u uzavřených čar. Šrafy jsou proto samostatné krátké čáry. Po ručním posunu zdi v Excalidraw se šrafy neposunou.
