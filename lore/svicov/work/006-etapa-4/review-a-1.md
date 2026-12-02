# Review a-1 (reviewer, kolo 1)

Ověřeno nezávisle: sha256 devíti souborů v1–v3 (+PNG) v `maps/` = `build/otisky-a.txt` (OK); v4 `.excalidraw` sha256 `837265cb…` = `result-a.md`; git čistý, `etapa4.py` + v4 výstupy + `build/` + LORE.md (Rychta, dřívější commit) — jiné cesty se nezměnily; diff prvků v3 → v4 z JSON (5161 → 5266, nic neodebráno, 105 přidáno, 51 změněno): změny jsou legenda (posun položek kvůli dvěma novým), titul v4, přejmenování Přijímna → Rychta (`e3-prijimna-t`, `x-titul`, `y-titul`, `leg-etapa3-t`, `leg-patro-t`; v popiscích v4 žádná „Přijímna“, žádný žargon návrh/varianta/krok); K1a: šířka vjezdu u x = 150 přepočtena přímo z JSON (`zdivo-lic-2-0` −292,03 a `zdivo-lic-1-0` −230,52 j.) = 61,51 j. = **7,381 m**, souhlasí; vizuálně legenda (nové položky „zdivo etapy 4“, „hrázdění“ nepřekrývají nic) a výřez vjezd/sklad.

Neověřeno vlastním měřením (beru z `result-a.md`/logů): dvojí generování v4, plocha skladu 37,451 m², vzdálenosti cesty od pilířů 1,32/0,69 m, překryv 0 m² v G1/G2, výšky koruny (006-A15).

## Nálezy

1. [minor] Ve v4 se proti v3 změnily tři vrstevnice (`vrst-10-29-6/7/8`: méně bodů, `-7` posunuta) a přibyly dvě (`vrst-10-29-8`, `vrst-11-30-9`) — vypadá to na ořez větší legendou, ne na změnu terénu; brief žádá „nic jinde než podle K0–K1c“. Builder to v `result-a.md` neuvádí; stojí za jednu větu.
2. [minor] Vrstevnice prochází těsně středním pilířem vjezdu (u x ≈ 150) a pilíř ji kreslí přes sebe — v půdorysu běžné, jen vizuální.
3. [minor] Severní podpora u K05 má na východním konci malý schod/zub u zdi G2 (`e4-vjezd-severni-podpora`); odpovídá „končí u G2“, ale vypadá jako artefakt — zvážit vyhlazení při b.

## Splněno
Kritéria 1, 3, 4 (šířka vjezdu v rozpětí), 7 a 8 podle ověření/logů; 2, 5, 6 podle logů builderu. Blokující nález žádný.
