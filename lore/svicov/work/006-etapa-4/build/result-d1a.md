# 006 d1a — K5, řez C–C kuchyní

Řez západ–východ v měřítku plánu (y = −136 j., [poloha a rám](d1a/misto.txt)). Nový generátor `maps/nastroje/etapa4_rezy_c.py`; [samostatný běh v4](d1a/v4-d1a.excalidraw), [detail](d1a/detail-c5.png), [nativní Excalidraw](d1a/native-c5.png). Žádný zásah do odevzdaných map ani jiných modulů.

## Měření a přijetí — 4/4 (jedna schválená výjimka)

| Kritérium | Výsledek |
|---|---|
| 1 — regrese | **Ano.** v1–v3: 9/9 Excalidraw a PNG před i po, shoda s [výchozím otiskem](d1a/otisky-d1a.txt); [před](d1a/regrese-pred.log), [po](d1a/regrese-po.log). |
| 2 — střecha | **Ano.** Střecha končí na zadní zdi, nezasahuje nad ochoz ani za vnější líc; 30° v řezu směrem ke žlabu do dvora. Od okapu +6,80 po vnitřní líc zadní zdi je vodorovně 7,239 m → **+10,980 m** (−0,120 m proti +11,10), na vnějším líci zadní zdi +11,283 m. |
| 3 — ochoz | **Přijato jako výjimka** (`work/DECISIONS.md`, 3. 12. 2026). Koruna 0,902 m v rovině řezu, 0,859 m kolmo na hradbu. Po odečtení cimbuří zbývá 0,587 m v řezu a 0,559 m kolmo; kóta uvádí skutečnou šířku **0,56 m kolmo** s popiskem „úzké místo, průchod“. Nejde o bojovou plošinu; půdorys a poloha zadní zdi se nemění. |
| 8 — výšky proti c | **Ano pro společné kóty:** +3,80 podlaha a +7,00 ochoz jsou shodné s c1 (Δ 0,00 m). Podhled +3,45 a koruna/trám +6,80/+7,05 jsou z § 3/A2; výška cimbuří +8,00 z K1a. Problém s půdorysem zadní zdi viz níže. |

### Geometrie a zdroje

- `KIT3_OUT/IN` (v3): dvorní líce x 98,949/105,785 j.; od dvorního líce k vnitřnímu líci hradby 6,872 m, čistá hloubka kuchyně s vyzdívkou 5,526 m. `e4-p2-hrazda-v/n` (c1): x 95,012/96,765 j.; převis 0,472 m v šikmém průřezu, 0,449 m kolmo na fasádu (= 0,45 m). Přesah střechy je 0,40 m kolmo na fasádu.
- `CURTAIN_CROWN`/pata 007: vnitřní líc x 156,212, vnější líc koruny 163,730, pata 173,020 j. Pata v řezu široká 2,017 m. Římsy +2,50 a +5,00 podle profilů 007, spád ven 0,08 m. Terén z finální mřížky 007b (shodná s 007c, viz výsledek 007c); u paty **−0,332 m**, před dvorní zdí +0,050 m. Podlaha kuchyně −0,20 m z b1, světlá výška pod trámy 3,65 m. Řez míjí schody; průvlak a pilíř vjezdu ani římsa štítu do K5 nepatří.
- **Otevřené pro mastera:** geometrie `back_k` ve výřezu c1 nezasahuje do roviny C–C; její pás je zde po odečtu `MAIN` prázdný. Řez kreslí požadovanou 0,50m zeď na vnitřní straně skutečného líce hradby, nad stejně širokou vyzdívkou, jako pracovní detail dle briefu a § 3. Půdorys c1 zůstává podle rozhodnutí mastera beze změny.
- **Předpoklady:** cimbuří 0,30 m podle dodatku mastera; měřeno kolmo na K12. Založení hradby a naznačené paty zdí na −2,50 m podle `H_FOOT` z řezu B–B, nikoli nově měřený základ. Žlab i vzpěra jsou schematické.

Dva běhy shodné ([SHA-256](d1a/hashe.txt)). [Kontrola](d1a/kontrola.log): 92 nových prvků, 6384 předchozích beze změny mimo indexy; bez překryvu se starší kresbou. Otevřeno v Excalidraw při 100 % ([92 prvků](d1a/native-c5.log)); zkontrolovány popisky i detail řezu.

Z `maps/nastroje`:

```bash
w=../../work/006-etapa-4/build/d1a
t=../../work/007-hradby-teren/build/teren-c.excalidraw
m=jadro,predhradi,jadro_patro,predhradi_patro
ETAPY=etapa4.py E4_MODULES=$m,rezy_c ~/.venvs/svicov/bin/python -B draw.py "$t" "$w/v4-d1a.excalidraw"
ETAPY=etapa4.py E4_MODULES=$m ~/.venvs/svicov/bin/python -B draw.py "$t" "$w/base-kontrola.excalidraw"
~/.venvs/svicov/bin/python -B "$w/kontrola.py"
```
