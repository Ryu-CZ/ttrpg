# Brief d2 — strážnice T1 (K7)

**3/4 kritérií.** Podle [odpovědi d2b](answer-d2b.md) jsou JV a JZ opravené a vyhovují. Nejlepší změřený šikmý profil SV zůstává mimo limit; níže je proměřená varianta, která vyžaduje souhlas se zásahem do zdiva.

## Výstupy

- `maps/nastroje/etapa4_t1.py` → [pracovní v4-d2](d2/v4-d2.excalidraw): půdorys +7,0 bez otočení a řez E–E′ v měřítku plánu, [rám výřezu](d2/misto.txt). Šest otvorů v obvodových stěnách, střecha do +13,0, dva chrliče mimo trasu ochozu.
- `maps/nastroje/etapa4_jadro_patro.py`: ř. 167–178 sdílený výpočet příčných prahů, ř. 325–327 nahrazují symboly `e4-p2-dv-t1-sever` a `e4-p2-dv-t1-jih`; ř. 350 upravuje jejich popisek `e4-p2-t-t1`. Ostatní geometrii c1 ani `etapa4.py` a odevzdané plány jsem neměnil.
- [Excalidraw – T1](d2/native-t1.png), [detail dvou symbolů c1](d2/native-c1-dvere.png): načteno všech 6545 prvků po d2b. Dva běhy shodné po bajtech, [SHA-256](d2/hashe-d2.txt); generátor prošel kontrolou unikátních ID a pořadí indexů. Bez commitu.

## Kritéria

1. **Ano.** Regrese v1–v3: [9/9 před](d2/regrese-pred.log), [9/9 po](d2/regrese-po.log); [výchozí otisk](d2/otisky-d2.txt).
6. **Ano.** Dveře na +7,0 mají oboje světlost 0,80 × 2,00 m, otevírají se dovnitř. Skutečná šířka koruny v ose je 1,051 m (sever) a 0,867 m (jih); obě nástupní plochy 0,80 × 0,50 m celé na koruně. Pás trasy 0,80 m má průnik se zdmi a se schodištěm 0,0000 m², bez nábytku. Strážnice 46,21 m² hrubá, 33,70 m² světlá po odečtení otvoru schodů.
7. **Částečně.** JV a JZ splňují limit +0,50 m, SV ne. Dovnitř se limit podle d2b neuplatňuje.
8. **Ano.** V půdorysu a řezu jsou převzaté +3,80 / +7,00 m, rozdíl 3,20 m (odchylka 0,00 m); 15 stupňů po 0,2133 m, 14 nášlapů po 0,20 m a šířka 0,90 m podle c1. Výšky +10,0 a +13,0 z 006-A16 nejsou nové kóty c1.

## Výhled

Vzdálenosti v metrech od paty. Oko +8,60 m, 0,30 m za vnitřním lícem; referenční výhled v3 mezerou mezi zuby na +7,00 (tloušťka sousedního zubu jako odstup 0,30 m). Na východě chybí výšková dlaždice, proto jsou profily lineárně interpolované mezi vrstevnicemi 007 bez extrapolace.

| Strana | T1 | v3 | T1 − v3 |
|---|---:|---:|---:|
| SV (K05) | 10,899 | 3,645 | **+7,254 m — nevyhoví** |
| JV (K13) | 2,588 | 2,645 | −0,056 m — vyhoví |
| JZ (K13) | 2,890 | 2,668 | +0,222 m — vyhoví |
| Vjezd, dvůr, G2 | neurčeno | — | Výhled dovnitř; podle d2b mimo limit pro vnější terén. |

Rozdíly jsou počítané před zaokrouhlením. JV a JZ mají účinnou hranu +7,00 ve vzdálenosti 0,30 m od vnitřního líce; paprsek prochází vnějším lícem na +6,467 m. Špaleta klesá až na +6,40, aby paprsek nezakrývala. JV otvor posunut o 0,44 m k jihozápadnímu konci stěny. Detail je ve výkresu.

**SV:** Kolmice terén ve vzorku nezachytila. Přes skutečný otvor s parapetem +7,30 jsem prověřil šikmé profily po 1° z oka v ose; nejkratší nalezená vzdálenost je 10,899 m (+4° k JV). Bez změny svršku ani špalety nevyhověly ani vyzkoušené kolmice blíže ke zlomu. **Nenakreslená varianta ke schválení:** přesun k severnímu zlomu na (203,78; −289,01) j. a hrana +7,00 jen 0,15 m od vnitřního líce dávají 3,663 m, tedy zhruba +0,018 m proti v3. Paprsek ale prochází lícem až na +5,756 m; je třeba rozhodnout, zda je tak hluboké vybrání zdiva přijatelné.

## Předpoklady a opakování

Pracovní detaily: stěna 0,50 m mimo ostění; okna 0,55–0,70 m široká, horní hrana +9,40 m, dolní +7,30 m kromě snižovaných JV a JZ; chrlič 0,35 m ven, kreslený v řezu v pohledu. Podlaha 0,35 m; pod ní jsou tři nejnižší nášlapy (min. světlá výška 2,210 m). Bez statického posouzení. Souřadnice profilů a výsledky: [měření](d2/mereni-t1.log), [skript](d2/mereni-t1.py).

```bash
cd maps/nastroje
ETAPY=etapa4.py E4_MODULES=jadro,predhradi,jadro_patro,predhradi_patro,t1 \
  ~/.venvs/svicov/bin/python -B draw.py ../../work/007-hradby-teren/build/teren-c.excalidraw \
  ../../work/006-etapa-4/build/d2/v4-d2.excalidraw
```
