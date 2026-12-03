# Brief d2 — strážnice T1 (K7)

Hotovo k revizi, **3/4 kritérií**. Výhled nevyhověl; po měření jsem podle [odpovědi mastera](answer-d2.md) dokončil výkres a návrh opravy, nikoli změnu dispozice kvůli výhledu.

## Výstupy

- `maps/nastroje/etapa4_t1.py` → [pracovní v4-d2](d2/v4-d2.excalidraw): půdorys +7,0 bez otočení a řez E–E′ v měřítku plánu, [rám výřezu](d2/misto.txt). Šest otvorů v obvodových stěnách, střecha do +13,0, dva chrliče mimo trasu ochozu.
- `maps/nastroje/etapa4_jadro_patro.py`: ř. 167–178 sdílený výpočet příčných prahů, ř. 325–327 nahrazují symboly `e4-p2-dv-t1-sever` a `e4-p2-dv-t1-jih`; ř. 350 upravuje jejich popisek `e4-p2-t-t1`. Ostatní geometrii c1 ani `etapa4.py` a odevzdané plány jsem neměnil.
- [Excalidraw – T1](d2/native-t1.png), [detail dvou symbolů c1](d2/native-c1-dvere.png): načteno všech 6540 prvků. Dva běhy shodné po bajtech, [SHA-256](d2/hashe-d2.txt); generátor prošel kontrolou unikátních ID a pořadí indexů. Bez commitu.

## Kritéria

1. **Ano.** Regrese v1–v3: [9/9 před](d2/regrese-pred.log), [9/9 po](d2/regrese-po.log); [výchozí otisk](d2/otisky-d2.txt).
6. **Ano.** Dveře na +7,0 mají oboje světlost 0,80 × 2,00 m, otevírají se dovnitř. Skutečná šířka koruny v ose je 1,051 m (sever) a 0,867 m (jih); obě nástupní plochy 0,80 × 0,50 m celé na koruně. Pás trasy 0,80 m má průnik se zdmi a se schodištěm 0,0000 m², bez nábytku. Strážnice 46,21 m² hrubá, 33,70 m² světlá po odečtení otvoru schodů.
7. **Ne.** Výsledky níže. Vjezd navíc zakrývá stávající patro c1.
8. **Ano.** V půdorysu a řezu jsou převzaté +3,80 / +7,00 m, rozdíl 3,20 m (odchylka 0,00 m); 15 stupňů po 0,2133 m, 14 nášlapů po 0,20 m a šířka 0,90 m podle c1. Výšky +10,0 a +13,0 z 006-A16 nejsou nové kóty c1.

## Výhled

Vzdálenost v metrech od paty po stejném výpočtu nejstrmějšího paprsku z oka +8,60 m: T1 přes parapet +7,30 (špaleta 0,50 m), v3 přes mezeru mezi zuby na +7,00 (0,30 m tloušťka parapetu sousedního zubu jako odstup). V obou případech oko 0,30 m za vnitřním lícem. Na východě není výšková dlaždice; počítáno z průsečíků s vrstevnicemi terénu 007, lineárně jen mezi nimi. `≤` je horní mez daná první vrstevnicí, nikoli naměřená přesná vzdálenost. Pro výhled do dvora je patou vnitřní líc.

| Strana | T1 | v3 | Zhoršení |
|---|---:|---:|---:|
| SV (proti sousední K05) | bez průsečíku ve vzorku | 3,645 | neurčeno |
| JV (K13) | 9,848 | 2,645 | **+7,204 m** |
| JZ (K13) | 6,001 | 2,668 | **+3,333 m** |
| vjezd (K05 dovnitř) | ≤ 10,298 | 2,964 | neurčeno |
| dvůr (K12 dovnitř) | ≤ 27,587 | ≤ 25,640 | neurčeno |
| G2 (K12 dovnitř) | ≤ 20,462 | ≤ 25,640 | neurčeno |

Na ose vjezdu po 0,10 m bylo výškově podloženo 103 vzorků. Otvorem k vjezdu z nich neprojde žádný paprsek, otvorem G2 projde 18, ale všechny protínají podlahu knih nad vjezdem v +3,8. Výpočet neprokazuje, že by žádný jiný bod mimo měřenou osu nebo neohraničenou část cesty nemohl být vidět.

**Návrh opravy:** snížit JV a JZ parapety na +7,00 a rozevřít špaletu tak, aby dolní účinná hrana byla jen 0,30 m od vnitřního líce: JZ pak přibližně +0,443 m proti v3, JV +0,539 m (ještě nevyhoví). Pro JV posunout či rozšířit otvor a znovu proměřit; na SV ani tato varianta v dané kolmici terén nezachytí, doporučuji změřit šikmý profil nebo posunout otvor k severnímu zlomu. Dohled na krytý vjezd vyžaduje samostatný pohled pod patro; samotná úprava ostění strop neodstraní. Změny nebyly nakresleny.

## Předpoklady a opakování

Pracovní detaily: stěna 0,50 m mimo ostění; okna 0,55–0,70 m široká, otvor +7,30 až +9,40 m, poloha dle stěn; chrlič 0,35 m ven, kreslený v řezu v pohledu. Podlaha 0,35 m; pod ní jsou tři nejnižší nášlapy (min. světlá výška 2,210 m). Bez statického posouzení. Souřadnice profilů a výsledky: [měření](d2/mereni-t1.log), [skript](d2/mereni-t1.py).

```bash
cd maps/nastroje
ETAPY=etapa4.py E4_MODULES=jadro,predhradi,jadro_patro,predhradi_patro,t1 \
  ~/.venvs/svicov/bin/python -B draw.py ../../work/007-hradby-teren/build/teren-c.excalidraw \
  ../../work/006-etapa-4/build/d2/v4-d2.excalidraw
```
