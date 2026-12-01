# 003 — oprava 1c (master, 1. 12. 2026)

## TEĎ (master, 1. 12. 2026) — opravy 1a a 1d přijaty (eea676c)

- Výchozí stav je současný kód po 1d (sráz, přeložená cesta podle `most.md`). Sráz, řeku, most ani cestu neměň.
- Nejdřív spusť `sonda-predhradi.py`. Pokud plocha předbraní mimo cestu už splňuje ±0,15 kroku, bod 1 jen zapiš jako splněný a nic neměň.
- Pozor: `maps/nastroje/model.py` čte cache terénu bez vrstvy `sraz.py` (klíč cache ji nezahrnuje). Regeneruj přes `overeni/regen.sh` nebo cache smaž; ověř, že sráz ve výstupu zůstal.
- Bod 3 (SV roh): jen viditelný ostrý zlom vrstevnic, žádné ladění čísel.
- Max ~30 minut. Pak oddíl „Oprava 1c“ v `result.md` a konec.

Malá část opravy 1: předbraní a terasa. Podklady: `review-1.md` nálezy 3–5, `build-brief.md` L66, `work/DECISIONS.md`. Měř proti `kontrola/pred-opravou-1/` a vzorkům H0 z opravy 1a. Pás koryta a sráz pod věží neměň.

1. **Pracovní plocha předbraní (nález 3).** Mimo vnitřní cestu se terén předbraní smí změnit nejvýš o 0,15 kroku proti H0. Výplň tam omez nebo přesuň. Výchozí měření: `sonda-predhradi.py`.
2. ~~Terasa (nález 4)~~ — vypuštěno, odtok neřešíme (uživatel, 1. 12. 2026).
3. **SV roh předbraní (nález 5)** (235; −247): zjemni ostrý ohyb vrstevnic, jen vizuálně.

Podle rozhodnutí uživatele (DECISIONS, „míra detailu“) řeš jen zjevné vady, žádné jemné ladění čísel.

## Předání

- Regeneruj v1 i v2 a PNG. Ulož zvětšené snímky předbraní, terasy a SV rohu.
- Ověř vizuálně, že nevzniklo jezírko na kopci.
- Do `result.md` přidej oddíl „Oprava 1c“ s měřeními. Při nejasnosti napiš `returned.md` a skonči.
