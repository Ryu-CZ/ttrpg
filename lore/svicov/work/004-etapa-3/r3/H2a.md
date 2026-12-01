# H2a · opěráky SZ křídla

Hotovo 1. 12. 2026, builder-b. Návrh kresby, ne kánon.

## Změna

Patch `patches/H2a.patch` (jen `maps/nastroje/etapa3.py`, oddíl 5a; ve worktree commit `2f9062b` nad H1e `e3d6b9a`). V hlavním repu prošel `git apply --check`; sled H1e → H2a nad `0739875` dává soubor shodný s worktree.

- Na osách `LW_AX` blok 8 × 8 j. a před ním příložka 7,5 × 5 j. do dvora (`LW_BUTT`), sloučené s pilíři v tělese `etapa3-szk-pilire`. `LW_PIERS` se nemění (používá je pohled 5b).
- **P1** přizděný k nároží knihovny: kapsa mezi pilířem, blokem a zbytkem příčné zdi vyplněná na hloubku pilíře (+0,11 m²).
- **P5** nárožní opěrák: blok protažený k severní hradbě, vyplněný i klín k vnitřní podpoře (+1,49 m²).
- Popisek `e2-vez-t` posunutý z (37,0; −229,0) na (37,5; −223,5), na starém místě ležel přes opěrák.

## Měření (terén HR-0, sha256 `9564265b…c247e`)

| Co | Hodnota | Návrh |
|---|---|---|
| Mezera P1 → hradba (`MAIN`) / knihovna | 0 / 0 m | cíl 0 (dřív 0,36) |
| Mezera P5 → hradba / podpora | 0 / 0 m | cíl 0 (dřív 0,69 / 0,20) |
| Překryv opěráků s hradbou, knihovnou, podporou | 0 m² | — |
| Hloubka do dvora | 1,56 m | 1,56 |
| Volno mezi opěráky (4 pole) | 2,08 m | 2,09 |
| Opěrák – studna / sklad | 7,16 / 5,32 m | 7,16 / 5,32 |
| Závěs dveří věžička–dvůr → blok P1 / → přizdění P1 | 3,37 / 2,78 m | 3,37 |
| Výseč dveří věžička–dvůr / dveří na ochoz → opěráky | 2,11 / 4,29 m | bez kolize |

Skript hlásí u P1 a P5 plošky 0,02–0,06 m² nedosažitelné kruhem 0,9 m; na výřezech `p1.png`, `p5.png` štěrbinu nevidím, beru je jako vnitřní kouty.

Proti H1e: +46 prvků šrafy pilířů, změněná šrafa a líce pilířů, popisek věžičky a vrstevnice `vrst-11-28-9` (zkrácená o 6 j. pod stopou P5, nově nic nepřibylo). Dvě generování dala shodný `.excalidraw`.

## Otevřené (pro mastera)

1. **Kolize se značkou řezu B–B (neopraveno, oddíl 5b není můj):** hrot dolní šipky `e3-rez-B-d-hrot` leží přes opěrák P3. Ověřená oprava v kopii: v `etapa3.py` u `# section mark B-B` nahradit `("d", LQ_NY + 3.0, LQ_NY + 10.0, LQ_NY + 10.0, LQ_NY + 12.0, -5.0)` za `("d", LQ_NY + 15.0, LQ_NY + 22.0, LQ_NY + 22.0, LQ_NY + 23.0, 12.0)`. Značka pak neprotíná nic kromě případných vrstevnic (ty jsem z kontroly vyřadil); náhled `szk-navrh-znacka-B.png`.
2. **Popisek věžičky:** koncová závorka 3. řádku protíná cestu. Volné místo pro celý dnešní text u věžičky jsem uvnitř hradby nenašel. Podle odhadu šířek bude text z R1-8 na stejném místě bez kolize; ověřit v R1R.
3. HR-3: průchody metodou oddílu 6 a paty opěráků proti vrstevnicím (neměřeno).

## Kontrola

`kontrola/r3-H2a/`: `szk-pred.png`, `szk-po.png`, `p1.png`, `p5.png`, `szk-navrh-znacka-B.png`, `mereni.py` (z `maps/nastroje`: `<terén> <dočasný adresář>`).
