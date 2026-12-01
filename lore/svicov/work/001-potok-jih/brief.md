# 001 Potok kolem jihu, rovný protější břeh, most, šipka Voskovice

Fáze: **návrh (designer)**. Stavbu zadá designer builderovi samostatným `build-brief.md` v této složce až po rozhodnutí mastera.

## Požadavky uživatele (30. 11. 2026, číslováno)

1. Na břehu za potokem (směrem od hradu) má být terén rovnější. Budou tam asi pole; pole nekreslit.
2. Potok na jižním konci neodvádět na západ (dnes vlevo z mapy nad legendou). Má obtékat Svícov z jihu a téct dál na jihovýchod.
3. Přes potok vede most.
4. Za mostem začíná vesnice. K cestě přidat šipku s nápisem „Voskovice“.

5. (doplněno) Je to **dravá řeka**, ne potok. Jedna čára je na řeku úzká, ale na plánu hradu stačí. Jak se řeka zakresluje v plánech hradů, zjistí researcher (`research.md` v této složce); designer podle toho navrhne zákres a popisek („dravá řeka“ místo „dravý potok“, i v legendě).

## Vstupy

- `AGENTS.md`, `ARCHITECTURE.md` (úvod: potok, studna; oddíl Voskovice), `LORE.md` (Voskovice, drobná pole).
- Generátor `maps/nastroje/` a jeho `README.md`. Potok: `terrain.py` (`RIVER`, `river_side`, `H()`, trasování paty západního svahu, parametry `rlev`, `kbank`, `kfar`, `rmea`, `ry0`, `ry1`), kreslení v `etapa0.py` (`RIVER`, `ROAD`, popisek „dravý potok“, `FINISH_PLAN`). Legenda je pevně v `draw.py` (`LX, LY = -200, 262`) a v `etapa0.py` (`FINISH_PLAN`).
- Náhledy: `maps/svicov-plan-v1-jadro-nahled.png`, `maps/svicov-plan-v2-etapa1-2-nahled.png`.
- Příkazy pro terén a obě klíčové verze: `maps/nastroje/README.md`, oddíl Spuštění. Dnešní terén: `t=0.6 gdrop=1.0 west=3 river=1 lmin=-7 kfar=0.2 kbank=0.4`.

## Co víme o terénu (sonda mastera, `H(p, river=False)`, bez potoka)

- Hladina potoka `rlev = -7`. Nádvoří kolem 11–12.
- Hřbet cesty pokračuje od začátku cesty z náčrtu (146, 264) dál na jih k `EXT ≈ (96, 458)` a klesá jen asi o 0,02 na jednotku: v ose hřbetu je u y = 300 asi −1, u y = 460 asi −4. Potok na úrovni −7 by tedy hřbet přetnul roklí hlubokou asi 6 kroků (≈ 6 m podle odhadu v ARCHITECTURE.md).
- Jižně od věže (x −70 až 20) je u y = 240–300 výška −2 až −12; východně od hřbetu (x > 200) svah rychle klesá pod −7 už u y ≈ 150–250.
- Kreslicí plocha: mřížka terénu x −230…430, y −460…340; vrstevnice se ořezávají elipsou (střed 110, −60; poloosy 330, 400). Legenda zabírá zhruba x −200…220, y 234…400 a dnes by se s jižní trasou potoka překrývala.

## Úkol designera

1. Navrhni trasu potoka kolem jihu hradu na jihovýchod a polohu mostu na cestě. Navrhni, jak se změní terén: rovnější protější (jižní a západní) břeh jako mírně vyvýšená terasa mimo záplavy (srovnej ARCHITECTURE.md, Voskovice), cesta od hlavní brány k mostu bez stoupání proti směru, kde má.
2. Pro výšku mostu nad vodou a sklon cesty k mostu dej 2–3 varianty s doporučením (např. most nad roklí vs. cesta sestoupí skoro k vodě). Podlož je skutečnými příklady (most pod hradem přes horský potok); prameny si můžeš vyžádat od researchera přes mastera.
3. Navrhni, kam přesunout legendu, měřítko a případně rozšířit mapu na jih, aby se nic nepřekrývalo.
4. Šipka „Voskovice“: kde na cestě za mostem, jakým stylem (sladit s cestou a popisky).
5. Předpoklady zapiš do `work/ASSUMPTIONS.md`. Návrh zapiš do `work/001-potok-jih/proposal.md`: varianty, doporučení, dopady (studna, ARCHITECTURE.md, legenda, hashe v1/v2), a otázky pro uživatele (nejvýš 3, s doporučenou odpovědí).

## Co se nesmí změnit

- Zdivo, brány, věž, studna, cesta uvnitř hradu, zástavba etap 1–2.
- Západní sráz a rokle potoka podél západní paty zůstávají (mění se jen jižní konec a protější břeh).
- Kánon měnit nebudeš; změny kánonu zapisuje master po schválení uživatelem.
- Tajemství (Ramon, jeskyně, archiv) se do plánů nekreslí.

## Výstup

`work/001-potok-jih/proposal.md`. Odpověz jen krátkým shrnutím.
