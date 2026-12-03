# Brief d3 — řezy T1, C–C a D–D

[Pracovní výkres](d3/v4-d3.excalidraw) z terénu 008 · náhledy [T1](d3/t1.png), [C–C](d3/c.png), [D–D](d3/d.png). Odevzdané plány ani `etapa4.py` se neměnily.

**E–E′** vede od dvorního okna přes schody, strážnici a vrchol stanu k SV hradbě. Okno do dvora a nášlapy jsou v řezu, severní dveře a okna k G2 a vjezdu v pohledu. Vrchol je nad středem největšího vepsaného kruhu půdorysu (207,33; −246,06 j.). Pro každou z obou řezaných střešních ploch je sklon odvozen kolmo k její okapní hraně; střecha končí na koruně +10,00, vrchol je +13,00. Výšky od podlahy strážnice jsou 3,00 m ke koruně a 6,00 m pod vrcholem (bez odečtu krovu); dolní podlaží má 2,85 m pod podhledem a 2,21 m u třetího nášlapu. Oko +8,60 je 1,60 m nad podlahou a 0,85 m nad srovnávací deskou +7,75 (předpoklad, žádný nový nábytek v půdorysu).

| Měření | Před | Po |
|---|---:|---:|
| E–E′ vnější / světlá šířka | 1,85 / 0,90 m | 8,11 / 6,92 m |
| Sklony střechy v rovině řezu | ≈ 74° / 72° | 31° / 45° |
| Skutečné sklony řezaných ploch JZ / SV | — | 38° / 45° |
| C–C ochoz kolmo k hradbě | 0,5587 m | 0,5587 m |
| D–D podhled nad cestou | 4,2015 m | 4,2015 m |
| D–D pod průvlakem mimo cestu | 4,0163 m | 4,0163 m |
| D–D stáje pod schodnicí | 2,7241 m | 2,7241 m |
| T1 výhled SV / JV / JZ od paty (008) | 8,931 / 2,616 / 2,890 m | 8,931 / 2,616 / 2,890 m |

Oproti v3 jsou rozdíly výhledu na terénu 008 **SV +5,279 m (schválená výjimka)**, **JV −0,029 m**, **JZ +0,222 m**. Půdorys +7 včetně otvorů a účinných parapetních hran +7,00 je shodný mimo přeznačení osy ([porovnání prvků](d3/kontrola.log), [přeměření výhledu](d3/mereni-t1.log)). Dveře 0,80 × 2,00 m a volný průchod zůstaly beze změny.

**Kosmetika:** C–C má odkaz na vazný trám pod střechou; D–D má odkazové čáry vlevo a označené konce měřítka. Detail JV/JZ má vlastní měřítko 0,50 m a výškové kóty.

**Ověření:** [před](d3/pred.log) a [po](d3/po.log); dva běhy shodné po bajtech, `regrese-a.sh` [9/9, exit 0](d3/regrese.log). Náhledy zkontrolovány jako SVG/PNG, ne nativně v Excalidrawu.

```bash
cd maps/nastroje
ETAPY=etapa4.py ~/.venvs/svicov/bin/python -B draw.py \
  ../../work/008-teren-sever/build/teren-s.excalidraw \
  ../../work/006-etapa-4/build/d3/v4-d3.excalidraw
```
