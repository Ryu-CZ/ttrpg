# S2b · lomené oblouky podloubí (patka +1,8, hrot +3,4)

Hotovo 1. 12. 2026, builder-b. Rozhodnutí mastera po zastaveném prvním pokusu: skutečný lomený oblouk se středy na úrovni patky a vyšším vzepětím podle klenby přízemí knihovny (4b). Návrh kresby, ne kánon.

## Změna

Patch `patches/S2b.patch` (`maps/nastroje/etapa3.py`, oddíl 5b; ve worktree commit `9de30a4` nad S2). **Aplikovat po S1 a S2.**

- `LQ_SPR/LQ_APX` 2,0/3,3 → 1,8/3,4. `_warch` se neměnil, středy na patce počítá z těchto hodnot sám.
- V řezu B–B se tím posunula patka klenby na +1,8 (vrchol zůstává +3,4), pilíř za řezem sahá do +3,4 a dvorní zeď začíná +3,4.
- Kóty: v řezu sloučené do „+3,4 vrchol oblouků a klenby“; v pohledu +1,8 a +3,4. Upravené obě poznámky.

## Měření (z generátoru)

| Co | Hodnota |
|---|---|
| Světlost / patka / hrot | 2,446 m / +1,8 / +3,4 |
| Středy oblouků | na patce, ±0,435 m od osy |
| Poloměr | 1,658 m |
| Zlom v hrotu | 30,4° |
| Klenba v řezu | +1,8 až +3,4 |
| Viditelný začátek oblouku mezi opěráky | +2,55 |
| Pruh u ostění s výškou pod 2,0 m | 1,2 cm |

Oba rámečky: nic mimo rámeček, žádné překryvy textů. V řezu se dál stýkají dvě kóty ve výšce +7,0. Proti S2 se mění jen prvky řezu a pohledu (`q-*`, `rez5b-*`, `w-*`, `pohled5b-*`). S1 → S2 → S2b se aplikují na kopii pracovního `etapa3.py` hlavního repa (nad `630b667`) a se skripty z worktree na terénu HR-0 generátor doběhne.

## K posouzení

1. **Vrchol oblouku = spodek trámu mezipatra (+3,4).** V řezu uprostřed pole není pod vnitřní částí uložení trámu (0,35 m) mezi obloukem a trámem žádné zdivo; zbývá jen vnější část zdi 0,25 m. Stavebně potřebuje oblouk nad vrcholem výšku klenáků, tedy uložit trám výš nebo na pilíře. Nemění se bez rozhodnutí.
2. `navrh-r2.md` 2a chtěl patku +2,0 kvůli průchodu 2,0 m; s +1,8 chybí tato výška jen v pruhu 1,2 cm u ostění.
3. Patka +1,8 je v pohledu schovaná za opěráky, kóta zůstává.

## Kontrola

`kontrola/r3-S2b/pohled-w.png`, `rez-bb.png`, `mereni.py` (z `maps/nastroje`: `<terén> <dočasný adresář>`). Soubory `detail-A-B-C.png` a `pohled-w-varianta-*.png` patří k zamítnutým variantám prvního pokusu.
