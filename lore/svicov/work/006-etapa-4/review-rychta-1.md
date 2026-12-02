# Review Rychta, kolo 1 – no findings

Změřeno z JSON a výřezů, výsledek buildera čten až po měření.

- v3 vs `7717a04`: 5161 = 5161 prvků, id i pořadí shodné. Změněno přesně 5 popisků (`leg-etapa3-t`, `e3-prijimna-t`, `x-titul`, `y-titul`, `leg-patro-t`), jen `text`/`originalText`; `width` jen u `leg-etapa3-t` (1278,2→1247,4), `x-titul` (382,8→356,4), `y-titul` (462,0→435,6). Geometrie beze změny.
- „Přijímn“ ve v3 i v4 JSON: 0. Skloňování „v Rychtě“ správně (`leg-patro-t`). Ve zdroji zůstal jen anglický komentář `etapa3.py:7` („formerly working name“), povoleno.
- v1, v2 (.excalidraw i oba PNG): `git diff 7717a04 HEAD` prázdný; hash v1/v2 shodný s README.
- sha256 v3 (JSON, světlý, tmavý PNG) a v4 (JSON, oba PNG) sedí s `result-rychta.md`; v3 hashe sedí i s README. v4 vůči `7717a04` nezměněn (už měl Rychta přes e4_rychta); odstranění `e4_rychta` z `etapa4.py` dává stejný výstup.
- v4 obsahuje všech 5161 prvků v3; 47 liší polohou/textem = legenda a měřítko posunuté řádky etapy 4 (očekávané).
- Výřezy světlého PNG (legenda etapy 3, `leg-patro-t`, `e3-popisek`, `x-titul`, `y-titul`): čitelné, žádné překryvy; užší titulky se vejdou do rámečků.
- Poznámka (minor, bez akce): README nemá hash v4; není součástí zadání.
