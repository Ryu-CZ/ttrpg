# 006a — kostra v4 a přízemí vjezdu a skladu

## K0 — kostra v4

`maps/nastroje/etapa4.py` nejdřív spouští etapu 3. Nový titul, svislé šrafy „zdivo etapy 4“ (etapa 3 už má křížové) a značka „hrázdění“: dvojice vodorovných čar se třemi vzpěrami. Nové zdivo v půdorysu zatím nepřibylo. Dva běhy K0 daly shodný SHA-256 `60b041a0c78a7ca6d694ccf3d0831a200b9c1b483f6bd6a1f169afb542707927`. Regrese v1–v3: **ano, 9/9 souborů** ([log](regrese-K0.log)).

## K1a — měření v3 po 007

Kolmé profily v souřadnicích náčrtu (x; y) [j.], 1 j. = 0,12 m. Líc koruny z `CURTAIN_CROWN`, líc paty z `MAIN` po `_draw_curtain_foot()` v `etapa0.py`; obojí z regenerované v3 shodné s otiskem. Šířka ochozu v tabulce je celá šířka koruny; čistou šířku mezi cimbuřím a stavbou v3 neurčuje (není určena síla cimbuří).

| Úsek, bod profilu [j.] | Vnitřní líc [j.] | Vnější líc koruny [j.] | Vnější líc paty [j.] | Šířka koruny / paty [m] | Výška koruny = ochozu / cimbuří [m od ±0] |
|---|---|---|---|---:|---|
| Sever vjezdu K05 (150; −301) | (148,71; −292,22) | (150,03; −301,21) | (151,01; −307,89) | 1,090 / 1,901 | neurčeno, platí 006-A15 (+7,0 / +8,0) |
| Východ za kuchyní K12 (166; −142) | (159,02; −144,25) | (165,88; −142,04) | (174,09; −139,39) | 0,865 / 1,900 | neurčeno, platí 006-A15 (+7,0 / +8,0) |
| Východ skladu, jižní pokračování G2 (177; −214) | (174,02; −213,85) | (180,29; −214,17) směrem k bráně | stejný, bez vnějšího zesílení | 0,754 / 0,754 | neurčeno, platí 006-A15 (+7,0 / +8,0) pro pracovní řez |
| SV K04 (221; −269) | (214,91; −263,70) | (221,07; −269,06) | (226,86; −274,10) | 0,980 / 1,901 | neurčeno, platí 006-A15 (+7,0 / +8,0) |
| Zeď G1, jižní ostění K13 (197; −206) | (192,73; −211,45) | (196,93; −206,09) | (202,49; −198,99) | 0,817 / 1,900 | neurčeno, platí 006-A15 (+7,0 / +8,0) |
| Zeď G1, severní ostění K01 (233; −234) | (228,40; −239,83) | (232,88; −234,15) | (238,21; −227,40) | 0,868 / 1,900 | neurčeno, platí 006-A15 (+7,0 / +8,0) |

Zdroj výškové analogie: `H_WALL = 7.0` v `etapy_zastavby.py`; v řezu B–B v `etapa3.py` je koruna = ochoz (`LQ_FL = H_WALL`) a čárkovaná hlava cimbuří `H_WALL + 1.0` (prvek `q-cimburi-hlava`). Východ a prostor u brány nemají vlastní kótovaný řez. Nula je nádvoří u studny (`HILL['z_ref'] = 11,9044` v terénní mřížce).

Vjezd (svislé řezy mezi vnitřním lícem severní hradby a skutečným severním lícem osamělé zdi):

| x [j.] | Líc hradby y [j.] | Líc osamělé zdi y [j.] | Šířka [m] |
|---:|---:|---:|---:|
| 125 | −295,793 | −233,538 | 7,471 |
| 150 | −292,028 | −230,522 | 7,381 |
| 170 | −289,489 | −228,002 | 7,379 |

Proti § 1 návrhu (7,35–7,47 m) se největší překročení rozpětí po zaokrouhlení ztrácí (0,001 m). Sklad `SK_IN` má **43,515 m²**, rozdíl proti 43,5 m² je +0,015 m². Žádná známá výšková odchylka ani překročení prahu K1a; skutečné šířky koruny jsou místy menší než odhad 1,0–1,1 m (patu za šířku ochozu nezaměňovat). [Měření](mereni-K1a.log); regrese v1–v3: **ano, 9/9** ([log](regrese-K1a.log)).

## K1b — vjezd

Dva pilíře **0,60 × 0,60 m**, přizdívka **0,40 m** do skladu u osamělé zdi a severní podpora **0,50 m** uvnitř K05. Středy (121; −272,218) a (150; −268,855) j. jsou přímo 4,60 m severně od skutečného severního líce osamělé zdi. Nejkratší vzdálenost od hran čtverců k obálce osy cesty široké 2 m je **1,320 m** (dvorní) a **0,693 m** (střední). Sklad po samotné přizdívce: **41,061 m²**. Průnik s G1, G2 i vnějškem: **0 m²**. [Měření](mereni-K1b.log); regrese v1–v3: **ano, 9/9** ([log](regrese-K1b.log)).

## K1c — sklad

Podél východního vnitřního líce od osamělé zdi ke kuchyňskému štítu přibyla podpora **0,50 m**; její uliční protějšek ani starší zdivo se neupravují. Podpora zabírá **3,610 m²**; čistá plocha skladu po obou krocích je **37,451 m²** (o 0,149 m² méně než návrhových 37,6 m²). G1, G2, starší zdivo i prostor za hradbou: překryv **0 m²**; kontrola vnějšku je konzervativní, končí už na osách zdí. [Měření](mereni-K1c.log), [detail](detail-vjezd-a.png). Regrese v1–v3: **ano, 9/9** ([log](regrese-K1c.log)).

Na pokyn mastera je ve všech pěti dotčených popiscích v4 potvrzené jméno **Rychta** (včetně tvaru „v Rychtě“). Staré popisky a generátor v3 zůstávají nedotčeny.

## Nové předpoklady

Žádné nové rozměry stavby. Pracovní výškový předpoklad 006-A15 přebírám, neověřuji fyzickou výšku ze samotného půdorysu. Uložení na severní zdi končí v prodloužené dvorní čáře skladu a u G2; přesný stavební detail styku patří do řezu. Půdorys není statický posudek.

## Výstupy a opakování

- `maps/nastroje/etapa4.py`
- `maps/svicov-plan-v4-etapa4.excalidraw`: dvakrát shodný SHA-256 `837265cbcccdd5f85fd5d20a19ac2bb79c48eb33a27e4ff834dbd08d5ac6d706`
- `maps/svicov-plan-v4-etapa4-nahled.png` a `maps/svicov-plan-v4-etapa4-nahled-dark.png`
- [Otevření v Excalidraw](native-a.png): [5266 prvků](native-a.log). Prohlédnutý [detail vjezdu a skladu](detail-vjezd-a.png) a [legenda](detail-legenda-a.png); žádný překryv nových textů v legendě ([kontrola](kontrola-v4-a.log)).
- [Vstupní otisk](otisky-a.txt) souhlasí s aktuální tabulkou v README generátoru i dodatkem 007d po revizi d-1. První běh a průběžné regrese použily ověřený terén 007c; současně od začátku běžela nová tvorba terénu s přepínači z README. Čerstvý i uložený terén mají shodný SHA-256 `b3f41435a2acddf2355ae11a6c2bbef08e6062424194a24a7991f969abfd775d`; na čerstvém terénu v1–v3 znovu [9/9](regrese-teren.log).

Z kořene projektu:
```bash
~/.venvs/svicov/bin/python -B work/006-etapa-4/build/mereni-a.py
bash work/006-etapa-4/build/regrese-a.sh
```

Generování v4 z ověřeného terénu (stejné příkazy jako v README, s etapou 4 a bez přepisu v1–v3):
```bash
cd maps/nastroje
ETAPY=etapa4.py ~/.venvs/svicov/bin/python -B draw.py ../../work/007-hradby-teren/build/teren-c.excalidraw ../svicov-plan-v4-etapa4.excalidraw
```

## Kritéria přijetí — 8/8

1. **Ano:** vstupní otisk a regrese po K0, K1a, K1b a K1c.
2. **Ano:** dva shodné běhy v4.
3. **Ano:** obě položky legendy, bez průniku s jiným textem.
4. **Ano:** tabulka K1a se zdroji a jednotkami; žádná naměřená odchylka vyžadující zastavení.
5. **Ano:** obě vůle ≥ 0,5 m.
6. **Ano:** sklad 37,451 m².
7. **Ano:** G1, G2 i vnějšek 0 m².
8. **Ano:** měřicí skript a příkaz výše.

Bez commitu.

## Poznámky mastera po revizi a-1 (2. 12. 2026)
- Nález 1: tři vrstevnice (`vrst-10-29-6/7/8`) mají ve v4 méně bodů a dvě přibyly (`vrst-10-29-8`, `vrst-11-30-9`): ořez a rozdělení kvůli větší legendě, ne změna terénu. Přijato; při dalších krocích nezasahovat.
- Nález 2: vrstevnice prochází středním pilířem vjezdu: v půdorysu běžné, přijato.
- Nález 3: zub u G2 na severní podpoře (`e4-vjezd-severni-podpora`) vyhladit v briefu b (zadat builderovi).
Brief a přijat masterem po revizi a-1 (0 blocking; kolo 2 vynecháno, zápis bez změny výkresů, nález 3 se řeší v b).
