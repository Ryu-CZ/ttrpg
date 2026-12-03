# Review 010a-1 (v4: rámy skupin, číslování, sloučení g→c a j→k)

Zkoumáno: `maps/svicov-plan-v4-etapa4.excalidraw` (sha `a16d8bee…e563`, HEAD f233902), `maps/nastroje/etapa4_rozlozeni.py`. Výsledek: **0 blocking, 2 hurts, 4 minor**. Kontrolní seznam 8.10 je splněn až na dva body v „hurts“.

## Hurts

**H1. Dvě části „C.“ v rámu k (3.5).** `k-c-titul` zní „C. rozvinutý řez po výstupní čáře: z ochozu po podlahu nadstavby“ a sloučený `j-titul` „C. Řez schodištěm věžičky“. V jednom rámu jsou tedy dvě části C (A, B, C, C). Builder zadání splnil doslova (8.9 bod 4), chyba je v zadání: 8.4 počítá „A, B, C jako dnes“ a pak dává j písmeno C. Odkaz „část C“ je nejednoznačný. Navrhuji písmeno D (nový titulek „D. Řez schodištěm věžičky“, size 14,4). Doporučuji upravit i `navrh.md` 8.4/8.9.

**H2. Podskupiny v etapě 3 nejsou odděleny mezerou.** Sloupce Knihovna / Věžička / SZ křídlo leží na 56 j. (stejná mezera jako uvnitř sloupce). Mezeru 112 má jen Rychta (w–x) a v etapě 4 řada 1 → řada 2. Na PNG je vidět, že hranice Knihovna | Věžička | SZ křídlo se pozná jen z čísel a jmen v titulcích; checklist 8.10 („podskupiny jsou oddělené mezerou“) to neplní. Poloha odpovídá tabulce 8.8, takže jde o chybu zadání, ne buildera. Oprava by posunula sloupce o 56 j. (celek +112 j. do šířky; dopad na obal 7944 → 8056).

## Minor

**M1. Mezera v čáře nadpisu je v PNG nesymetrická.** Šířka textu je odhad (`text_el`, 0,55 × size); rsvg vykresluje užší písmo než odhad. Levá mezera je 16 j., pravá 18–45 j. (nejvíc „Etapa 0–1“ a „Etapa 2“). Čára text nepřeškrtává. V Excalidrawu s fontem 5 může být šířka jiná; nepotvrzeno.

**M2. Úzké okraje obsahu ve starých rámech** (z 009, nezhoršeno): y-ramec vpravo 5 j., t1 vpravo/dole 21/17, e4c vlevo/nahoře/vpravo 24, p2 vlevo 16. Žádný prvek rám nepřetíná; pravidlo obsah + 56 platí jen pro zmenšené rámy (a ty ho splňují, kromě e4c a p2 vlevo, kde tabulka 8.8 dává rozměr bez okraje).

**M3. Detail stájí v d (4.6)** má titulek size 24, stejný jako titulek rámu, a vypadá jako druhý hlavní titulek. Pravidlo 8.4 bod 2 chce u detailu 14,4. Mimo kritéria 010a (týká se jen g a j); do 010b.

**M4. README** (řádek 14 a 190) uvádí nový sha, ale popis v4 nezmiňuje rámy skupin, nadpisy ani sloučení g/j.

## Ověřeno

Skriptem (`/tmp/claude-1000/s/469086545307/scratchpad/c1.py`, nezávisle na `build/overeni.py`):
- Počet 7026, ID unikátní, indexy unikátní a vzestupné; indexy starých prvků beze změny. Oproti předchozí v4 (HEAD~1) ubyly přesně `g-ramec`, `j-ramec`, přibylo 6 (5 rámů skupin + `e4-skupina-m-t`).
- 18 rámů náhledů přesně podle 8.8 (poloha i rozměr); 5 rámů skupin přesně podle tabulky 8.8; obal plátna (−992, −4528)–(6952, 6805).
- Mapa: 1567 prvků vně rámů, žádný změněn (x, y, index, vlastnosti); obal (−912, −1832)–(1720, 3524).
- Každý prvek (obal bodů čar) je celý v právě jednom rámu náhledu nebo je mapa; žádný nepřesahuje hranu. g (139 prvků) a j (45) jsou celé uvnitř c a k; žádný sirotek ve staré poloze.
- Mezery: rámy skupin min. 128; nadpis k cizímu rámu 88 (Etapa 4, Půdorys), jinde ≥ 176; náhledy 56; podskupiny 112 (w–x, d–t1, t1–předhradí); žádný překryv. Rámy skupin obalují náhledy s okrajem přesně 80.
- Nadpisy: size 64, fontFamily 5, #1e1e1e, výška 80, střed na horní čáře, x = levá + 48. Čáry `#868e96`, tl. 2, plné, roughness 0; geometrie mezery přesně text ± 16 podle `text_el`.
- Titulky 0.1, 2.1, 3.1–3.9, 4.1–4.7 v pořadí 8.7, size 24, bez „etapa N“; g a j size 14,4.
- Regenerace (`ETAPY=etapa4.py … draw.py`): sha256 shodný s HEAD; `regrese-a.sh` rc 0; v1–v3 beze změny; nezávislý rerender PNG RS=0.6 (světlý i tmavý) bajtově shodný s `maps/*-nahled*.png`; README sha odpovídá.

Zrakem (RS=1, ne 2; celek 12 % + výřezy): nadpisy čitelné ve světlém i tmavém režimu, čára je nepřeškrtává, tři úrovně rámů nikde nejsou v sobě. Detail g je pod hlavním pohledem c oddělen jen mezerou a titulkem (bez rámu, bez písmene, záměrně podle zadání). Žádný ořezaný popisek ani text přes hranu ve zmenšených rámech p2, dvůr, e4c, d, předhradí.
