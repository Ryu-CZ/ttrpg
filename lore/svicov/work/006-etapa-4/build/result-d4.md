# Brief d4 — oprava řezu T1

[Pracovní výkres](d4/v4-d4.excalidraw) z terénu 008 · [nativní výřez T1](d4/native-t1.png). Odevzdané plány `maps/svicov-plan-v4*` beze změny.

- **E–E′:** popisky oddělené od oken, kót a střechy. Celé schodiště je v odsazeném šikmém průseku (hnědá osa v půdorysu), promítnutém do E–E′. Má 15 výšek mezi podlahami +3,80 a +7,00 m, tedy převýšení 3,20 m. Půdorysné rameno je podle c1 2,80 m (14 nášlapů po 0,20 m), v šikmém průmětu 1,99 m. Úhlová kóta ukazuje 56° v řezu (skutečný sklon 47°). Světlost je okótována u třetího nášlapu.
- **JV/JZ:** výšky +7,00 a +6,40 mají vynášecí a kótovací čáry, štítek měřítka 0,50 m je mimo zeď a řez zdivem je dole uzavřený.

| Měření | d3 | d4 |
|---|---:|---:|
| Překryvy textů s grafikou a mezi sebou (E–E′ + detail) | 14 | 0 |
| Výškový rozsah nakresleného ramene | +4,65 až +5,51 m | +3,80 až +7,00 m |
| Délka nakresleného ramene v průmětu | 1,28 m (výřez) | 1,99 m (celé) |
| Světlost u 3. nášlapu | jen text | 2,21 m (kóta) |
| E–E′ vnější / světlá šířka | 8,1144 / 6,9228 m | 8,1144 / 6,9228 m |
| C–C ochoz kolmo k hradbě | 0,5587 m | 0,5587 m |
| D–D podhled nad cestou / pod průvlakem / stáje pod schodnicí | 4,2015 / 4,0163 / 2,7241 m | 4,2015 / 4,0163 / 2,7241 m |
| T1 výhled SV / JV / JZ od paty (008) | 8,931 / 2,616 / 2,890 m | 8,931 / 2,616 / 2,890 m |

**Ověření:** [skript překryvů](d4/overlaps.py), [výsledky před/po](d4/prekryvy.log), [napojení schodů a porovnání prvků](d4/kontrola.log), [přeměření výhledů](d4/mereni-t1.log). [Regrese](d4/regrese.log) 9/9, exit 0. [Nativní Excalidraw](d4/native.log) načetl celý místní soubor přes Ctrl+O; výřez byl vizuálně zkontrolován.

```bash
cd maps/nastroje
ETAPY=etapa4.py ~/.venvs/svicov/bin/python -B draw.py \
  ../../work/008-teren-sever/build/teren-s.excalidraw \
  ../../work/006-etapa-4/build/d4/v4-d4.excalidraw
```
