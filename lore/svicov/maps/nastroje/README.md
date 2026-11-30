# Generátor plánu Svícova

Skripty převádějí ruční náčrt `../svicov-tom-plan.excalidraw` na čistopis `../svicov-tom-plan-teren.excalidraw`: vrstevnice, zdivo se dvěma líci, šrafy mladšího zdiva, skalní hranu a legendu. Výstup je pro stejný vstup vždy stejný.

## Klíčové verze

| Soubor | Stav | Datum |
|---|---|---|
| `../svicov-plan-v1-jadro.excalidraw` | v1: jádro hradu, předhradí se stájemi, brány, zahrada, terén | 29. 11. 2026 |
| `../svicov-plan-v1-jadro-nahled.png` | náhled v1 z `render.py` (přibližný, tečkovaná cesta je plná čára) | 29. 11. 2026 |
| `../svicov-plan-v2-etapa1-2.excalidraw` | v2: v1 + zástavba etap 1–2 (kuchyně se síní, Igorova dílna, gotická knihovna se schodišťovou věžičkou), měřítko 0,12 m na jednotku, výřez patra knihovny a pohled zvenčí. Vzniklo `ETAPY=etapy_zastavby.py`, sha256 `4d8c46b0…6340` | 30. 11. 2026 |
| `../svicov-plan-v2-etapa1-2-nahled.png` | náhled v2 z `render.py` | 30. 11. 2026 |

Klíčové verze se nepřepisují. Další stav se uloží jako nový soubor `svicov-plan-v3-….excalidraw`.

## Spuštění

`draw.py` potřebuje knihovnu `shapely`. Virtuální prostředí stačí vytvořit jednou, mimo projekt:

```bash
python3 -m venv ~/.venvs/svicov && ~/.venvs/svicov/bin/pip install shapely
```

Generování (přepíše `../svicov-tom-plan-teren.excalidraw`, klíčové verze nemění):

```bash
cd maps/nastroje
python3 terrain.py ../svicov-tom-plan.excalidraw /tmp/svicov-teren.excalidraw t=0.6 gdrop=1.0
~/.venvs/svicov/bin/python draw.py /tmp/svicov-teren.excalidraw ../svicov-tom-plan-teren.excalidraw
```

Návrh stavebních etap jádra (soubor etap se spustí uvnitř `draw.py`, klíčové verze nemění):

```bash
ETAPY=etapy_zastavby.py ~/.venvs/svicov/bin/python draw.py /tmp/svicov-teren.excalidraw ../navrhy/svicov-zastavba-etapa1-2.excalidraw
```

Bez proměnné `ETAPY` dává `draw.py` bajtově stejný výsledek jako klíčová verze v1.

Náhled bez Excalidraw (zapíše SVG vedle zadaného PNG):

```bash
RS=0.6 python3 render.py ../svicov-tom-plan-teren.excalidraw /tmp/nahled.png
rsvg-convert /tmp/nahled.svg -o /tmp/nahled.png
```

`terrain.py` vypíše výšky podél cesty a řádek `downhill steps on path`. Prázdný seznam znamená, že cesta nikde neklesá.

## Co který skript dělá

| Skript | Úloha |
|---|---|
| `terrain.py` | Výškový model a vrstevnice. Vrchol na konci cesty u věže, hřbet pod cestou, rovné předhradí s opěrnou zdí, zahrada na skalním výstupku. Výšky jsou bez jednotek, 1 = 1 vrstevnice. |
| `walls.py` | Knihovna geometrie zdí (osa, tloušťka, napojení v rozích). `draw.py` z ní načítá funkce. Samostatné spuštění vyrobí starší styl s plnými zdmi. |
| `draw.py` | Čistopis: tělesa zdiva, průchody bran podle cesty, šrafy, skalní hrana, ořez vrstevnic pod zdmi, legenda, zvětšení 4× (`SCALE=4`). |
| `render.py` | Hrubý náhled do SVG. |
| `etapy_zastavby.py` | Návrh zástavby jádra po etapách: etapa 1 kuchyně a Igorův přístřešek, etapa 2 gotická knihovna u západní hradby. Hlavní plán ukazuje přízemí. Výřez vpravo dole ukazuje patro knihovny (natočené o 28° tak, aby knihovna stála svisle, strany jsou jako v plánu) a pohled zvenčí na hradbu s knihovnou. Výšky v pohledu jsou odhad (`H_*` v souboru). Spouští se přes `ETAPY` v `draw.py`. |
| `varianty_goticke.py` | Starší hrubé varianty A a B zástavby (barevné obrysy přes v1). |

## Kde se mění obsah

- Souřadnice zdí jsou přepsané z náčrtu přímo v `draw.py` (funkce `run(...)`). Když se v náčrtu posune zeď, musí se upravit i tam.
- Rozdělení na původní a mladší zdivo: `BODIES` v `draw.py`. Mladší zdivo (šrafované) je brána, vstupní zeď, stáje a opěrná zeď.
- Trasa cesty: `PATH` ve `walls.py` a `terrain.py`.
- Zahrada: `GARDEN`, `HG` (výška) a `K_GARDEN` (strmost hrany) v `terrain.py`.
- Etapy zástavby: `etapy_zastavby.py`. Knihovna se kreslí v souřadnicích `u` (podél západní hradby od severozápadního rohu) a `v` (do nádvoří), rozpětí polí je v `BAYS`. Kuchyně a dílna jsou v souřadnicích náčrtu. Měřítko je `UNIT_M = 0.12` (metrů na jednotku náčrtu), podle něj se kreslí měřítka v plánu.

## Známá omezení

- Skripty nečtou geometrii zdí z náčrtu automaticky. Souřadnice jsou zapsané ručně.
- Tvar terénu je návrh, ne měření. Bez měřítka a bez orientace ke světovým stranám.
- Excalidraw nevykreslí vestavěnou výplň `hachure` u uzavřených čar. Šrafy jsou proto samostatné krátké čáry. Po ručním posunu zdi v Excalidraw se šrafy neposunou.
