# Vizuální kontrola v Excalidraw (builder, 30. 11. 2026, po opravě 2)

## Nástroj

Webová aplikace excalidraw.com v headless Chromiu 151 (Chrome for Testing 151.0.7922.34 z Playwrightu), okno 1800 × 1800, písmo Excalifont. Skript `../overeni/excalidraw.mjs` vloží prvky plánu do místního úložiště jednorázového profilu a snímkuje zadané výřezy. Povoleny byly jen požadavky GET na excalidraw.com; analytika, Sentry a další hosty byly zablokované, plán z počítače neodešel. Není to ruční práce v uživatelově prohlížeči.

Záznam `v1-excalidraw.json` a `v2-excalidraw.json` obsahuje sha256 kontrolovaného souboru. Po načtení a uložení v Excalidraw: v1 445/445 a v2 931/931 prvků (po opravě 2 se mění jen dva popisky bran), žádný chybějící, žádný změněný index ani geometrie.

## Prohlédnuté oblasti

| Snímek (`v1-`, `v2-`) | Co je vidět |
|---|---|
| `cely` | Celý list: řeka od severozápadu kolem jihu na jihovýchod, most na přímé cestě, šipka a „Voskovice“, legenda pod mapou; ve v2 oba výřezy vedle mapy bez překryvu. |
| `j0` | Západní osa navazuje na jižní bez mezery; vlásenky vrstevnice −7 přes osu zmizely, místy se vrstevnice u dna dotýká modré čáry. |
| `zapadni-koryto`, `zapadni-cele` | Vrstevnice běží podél osy po obou stranách, žádné vlásenky ani uzavřené kapsy u řeky. |
| `jizni-oblouk` | Plynulý oblouk, na protější straně souběžný břeh. |
| `most`, `most-hradni-opera`, `most-vesnicka-opera` | Dvě hrany s rozevřenými konci, voda a vrstevnice pod mostovkou přerušené, tečkovaná cesta středem. Vrstevnice 0 (výška mostovky) prochází oběma konci mostu a vypadá jako příčná hrana opěry. |
| `voskovice` | Zelená šipka s otevřeným hrotem na konci cesty za mostem, nápis vlevo. |
| `odtok` | Modrá šipka s plným hrotem na hradní straně vedle jihovýchodního úseku. |
| `legenda` | Všechny řádky celé, bez překryvu; 10m měřítko pod nimi. |
| `popisek-reky` | „dravá řeka“ na jednom řádku, vrstevnice pod ním přerušené. Výřez snímku končí uvnitř posledního písmene; celý nápis je na `cely`. |
| `brana-cesta` | Brána a napojení vnější cesty beze zlomu; průchod volný. |
| `v2-nadvori` | Víceřádkové popisky jsou celé; dva posunuté popisky nekříží cestu ani kuchyni. |
| `v2-vyrez-knihovny`, `v2-vyrez-veze` | Výřezy celé, vlastní 5m měřítka, popisky celé. |
| `popisek-brana`, `popisek-vnitrni-brana` | Oba popisky jsou celé na volném místě vedle brány; neprochází jimi vrstevnice ani jiná čára. „vnitřní brána“ je na jednom řádku. |
| `v2-popisek-nadezdeni` | „gotické nadezdění“ je celé, mezi římsou a první řadou šindelů, nad šedým pásem. |
| `v2-popisek-horni-patro` | „horní patro, střílny“ je celé, vpravo od čárkovaných schodů. |

## PNG náhledy proti Excalidraw

Obsah a rozložení souhlasí. Rozdíly dané `render.py`: jiné písmo, tečkovaná cesta vypadá jako plná čára, tloušťky čar a šrafy jsou jen přibližné. Při celkovém pohledu (asi 35 %) jsou nejmenší popisky v Excalidraw špatně čitelné, po přiblížení jsou v pořádku.

## Zjištěno a opraveno během kontroly

Víceřádkové popisky ukazovaly v Excalidraw jen první řádek (chyba i v dosavadních v1/v2, ověřeno na baseline). V režimu `south=1` opraveno; staré režimy zůstaly bajtově stejné.
