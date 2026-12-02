# 007b — vráceno před P1: zaoblení K07/K08 a ochrana PADS se překrývají

P1 požaduje zachovat výšky v `PADS`; P3 vyžaduje R ≥ 5 m na vrstevnicích +1 až +7 u K07/K08 a neposouvat horní hranu. V `maps/nastroje/kopec.py` má plocha **pata schodů** střed (−83,34; −117,83 j.), plný poloměr **6 j. (0,72 m)** a nenulový doběh až do **38 j. (4,56 m)**. Není určeno, zda ochrana zasahuje i do tohoto doběhu.

| Kontrola +7 u K07/K08 | Výsledek |
|---|---:|
| Poloměr z přijatého K1 (`pred/rohy.csv`, nevyhlazená izolinie) | 1,90 m |
| Nová pata na stejném bisektoru, z `v1-a.excalidraw` | 0,701 m směrem ven od původního rohu |
| Izolinie +7 z `teren.excalidraw` na bisektoru, vzdálenost za novou patou | 0,254 m |
| Poloměr z exportované izolinie, kontrolní 3 body po ±0,75 m | 1,818 m |
| Vzdálenost těchto 3 bodů od středu plochy schodů, v pořadí po izolině | 31,039 / 30,206 / 28,075 j. |

Celý rozhodný oblouk +7 v okně měření leží uvnitř doběhu: i horní odhad podle měření K1 je **30,326 + 6,25 = 36,576 j. < 38 j.** Při ochraně celého doběhu tedy zůstane tento oblouk ostrý. Změnit jej a současně v celé této ploše zachovat výšky nelze. Nejde o případ vedlejšího rohu, který brief dovoluje jen zdokumentovat.

**Rozhodnutí pro mastera:**
1. **Doporučeno:** zachovat plnou plochu paty schodů (6 j.), skutečné napojení schodů i vnitřek hradby. Povolit lokální změnu v **doběhu 6–38 j. jen vně nové paty** u K07/K08; ostatní chráněné plochy nedotčené. Pak měřit +1 až +7 a kontrolovat napojení schodů.
2. Pokud je chráněný celý doběh do 38 j., explicitně vyjmout dotčené hladiny u K07/K08 z požadavku R ≥ 5 m; zaznamenat původní zakřivení a neměnit je tam.

Vznikl [otisk před](otisky-b.txt). Generátory, plány ani podklady z briefu a jsem neměnil. P1–P4 nebyly zahájeny.
