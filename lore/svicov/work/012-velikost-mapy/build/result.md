# 012 — Půdorys 2×, rozložení L1

[Půdorys v4](po.excalidraw) · náhledy RS 0,6 [světlý](po-nahled.png) / [tmavý](po-nahled-dark.png) · [výřezy RS 1,2](vyrezy/) · [nativní náhled Excalidraw](vyrezy/native-list.png).

Varianta **B/L1**: půdorys a značky 2×, tloušťky čar původní. Legenda a rejstřík 1× pod mapou. Etapa 4 je ve třech řadách pod etapou 3; obsah náhledů a jejich vnitřní rozložení se nezměnily. Implementace je jen v `maps/nastroje/etapa4_rozlozeni.py`.

| Rám | Levý horní roh | Pravý spodní roh |
|---|---:|---:|
| Etapa 0–1 | −992, −4488 | 232, −2040 |
| Etapa 2 | 360, −4488 | 2028, −3248 |
| Etapa 3 | 3696, −4488 | 8604, 2016 |
| Etapa 4 | 3696, 2144 | 8464, 6392 |
| Půdorys | −992, −1912 | 3568, 6096 |

List **9596 × 10 920 j.**, při zobrazení celého listu na 1920 × 1080 **0,098901 px/j.** Obal hradu: **(−18,56; −986,16) – (3257,68; 2399,60)**. Ořez terénu zachoval hrad, most, cestu, severku, popisky a obě šipky. Měřítko má 666,64 j. na 10 m.

**Nesplněný detail § 4.3:** čísla 0 / 5 / 10 m jsou vodorovně vystředěná na dílcích, ale zůstala pod nimi jako ve výchozí legendě. Při zachování předepsané polohy měřítka by se čísla nad dílky střetla s řádkem „líc hradby nad příkosem“. Nula přesahuje levý okraj kresby legendy o 5,5 j. do vnitřního odsazení rámu.

## Ořez a změněná ID

- **25 oříznutých čar:** `e-reka-1`, `vrst--1-13-2`, `vrst--1-14-0`, `vrst--1-14-2`, `vrst--2-11-2`, `vrst--2-12-0`, `vrst--2-12-2`, `vrst--3-10-0`, `vrst--3-10-2`, `vrst--3-9-2`, `vrst--4-6-2`, `vrst--4-8-0`, `vrst--4-8-2`, `vrst--5-4-2`, `vrst--5-5-2`, `vrst--6-2-2`, `vrst--6-3-2`, `vrst--7-0-2`, `vrst--7-1-2`, `vrst-0-15-2`, `vrst-0-16-0`, `vrst-0-16-2`, `vrst-1-17-0`, `vrst-1-17-2`, `vrst-2-19-0`.
- **2 smazané:** `vrst--4-7-0`, `vrst-2-20-0`.
- **5 přidaných úseků:** `vrst--1-14-0-o2`, `vrst--2-12-0-o2`, `vrst--3-10-0-o2`, `vrst-0-15-2-o2`, `vrst-2-19-0-o2`.
- [Všechna změněná ID a pole](zmenena-id.tsv).

## Ověření

- [Skript](overeni.py) a [log](overeni.log): 7142 unikátních ID, přísně vzestupné indexy, 124 textových obalů mapy, legendy a rejstříku bez průniků. Posuny rámů a všech jejich prvků ověřeny proti základu, stejně jako zachování tlouštěk čar a geometrie ořezu.
- [Excalidraw](native.log) otevřel všech 7142 prvků; vizuálně zkontrolován list, rám mapy, ořez, značky, věž, legenda a pravý dolní blok.
- [Regrese v1–v3](regrese.log): rc 0, shodné plány a náhledy. Dva exporty v4 byly bajtově totožné: `617f0b3fcd17b057c718d31f5c0991df388039960e34aa0f9a915d3d7838ce5c`.

Vydaná v4 v `maps/` a README zůstaly beze změny. Bez commitu.
