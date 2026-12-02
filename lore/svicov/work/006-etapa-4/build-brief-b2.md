Builder: pi, openai-codex/gpt-6.2-sol, thinking medium — Předhradí: zdi, komíny a schody (K2a, K2b)

# 006 — kreslení v4, brief b2: Předhradí: zdi, komíny a schody (K2a, K2b)

**Souběžná práce (master, 2. 12. 2026):** druhý builder dělá druhou polovinu briefu b ve vlastním modulu. Smíš měnit jen modul `maps/nastroje/etapa4_predhradi.py` (nový soubor; hák na něj už je v `etapa4.py`, ten neměň), `build/result-b2.md` a `build/b2/`. **Nezapisuj do `maps/svicov-plan-v4*`, do `etapa4.py` ani do souborů druhého builderu.** Generuj jen s `E4_MODULES=predhradi` do `build/b2/` (příkazy jako v README, `ETAPY=…/etapa4.py`); sloučení a finální v4 udělá master. Modul jen doplňuje seznamy generátoru (`NEW_BODIES`, `EXTRA_TEXT`, funkce `e4_masonry`, `FINISH_PLAN` apod. z `etapa3.py`/`etapa4.py`); neměň v3 ani jejich výstupy. Úkol 007 je hotový a brief a přijat (`build/result-a.md`, koruna +7,0).

## K2a — předhradí, zdi

Nová západní zeď stájí 0,78 m od jižního konce stávající západní zdi k bráně, s dveřmi do stájí (asi 1,4 m) a samostatnými dveřmi ke schodům strážce. Příčná zeď u y ≈ −12 přestavěná přes celou šířku na 0,78 m (požární zeď). Mezeru v SZ rohu rozšiř na dveře čítárny (navrh.md, oddíl 5; 006-A9).

## K2b — komíny a schody (K-B)

- Komín strážce ve východním pilíři vnější brány (006-A19). Komín čítárny na požární příčné zdi se dvěma průduchy, ohniště na severní straně (do čítárny), 006-A12.
- Schody čítárny podél západní zdi od vstupu k jihu: 17 stupňů po 0,20 m, asi 4,3 m, šířka 0,9 m. Schody strážce v jižním dílu stájí u nové západní zdi: asi 19 stupňů, šířka 0,9 m (006-A18).



Do jádra (kuchyně, sklad, věžička S1) nezasahuj. Doplněk mastera: na začátku vyhlaď zub u G2 na severní podpoře `e4-vjezd-severni-podpora` (to je ve v4 z briefu a; změnu udělej v modulu, ne v `etapa4.py`, nebo řekni v result, že ji má udělat master).

## Kritéria přijetí
1. Otisk v1–v3 shodný s `build/otisky-a.txt` (aktualizované po Rychta) po každém kroku.
2. Běh se samotným modulem `predhradi` a běh se všemi moduly (jakmile druhý existuje) se vygeneruje bez chyby; dvakrát stejný sha256.
3. Nic nového za vnějším lícem hradby ani v průchodech G1 a G2 (překryv 0 m²).
4. Každý nový rozměr s jednotkami a zdrojem v `build/result-b2.md`; předpoklady v oddíle „Nové předpoklady“.
5. Popisky česky, Rychta (ne Přijímna), bez pracovního žargonu.

Po dokončení: herdr agent prompt master 'builder: 006 brief b2 hotový, viz work/006-etapa-4/build/result-b2.md'.

## Společná pravidla (zkráceně z briefu b)
## Společná pravidla (platí pro všechny briefy a–e)

- Čti projektové `AGENTS.md`, `maps/nastroje/README.md` a `work/006-etapa-4/navrh.md` (hlavně oddíly 3–7 a 11). Rozhodnutí jsou ve `work/DECISIONS.md` (oddíly 006 a 007), předpoklady ve `work/ASSUMPTIONS.md` (006-A*).
- **Začni jen tehdy, když** master v panelu potvrdil, že úkol 007 (zesílení hradeb ven, úprava terénu, nové v1–v3 a otisky v README) je hotový a předchozí brief je převzatý. Jinak nic nedělej, zapiš `build/returned-b.md` s důvodem a skonči.
- Pracuj v hlavní kopii `/home/tomt/sandbox/ttrpg/lore/svicov`. Worktree `ttrpg-wt/b` nepoužívej. Měníš jen `maps/nastroje/etapa4.py`, výstupy v4 (`maps/svicov-plan-v4-etapa4.excalidraw` a náhledy) a soubory ve `work/006-etapa-4/build/`. V1–v3, jejich generátory (`etapa0.py` … `etapa3.py`, `draw.py`), kánon a `navrh.md` neměň. Pokud by krok bez změny dřívějšího generátoru nešel, zastav se a napiš to do `build/returned-b.md`.
- Spouštění: `~/.venvs/svicov/bin/python`, příkazy přesně podle `maps/nastroje/README.md` **v jeho stavu v době zahájení** (úkol 007 je mohl změnit). 1 j. = 0,12 m, y roste k jihu, výšky v m od nádvoří ±0 (Z_REF).
- **Otisk v době zahájení:** než cokoli změníš, vygeneruj v1, v2 a v3 do dočasného adresáře, ověř shodu sha256 s odevzdanými soubory v `maps/` (excalidraw i PNG náhledy) a zapiš je do `build/otisky-b.txt` s datem, časem a `git rev-parse HEAD`. Pokud se neshodují, zastav se (`build/returned-b.md`). Po každém kroku vygeneruj v1–v3 znovu a porovnej s tímto otiskem. Pevné hashe z 2. 12. 2026 ani z `navrh.md` nepoužívej.
- Kreslí se zvolené varianty **S1, T1, K-B** (navrh.md, oddíl 10). Čísla bez zdroje nevymýšlej. Co v návrhu chybí, zvol nejmenší rozumnou hodnotu, označ ji v popisku „předpoklad“ a zapiš do `build/result-b.md` (oddíl „Nové předpoklady“). Do `ASSUMPTIONS.md` je nepiš, to udělá designer.
- Každý krok ≤ 10 min práce. Po každém kroku krátký zápis do `build/result-b.md`: co se nakreslilo, čísla kontroly, otisk v1–v3 shodný ano/ne. Necommituj. Po posledním kroku skonči.
- Popisky v plánu česky, bez tajemství pro DM (Ramon, zakázaný archiv). Knihovní místnosti se v plánu popisují jen jako „knihy“.

Předpoklad: brief a je převzatý a `build/result-a.md` potvrzuje korunu +7,0 (nebo master zapsal jinou hodnotu).

