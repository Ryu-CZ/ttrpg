# 014 — karpatská krajina V-A v 3D modelu (builder)

Podklad: `navrh.md` §1, §3–§7 a §9 (varianta **V-A**, předhradí **Δ = 6 m**), `ref/POZOROVANI.md` a fotky v `ref/`, vady `vady/c1–c10`. Studnu a jeskyni nemodeluj. Piš jen do `model3d/` a `work/014-krajina/`; `maps/` a 2D beze změny.
- Přepínač `model3d/make.sh` (výchozí = nová krajina; `--teren=008` postaví dosavadní a musí dál projít kontrolami). Hrad se nemění ani nezvětšuje; předhradí, brána, stáje, čítárna a nízká zeď klesnou jako celek.
- Terén 600×600 m (jemná mřížka u hradeb, hrubší dál), lámané skalní stěny se stupni (ne hladký kužel, ne svislé „záclony“), suť, bystřina, protější terasa, zalesněné hřebeny. Les jako jednoduché instance (kužely/koruny) v odlišné zelené, ne na holých stěnách; velikost GLB drž ≤ 30 MB.
- Serpentina od mostu a rampa k vnitřní bráně: dopočítej geometrii; sklon ≤ 10 % (obraty ≤ 5 %), poloměry dle návrhu, zářez/násep v terénu, opěrné zdi kde nutné; nový most. Kontrola změří sklon a poloměry po celé délce; co nevyjde, napiš s čísly, neohýbej meze.
- Oprav c1–c10 a svislé pruhy příkosů; po opravě rendry ze stejných kamer.
- Kontroly doplň: paty všech zdí a staveb pod terénem, nic nevisí, cesta nikde pod ani nad terénem, výška nádvoří nad vodou 90 m.
- Rychlá smyčka zůstává (celé kolo ≤ 90 s). Nové pohledy: od řeky ze západu, z údolí od JV, od cesty před mostem, z protějšího svahu, ptačí přehled; srovnávací list s fotkami `srovnani.png`. Každý si prohlédni a porovnej s referencemi; iteruj, dokud nevypadá jako skutečná karpatská krajina.
- Nejdřív velký tvar a náhled: po něm `herdr agent prompt master 'builder: 014 velký tvar hotov'` a pokračuj bez čekání. Necommituj. Na konci `result-build.md` a `herdr agent prompt master 'builder: 014 hotovo'`. Do panelu mastera posílej jen přes herdr agent prompt; když to nejde, napiš to do result.
