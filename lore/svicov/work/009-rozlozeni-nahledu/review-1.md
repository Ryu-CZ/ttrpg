# Review 009-1 — rozložení náhledů ve v4 (varianta A)

Zkoumáno: HEAD `fc433ee`, `maps/svicov-plan-v4-etapa4.excalidraw`, `etapa4_rozlozeni.py`, `etapa4.py`, `draw.py`. Starý stav: `a73a9d7~1`.

## Nálezy

### Blocking
Žádné.

### Hurts
Žádné.

### Minor
1. **Mezera nadpis → rámeček je 46 j., ne 56.** `navrh.md` odd. 6 počítá pás 96 = 40 + 56, ale textový prvek velikosti 40 má výšku 50 (řádkování 1,25). Skutečná mezera je tedy 46 u všech čtyř nadpisů (`e4-skupina-01-t`, `-2-t`, `-3-t`, `-4-t`) a odd. 9 bod 5 („všude ≥ 56“) se doslova nesplňuje. Chyba je už v návrhu, builder ho splnil přesně. Vizuálně nevadí. Opravit lze posunem nadpisů o −10 j. (plátno se zvětší na horním okraji na −4282).
2. **Mezera `c-ramec`–mapa a `g-ramec`–mapa je 55,99999999999977** (plovoucí desetinná čárka u pravého okraje mapy 1720,0000000000002). Fakticky 56, jen poznámka.
3. **Commit `a73a9d7` mění i `work/DECISIONS.md` a soubory v `work/009…/build/`.** Mimo seznam v odd. 9 bod 2, ale jde o master/builder záznamy, ne o výkres. Výkresové soubory: jen `etapa4.py`, `etapa4_rozlozeni.py` (nový), 1 řádek `draw.py`, v4 + dva PNG, README.
4. **Barvy.** Výkres není striktně černobílý: kromě modré vody (`#1971c2`) jsou v něm hnědé vrstevnice, zelená trasa, oranžové a šedé prvky. Všechno to už bylo ve v4 před rozložením; porovnáním podle id se u žádného prvku nezměnila žádná jiná vlastnost než x, y. Nové prvky (nadpisy, `e4c-ramec`) jsou `#1e1e1e` / průhledné.

## Kontrolní seznam (odd. 9)

- [x] v1–v3: `regrese-a.sh` rc 0, všech 9 souborů OK.
- [x] Rozsah výkresových souborů viz minor 3.
- [x] Mapa: 1567 prvků podle id, posun (0, 0). Obal −912…1720, −1832…3524.
- [x] 20 rámečků: levý horní roh přesně na cíli A (odchylka 0,0), rozměry podle tabulky. U všech 5450 prvků v rámečcích je vektor shodný s vektorem rámečku (0 nesrovnalostí); 18 různých vektorů, žádný prvek nemá jiný.
- [x] Počty v rámečcích (zahrnují rámeček) sedí se všemi 20 hodnotami z 8.3: v 204, t 130, r 271, s 73, u 59, c 765, q 334, w 981, x 302, y 454, k 117, g 140, j 46, e4-p2 433, e4-c5 92, d 83, e4-t1 199, pohled-dvůr 149, pohled-předhradí 115, e4c 503. Součet 5450 + mapa 1567 = 7017.
- [~] Mezery: mezi rámečky a mapou nejméně 56, bez překryvů (žádný průnik obalů mezi rámečky, mapou a nadpisy). Nadpisy viz minor 1.
- [x] Nadpisy: velikost 40, fontFamily 5, `#1e1e1e`, bez pozadí, bez `containerId`, zarovnání vlevo, pozice (−912,−4272), (208,−4272), (1776,−4272), (−912,3580).
- [x] PNG (světlý, obsah shodný s `build/po-nahled*.png`): pořadí 0–1 → 2 → 3 → 4, etapa 3 po sloupcích, etapa 4 po řádcích, titulky se neusekly. „Poznámky k patrům“ a měřítko 0–5 m v `e4c`, detail parapetu T1 v `e4-t1-frame`, měřítka u svých náhledů.

## Vlastní skript (bod 2)
- Každý z 7017 původních prvků leží celý v jednom rámečku (obal bodů čar, tolerance ±1), nebo celý mimo všechny. Částečný průnik: 0. Žádný „sirotek“ ve staré poloze.
- 7022 prvků (7017 + `e4c-ramec` + 4 nadpisy), id unikátní, indexy rostoucí a unikátní. Nové id jen těchto 5.
- Plátno −912…6412 × −4272…6732 (7324 × 11 004).

## Reprodukce (bod 3)
Dvě generace v4 z `teren-s.excalidraw` dávají `dd2b4d55f35b74c822cac054165eddf616fe7380ed40675baf8967831e049c80`. Shoduje se s repem i s README (řádek v4).

## Omezení kontroly
Zvětšené výřezy (bod 4) jsem nedělal v RS≥1,2: prohlédl jsem celý světlý PNG zmenšený a horní a dolní pás v asi 40 %; ořez a překryv u hran jsem ověřil spíš výpočtem z obalů. Tmavý PNG jsem neprohlížel, jen ověřil shodu s buildem. Nic jsem neopravoval.
