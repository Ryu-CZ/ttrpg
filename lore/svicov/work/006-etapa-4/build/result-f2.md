# 006 f2 — opravy po review-f-1

[Excalidraw](f2/po.excalidraw) · [detail přízemí](f2/detail-prizemi.png) · [výřez patra](f2/detail-patro.png)

„Schody z nádvoří“ jsou v knihách východně od otvoru Š1, „poklop“ vlevo od kuchyňského otvoru. Popisky a legenda patra uvádějí čisté plochy bez otvorů. Posunul se i popisek svodu o 0,24 m, aby do něj nezasahoval žlábek; vyústění zůstalo na místě.

## Měření před a po

| Kontrola | f | f2 |
|---|---:|---:|
| Světlý podchod Š1, 21 výšek | 2,116 m | 2,116 m |
| Dveře Š1 / výstup v zábradlí | 0,80 / 0,80 m | beze změny |
| Otvor Š1 / kuchyňský otvor | 3,148 m² / 1,40 × 0,90 m (1,26 m²) | beze změny |
| Podchod pod hranou kuchyňského otvoru | 2,075 m | 2,075 m |
| Sklad v přízemí | 33,15 m² | 33,15 m² |
| Knihy nad skladem, bez otvoru | 44,09 m² | 44,09 m² (popisek 44 m²) |
| Chodba | 17,20 m² s otvorem v popisku; čistých 15,94 m² | 15,94 m² bez otvoru v popisku |
| Ložnice | 54,66 m² | 54,66 m² (popisek 55 m²); otvor leží celý v chodbě |

**Odkud se vzalo 46,92 → 47,24 m²:** starý kruhový obrys S1 nezasahoval do přízemního `SK_IN` (0 m²), ale překrýval **0,31684 m² podlahy patra**, protože `room_s` zahrnuje i pás hrázděného převisu. Výpočet před f tento průnik odřízl (`room_s.difference(E4_S1_OUTLINE)`): 47,23757 − 0,31684 = 46,92073 m². Základní polygon se nepřekreslil; po odstranění starého ořezu se místo něj odečítá otvor Š1: 47,23757 − 3,14756 = 44,09001 m².

## Odvodnění Š1 — návrh záznamu pro ASSUMPTIONS

- Bilineární odečet z mřížky 007b mimo severní dlaždici 008, vztažený k `Z_REF` terénu 008: v ose dveří těsně venku **−0,2529 m**, v 0,5 m **−0,2432 m**, v 1 m **−0,2339 m**. Dvůr tedy na posledním metru **padá k prahu asi 1,9 %**. Terén u bodu `OUTLET` je −0,1688 m; střed značky vyústění leží 1,91 m od prahu.
- Před prahem navržen kamenný sběrný žlábek široký 0,20 m, dlouhý 3,18 m, s odtokem k severu a od fasády. Dno od −0,310 m k vyústění na terénu −0,363 m (asi 1,7 %); proti modelu ověřeno ve 21 bodech. V dosahu křídla je štěrbinový kryt v rovině dlažby. Malá vydlážděná podesta dostane místní spád od prahu ke žlábku; povrch podesty ani průtočnost nejsou v terénním modelu ověřené. Původní svod zůstává.

[Strojová kontrola](f2/overeni.log): 0 překryvů text–text, upravené popisky bez křížení čar, otvory nezměněny. Dva exporty se shodují ([SHA-256](f2/sha256.txt)); [regrese v1–v3](f2/regrese.log) 9/9, exit 0. Publikovaný v4 nepřepsán.
