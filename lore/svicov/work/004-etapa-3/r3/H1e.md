# H1e · dveře a okno dílny

Hotovo 1. 12. 2026, builder-b. Návrh kresby, ne kánon.

## Změna

Patch `patches/H1e.patch` (jen `maps/nastroje/etapa3.py`, oddíl 2; ve worktree commit `e3d6b9a` nad `0739875`). V hlavním repu prošel `git apply --check`.

- `D3_T`, `W3_T`: středy zadané jako u (127,0 a 116,5) a přepočtené na zlomek skutečného dvorního líce `_wface`.
- `D3_HW`: 0,45 m místo 4,5 j., světlá šířka dveří 0,9 m (dřív 1,08 m).
- Okno (šířka vně i uvnitř), závěs, otevírání dovnitř a odtok se nemění.

## Měření (terén HR-0, sha256 `9564265b…c247e`)

| Co | Hodnota |
|---|---|
| Dveře: střed na líci / u / rozsah u | (71,0; −44,0) / 127,0 / 123,25–130,75 |
| Dveře: šířka vně / uvnitř | 0,90 / 0,90 m |
| Okno: střed na líci / u / rozsah u vně | (75,7; −53,4) / 116,5 / 114,5–118,5 |
| Okno: šířka vně / uvnitř | 0,48 / 0,71 m |
| Zdivo mezi vnitřní špaletou okna a dveřmi | **0,33 m** (dřív 0,66 m) |
| Výseče dveří ve zdivu | 0 m² (obě) |
| Výseč dvorních / kuchyňských dveří od athanoru | 2,06 / 0,97 m |
| Výseče mezi sebou | 4,19 m |
| Okno a dveře × kuchyně | 0 m² |
| Hrot odtoku od dveří | 2,32 m (stále na straně věže) |

Proti `HEAD` se liší jen prvky dílny (šrafa, líce, okno, dveře `dv-dilna-dvur`); z šrafy ubyl jeden prvek (3307 → 3306).

## Kontrola

Výřezy `kontrola/r3-H1e/dilna-pred.png` a `dilna-po.png`, měření `kontrola/r3-H1e/mereni.py` (spouštět z `maps/nastroje`: `<terén> <dočasný adresář>`).

## Pro HR-3 / mastera

- Pilíř mezi oknem a dveřmi klesl na 0,33 m. Vychází to ze zadaných středů; polohy jsem neupravoval.
- Neměřeno: průchod brána → dveře dílny (4,90 m) závisí na nové čelní zdi z H1b, patří do HR-3.
- Práh dveří proti vrstevnicím: HR-3.
