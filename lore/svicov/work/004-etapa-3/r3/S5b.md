# S5b · okna, dveře a komín v pohledu

Hotovo 1. 12. 2026, builder-a. Commit `b17695e`, patch `patches/S5b.patch` (za S5a).

## KOLIZE pro SR: S1–S5b dohromady nejdou nakreslit

Na `9bcf1f2` se patche S1 → S2 → S3 → S4 → S5a → S5b aplikují, ale `draw.py` spadne (`IndexError` v `Keys`): zdivo a čáry mají dvoumístné klíče s kapacitou 3843.

| Stav | Klíčů |
|---|---|
| `9bcf1f2` | 3111 |
| + S1, S2 | 3586 |
| + S3–S5b | 4172 |

Samostatná větev S3–S5b se do limitu vejde, proto prošly rychlé běhy. `draw.py` je sdílený skript mimo můj oddíl, **neupravil jsem ho**. Navržená oprava (vyzkoušená jen ve scratchpadu): společný výsledek se nakreslí (4577 prvků, klíče jedinečné a vzestupné, rámečkům `x` a `y` se nedotýká cizí prvek); v1 (`etapa0.py`) a v2 (`etapy_vez.py`) vycházejí bajtově shodně s původním `draw.py`. Zobrazení v Excalidraw neověřeno.

```diff
--- a/lore/svicov/maps/nastroje/draw.py
+++ b/lore/svicov/maps/nastroje/draw.py
@@ -149,6 +149,9 @@
     def __call__(self):
         self.n += 1
         if self.n % 62 == 0: self.n += 1
+        if self.n >= 62 * 62:                  # past two digits: go on after 'zz' (sorts between 'b0zz' and 'b2')
+            m_ = self.n - 62 * 62
+            return self.p + digits[61] * 2 + digits[m_ // 62] + digits[m_ % 62]
         return self.p + digits[self.n // 62] + digits[self.n % 62]
 
 # ---------- contours clipped under masonry ----------
```

## Změna (oddíl 7)

- Hlavní dveře v 70–79 a dveře přístavku v 148–157; v 3,8 a 7,0 po dvou lomených oknech 0,7 m (nad dveřmi a ve středu jizby), v přízemí okno jizby a okno přístavku 0,5 × 0,9 m.
- Hlava komína +14,4 nad hřebenem, kóta, popisky.
- Odkaz „severní valba“ přesunut mimo komín.

## Měření

| | Vyšlo | Návrh 5.4 |
|---|---|---|
| Okna +3,8: parapet / patka / hrot | 4,8 / 5,8 / 6,3 | shodně |
| Okna +7,0 | 7,9 / 8,4 / 8,8 | shodně |
| Komín nad hřebenem | 0,59 m (+14,4) | ≈0,6 |
| Okno nad síní od nárožního opěráku | 0,25 m | – |
| Ostění hlavních dveří k opěráku | 0,06 m | – |

Otvory leží celé na čelní zdi. Rámečku `y` se nedotýká cizí prvek. Prvky: 3990 → 4096.

## Předpoklady buildera

- Výška obojích dveří 2,05 m (návrh ji neurčuje), pravoúhlé.
- Osy oken v = 74,5 a 97,3; okno přístavku v = 130, parapet +1,5.

## K ověření

Hrot oken +7,0 (+8,80) leží v pohledu přesně na hraně přesahu střechy (+8,80): „0,3 m pod okapem“ platí pro korunu zdi, přesah ho v pohledu spotřebuje.

Výřez: `kontrola/r3-S5b/pohled-prijimna.png`.
