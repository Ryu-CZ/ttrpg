Builder: pi, openai-codex/gpt-6.2-sol, thinking medium — f. Úprava dvou existujících modulů podle přesných id, bez nové kompozice. Terén je od 3. 12. 2026 `work/008-teren-sever/build/teren-s.excalidraw` (místo teren-c; měř znovu na něm); `regrese-a.sh` musí dát exit 0. Stav: d přijato, v4 je aktuální.

# 006 — brief f: vnitřní schodiště do knih místo věžičky S1

**Rozhodnutí uživatele (DECISIONS.md, oddíl „Věžička S1 odpadá, jen vnitřní schodiště“, 2. 12. 2026):** věžička S1 se nestaví. Do knih +3,8 se chodí vnitřními schody v budově, odděleně od ubytování. Kuchyňské schody do patra zůstávají. Kde `navrh.md` mluví o S1 (§ 3 Voda, § 7, § 8, § 10, § 11 K1d a K8b), platí tento brief. Předpoklady: `ASSUMPTIONS.md` 006-A13 (zrušeno), 006-A18 (opraveno), 006-A20 (nové).

**Souběžná práce:** smíš měnit jen `maps/nastroje/etapa4_jadro.py`, `maps/nastroje/etapa4_jadro_patro.py`, `work/006-etapa-4/build/result-f.md` a `work/006-etapa-4/build/f/`. **Nezapisuj do `maps/svicov-plan-v4*`, `etapa4.py`, jiných modulů ani do souborů jiných builderů.** Generuj jen do `build/f/`, příkazy jako v `build/result-c1.md` (`ETAPY=etapa4.py … draw.py ../../work/007-hradby-teren/build/teren-c.excalidraw <výstup>`). Generuj s výchozím seznamem `E4_MODULES` z `etapa4.py`, ale vynech moduly, které v `maps/nastroje/` ještě nejsou. Sloučení do v4 dělá master.

## Návrh (designér, 3. 12. 2026)

### 1. Přístup do knih +3,8: dvě varianty

Míry jsem změřil na geometrii v4 (`E4_MODULES=jadro`, terén `teren-c`). Vnitřní JZ roh skladu (`SK_IN`) je (118,4; −174,8) j.

- Dvorní zeď skladu: od rohu je volných **2,39 m**, pak začínají dvorní dveře skladu (2,39–3,47 m).
- Štít K3: od rohu je volných **2,40 m**, pak začínají dveře z kuchyně do skladu (2,40–3,36 m).
- Sklad po K1b a K1c má **37,45 m²** (`result-a.md`).

| | **Š1 — zděná šachta ve skladu (doporučeno)** | Š2 — schody v severním poli vjezdu |
|---|---|---|
| Poloha | JZ roh skladu, v koutě dvorní zdi a štítu K3 (požární zeď) | podél severní podpory 0,5 m u hradby, mezi ní a průvlakem |
| Schody | vřetenové, průměr asi 1,7 m jako u S1 (006-A13). 12 stupňů na otáčku, výška ≤ 0,20 m, podchod asi 2,2 m. Výška od prahu na +3,8, asi 2 otáčky | přímé rameno 0,9 m. Výška asi 4,8–5,1 m (terén −1,0 až −1,3), tedy 24–26 stupňů po ≤ 0,20 m s nášlapem 0,22 m. Rameno 5,1–5,5 m + dolní podesta 0,9 m v poli dlouhém 7,7–8,5 m |
| Zdivo | dvě nové zdi 0,3 m (zbylé dvě strany jsou stávající dvorní zeď a K3). Uvnitř 1,8 × 1,8 m, vně 2,1 × 2,1 m. Úhel rohu je asi 96,6°, takže je to kosodélník | nová zeď 0,3 m souběžně s hradbou, 1,2 m od líce podpory, s vlastním základem. Uzavře severní pole vjezdu do dvora |
| Dveře | jen z nádvoří: nový průraz ve dvorní zdi skladu, 0,8 m, plné okované, otevírané ven. **Do skladu dveře nejsou**, protože sklad je dveřmi spojený s kuchyní (oheň) | z vjezdu na západním konci, 0,8 m, plné |
| Otvor ve stropě / v podlaze knih | rovná se vnitřku šachty (asi 3,2 m²). Kolem něj zábradlí s výstupem 0,8 m na sever do knih | asi 0,9 × 2,6 m (podchod 2,0 m pod podhledem +3,45) + horní podesta |
| Ztráta plochy | sklad asi −4,4 m² (37,45 → asi 33,1); knihy nad skladem asi −3,2 m² (46,9 → asi 43,7). Podhled skladu se nemění | sklad 0; knihy nad vjezdem asi −2,5 m². Zanikne kryté složiště zásilek v severním poli (navrh § 2) |
| Klady | nejmenší zásah; vjezd zůstane otevřený; krátká cesta od kuchyně a studny; uživatel tuto polohu sám zmínil; kreslí se stejnou značkou jako S1 | nejdál od ohně; zásilky z předhradí jdou G1 → G2 → nahoru, nádvořím neprocházejí |
| Zápory | šachta stojí ve skladu, který má dveře do kuchyně, proto je zděná a dole má jen dveře z nádvoří | dlouhé strmé rameno v tmavém pruhu u hradby; nová zeď s vlastním základem; mění vjezd |

**Doporučuji Š1** a kreslí se jen Š1. Š2 se nekreslí, zůstává jako alternativa pro uživatele, kdyby mu sklad 33 m² nestačil.

- **Požární oddělení:** knihy oddělují od ubytování požární zeď K3 a jedny plné dveře v patře (`e4-p2-dv-k3`, beze změny). Od skladu, a tím i od kuchyně, je odděluje zděná šachta.
- **Patro:** šachta končí na úrovni +3,8 a v patře je jen otvor se zábradlím. Nahoře dveře nejsou, zamykají se dolní dveře.
- **Reference:** historicky ověřený vzor pro šachtu uvnitř budovy v projektu není. `research.md` 6 (Hrubý Rohozec, Nové Dvory, kout dvou křídel) se týká věžičky a průměr nedokládá. `research-vezicka.md` se už nepoužije.

### 2. Kuchyňské schody do patra (zůstávají)

- **Přízemí beze změny:** 20 výšek po 0,20 m, sklon 60°, rameno 2,19 m, šířka 0,9 m, podesta dole (`result-b1.md`). Dole dveře nejsou.
- **Otvor v patře se zmenší** z celého ramene (2,19 m) na **1,4 × 0,9 m** od líce K3. Výpočet: podchod ≥ 2,0 m pod podhledem +3,45 dává výšku stupně ≤ +1,45. Na schodech 60° s hlavou na +3,8 to je (3,8 − 1,45) / tan 60° = 1,36 m od K3.
- **Zábradlí** je na volných stranách otvoru. Výstup je bokem u hlavice, na tu stranu, kde je v chodbě víc místa.
- **Poklop:** dřevěný, zavírá se v noci a drží kouř z kuchyně mimo ložnice. Zavěšený je na straně se zábradlím.
- **Dveře ze S1 do ubytování zanikají.** Do kuchyně se tak chodí jen těmito schody. Druhá cesta ven vede dveřmi v K3 přes knihy a šachtu Š1 na nádvoří.
- **Popisek:** „schody do jizby“ se změní na „schody do ubytování“, protože hlavice ústí do chodby, ne do jizby.

### 3. Svod a dvůr po S1

- **Vyústění svodu se vrací na místo z v3** (`OUTLET` (102; −173,5)). Prvky `e3-odtok-osa`, `e3-odtok-hrot`, `e3-odtok-vyusteni` a `e3-odtok-t` zůstanou, jak je kreslí v3. Střecha dál padá do dvora.
- **Uvolní se asi 4,9 m² nádvoří.** Odstupy kliky (3,2 m od K3_NW) a studny (3,0 m od líce kuchyně) jsou jako ve v3.
- **Nic nového se tam nestaví.** Je to pracovní plocha u studny a cesta mezi kuchyní a studnou. Jediný nový prvek u rohu jsou dveře šachty Š1 na straně skladu.

## Kroky (každý ≤ 10 min)

### F0 — výchozí stav, nic se nemění
1. Otisk v1–v3 podle `build/otisky-a.txt` a `build/regrese-a.sh`. Pokud se neshoduje, zastav se a zapiš důvod do `build/returned-f.md`.
2. Vygeneruj v4 do `build/f/pred.excalidraw` a vypiš seznam id prvků.
3. Zkontroluj grep `E4_S1|e4-s1|E4_SVOD|e4-svod|E4_KUCH|e4_kuch` ve všech `maps/nastroje/etapa4_*.py`. Pokud jiný modul než jadro a jadro_patro používá jména, která se v tomto briefu ruší, zastav se (`returned-f.md`) a jmenuj řádky. Moduly jiných builderů neměň.

### F1 — `etapa4_jadro.py`: pryč S1, svod zpět
- Smaž `E4_S1_R`, `E4_S1_IN`, `E4_S1_C`, `E4_S1_OUTLINE`, `E4_S1_ENTRY`, `E4_S1_WALL`, `e4_s1_*` a `FOOTPRINT.union(E4_S1_OUTLINE)`.
- Smaž prvky `e4-s1-dvere`, `e4-s1-vreteno`, `e4-s1-stupen-0…9`, `e4-s1-t` a volání `e4_masonry("e4-s1", …)` ve `FINISH_PLAN`.
- Smaž filtr, který odstraňuje `e3-odtok-*`, a prvky `e4-svod-vyusteni`, `e4-svod-odkaz`, `e4-svod-t` (`E4_SVOD*`).
- Kuchyňské schody (`E4_KUCH_*`, `e4-kuch-schody-*`) zůstanou. Změní se jen text `e4-kuch-schody-t` na „schody do ubytování\n(předpoklad)“.

### F2 — `etapa4_jadro.py`: šachta Š1 v přízemí
- **Vnitřní roh** spočítej jako průsečík vnitřních líců `SK_IN`, tedy dvorní zdi (směr `SU`) a štítu K3 (směr `NU`). Nezadávej ho číslem.
- **Geometrie:** `E4_SACHTA_IN` je kosodélník 1,8 m podél obou líců. `E4_SACHTA_OUT` je o 0,3 m větší na obou nových stranách.
- **Zdivo:** `E4_SACHTA_ZED` = `E4_SACHTA_OUT` − `E4_SACHTA_IN` − `MAIN` − stávající zdi. Kresli ho `e4_masonry("e4-sachta", …)` ve `FINISH_PLAN` (stejný hák jako dřív u S1).
- **Průraz ve dvorní zdi skladu:** 0,8 m, střed v polovině vnitřní strany šachty podél dvorní zdi.
  - Jen ve v4: v modulu odečti otvor od geometrie těla `etapa3-sklad` v `NEW_BODIES`. Nahraď položku podle jména, ostatní nech.
  - Křídlo `e4-sachta-dvere` se otevírá ven, do nádvoří.
- **Značka schodů** je stejná jako dřív u S1:
  - vřeteno `e4-sachta-vreteno` (r 0,12 m) ve středu vepsané kružnice;
  - paprsky `e4-sachta-stupen-k` do poloměru 0,85 m;
  - šipka nahoru `e4-sachta-hrot`.
- **Popisek** `e4-sachta-t`: „schody do knih\n(předpoklad)“. Umísti ho do nádvoří, ne přes studnu.
- **Počet stupňů:**
  - Výška prahu `z_prah` = terén nádvoří před dveřmi (odečti z `teren-c`, zapiš zdroj).
  - n = ceil((3,8 − z_prah) / 0,20), 30° na stupeň.
  - Směr točení zvol tak, aby poslední stupeň končil u severní hrany šachty.
- Do `FOOTPRINT` přidej `E4_SACHTA_OUT`.

### F3 — `etapa4_jadro_patro.py`: pryč S1 v patře, šachta a otvory
- **Smaž blok „věžička S1 v patře“:**
  - `ring`, `rmid`, `s1_gaps` a smyčku dveří (`e4-p2-dv-s1-ub`, `e4-p2-dv-s1-kn`);
  - `e4-p2-s1-vreteno`, `e4-p2-s1-stupen-*`;
  - `room_k/room_s.difference(E4_S1_OUTLINE)`;
  - `e4_masonry("e4-p2-s1-zdivo", …)`;
  - popisek `e4-p2-t-s1`;
  - `ring` v `allnew`;
  - `"S1", s1_gaps` v tisku ploch.
- V orientační smyčce nahraď `("s1", E4_S1_OUTLINE)` za `("sachta", E4_SACHTA_OUT)` (id `e4-p2-zem-sachta-*`).
- **Otvor šachty v podlaze knih:**
  - `room_s = room_s.difference(E4_SACHTA_IN)` (otvor není podlaha);
  - obrys `e4-p2-sachta-otvor` a poslední stupně se značkou;
  - zábradlí `e4-p2-sachta-zabradli-*` na všech stranách kromě K3;
  - výstupní mezera 0,8 m na severní straně a popisek `e4-p2-t-sachta` „schody z nádvoří“.
- **Otvor kuchyňských schodů:**
  - `hole` zkrať na délku `E4_KUCH_OTVOR = 1.4 * M1` od líce K3 (místo `E4_KUCH_RAMENO`), šířka beze změny;
  - stupně `e4-p2-schody-stupen-k` kresli jen uvnitř otvoru;
  - šipku `e4-p2-schody-hrot` posuň do otvoru;
  - přidej zábradlí `e4-p2-schody-zabradli-*` na volných stranách s výstupem bokem u K3 a čárkovaně poklop `e4-p2-schody-poklop` s popiskem „poklop“.
  - Příčka chodby (`s_c` z `E4_KUCH_RAMENO`) se nemění.
- Popisky ploch (sklad, chodba) se přepočítají samy. Zkontroluj, že nejsou přes zábradlí.

### F4 — kontrola a zápis
Vygeneruj `build/f/po.excalidraw` (2×), porovnej id s `pred` a změř kritéria níže. Ověř import v Excalidraw a zapiš `build/result-f.md`: kroky, čísla, zdroje, sekci „Nové předpoklady“ a seznam závislostí v jiných modulech nebo výřezech (řezy C–C a D–D, T1, pohled K8b „věžička“), které f nemění.

## Kritéria přijetí
1. Otisk v1–v3 shodný s `build/otisky-a.txt` po každém kroku (`regrese-a.sh`).
2. Dva běhy `po` dají stejný sha256. Moduly jdou spustit samostatně (`E4_MODULES=jadro`, `jadro,jadro_patro`) i s ostatními bez chyby a bez duplicitních id.
3. **Rozdíl id `pred` → `po`:**
   - zmizí jen `e4-s1-*`, `e4-svod-*`, `e4-p2-s1-*`, `e4-p2-dv-s1-*`, `e4-p2-zem-s1-*`, `e4-p2-t-s1` a stupně `e4-p2-schody-stupen-*` mimo nový otvor;
   - přibudou jen `e3-odtok-*` (4 prvky z v3), `e4-sachta*`, `e4-p2-sachta*`, `e4-p2-zem-sachta*`, `e4-p2-t-sachta`, `e4-p2-schody-zabradli*`, `e4-p2-schody-poklop*`;
   - geometrie se změní jen u těla `etapa3-sklad` (průraz), `e4-p2-schody-otvor`, `e4-p2-schody-hrot`, `e4-kuch-schody-t` a popisků ploch.
   - Jiné změny vysvětli v result.
4. **Šachta:**
   - vnitřek 1,8 × 1,8 m (± 0,05), zdi 0,3 m;
   - odstup vnějšího líce šachty od otvoru dvorních dveří skladu i od dveří z kuchyně ≥ 0,25 m (změř);
   - průnik šachty s `MAIN`, G1, G2 a s kuchyňskými schody 0 m²;
   - pokud odstup nevyjde, zmenši vnitřek nejvýš na 1,6 m a zapiš to; pod 1,6 m se zastav (`returned-f.md`).
5. Dveře šachty: 0,8 m, otevírané ven. Oblouk křídla je ≥ 1,6 m od kliky rumpálu a ≥ 1,4 m od obruby studny (stejné meze jako K1d) a neprotíná prvky `e3-odtok-*`.
6. **Výšky a stupně:** `z_prah` se zdrojem, počet stupňů, výška stupně ≤ 0,20 m, podchod po otáčce ≥ 2,0 m (12 stupňů na otáčku).
7. **Plochy v m²:** sklad po šachtě (asi 33,1), knihy nad skladem bez otvoru (asi 43,7), chodba, ložnice, otvor kuchyňských schodů (1,4 × 0,9 = 1,26).
8. Otvor kuchyňských schodů je 1,4 m (± 0,05) od líce K3. Výpočet podchodu ≥ 2,0 m je uvedený v result.
9. **Popisky** česky, bez tajemství pro DM. Knihy se popisují jen „knihy“. Nové popisky v plánu nesmí mít „(předpoklad)“ kromě dvou textů z F1/F2, které se odstraní v K9 jako ostatní. V3 prvky odtoku zůstanou beze změny textu.
10. Nic nového za vnějším lícem hradby ani v G1/G2. Kontrola `p2 kontrola…` v `jadro_patro` dál vypisuje 0 vrcholů za hradbou.
11. Import v Excalidraw bez chyby. Zblízka zkontroluj roh K3_NW v přízemí, šachtu a oba otvory v patře (PNG detail v `build/f/`).

Po dokončení: `herdr agent prompt master 'builder: 006 brief f hotový, viz work/006-etapa-4/build/result-f.md'`. Necommituj.

## Společná pravidla
- Čti `AGENTS.md`, `maps/nastroje/README.md`, `navrh.md` § 3–7 (S1 tam neplatí, viz výše), `build/result-b1.md` a `build/result-c1.md`.
- Pracuj v `/home/tomt/sandbox/ttrpg/lore/svicov`, ne ve worktree `ttrpg-wt/b`. Spouštěj přes `~/.venvs/svicov/bin/python`. Měřítko je 1 j. = 0,12 m, y roste k jihu, výšky se udávají od Z_REF.
- Čísla bez zdroje nevymýšlej. Co chybí, zvol nejmenší rozumnou hodnotu a zapiš ji do `result-f.md` („Nové předpoklady“). Do `ASSUMPTIONS.md` nepiš.
- Po každém kroku krátký zápis do `result-f.md`, včetně toho, zda je otisk v1–v3 shodný (ano/ne). Při problému hned `herdr agent prompt master 'builder: f problém, <co>, work/006-etapa-4/build/returned-f.md'`.
