# Review f-2 — vnitřní schodiště Š1 (kolo 2)

Zkontrolováno: `maps/svicov-plan-v4-etapa4.excalidraw` (SHA-256 shodný s `build/f2/po.excalidraw`, 6 737 prvků), moduly `etapa4_jadro*.py`, `build-brief-f2.md`, `build/result-f2.md`, výřezy zblízka (přízemí RS 5 a 10, patro RS 6). Míry přepočítány ze souřadnic (33,33 px/m). Nic neopraveno.

## Výsledek: 0 blocking, 2 hurts, 2 minor

1. [hurts] Žlábek před prahem Š1 (`e4-sachta-zlab-*`) končí v prázdném nádvoří šipkou a nikam nevede — přízemí, x 431–442, y −817 — `result-f2.md` mluví o „vyústění na terénu −0,363 m“, ale ve výkresu žádné vyústění není (není jímka, brána, příkop ani odkaz na spád dvora). Ověřeno je jen dno žlábku ve 21 bodech podél něj, ne co je za koncem. Voda ze žlábku (a ze svodu, který ústí 1,7 m od prahu na vyšším terénu −0,169) se může zastavit v prohlubni u zdi, tj. problém z f-1 č. 5 se posunul o 3 m dál. Doplnit, kam žlábek odvádí (nebo že je to otevřený spád dvora a kam dvůr odvodňuje), a zapsat do ASSUMPTIONS.
2. [hurts] Popisek „schody do knih (předpoklad)“ (`e4-sachta-t`) leží ~3,7 m (124 px) od nejbližšího rohu šachty, v rohu mezi zdivem a obloukem dveří skladu, a nic neukazuje — přízemí, x 344–452, y −868…−833. Nejbližší prvek, ke kterému se čte, je blok zdi a oblouk jiných dveří, ne šachta. Totéž, co f-1 č. 1 řešilo v patře; přízemní popisek se neopravil. Přesunout k šachtě nebo doplnit odkazovou čáru.
3. [minor] Poklop kuchyňských schodů (`e4-p2-schody-poklop`) má 1,16 × 0,66 m, otvor 1,40 × 0,90 m — kolem poklopu zůstává pás 0,12 m, o kterém nic není (obruba? rám?). Poklop má držet kouř z kuchyně; bez zmínky obruby vypadá jako netěsný. Doplnit do legendy/result („rám otvoru 0,12 m“) nebo poklop zvětšit na otvor.
4. [minor] Popisky těsně u čar: „chodba 15,94 m²“ 0,10 m od `e4-p2-zdivo-lic-4-0`; „schody z nádvoří“ 0,13 m od čárkovaného obrysu šachty (`e4-p2-zem-sachta-0-0`); „žlábek od prahu“ 4 px (0,12 m) nad popiskem svodu. Nic nekříží, ale ve skutečném písmu Excalidrau mohou splynout.

## Kritéria (změřeno / ověřeno)

- Regrese v1–v3 `regrese-a.sh`: exit 0, všechny soubory OK (znovu spuštěno). Duplicitní id 0; `index` seřazené, žádný nekončí na `0`.
- S1 a svod pryč: žádná id `e4-s1*`/`e4-svod*`, žádný text „S1“ v modulech ani výkresu. Svod `e3-odtok-*` zpět; nic nevisí na zrušených prvcích (zbylé „věžička“ jsou etapa 3 / SZ křídlo, ne S1).
- Šachta Š1 (přízemí): kosodélník, vnitřní strana 59,34 px = 1,78 m, venkem 2,08 m, zeď 0,30 m; jižní stěna K3, západní dvorní zeď (obě stávající), severní a východní nové. Zapuštěná v koutě skladu, nelepí se zvenčí. Vstup jen dveřmi 0,79 m (kolmo 26,6 px = 0,80 m) z nádvoří, otevírání ven; do skladu dveře nejsou. Křídlo nic neprotíná kromě krytého žlábku (záměr). Zbytek zdiva u rohu 0,40 m (≥ 0,25 ✓).
- Schodiště: 21 stupňů, výška 4,053 / 21 = 0,193 m (≤ 0,20 ✓), podchod 12 × 0,193 − 0,20 = 2,116 m (≥ 2,0 ✓); běžná šířka od vřetene ≥ 0,6 m. Šipka stoupání a výstup na sever sedí s patrem.
- Patro: otvor Š1 = vnitřek šachty 3 497 px² = 3,148 m²; zábradlí z dvora a východu, severní hrana s výstupem 0,8 m; kuchyňský otvor 46,66 × 30,01 px = 1,40 × 0,90 m (1,26 m²), podchod 2,075 m ✓. Plochy: knihy 47,24 − 3,15 = 44,09 m² ✓ (popisek 44), chodba 17,20 − 1,26 = 15,94 m² ✓, ložnice 54,66 → 55 m² (otvor je celý v chodbě), sklad 33,15 m² ✓. Všechny popisky „bez otvorů“ a legenda `e4-p2-leg-plochy` to říká — f-1 č. 2 vyřešeno.
- f-1 č. 1, 3, 4 vyřešeno: „schody z nádvoří“ je v knihách východně od otvoru, „poklop“ mimo čárkovanou linii; příčina změny 46,92 → 47,24 m² je vysvětlená (0,317 m² překryvu S1 s pásem hrázděného převisu) a sedí s 47,23757 − 3,14756 = 44,09.
- Za vnější líc hradby nic nevyčnívá (šachta a otvory leží západně od zdivosti hradby v patře, nejbližší `e4-p2-hradba-lic` x ≥ 7 353).
- Překryvy text–text 0; text × čára 0 (vlastní kontrola shapely, bbox textů). České popisky; „(předpoklad)“ jen u `e4-sachta-t`, `e4-kuch-schody-t` (povoleno).
- Fyzická logika: šachta je zděná a otevřená jen do knih (kouř ze skladu/kuchyně se do knih nedostane jinak než přes zavřené dveře skladu, které k šachtě nevedou); poklop kuchyňských schodů uzavírá patro nad ohněm; chodba ke knihám vede jedinými dveřmi K3 v patře a šachtou ven. Voda: dvůr padá k prahu (1,9 %), žlábek ji chytá, ale konec odtoku není doložen (č. 1).
- Nebyla provedena nezávislá kontrola v nativním Excalidraw; preview rsvg je přibližný.
