# 002 Tmavý režim PNG náhledů (fronta, po 001)

Požadavek uživatele (30. 11. 2026): podívat se, jak vypadá tmavý režim v Excalidraw, a použít ho na naše PNG náhledy.

## Krok 1: researcher

Zjisti ze zdrojového kódu Excalidraw (github.com/excalidraw/excalidraw, aktuální master), jak tmavý režim mění barvy na plátně a při exportu PNG/SVG s volbou dark mode. Dřív to byl CSS filtr `invert(93%) hue-rotate(180deg)`; ověř, jestli to platí i teď, nebo se barvy převádějí jinak (po prvcích, jiná barva pozadí). Uveď soubor a řádek. Výstup: `work/002-dark-nahledy/research.md`.

## Krok 2: builder

1. Náhledy dělá `maps/nastroje/render.py` (SVG) a `rsvg-convert` (PNG). Přidej volbu tmavého režimu, která dá stejné barvy jako Excalidraw v tmavém režimu (podle research.md), včetně barvy pozadí.
2. Přegeneruj tmavě náhledy klíčových verzí: `maps/svicov-plan-v1-jadro-nahled.png`, `maps/svicov-plan-v2-etapa1-2-nahled.png`, kopii v `maps/navrhy/`. Soubory `.excalidraw` se nemění (hashe zůstávají).
3. Doplň do `maps/nastroje/README.md` příkaz pro tmavý náhled.

## Kritéria

1. Barvy čar, vrstevnic, řeky a cesty odpovídají tmavému režimu Excalidraw (ověřit na vzorku: ink, vrstevnice #9c6644, voda #1971c2, cesta #2f9e44).
2. Šrafy a text jsou na tmavém pozadí čitelné.
3. Světlý náhled jde vyrobit dál beze změny (výchozí chování).

Pozor: úkol 001 mezitím mění terén a náhledy; tento úkol se spouští až po jeho dokončení.
