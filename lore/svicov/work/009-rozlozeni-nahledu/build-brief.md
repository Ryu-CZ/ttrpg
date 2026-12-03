Builder: pi, openai-codex/gpt-6.2-sol, thinking medium — rozmístění vložených náhledů ve v4 (varianta A)

# 009 — build: rozmístění náhledů ve v4, varianta A (prstenec po směru hodin)

Přečti `navrh.md` v této složce: oddíl 3 (varianta A), 6 (nadpisy), 7 (tabulka, sloupec „cíl A“), 8 (pravidla pro buildera) a 9 (kontrolní seznam). Platí AGENTS.md a `maps/nastroje/README.md`. Prototyp je jen podklad: `prototyp-etapa4.diff` (nepoužívej jeho středový test, viz bod 8.1).

Rozhodnutí mastera: **varianta A**. Mapa se nehýbe. v1–v3 se nemění.

Úkol: implementuj `POST_LAYOUT` v `maps/nastroje/etapa4.py` (nový modul `etapa4_rozlozeni.py` přidej do `E4_MODULES` jako poslední, pokud je to čistší) a jeden řádek v `maps/nastroje/draw.py` za změnou měřítka a tlouštěk čar (před kontrolou indexů). Přiřazuj prvky k rámečkům podle skutečného obalu bodů. Nadpisy „Etapa 0–1 / 2 / 3 / 4“ přidej v `POST_LAYOUT` podle oddílu 6. Rámeček `e4c-ramec` jako v prototypu.

Postup: pracuj ve `work/009-rozlozeni-nahledu/build/`; výsledek `build/po.excalidraw`, náhledy `po-nahled.png` a `po-nahled-dark.png` (`RS=0.6`), výřezy RS≥1,2 každé skupiny a mapy, `build/result.md`. Regresní test v1–v3: `bash work/006-etapa-4/build/regrese-a.sh` musí skončit 0. Generuj: `cd maps/nastroje; ETAPY=etapa4.py ~/.venvs/svicov/bin/python -B draw.py ../../work/008-teren-sever/build/teren-s.excalidraw <výstup>`. Dvakrát po sobě stejný sha256. Do `maps/` nic nekopíruj (sloučí master), README ani nic jiného neměň, necommituj. Panel nezavírej; odpověz krátce a cestou k `result.md`.

Kritéria: všech 9 položek z oddílu 9 plus: počty prvků v rámečcích podle bodu 8.3 (vypiš tabulku skutečných počtů), celkem 7017 vstupních prvků + 1 rámeček + 4 nadpisy = 7022, žádné duplicitní id, plátno x −912…6412 a y −4272…6732 (±1). Rozměry plátna a mezery změř ze souřadnic a uveď v `result.md`.
