# Review d-2 (reviewer, kolo 2)

Ověřeno: sha256 všech 9 souborů v `maps/` spočítány a každý je v README (v1/v2/v3 + světlé i tmavé PNG; 4 kopie shodné s v1/v2); `porovnej.py --vyrezy-c` proti záloze `9001791`: v1 2, v2 2, v3 3 změněné prvky (`popis-zahrada` x/font, `e1-prevet-t` x jen ve v3, poznámka o terénu); `git diff 9001791 HEAD` generátorů: `draw.py` jen volitelná `GARDEN_LABEL` (výchozí = stará hodnota 160; −122; 5,5, staré režimy beze změny), `etapa0.py` nastavuje 168; −122; 4,9 a krátkou poznámku, `etapa3.py` posun prevétu jen s `HILL`; poznámka nově bez „pracovní vysvětlení/ne kánon“ a bez souřadnic (3 řádky, odkaz na 007); vlastní render v3 (výřezy „zahrada“ a „prevét“). Původní v1 bez `ETAPY` a G1/SZ/věž/A–A jsem znovu nerenderoval (generátory touto změnou jinak nedotčeny; beru z `opakovani`/`result-d.md`).

## Nálezy

1. [minor] „zahrada“ ve v1–v3 už nic neprotíná, ale konec písmene „a“ se těsně (≈ na čáru) dotýká zubaté linie paty; písmo zmenšeno 22 → 19,6 (≈ 11 %), čitelné. Přijatelné; kdyby se doladilo, stačí x o −1 až −2 j.
2. [minor] V3 „prevét (etapa 1)“: text čitelný, značka A beze změny; konec „(etapa 1)“ se dotýká tučné vrstevnice. U map běžné, přijatelné; případně x o −1 j.
3. [minor] Zmenšené písmo „zahrada“ není shodné s ostatními popisky (19,6 vs 22) — jen kosmetika, zdůvodněno místem mezi patou a srázem.

## Splněno
Nálezy 1–4 z review-d-1 opraveny: popisek neprotíná líc, poznámka zkrácená, hashe v README sedí se spočtenými, změny jen popisky + poznámka (2/2/3 prvky), mimo-rozsah pouze tyto zamýšlené popisky; generátory beze změny chování starých režimů. Žádný blokující nález.
