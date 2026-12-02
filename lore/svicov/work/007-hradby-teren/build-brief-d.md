Builder: pi, openai-codex/gpt-6.2-sol, thinking medium — regenerace odevzdaných v1–v3, nové otisky a náhledy a README; je to mechanická práce, ale mění klíčové verze

# 007 — hradby a terén, brief d: Regenerace v1–v3, otisky, náhledy, README (D1–D4)

Výstup: `work/007-hradby-teren/build/result-d.md`.

## Společná pravidla (briefy a–d)

- Čti projektové `AGENTS.md`, `maps/nastroje/README.md`, `work/DECISIONS.md` (oddíl 007), `work/007-hradby-teren/result.md` (měření K1, přijaté masterem) a `work/ASSUMPTIONS.md` (řádky 007-A1 až 007-A4).
- Pracuj v hlavní kopii `/home/tomt/sandbox/ttrpg/lore/svicov`. Worktree `ttrpg-wt/b` nepoužívej. Briefy jdou za sebou (a → b → c → d) a každý začne až po převzetí předchozího masterem. Jinak zapiš `build/returned-d.md` s důvodem a skonči.
- **Zpětné doplnění etapy 0** (výjimka uživatele z 30. 11. 2026, rozhodnutí 007): v1, v2 a v3 se změnit smějí. Měnit smíš jen hradbu jádra (zesílení ven), terén u paty, výřezy, kde je hradba vidět zvenku nebo v řezu, legendu a README. **Vnitřní líc hradby a všechny vnitřní stavby zůstávají přesně stejné.** Hradby se nepřesouvají.
- **Staré režimy se nemění:** změny patří do `etapa0.py` (a do `kopec.py` pro terén), zapnuté jen s terénem `hill=1` (`svicov_hill`), ne do `draw.py`. Původní v1 bez `ETAPY` (sha256 `62e0f5e0…6748` z README) a starší režimy v `work/003-prirozeny-kopec/overeni/overeni.sh` musí dát stejné hashe jako před úpravou. `terrain.py` bez voleb musí dát stejné bajty.
- Spouštění: `~/.venvs/svicov/bin/python`, terén a v1/v2 podle `maps/nastroje/README.md`, v3 podle `work/004-etapa-3/result.md` (`ETAPY=etapa3.py … draw.py <teren> <v3>`). 1 j. = 0,12 m, plátno je 4× zvětšené, y roste k jihu, výšky terénu v krocích (≈ 1 m), výšky staveb v m od Z_REF.
- **Otisk před:** briefy a–c začnou zápisem `build/otisky-d.txt`: sha256 odevzdaných v1–v3 (excalidraw i náhledy), `git rev-parse HEAD`, datum a čas. Zatím se do `maps/svicov-plan-v*.excalidraw` nezapisuje. Pracovní výstupy patří do `work/007-hradby-teren/build/`, nové odevzdané soubory vytvoří až brief d.
- **Kontrola vnitřku po každém kroku:** skript `build/porovnej.py` (napíše ho brief a) porovná pracovní v1–v3 s odevzdanými a vypíše změněné prvky podle id. Mezi změněnými smějí být jen prvky hradby jádra (`zdivo-*` jádra), vrstevnice, legenda a prvky výřezů, kde je hradba nebo terén. Cokoli jiného je chyba.
- Čísla nevymýšlej. Co chybí, zvol nejmenší rozumnou hodnotu, popiš ji jako předpoklad a zapiš do `build/result-d.md` (oddíl „Nové předpoklady“). `ASSUMPTIONS.md`, kánon a `work/006-etapa-4/` neměň.
- Každý krok ≤ 10 min. Po každém kroku krátký zápis do `build/result-d.md` (co, čísla kontroly, výsledek `porovnej.py`). Necommituj. Po posledním kroku skonči. V panelu odpověz jen krátce: hotové kroky, splněná kritéria, cesta k `result-d.md`.

Předpoklad: briefy a–c jsou převzaté.

## D1 — regenerace

Nový terén (`terrain.py … south=1 hill=1` podle README), pak v1 (`ETAPY=etapa0.py`), v2 (`ETAPY=etapy_vez.py`) a v3 (`ETAPY=etapa3.py`) přímo do `maps/`. Kopie podle README (`svicov-tom-plan-teren.excalidraw` = v1, `navrhy/svicov-zastavba-etapa1-2.excalidraw` = v2). Všechno dvakrát, jednou do dočasného adresáře, a porovnat sha256.

## D2 — náhledy

Světlé a tmavé náhledy v1, v2 a v3 (`render.py`, `rsvg-convert` podle README) včetně kopií v `navrhy/`. Výřezy PNG do `build/kontrola/`: celé mapy, okolí paty u K05/K06, roh K07/K08, G1, věž, zahrada a každý upravený řez.

## D3 — README a regrese

- `maps/nastroje/README.md`: nové sha256 v1 a v2 v tabulce, do popisu v1 jedna věta o zesílení paty a úpravě terénu (odkaz na 007), popis nové vrstvy v `kopec.py` a změny v `etapa0.py`. Pokud README vede i hash v3, aktualizuj ho, jinak ho zapiš do `result-d.md`.
- Spusť `work/003-prirozeny-kopec/overeni/overeni.sh`. Staré režimy musí projít. Řádky s novými v1/v2 proti odevzdaným souborům musí projít s novými hashi. Pokud skript má hashe natvrdo, uprav jen ty dva řádky a zapiš to.

## D4 — měření po a souhrn

`mer.py` (verze z briefu b) na odevzdané v1 → `work/007-hradby-teren/mereni/` (nová `tabulka.md`, `stanice.csv`, `rohy.csv`). Předchozí stav zůstane v `build/pred/`. `result-d.md`: souhrnná tabulka před/po, hashe, seznam nových předpokladů ze všech briefů a–d pro designera, známé problémy.

## Kritéria přijetí

1. v1, v2 a v3 se dvakrát po sobě vygenerují se stejným sha256. Ten je v README (v1, v2) a v `result-d.md` (všechny tři).
2. Původní v1 bez `ETAPY` má stále sha256 `62e0f5e0d3625287ed28fa12502a76030669a4b41247d8df48a0387540f86748`.
3. `overeni.sh` doběhne s nulovým kódem a jeho výstup je uložený v `build/overeni.log`.
4. `porovnej.py` (odevzdané nové proti stavu z `build/otisky-a.txt`, tedy z gitu v `HEAD` při zahájení briefu a) hlásí ve v1–v3 změny jen u hradby jádra, vrstevnic, legendy a výřezů s hradbou nebo terénem.
5. Měření po (`mereni/tabulka.md`) splňuje kritéria 2–4 briefu b. Pokud se odevzdané výstupy liší od pracovních z briefu b, je rozdíl vysvětlený.
6. Světlé i tmavé náhledy existují a jsou aktuální (sha256 PNG v `result-d.md`). Seznam překryvů textu a čar z výřezů je v `result-d.md`.
7. Kopie v `navrhy/` a `svicov-tom-plan-teren.excalidraw` jsou bajtově shodné se zdroji.
8. Mimo `maps/`, `work/007-hradby-teren/` a `work/003-prirozeny-kopec/overeni/` (jen pokud bylo nutné) se nic nezměnilo (`git status`).

## Doplněk mastera (2. 12. 2026, po revizi b-1)
V README (`maps/nastroje/README.md`) a v poznámce k terénu zmiň: (a) výjimku G1/K13 (příjezd k bráně zůstává rovný, vrstevnice +10 končí u jižního ostění), (b) že úprava terénu u paty znamená odkop/navážku v rozsahu ≈ −1,3 až +1,5 m (pracovní vysvětlení, ne kánon), (c) seznam výjimek z `build/result-b.md` (kritérium 7).
