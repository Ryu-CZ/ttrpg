Builder: pi, openai-codex/gpt-6.2-sol, thinking medium — zbytek přízemí v jádru a v předhradí podle zvolených variant S1 a K-B

# 006 — kreslení v4, brief b: Věžička S1 a přízemí předhradí (K1d, K2a, K2b)

Kroky jsou z `navrh.md`, oddíl 11. Výstup: `work/006-etapa-4/build/result-b.md`. V panelu odpověz jen krátce: které kroky jsou hotové, kolik kritérií splněno, cesta k `result-b.md`.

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

## K1d — věžička S1 a schody z kuchyně

- Věžička: kruh s vnějším poloměrem 1,25 m, zeď 0,4 m, vepsaný do vnitřního úhlu dvorních líců u `K3_NW` a tečný k oběma (006-A13). Vchod z nádvoří, točité schody naznačené, dveře do ubytování a do knih na +3,8 se kreslí až v K3c.
- Vnitřní schody z kuchyně do jizby: asi 3 m² v kuchyni u požární zdi K3, rameno 0,9 m, na výšku asi 3,8–4,2 m (006-A18). Aby se vešly do asi 3 m², jsou strmé (sklon asi 60°, jako půdní schody); skutečný sklon a plochu zapiš. Nesmí zakrýt dveře z kuchyně do skladu ani do dvora.
- Vyústění svodu z v3 (102; −173,5) přesuň těsně vedle věžičky, mimo vchod do ní.

## K2a — předhradí, zdi

Nová západní zeď stájí 0,78 m od jižního konce stávající západní zdi k bráně, s dveřmi do stájí (asi 1,4 m) a samostatnými dveřmi ke schodům strážce. Příčná zeď u y ≈ −12 přestavěná přes celou šířku na 0,78 m (požární zeď). Mezeru v SZ rohu rozšiř na dveře čítárny (navrh.md, oddíl 5; 006-A9).

## K2b — komíny a schody (K-B)

- Komín strážce ve východním pilíři vnější brány (006-A19). Komín čítárny na požární příčné zdi se dvěma průduchy, ohniště na severní straně (do čítárny), 006-A12.
- Schody čítárny podél západní zdi od vstupu k jihu: 17 stupňů po 0,20 m, asi 4,3 m, šířka 0,9 m. Schody strážce v jižním dílu stájí u nové západní zdi: asi 19 stupňů, šířka 0,9 m (006-A18).

## Kritéria přijetí

1. `build/otisky-b.txt` existuje; v1–v3 se po každém kroku shodují s otiskem v době zahájení.
2. Věžička je od obruby studny ≥ 1,4 m a od kliky rumpálu ≥ 1,6 m (navrh: 1,42 a 1,67 m). Změřeno a zapsáno.
3. Věžička ani vnitřní schody nezakrývají žádné dveře a nepřekrývají cestu ani stopu studny (překryv 0 m²).
4. Průjezd vnější brány (2,5 m) a cesta v předhradí zůstávají volné; nové zdi, dveřní křídla ani komíny do nich nezasahují (překryv 0 m², nejmenší vůle zapsaná v m).
5. Komín v pilíři brány se vejde: průduch asi 0,4 × 0,4 m a stěny kolem ≥ 0,3 m, zbytek pilíře ≥ 0,5 m k průjezdu. Pokud ne, zastav se (`build/returned-b.md`).
6. Obě schodiště se vejdou do zapsané délky a šířky a jejich výstup nekoliduje se zdmi ani komíny.
7. Nic nového neleží za vnějším lícem vnější zdi předhradí.
8. Plocha stájí po K2a je asi 45 m² ± 5 m² a plocha přízemí čítárny asi 30 m² ± 5 m². Změřeno a zapsáno.

## Doplněk mastera (2. 12. 2026, po revizi a-1)
Na začátku vyhlaď malý schod/zub na východním konci severní podpory (`e4-vjezd-severni-podpora`) u zdi G2: stavební smysl zachovat (podpora končí u G2), geometrie bez artefaktu; zapiš do `result-b.md`. Přijímna se ve všech popiscích v4 píše **Rychta**.
