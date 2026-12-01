# H1a · zrušení malé Přijímny

Hotovo 1. 12. 2026, builder-a. Worktree commit `b7efb66` (nad `0739875`), patch `patches/H1a.patch` (sha256 `d66ad75b…c644`); `git apply --check` v hlavním repu na `70e91b3` prošel.

## Změna (jen `etapa3.py`)

- Oddíl 3: odstraněno těleso `etapa3-prijimna`, jeho stopa ve `FOOTPRINT`, okno, dveře, odtok, popisek a proměnné `H_S0`…`H_OUTLET` včetně `_gq`.
- Konec souboru: z výpisu ubrána hodnota „prijimna vnitrek m2“ (závisela na `H_IN`).
- Ponecháno: řádek legendy se slovem „Přijímna“ (řeší H1h; stejně ho přepisují oddíly 4a a 5a). Úvodní docstring o oddílu 3 zatím popisuje starý domek, upravit s H1b–H1h.

## Měření (rychlý běh s terénem HR-0, před → po)

- Prvky: 3307 → 3251. Ubylo 56, všechny patří malé Přijímně (50 zdivo, okno, 2 dveře, 2 odtok, popisek). Nepřibyl žádný.
- Změnil se jen `vrst-12-42-2`: vrstevnice se vrátila pod bývalou stopu domku.
- Ostatní výpis: kuchyně 72,6 m², sklad 43,5 m², dílna 77,6 m².

Výřezy: `kontrola/r3-H1a/pred.png`, `po.png` (z SVG, v Excalidraw nekontrolováno).
