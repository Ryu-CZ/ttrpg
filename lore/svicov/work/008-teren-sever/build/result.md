# 008 — severní svah u paty hradby

**Příčina.** Výřez skutečné v3 [světlý](pred-sever.png) / [tmavý](pred-sever-dark.png) ukazuje stejný prázdný pás jako [screenshot uživatele](../uzivatel-prazdno-sever.png). [Diagnóza](diagnoza.md) jej našla ve výškovém poli: mělké severní rameno původního kopce kolem +10 zachovala výšková ochrana odkopu 007. Ořez posunul měřené průsečíky nejvýš o 0,01 m; neměnil se.

**Oprava.** Pouze v `hill=1`: po výpočtu kopce se mělké rameno seřízne klesajícím profilem se zaoblením K05/K06. Profil přechází do původního spodního svahu; silnější vyhlazení na západě spojuje vrstevnice i na styku K06/K07. Oba vyhlazovací doběhy mají parametr 15 m a na východě se vymezující hranice stáčí ven od G1. Tam změna přirozeně vyhasíná dříve, jakmile je původní terén pod profilem odkopu. Pole v předhradí, bezprostředním okolí G1/K13, na cestách, v zahradě a v korytě zůstalo beze změny. Hradby ani stavby se nepřekreslovaly; v řezech a pohledu se aktualizuje zemní čára a s ní viditelná část paty či zdiva.

## Měření terénu

Číselné výšky jsou výškové kroky (pracovně 1 krok ≈ 1 m). [Profily a kontrola 159 211 uzlů](mereni.txt): 12 normál po nejvýše 2,73 m; navíc po 100 normálách na každý úsek. Spád je měřen v posuvném metrovém okně; (R) z bodů na bisektoru a ±0,75 m na mřížkové izolinie jako v 007.

- Téměř rovné úseky dlouhé až 3,10 m v prvních pěti metrech od paty zmizely na všech 12 profilech. První vrstevnice je nyní 0,28–0,99 m od paty (předtím až 5,74 m). Na husté sadě normál vyšel nejmenší metrový spád 0,540 m/m (K05) a 0,646 m/m (K06).
- Poloměr v rohu K05/K06 je na hladinách +4 až +9 přibližně 16,8 m. U K06/K07 jsou horní vrstevnice +9 a +10 těsnější (R 6,49 a 5,84 m); zůstávají nad 5 m.
- Odkop změnil 5 621 uzlů; maximum je 5,063 m vně hradeb, bez navážky. Test odtoku nenašel žádné prohloubení bezodtokého místa. Nezměněné je i jádro za patou a terén mimo vymezený svah.

## Etapa 4: stejný postup před a po

[Výpis před](kontrola-pred.log), [výpis po](kontrola-po.log). D–D odebírá výšku z přesné mřížky, c2 ze vzorků pod převisem; výhled T1 znamená nejbližší viditelnou zem od vnější paty podle průsečíků s vrstevnicemi (metodika 006, bez extrapolace).

| Kontrola | Před | Po |
|---|---:|---:|
| D–D, minimum pod průvlakem (limit 4,00 m) | 4,0163 m | 4,0163 m |
| D–D, minimum pod trámy | 4,2015 m | 4,2015 m |
| Stáje pod schodnicí (limit 2,40 m) | 2,7241 m | 2,7241 m |
| c2 čítárna (limit 2,20 m) | 2,2434 m | 2,2434 m |
| c2 severní sklad | 2,4231 m | 2,4231 m |
| c2 jižní sklad | 2,7092 m | 2,7092 m |
| T1 SV, kolmý profil | 9,017 m | 9,017 m |
| T1 SV, nejlepší profil +18° | 8,931 m | 8,931 m |
| T1 JV | 2,588 m | 2,616 m |
| T1 JZ | 2,890 m | 2,890 m |

Srovnávací profil z K05 ve v3 vychází 3,645 → 3,652 m, tedy výhoda T1 SV činí 5,286 → 5,279 m. JV proti referenci v3 K13: −0,056 → −0,029 m; JZ: +0,222 m beze změny. Žádné otvory ani kamenné konstrukce se neposouvaly.

## Vizuální a regresní kontrola

- Stejný detail v3 při RS 1,4 [po, světlý](po-sever.png) / [po, tmavý](po-sever-dark.png); [celé hradby](po-hradby.png) a [tmavá varianta](po-hradby-dark.png) při RS 0,6. Vrstevnice vedou k patě a prázdný pás před hradbou zmizel.
- Všechny čtyři mapy otevřeny v nativním Excalidraw (494 / 981 / 5 160 / 6 707 prvků). Detail v3 [před](native-pred.png) / [po](native-po-v3.png), [v4 po](native-po-v4.png). 
- [Rozsah změn podle ID](porovnani-map.txt), [reprodukce v1–v4 před opravou](reprodukce-pred.txt), [druhá kresba v1–v4 z terénu po opravě](opakovani-po.txt), [starší režimy a v1 bez `ETAPY`](regrese.log), [otisky dosavadních map a náhledů](otisky-pred-koncem.log). Žádný zápis do `maps/` ani do README. 

## Předání

- [Odevzdání](odevzdani/): v1–v4, pro každou Excalidraw, světlý a tmavý PNG, názvy shodné s `maps/`. [SHA‑256 všech 12 souborů](otisky-po.txt).
- [Patch generátoru](generator-008.patch), [odstavec do README](README-008.md), [přepočtený terén](teren-s.excalidraw) a [mřížka](mrizka-008.npy). Z kořene Svícova lze patch ověřit `git apply --check work/008-teren-sever/build/generator-008.patch`.
- Reprodukce do `build/`: `python3 priprav.py` ([priprav.py](priprav.py), před aplikací patche), `~/.venvs/svicov/bin/python -B generuj-teren.py`, `bash dokonceni.sh`. Po převzetí aktualizovat v README otisky a stávající kopie v1/v2 podle 007d.
