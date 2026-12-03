# Review f-4 — vnitřní schodiště Š1 (kolo 4, ověření oprav)

Zkontrolováno: `maps/svicov-plan-v4-etapa4.excalidraw` (SHA-256 `53f16bfb…`, shodný s `build/f4/po.excalidraw`, 6 757 prvků), `build-brief-f4.md`, `build/result-f4.md`, rozdíl f3 → f4 po prvcích, výřezy odtoku, Š1 a patra (RS 1,3 a 4–7; `render.py` + rsvg, tedy přibližné, nativní Excalidraw nebyl k dispozici). Míry z 33,33 px/m. Nic neopraveno.

## Výsledek: 0 blocking, 0 hurts, 3 minor

1. [minor] Osa krytého odtoku se láme v bodě (428; −932) jen 0,44 m od rohu zdi skladu/hradby (`zdivo-lic-1-0`, bod 469; −938), pak vede 0,56–0,9 m od severního líce skladu. Brief f4 č. 2 chtěl odstup ≥ 0,6 m pro vpust a začátek (splněno: vpust 0,77–0,84 m, rýha 0,64 m, svislý úsek 428 px je od líce 459 px ≥ 0,9 m). Ohyb u rohu je ale o 0,16 m pod tou hodnotou a konec skluzu (876; −888) je 0,56 m od líce hradby (`zdivo-lic-2-0`). Jen do úvahy; návrh, neposuzuji stavbu.
2. [minor] Odkazová čára popisku „krytý odtok (návrh)“ (`e4-dvur-odtok-odkaz`, 1,81 m) kříží zelenou čáru cesty (`e-cesta`) a popisek leží 0,34 m od ní. Builder to sám uvádí. Čte se správně (modrý odkaz míří na čárkovanou trasu), jen to není čistá výtka k ničemu jinému. Text „branou u skladu / k vnitřní bráně“ používá dvě různá pojmenování brány; v přízemí je popsaná jen „vnitřní brána“, takže „brána u skladu“ si čtenář musí domyslet jako tutéž.
3. [minor] V3 prvek `e3-odtok-osa` + `e3-odtok-hrot` (modrá šipka svodu, x 405–470, y −700…−698) leží přes šrafované zdivo jižně od Š1. Po zrušení S1 to nic nevisí, ale šipka čtená přes zeď působí jako voda ve zdivu (v3 je zmrazená, výkres ji nemění; stejně tak bylo v f3). Doporučuji do úvahy při další etapě (popisek „svod obou střech“ ji zakrývá jen částečně).

## Kritéria (změřeno / ověřeno)

- Rozdíl f3 → f4: jediné změněné prvky `e4-dvur-{odtok-t, vpust, kryty-odtok, spad-0/1, spad-hrot-0/1}`, `e4-p2-schody-poklop-t`, `e4-p2-leg-poklop`, nový `e4-dvur-odtok-odkaz`; ostatních 1 071 rozdílů je jen přečíslování `index` po vložení nového prvku. Geometrie Š1, dveří, schodů, otvorů, hradby beze změny, takže platí měření z f-2/f-3 (21 stupňů × 0,193 m, podchod 2,116 m; plochy sklad 33,15, knihy 44,09, chodba 15,94, ložnice 55 m²; kuchyňský otvor 1,40 × 0,90 m).
- S1 a svod pryč: žádná `id` `e4-s1*`/`e4-svod*`, žádný popisek „S1“. Nic nevisí na zrušených prvcích. Šachta Š1 zděná, zapuštěná do budovy, vstup jen z nádvoří (výřez Š1 znovu zkontrolován, dveře se otevírají bez kolize).
- Regrese v1–v3 `regrese-a.sh`: exit 0, znovu spuštěno. Duplicitní id 0; `index` seřazené, žádný nekončí na `0`.
- Č. 1 (popisek): nový popisek je modrý a odkaz míří přímo k čárkované trase (odstup 0,05 m od textu), „G1/G2“ v přízemním popisku už nejsou. Ve výkresu zbývá „G2“ jen v patře („zeď G2 s dveřmi“, existující popis).
- Č. 2 (odsazení vpusti): vpust (střed 428; −852, poloměr 5 px) od líce zdi skladu 0,77 m (builder 0,84 m), svislý úsek trasy x = 428 je 0,93 m od líce; trasa a obě povrchové větve jsou přepojené do posunuté vpusti. Obě větve (1,05 m, 4,49 m) končí přesně ve vpusti, souvislé. Trasa neprotíná žádnou čáru zdiva (jediné průsečíky: zelená cesta a dvě hnědé vrstevnice terénu).
- Spád: kryté dno 15,48 m (přeměřeno z bodů), skluz 2,12 m (součet 17,60 m); nejmenší sklon 1,986 % ≥ 1,95 %, dno 0,07–0,18 m pod povrchem, z −0,413 m. Logika spádu sedí; nic nestoupá. Stále platí, že konec odtoku vyúsťuje podél cesty a že příkop za branou není doložený (označeno „(návrh)“, do ASSUMPTIONS zapsat při schválení).
- Č. 3 (délky): `result-f4.md` (15,48 + 2,12 m) = výkres (15,48 m / 2,12 m). Sjednoceno.
- Č. 4 (patro): „poklop“ 0,272 m od čáry (≥ 0,25), `e4-p2-leg-poklop`/`e4-p2-leg-plochy` od sebe 0,36 m, od čar 0,7–1,0 m. Překryvy ohraničujících rámečků změněných popisků s jinými texty: 0; celkem 549 textů.
- Za vnější líc hradby nic nevyčnívá. Zbylé „(předpoklad)“ jsou jen u `e4-sachta-t`, `e4-kuch-schody-t` a starších popisků (v pořádku). České popisky.
- Fyzická logika: voda ze svodu a žlábku jde do vpusti 0,8 m od základu, krytým dnem mimo kolizi se zdivem do vnitřní brány a otevřeným skluzem ven; kouř ze skladu do knih přes zavřené dveře Š1 beze změny; pohyb lidí (vstup do Š1 z nádvoří, dveře skladu) nezablokován.
