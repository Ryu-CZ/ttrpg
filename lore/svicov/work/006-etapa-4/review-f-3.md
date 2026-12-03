# Review f-3 — vnitřní schodiště Š1 (kolo 3)

Zkontrolováno: `maps/svicov-plan-v4-etapa4.excalidraw` (SHA-256 `bbb50d7f…` shodný s `build/f3/po.excalidraw`, 6 756 prvků), `build-brief-f3.md`, `build/result-f3.md`, rozdíl f2 → f3 po prvcích, výřezy přízemí/odtoku/patra (RS 1,4–4). Míry z 33,33 px/m. Nic neopraveno. Nativní Excalidraw nebyl k dispozici, výřezy jsou z `render.py` + rsvg (přibližné).

## Výsledek: 0 blocking, 2 hurts, 4 minor

1. [hurts] Popisek „krytý odtok G2 → G1 (návrh)“ (`e4-dvur-odtok-t`, x 404–510, y −1056…−1024) leží ~2 m nad nejbližším bodem čárkované trasy (472, −956) a nemá odkazovou čáru; nejblíž je zelená cesta (0,56 m). Čte se spíš k cestě než k odtoku. Zkratky „G2“ a „G1“ nejsou v přízemí nikde vysvětlené (G2 jen v patře „zeď G2 s dveřmi“, G1 jen v legendě terénu). Přidat odkaz, nebo popisek přisunout k trase, a rozepsat „vnitřní brána“.
2. [hurts] Krytý odtok začíná i vede 2,2 m svisle (x 456, y −852…−932) 0,10–0,25 m od západního líce zdi skladu (líc x 459–469) — voda ze svodu a žlábku se sbírá přímo u základu zdi a vpust je v rohu zdi, jen 0,15 m od ní. Pro vodu u základu a pro čištění vpusti je to špatné místo; šlo by ji odsadit na západ aspoň o šířku kryté rýhy (0,5 m +). Posuzuji logiku umístění, ne stavbu.
3. [minor] `result-f3.md` uvádí krytý úsek 16,10 m + skluz 0,87 m; ve výkresu má kryté dno 14,85 m (`e4-dvur-kryty-odtok`) a skluz 2,10 m (`e4-dvur-skluz`). Součet sedí (16,95 vs 16,97), dělení ne. Sjednat text nebo výkres.
4. [minor] Voda se na konci stejně vrací na cestu: výtok leží vedle zelené cesty a šipky v předhradí vedou po její východní straně. Návrh to sám říká („bez doloženého příkopu za branou“), ale do ASSUMPTIONS ještě nezapsáno (soubor `ASSUMPTIONS` v repozitáři není, návrh je jen v `result-f3.md`). Doplnit při schválení.
5. [minor] Popisek „poklop“ v patře (`e4-p2-schody-poklop-t`) 0,18 m od čárkovaného obrysu schodů, `e4-p2-leg-poklop` a `e4-p2-leg-plochy` 0,24 m od sebe — pod požadovanými 0,25 m (brief f3 č. 4 jmenoval jen tři popisky, ty jsou splněné: 0,256 / 0,283 / 0,85 m).
6. [minor] Poklop kuchyňských schodů: pás 0,12 m je teď v legendě („dosedá do rámu širokého 0,12 m“) a výkres má plný otvor + čárkovaný poklop, takže čitelné. Ověřeno, jen poznamenávám, že rám v plánu sám popsán není.

## Kritéria (změřeno / ověřeno)

- Regrese v1–v3 `regrese-a.sh`: exit 0, 9/9 OK (znovu spuštěno). Duplicitní id 0; `index` seřazené, žádný nekončí na `0`.
- S1/svod pryč: žádná id `e4-s1*`/`e4-svod*`, žádný text „S1“; `e3-odtok-t` zkrácen na „svod obou střech“ (v3 soubory nezměněny). Nic nevisí na zrušených prvcích.
- Změny f2 → f3 jen: popisky `e4-sachta-t` (+ nový `e4-sachta-odkaz`), `e4-sachta-zlab-t`, `e3-odtok-t`, nová `e4-dvur-*`, `e4-predhradi-spad-*`, `e4-p2-leg-poklop`; geometrie Š1, dveří, schodů, otvorů nezměněna. Proto platí měření z f-2: Š1 zděná, zapuštěná, vstup jen z nádvoří, 21 stupňů × 0,193 m, podchod 2,116 m; plochy knihy 44,09, chodba 15,94, ložnice 55, sklad 33,15 m²; kuchyňský otvor 1,40 × 0,90 m. Dveře Š1 i skladu se otevírají bez kolize; křídlo Š1 překrývá jen kryté žlábek (záměr).
- f-2 č. 1: odtok je nyní dokreslen (vpust → kryté dno podél severní stěny skladu → mezi křídly vnitřní brány → skluz → šipky v předhradí). Trasa neprotíná žádnou čáru zdiva (test průsečíků: jediný průsečík je hnědá vrstevnice terénu), a prochází otevřeným průchodem. Spád 1,95 % / 64 % je návrh, označený jako „(návrh)“.
- f-2 č. 2: „schody do knih (předpoklad)“ má odkaz na severní líc Š1, nic nekříží (odkaz se dotýká jen vlastního popisku). Č. 3 a 4 splněné viz výše.
- Za vnější líc hradby nic nevyčnívá (odtok končí ~1,5 m západně od paty hradby, hradba v patře beze změny).
- Překryvy text–text 0; text × čára kromě odkazu 0. České popisky; „(předpoklad)“ jen u `e4-sachta-t`, `e4-kuch-schody-t` (a starší popisky v0–v3, v pořádku). Výřezy zblízka patra: zábradlí, poklop, otvor čitelné.
- Fyzická logika: šachta zděná, kouř ze skladu do knih jen přes zavřené dveře; voda ze dvora jde žlábkem do vpusti a krytým odtokem ven mimo hradbu (č. 2 výše: umístění u základu; č. 4: konec odtoku).
