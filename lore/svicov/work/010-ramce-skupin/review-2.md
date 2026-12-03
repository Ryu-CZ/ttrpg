# Review 010a-2 (ověření oprav po review-1)

Zkoumáno: `maps/svicov-plan-v4-etapa4.excalidraw`, sha `75ec0a62…3612`, HEAD e8a591d. Výsledek: **0 blocking, 1 hurts, 3 minor**. H1, H2, M3 a M4 z review-1 jsou opravené. Nic jsem neopravoval.

## Hurts

**H1. Druhý hlavní titulek (size 24, bez čísla) ve dvou rámech.** Čtenář ho vezme za nový náhled a čeká další číslo.
- `e4-t1-frame` (4.3): „T1 · řez E–E′ (jihozápad–severovýchod)“, size 24, x +960, y +68 od rámu.
- `e4c-ramec` (4.5): „Patra předhradí“, size 24, x +624, y +24.

Obě jsou stejný případ jako dřív Detail stájí (M3 z review-1). Návrh: stejná úprava jako u detailů (size 14,4 nebo písmeno A./B. jako v 3.5), případně číslo 4.3a / 4.5a. Opravu rozhoduje master (mění se v `etapa4_t1.py` a `etapa4_pohledy.py`, ne v hooku).

## Minor

**M1. Detail stájí (`d-staje-title`, size 14,4) má pod sebou podtitul „Samostatný řez, průchod u stájových dveří; jih vpravo.“ size 16,8.** Podtitul je větší než titulek, hierarchie je obrácená. Jinde (detail v 3.3, části A–D v 3.5) mají titulek i podtitul 14,4.

**M2. Odkazy v textu jdou přes písmena řezů, ne přes čísla náhledů.** „C–C“ (4.2, `e4-pohled-dvur-roof-t` v 4.4), „B–B“ (3.6, `e4-c5-legenda-predpoklad` v 4.2), „viz řez štítem“ (`c-t-jih`, ve skutečnosti „Detail: jižní štít, svislý řez“). Čtenář musí řez najít podle písmena; číslo 3.6 mu neřekne nic. Navíc písmeno části „D.“ v 3.5 a řez „D–D“ v 4.6 jsou různé věci. Žádný rozpor, jen zdržení.

**M3. Prázdná místa pod sloupci v etapě 3.** Knihovna končí y 80 (c), Věžička y −556 (k), SZ křídlo y −1432 (w), Rychta y 1936 (y); rám skupiny sahá do 2016. Pod sloupci Knihovna a Věžička zbývá 1,9 a 2,6 tis. j. prázdna, rám bez popisku. Oko tam hledá další náhled. Pořadí čtení to nenarušuje; jen se dá rozhodnout, zda tam něco přijde (rejstřík, legenda).

## Ověřeno

Skript `…/scratchpad/c2.py` (nezávislý, jiný než v review-1):
- **Počty a ID:** 7026 prvků, ID unikátní, indexy striktně vzestupné. Oproti f233902 (HEAD~2) stejné ID; změněno 2308 prvků: 2071 posunu x +112 (q,w,x,y), 234 x +56 (s,k), 1 titulek `j-titul` (C→D), `d-staje-title` (size 14,4), body rámu skupiny 3. Žádná jiná vlastnost se nezměnila.
- **Mapa:** 1567 prvků mimo rámy, beze změny proti f233902 i před-010a v4 (5932985), vlastnost po vlastnosti. Oproti 5932985 ubylo jen `g-ramec`, `j-ramec`, přibylo 6 (5 rámů skupin a `e4-skupina-m-t`).
- **Rámy:** 18 náhledů, 5 skupin. Sloupce etapy 3: s,k x 3856; q,w,x,y x 5476 (jako v briefu). Rám skupiny 3: x 2156…7064, šířka 4908, okraje k náhledům přesně 80 ze všech stran; stejně ostatní skupiny a mapa. Plátno −992…7064 × −4528…6805.
- **Každý prvek celý v jednom rámu:** 0 prvků přes hranu, 0 ve více rámech, 0 mimo náhledy kromě mapy (1567; nadpisy skupin a mapa leží v mapě nebo v čáře skupiny).
- **Mezery:** skupiny min. 128; podskupiny 112: Knihovna|Věžička (r–s, c–k) 112, Věžička|SZ (s–q) 112, SZ|Rychta (w–x) 112; uvnitř sloupců 56 (r–u, u–c, s–k, q–w, x–y); v etapě 4 řada 1 → řada 2 podle tabulky; náhledy min. 56. Nadpis k cizímu rámu: min. 88 (Etapa 4 → mapa, Půdorys → skupina 0–1), jinde ≥ 168.
- **Čísla:** 0.1, 2.1, 3.1–3.9, 4.1–4.7 všechna jednou; pořadí zleva doprava a shora dolů souhlasí s číslováním (etapa 3 po sloupcích Knihovna 3.1–3.3, Věžička 3.4–3.5, SZ 3.6–3.7, Rychta 3.8–3.9; etapa 4 řada 1 4.1–4.4, řada 2 4.5–4.7). Mimo náhledy a mapu nejsou žádné popisky.
- **Části v 3.5:** A., B., C., D. jednou, žádná dvojice „C.“, titulek D size 14,4. V textu žádný odkaz „část C/D“.
- **Regenerace:** `ETAPY=etapa4.py draw.py` → sha `75ec0a62…3612`, shodný s HEAD. `regrese-a.sh` rc 0 (v1–v3 OK). Rerender PNG RS=0,6 světlý i tmavý bajtově shodný s `maps/*-nahled*.png`.
- **README:** sha `75ec0a62…3612` je v řádku 14 (1×), starý `a16d8bee` nikde; řádky 14 a 190 zmiňují rámy skupin, nadpisy, číslování i sloučení g a j (M4 opraveno).

Zrakem (RS=1,2 výřezy, celek 12 %):
- **Nadpis „Etapa 3“:** čitelný, čára v mezeře symetrická, nepřeškrtává text; od horní hrany r-ramce 40 j., od mapy je skupina 3 vzdálená 356 j. Styk s mapou čistý.
- **3.5 část D:** titulek „D. Řez schodištěm věžičky“ i rozvinutý řez jsou uvnitř rámu k, vzdálenost k části C je zřejmá.
- **Detail stájí (d):** titulek malý, ale viz M1.
- **Celek:** Knihovna | Věžička | SZ | Rychta se poznají podle mezer i bez čtení čísel; tři úrovně rámů nikde nejsou (skupina → náhled, žádný třetí rám).
- Neprověřeno okem: tmavý režim (jen bajtová shoda s PNG; nic se v něm nezměnilo proti review-1).
