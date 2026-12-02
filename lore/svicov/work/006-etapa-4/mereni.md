# 006 — nezávislé měření pro etapu 4

Z pěti položek **2 sedí, 3 mají odchylku**. Cesta projde kolem obou pilířů s požadovanou vůlí; odchylka u cesty je v poloze osy na dvorním konci vjezdu.

| Položka | Návrh | Změřeno | Rozdíl | Jak změřeno |
|---|---:|---:|---:|---|
| 1. Vjezd, x = 125 / 150 / 170 | 7,35–7,47 m | 7,47 / 7,38 / 7,36 m | v rozsahu | Svislé řezy v půdorysu: severní líc osamělé zdi o tl. 0,36 m → jižní líc severní hradby z `MAIN`. |
| 2. Cesta – severní okraj od zdi | — | 2,75–3,58 m | — | Severojižně v souběhu se zdí, x = 118,82 až 175,00; obálka `ROAD_PTS` odsazená o 1,00 m kolmo k ose. U x = 121 a 150 je okraj 2,86 a 3,58 m od zdi. |
| 2. Cesta – osa od zdi | 2,00–2,50 m | 1,69–2,57 m | **!** −0,31 / +0,07 m | Stejný úsek, bez odsazení. Minimum je v průsečíku osy s prodlouženým dvorním lícem skladu (x = 118,82); měření na straně G2 končí s osamělou zdí. |
| 2. Cesta – vůle pilíře x = 121 | 0,80–1,30 m; požadavek ≥ 0,50 m | 1,34 m | +0,04 m nad odhadem; +0,84 m nad minimem | Nejkratší vzdálenost od celého čtverce 0,60 × 0,60 m k obálce cesty. Střed 4,60 m přímo na sever od líce zdi při daném x; strany pilíře rovnoběžné s osami plánu. |
| 2. Cesta – vůle pilíře x = 150 | 0,80–1,30 m; požadavek ≥ 0,50 m | 0,69 m | −0,11 m pod odhadem; +0,19 m nad minimem | Stejný postup. Rozdíl nad požadovaným minimem je bezpečnostní rezerva, ne odchylka od odhadu. |
| 3. Sklad – čistá plocha | 37,50 m² | 37,63 m² | +0,13 m² | Z `SK_IN` (43,51 m²) odečten sjednocený půdorys podpory 0,50 m u východního zdiva a přizdívky 0,40 m na jižním líci osamělé zdi, bez dvojího odečtu rohu. |
| 4. S1 – od kliky rumpálu | 1,60 m | 1,33 m | **!** −0,27 m | Vzdálenost středu S1 od celé lomené čáry kliky minus poloměr S1. |
| 4. S1 – od obruby studny | 1,90 m | 0,89 m | **!** −1,01 m | Vzdálenost střed–střed minus oba poloměry; studna z `WELL_C`, `WR_O`. |
| 5. Střecha – kuchyně, nejužší řez | +10,70 m | +11,09 m | **!** +0,39 m | Vodorovná hloubka 6,59 m od dvorního líce přízemí k líci vyzdívky, kolmo na místní dvorní líc. S přesahem 0,85 m a stoupáním 30° od okapu +6,80 m. |
| 5. Střecha – kuchyně, nejširší řez | +10,70 m | +11,14 m | **!** +0,44 m | Stejný postup; hloubka 6,66 m. |
| 5. Střecha – sklad, nejvyšší řez | +11,30 m | +11,23 m | −0,07 m | Stejný postup, hloubka 6,82 m po dvorní líc podpory. |

Návrhové hodnoty: `navrh.md` § 1, 3, 4 a 7; odhady vůle a plochy také `work/ASSUMPTIONS.md` (006-A7). **!** označuje odchylku přes 0,20 m nebo 2,00 m²; u položky 2 je zahrnut i číselný odhad polohy osy, pro severní okraj samostatný návrhový údaj není.

- **S1:** střed (98,90; −178,92) j. je průsečíkem obou dvorních líců odsazených o 1,60 m do dvora. Kruh se dotýká obou skutečných úseků, ne jen jejich prodloužení.
- **Střecha:** hlavní hodnoty jsou k zadanému líci zadní zdi, tj. k líci vyzdívky/podpory obrácenému do místnosti. Kdyby horní hrana měla ležet až na protějším líci zdi tl. 0,50 m, přibylo by 0,29 m: kuchyně +11,38 až +11,43 m, sklad +11,52 m (**!** +0,22 m vůči +11,30).
- **Reprodukce:** z `maps/nastroje` spusť `~/.venvs/svicov/bin/python -B ../../work/006-etapa-4/mereni/mereni.py`. Skript přes `runpy` spouští `draw.py` s `ETAPY=etapa3.py` a ukládá kopii plánu pouze do `mereni/`. Pracovní kopie je bajtově shodná s `maps/svicov-plan-v3-etapa3.excalidraw` (`cmp`, SHA-256 `bdb6c12d3f1207659ad75b860e89a602c18992a482edc72082c51999a01ff7f6`).
