## TEĎ (master, 1. 12. 2026)

- Úkol 003 skončil; měř proti aktuálním hashům (v1 1f89ce5b750e1b1b, v2 c90013b5ccaed848). `.excalidraw` ani světlé náhledy se nemění.
- Světlý náhled zůstává výchozí. Tmavý režim jen s volbou `--dark`.
- Tmavé náhledy ukládej do samostatných souborů `*-nahled-dark.png` (v1, v2 a kopie v `maps/navrhy/` také s `-dark`). Světlé PNG nepřepisuj.
- Ověř bajtovou shodu světlého výstupu před a po změně `render.py`. Výsledek do `result.md`. Necommituj. Max ~30 minut; při nejasnosti `returned.md` a konec.

---

Builder: claude sonnet, effort medium — přesný převod barev v rendereru a ověření světlého výstupu

# 002 Tmavé PNG náhledy — krok 2

Začni po dokončení úkolu 001. Použij tehdejší verze existujících mapových podkladů. Před úpravou ulož kontrolní součty souborů `.excalidraw` a vytvoř dočasný světlý SVG a PNG pro obě klíčové mapy podle příkazů v `maps/nastroje/README.md`.

## Renderer a výstupy

- Přidej do `maps/nastroje/render.py` volitelný přepínač `--dark`. Zachovej dosavadní vstupní a výstupní argumenty, volitelný seznam ID a měřítko `RS`. Výchozí režim je světlý.
- V tmavém režimu převeď jednotlivé barvy jednou při zápisu SVG. Použij přesné koeficienty a pořadí z `research.md` a odkazovaného `packages/common/src/colors.ts`. Po inverzi 93 % ořízni RGB kanály a zaokrouhli jako `Math.round`. Potom použij CSS matici otočení odstínu o 180° a opět ořízni a zaokrouhli. Převod platí pro obrysy, výplně, texty a čáry šrafovacích vzorů. Zachovej alfu, nastavení opacity, průhlednost, `none` a odkazy `url(#…)`. PNG vytvoř ze SVG příkazem `rsvg-convert`.
- V tmavém režimu čti pozadí z `appState.viewBackgroundColor` s výchozí hodnotou `#ffffff` a použij stejný převod. Průhledné pozadí vykresli bez neprůhledného obdélníku.
- Použij `RS=0.6` a přegeneruj `maps/svicov-plan-v1-jadro-nahled.png` a `maps/svicov-plan-v2-etapa1-2-nahled.png` z odpovídajících souborů `.excalidraw`. PNG verze v2 zkopíruj do `maps/navrhy/svicov-zastavba-etapa1-2-nahled.png`. Do `maps/nastroje/README.md` doplň postup pro tmavý náhled včetně `rsvg-convert` a kopie do `navrhy/`.

## Přejímací kritéria

1. Ve tmavém SVG ověř přesné dvojice `#ffffff` → `#121212` (pozadí), `#1e1e1e` → `#d3d3d3` (inkoust), `#9c6644` → `#b48668` (vrstevnice), `#1971c2` → `#56a2e8` (voda) a `#2f9e44` → `#39994b` (cesta). Na malém dočasném vstupu ověř i neprůhledné nebílé a průhledné pozadí, barevné šrafování a zachování alfy.
2. Otevři oba tmavé PNG a ověř čitelnost textu a šraf, včetně výřezů v2. Porovnej rozměry s kontrolními světlými PNG a pomocí `cmp` ověř shodu kopie v `navrhy/` s PNG verze v2.
3. Znovu vytvoř světlé SVG a PNG obou map bez přepínače a porovnej je bajtově s výstupy před úpravou. Ověř, že kontrolní součty `.excalidraw` jsou stejné jako před úpravou.
4. Do `work/002-dark-nahledy/result.md` zapiš cesty k výstupům, použité příkazy, naměřené barvy a rozměry, výsledky porovnání a případná omezení ověření.
