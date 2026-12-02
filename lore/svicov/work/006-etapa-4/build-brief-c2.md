Builder: pi, openai-codex/gpt-6.2-sol, thinking medium — Výřez pater předhradí (K4)

# 006 — kreslení v4, brief c2: Výřez pater předhradí (K4)

**Souběžná práce (master, 2. 12. 2026):** druhý builder dělá druhou polovinu briefu c ve vlastním modulu. Smíš měnit jen nový modul `maps/nastroje/etapa4_predhradi_patro.py` (hák v `etapa4.py` už existuje, ten neměň), `build/result-c2.md` a `build/c2/`. **Nezapisuj do `maps/svicov-plan-v4*`, do `etapa4.py`, do jiných modulů ani do souborů druhého builderu.** Generuj jen s `E4_MODULES=jadro,predhradi,predhradi_patro` do `build/c2/` (příkazy jako v `build/result-b1.md`/`result-b2.md`: `ETAPY=etapa4.py … draw.py ../../work/007-hradby-teren/build/teren-c.excalidraw <výstup>`). Sloučení a finální v4 udělá master. Brief a, b1, b2 jsou přijaté (v4 v `maps/` obsahuje přízemí; čti `build/result-a.md`, `result-b1.md`, `result-b2.md`).
**Umístění výřezu:** zjisti, kde ve v3/v4 jsou stávající výřezy a volné plátno. Tvůj výřez umísti do volného místa **pod** posledním stávajícím výřezem. Před kreslením zapiš zvolené obdélníky do `build/c2/misto.txt` (souřadnice j.), aby se nepřekrývaly s druhým builderem.

## Kroky
## K4 — výřez pater předhradí — výřez pater předhradí

Výřez: přízemí čítárny −6,2 a patro −2,8; patro nad branou a stájemi −3,6. Byt strážce nad průjezdem s krbem v komíně pilíře, sklad nad stájemi mezi strážcem a čítárnou, požární příčná zeď. Hrázděná stěna s převisem 0,45 m jen na západ do předhradí, ostatní stěny zděné (navrh.md, oddíl 5). Mezi čítárnou a strážcem žádné dveře.



## Kritéria přijetí
1. Otisk v1–v3 shodný s `build/otisky-a.txt` (včetně dodatku Rychta) po každém kroku; v4 přízemí z `maps/` beze změny.
2. Běh s tvým modulem dvakrát stejný sha256; samostatně i spolu s ostatními moduly bez chyby a bez duplicitních id.
3. Rozměry, plochy (m²) a výšky v `build/result-c2.md` s jednotkami a zdrojem; předpoklady v oddíle „Nové předpoklady“.
4. Popisky česky, Rychta, knihy se popisují jen jako „knihy“, bez tajemství pro DM; značky „(předpoklad)“ v plánu nepoužívej (předpoklady patří do result).
5. Nic nového za vnějším lícem hradby ani v G1/G2; ověř Excalidraw importem.

Po dokončení: herdr agent prompt master 'builder: 006 brief c2 hotový, viz work/006-etapa-4/build/result-c2.md'.

## Společná pravidla (z briefu c)


- Čti projektové `AGENTS.md`, `maps/nastroje/README.md` a `work/006-etapa-4/navrh.md` (hlavně oddíly 3–7 a 11). Rozhodnutí jsou ve `work/DECISIONS.md` (oddíly 006 a 007), předpoklady ve `work/ASSUMPTIONS.md` (006-A*).
- **Začni jen tehdy, když** master v panelu potvrdil, že úkol 007 (zesílení hradeb ven, úprava terénu, nové v1–v3 a otisky v README) je hotový a předchozí brief je převzatý. Jinak nic nedělej, zapiš `build/returned-c.md` s důvodem a skonči.
- Pracuj v hlavní kopii `/home/tomt/sandbox/ttrpg/lore/svicov`. Worktree `ttrpg-wt/b` nepoužívej. Měníš jen `maps/nastroje/etapa4.py`, výstupy v4 (`maps/svicov-plan-v4-etapa4.excalidraw` a náhledy) a soubory ve `work/006-etapa-4/build/`. V1–v3, jejich generátory (`etapa0.py` … `etapa3.py`, `draw.py`), kánon a `navrh.md` neměň. Pokud by krok bez změny dřívějšího generátoru nešel, zastav se a napiš to do `build/returned-c.md`.
- Spouštění: `~/.venvs/svicov/bin/python`, příkazy přesně podle `maps/nastroje/README.md` **v jeho stavu v době zahájení** (úkol 007 je mohl změnit). 1 j. = 0,12 m, y roste k jihu, výšky v m od nádvoří ±0 (Z_REF).
- **Otisk v době zahájení:** než cokoli změníš, vygeneruj v1, v2 a v3 do dočasného adresáře, ověř shodu sha256 s odevzdanými soubory v `maps/` (excalidraw i PNG náhledy) a zapiš je do `build/otisky-c.txt` s datem, časem a `git rev-parse HEAD`. Pokud se neshodují, zastav se (`build/returned-c.md`). Po každém kroku vygeneruj v1–v3 znovu a porovnej s tímto otiskem. Pevné hashe z 2. 12. 2026 ani z `navrh.md` nepoužívej.
- Kreslí se zvolené varianty **S1, T1, K-B** (navrh.md, oddíl 10). Čísla bez zdroje nevymýšlej. Co v návrhu chybí, zvol nejmenší rozumnou hodnotu, označ ji v popisku „předpoklad“ a zapiš do `build/result-c.md` (oddíl „Nové předpoklady“). Do `ASSUMPTIONS.md` je nepiš, to udělá designer.
- Každý krok ≤ 10 min práce. Po každém kroku krátký zápis do `build/result-c.md`: co se nakreslilo, čísla kontroly, otisk v1–v3 shodný ano/ne. Necommituj. Po posledním kroku skonči.
- Popisky v plánu česky, bez tajemství pro DM (Ramon, zakázaný archiv). Knihovní místnosti se v plánu popisují jen jako „knihy“.

Předpoklad: briefy a a b jsou převzaté.


