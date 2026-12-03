# Review e-1 (kolo 1): pohledy K8a–c, K9, drobnosti z d-3 a f-4

Reviewer, 3. 12. 2026. Nic jsem neopravoval. Zadání, `result-e.md`, kresba v4 (SHA-256 `a883f571…` shodný s README i `build/e/sha256.txt`), výřezy `build/e/*.png`, vlastní výřezy z SVG.

**Verdikt: přijmout, žádný blocking. 2× hurts (opravit v textu), 6× minor.**

## Kritéria 1–7

| # | Výsledek | Jak ověřeno |
|---|---|---|
| 1 | OK | `bash build/regrese-a.sh` exit 0. Všech 9 souborů v1–v3 OK. README řádky v1–v3 a jejich sha256 sedí se soubory (v2 jsem přepočítal). `git status` čistý. |
| 2 | OK, popisek počtu nesedí (hurts 1) | Výšky přepočteny ze souřadnic (měřítko 33,33 j./m; ±0 = y 10632): střecha C–C +11,28, okap +6,80, pravý konec střechy +9,44 (D–D), komín +12,10, T1 těleso +10,00 a hřeben +13,00, cimbuří +8,00, podlaha +3,80, okna +4,65…+6,25, průvlak +3,10…+3,45, pilíře 0,6 m. Všude ≤ 0,01 m. Segmentace polí odpovídá výřezu p2 (5 úzkých + 3/2/3/3 dělení dlouhých úseků). |
| 3 | OK | Střecha se zvedá nad +8,00 stejně jako v C–C. V pohledu K8a není vykreslen žádný prvek hradby, nic nepřesahuje vnější líc. |
| 4 | OK | Hash v4 v `maps/`, `build/e/sha256.txt` (2 exporty), README i `result-e.md` je `a883f571d963…`. Světlý i tmavý PNG v `maps/` mají stejný hash jako ve `build/e/`. |
| 5 | OK, s poznámkou (minor 4) | Světlý i tmavý náhled existují. Vlastní kontrola výřezů e4c-b-pozarni, e4c-b-strazce, e4b-ctitarna-komin-t, e4-p2-t-t1: žádný text nekryje čáru. Nové pohledy: žádný překryv. |
| 6 | OK | Seznam popisků je v `result-e.md`; Ramon ani zakázaný archiv se v plánu nevyskytují. „(předpoklad)“ jen `e4-sachta-t`, `e4-kuch-schody-t`; „(návrh)“ jen u `e4-dvur-odtok-t`. Slova „Předpoklady:“ v poznámkách `*-pozn` jsou nadpisy, ne pracovní značky. `y-t-knihovna` („knihovna, jižní konec“) je podědění z v3 (veřejná etapa 2), není tajemství: nechat. |
| 7 | OK | Oddíl „Nové předpoklady“ existuje, pokrývá a–e a f–f4. |

Duplicitní id: 0 (7018 prvků).

## Pohledy (zblízka)

- **K8a:** 16 polí, 11 křížových oken jednotné výšky 0,90 × 1,60 m, 9 konzol, žádná S1. Dveře Š1 **0,80 × 2,05 m** (kuchyně a sklad 1,08, dílna 0,90). Průvlak je zepředu 0,30 × 0,35 m nad středním pilířem, což souhlasí s navrhem (osa západ–východ). Terén sklad −0,48, vjezd −1,00 souhlasí s řezy.
- **K8c:** čítárna o 0,80 m výš než sklad (měřeno z obrázku ≈ 0,80). Požární zeď přečnívá obě střechy, komíny strážce a čítárny sedí na komínech v půdorysu. Průjezd 3,85 m. Štíty jsou schodovité, v dokumentaci jako předpoklad.
- **Odtok:** osa x = 428 je od hatchovaného bloku skladu 36 j. = **1,08 m**, ohyb se od f-4 přesunul jen o jeden bod ((44;−104) → (36;−112)). Nejmenší odstup celé osy od zdivo-lic ve v4 mi vychází **0,67 m** (`zdivo-lic-1-0`, builder 0,657 k okraji koruny), ≥ 0,6 m splněno. Popisek „krytý odtok (návrh) k vnitřní bráně“, odkaz nekříží cestu, v3 `e3-odtok-osa/hrot` skryté jen ve v4 (v3 beze změny, regrese OK).
- **T1 (d-3):** symbol i text 47° (skutečných 46,85°, souhlasí s 3,2 m / 15 × 0,20 m), kóta 2,21 m u nášlapu bez vynášení skrz zeď, „0,50 m“ pod měřítkem detailu, hnědá osa v legendě. Všechny čtyři body splněny.

## Hurts

1. **Počty v `result-e.md` neodpovídají kresbě.** Text říká „15 polí“ (K8a) a „deset křížových oken“ (K8b, kritérium 2). V kresbě je **16 polí** (17 sloupků) a **11 oken** (`kriz-5` až `kriz-15`; 3+2+3+3). Kresba souhlasí s dělením z c1, špatně je číslo v textu. Opravit v `result-e.md`, ať designer nepřenese 15/10 do ASSUMPTIONS.
2. **Pracovní číslo úkolu ve veřejných popiscích:** `e4-c5-kota-teren-vne-text` „terén po 007“ a `e4-c5-hradba` „hradba 007“. Čtenáři plánu nic neříká. Navrhuji „terén po zesílení hradby“ a „hradba“.

## Minor

1. V pohledu K8a je v ploše střechy samostatný čárkovaný kus cimbuří +8,00 (200 j. = 6 m, nad prostředními poli). Cimbuří je za střechou schované po celé délce, kousek navíc se čte jako viditelný prvek. Smazat, nebo kreslit celé a popsat u čáry.
2. „Š1“ v pohledu K8a nemá vysvětlení (jen v `e4-p2-t-sachta` „schody z nádvoří“, jinde „schody do knih (předpoklad)“). Doplnit u popisku např. „Š1 schody do knih“.
3. `result-e.md` říká „zbylých 51 zděděných překryvů“. Část jsou nové prvky v4 (`e4-c5-*`, `e4-p2-t-t1`, `e4-t1-plan-stair`, `e4b-*`, `e4c-b-*`), jen obálky popisků, vizuálně bez kolize. Zbývající slovo „zděděný“ opravit na „zbývající“.
4. Popisek „schody čítárny“ na půdorysu (`e4b-ctitarna-schody-t`) se dotýká světlé vrstevnice terénu (písmena „čí“). Čitelnost nenarušena, jen kosmetika.
5. K8c: pata čítárny leží v pohledu o ≈ 0,24 m výš než pata požární zdi vedle ní (skok čáry terénu, odhad z obrázku, nezměřeno). Pokud nejde o záměrný terén, srovnat; pokud ano, nechat.
6. `result-e.md` uvádí nový ohyb odtoku „(116; −241)“ v jiném souřadném systému než plán (v plánu je ohyb (428;−932) beze změny a posunut je až druhý bod). Připsat, o jaké souřadnice jde, ať se to dá přeměřit.

Nepřeměřoval jsem znovu délku 15,647 m ani spád 1,986–8,333 %. Z bodů osy v j. vychází 525 j. ≈ 15,8 m při 0,03 m/j. (builder počítá po terénu); rozdíl do 1 % beru jako způsob měření.
