# 004 — opravy po revizi 3 (master, 1. 12. 2026)

Základ `00bf7f6`. Každý krok ≤10 min, ve svém worktree, výstup jako patch proti `00bf7f6` do `work/004-etapa-3/patches/<krok>.patch` (absolutní cesta do hlavního repa), poznámka `r3/<krok>.md` (≤10 řádků: co, čísla, SHA-256 v3), výřez `kontrola/r3-<krok>/`. Terén a v3 generuj do dočasné složky postupem z oddílu 0 `result.md`. Měň jen `maps/nastroje/etapa3.py`. Necommituj, nic negeneruj do `maps/` hlavního repa. Výšky a počty stupňů jsou dané (varianta C, `r3/R2-1d.md`): dveře věžička–dvůr práh +1,5, nadpraží +3,3; venku 7 stupňů a podesta; uvnitř 10 stupňů na podestu +3,8; dveře do mezipatra +3,8; podchozí výška 2,09 m.

## R3-1a — pohled SZ křídla z nádvoří (builder-pi, worktree b)
Revize 3, nález 1 (část pohled) a 5 (věta o pohledu).
1. V pohledu SZ křídla z nádvoří nakresli na patě věžičky dveře do dvora (práh +1,5, nadpraží +3,3, šířka podle půdorysu) a před nimi 7 venkovních stupňů s podestou v osách podle půdorysu.
2. U dveří +3,8 přidej výškovou kótu +3,8 a krátký popisek.
3. V poznámce pod pohledem vyřaď z „Nekresleno“ dveře věžička–dvůr.
Výřez pohledu do `kontrola/r3-R3-1a/`.

## R3-1b — řez schodištěm věžičky (builder-codex, worktree a)
Revize 3, nález 1 (svislá návaznost).
1. Do podélného náčrtu (`p-naert`, kde jsou dnes jen tři čárkované proužky +3,8) nebo jako malý samostatný řez „řez věžičkou“ zakresli svislou trasu: terén ±0 → 7 stupňů a podesta → práh +1,5 → 10 vnitřních stupňů → podesta +3,8 → dveře do mezipatra +3,8 → podlaha mezipatra s trámy. Kóty +1,5, +3,3, +3,8 a podchozí výška 2,09 m.
2. Značka zlomu nesmí protínat nové prvky.
Výřez do `kontrola/r3-R3-1b/`.

## R3-2 — popisky (až po integraci R3-1, jeden builder)
Nálezy 2, 3, 4, 6, 7 revize 3: odkaz u „zamykací dveře na ochoz +7“; rozdělit popisek věžičky na „dveře do dvora +1,5, venku 7 stupňů a podesta“ a „uvnitř 10 stupňů na podestu +3,8“; plný trojúhelník na schodech nahradit šipkou „nahoru“; posunout popisky „knihovna (etapa 2)“ a „brána“ z cesty; pracovní výrazy („u = 0“, „v = 90“, „v = 58“, „(4a)“, „v generátoru“, „rozhodnutí mastera“) nahradit srozumitelným textem nebo smazat. Nález 5 (legenda) jen pokud zbude čas.

### R3-2 — doplněk (master)
Základ `c730075` (R3-1 zapracováno), worktree b, patch `patches/R3-2.patch`, poznámka `r3/R3-2.md`, výřezy `kontrola/r3-R3-2/`. Navíc: v pohledu SZ křídla venkovní stupně stojí před pilířem P1, šrafa pilíře za nimi nesmí prosvítat; v řezu schodištěm věžičky smaž osamělou čárkovanou značku nad podchozí výškou. Max ~10 min; když nestihneš vše, udělej nálezy 2–4 a zbytek zapiš.

## R3-3 — opravy po revizi 4 (builder-pi, worktree b, ≤10 min)
Ve worktree b je nad `c730075` aplikovaný R3-2 (necommitovaný). Patch `patches/R3-3.patch` = jen změny R3-3 nad R3-2 (`git diff` proti stavu po R3-2, ulož si ho předem do stash/kopie), poznámka `r3/R3-3.md`, výřezy `kontrola/r3-R3-3/`.
1. **Nález 1 revize 4 (blocking):** doplněk R3-2 byl chybný (chyba mastera). Schody a podesta jsou za pilířem P1. Vrať kresbu jako v R3-1i: šrafa P1 vpředu, skryté části stupňů a podesty čárkovaně.
2. Nález 2: odkaz „dveře do dvora +1,5“ ať končí na dveřích (ne na rohu podesty); odkaz „dveře do mezipatra +3,8“ ať končí na otvoru +3,8 mimo dvorní podestu.
3. Nález 5: v řezu schodištěm nakresli nad podestou prvek, který omezuje podchozí výšku 2,09 m (podhled nad podestou), a kótu k němu.
4. Jen pokud zbude čas: nálezy 3, 4, 6.
