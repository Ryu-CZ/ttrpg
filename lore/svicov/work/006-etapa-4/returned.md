# Vráceno: přejmenování Rychty

Kritéria 3 a 5 se při doslovném výkladu rozcházejí. Kritérium 3 dovoluje proti `HEAD` jen změnu textových polí v3. Kritérium 5 chce zároveň beze změny zachovat výsledek v4 a převzít do něj popisky z v3. Generátor `text_el()` odvozuje `width` z délky popisku; v4 už má novým textům přizpůsobené rámečky.

Změřeno v JSON z `HEAD` (šířky v jednotkách výstupu Excalidraw, po zvětšení 4×):

| Prvek | v3: Přijímna | v4: Rychta |
|---|---:|---:|
| `leg-etapa3-t` | 1278,20 | 1247,40 |
| `x-titul` | 382,80 | 356,40 |
| `y-titul` | 462,00 | 435,60 |

Další dva dotčené popisky mají šířku shodnou. Posun `leg-patro-t` v ose Y o 96 j. je již existující důsledek dvou nových řádků legendy v4.

**K rozhodnutí:**
1. **Doporučeno:** povolit v3 vedle polí `text` a `originalText` také přepočet `width` u těchto tří popisků. Geometrie kresby, polohy popisků, ID a pořadí zůstanou stejné; v4 může zůstat bajtově shodná.
2. Trvat na změně výhradně textových polí v3: zachovat původní šířky a převzít je i do v4. Pak je nutné povolit tyto tři změny šířek proti současné v4.

Generátor, plány, náhledy ani otisky nebyly změněny.
