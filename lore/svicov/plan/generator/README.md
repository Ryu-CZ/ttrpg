# Generátor plánu Svícova

Skripty převádějí ruční náčrt `../nacrt.excalidraw` na čistopis `../nacrt-teren.excalidraw`: vrstevnice, zdivo se dvěma líci, šrafy mladšího zdiva, skalní hranu a legendu. Výstup je pro stejný vstup vždy stejný.

## Výstup

[`../svicov-plan.excalidraw`](../svicov-plan.excalidraw) a náhled `../svicov-plan.png`. Starší verze, otisky a pracovní složky `work/NNN-*` jsou v git tagu `pred-uklidem`.

## Spuštění

`draw.py` potřebuje `shapely` (`python3 -m venv ~/.venvs/svicov && ~/.venvs/svicov/bin/pip install shapely numpy`). Z této složky:

```bash
python3 terrain.py ../nacrt.excalidraw /tmp/svicov-teren.excalidraw t=0.6 gdrop=1.0 west=3 river=1 lmin=-7 kfar=0.2 kbank=0.4 south=1 hill=1
ETAPY=etapa4.py ~/.venvs/svicov/bin/python draw.py /tmp/svicov-teren.excalidraw ../svicov-plan.excalidraw
python3 render.py ../svicov-plan.excalidraw /tmp/nahled.png   # SVG; PNG přes rsvg-convert, volba --dark
```

Terén, řeku, cestu a most v hlavním půdorysu určuje 3D model: `model/sestav.sh` je zapíše do `data/teren-model.json` a `etapa0.py` je odtud kreslí. Po změně terénu: sestavit model, vyrobit plán, sestavit model znovu (kontrola shody). Řezy a pohledy v rámečcích zatím používají starší terén z `terrain.py`.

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
| `etapa3.py` | Pracovní v3 (úkol 004, zatím ne klíčová verze), spustí nejdřív `etapy_vez.py`. Oproti v2: kuchyně prodloužená k severu, sklad k osamělé zdi u vnitřní brány, kamenné čelo Igorovy dílny, Rychta u západní hradby a půdorys patra knihovny (obrys, osy pilířů, zesílení) a jeho příčný řez A–A v samostatném rámečku pod výřezem knihovny. Patro končí severním štítem před zvýšenou věžičkou; pod řezem je podélný náčrt severního konce a pod ním pohled z nádvoří na dvorní fasádu s patrem. SZ křídlo: obrys patra +7 m od věžičky k SZ cípu hradby, vnitřní podpora u hradby, otevřené podloubí s pilíři a dveře v zadní zdi na ochoz (+7 m); vpravo od okének knihovny příčný řez B–B a pohled z nádvoří. |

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
- Tvar terénu je návrh, ne měření. Výšky nemají jednotky; sjízdná cesta odpovídá asi 1 m na vrstevnici (odhad v kanon/architektura.md u studny). Sever je nahoře (`NORTH_DEG` v `etapa0.py`).
- Bez `south=1` má západní osa řeky v modelu nerovné dno (od −9,0 do −6,9, místní protispády do asi 2 kroků). Se `south=1` je dno srovnané, na západě a v prvních asi 12 m za J0 je ale vodorovné; spád tam model neurčuje.
- Bez `hill=1` zůstává na východním svahu terén pod úrovní referenční hladiny a jsou tam drobné skoky výšky.
- S `hill=1` zůstává u brány G1 krátký strmý úsek vnitřní cesty (asi 1 krok na 1 m), převzatý z H0.
- S `hill=1` jsou na vrstevnicích ostré zlomy na severovýchodě mezi bokem kopce a údolní obálkou, u rohu hradby u G1 a východně od hradní opěry mostu.
- S `hill=1` vrstevnice nově víc protínají popisek „prevét“ na západním srázu.
- Excalidraw nevykreslí vestavěnou výplň `hachure` u uzavřených čar. Šrafy jsou proto samostatné krátké čáry. Po ručním posunu zdi v Excalidraw se šrafy neposunou.

