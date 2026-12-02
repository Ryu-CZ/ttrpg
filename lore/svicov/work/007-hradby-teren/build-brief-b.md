Builder: pi, openai-codex/gpt-6.2-sol, thinking medium — úprava terénu u nové paty podle měření K1; hradby se nehýbou, vrstevnice se jen zaoblí a přiblíží

# 007 — hradby a terén, brief b: Úprava terénu u paty hradby (P1–P4)

Výstup: `work/007-hradby-teren/build/result-b.md`.

## Společná pravidla (briefy a–d)

- Čti projektové `AGENTS.md`, `maps/nastroje/README.md`, `work/DECISIONS.md` (oddíl 007), `work/007-hradby-teren/result.md` (měření K1, přijaté masterem) a `work/ASSUMPTIONS.md` (řádky 007-A1 až 007-A4).
- Pracuj v hlavní kopii `/home/tomt/sandbox/ttrpg/lore/svicov`. Worktree `ttrpg-wt/b` nepoužívej. Briefy jdou za sebou (a → b → c → d) a každý začne až po převzetí předchozího masterem. Jinak zapiš `build/returned-b.md` s důvodem a skonči.
- **Zpětné doplnění etapy 0** (výjimka uživatele z 30. 11. 2026, rozhodnutí 007): v1, v2 a v3 se změnit smějí. Měnit smíš jen hradbu jádra (zesílení ven), terén u paty, výřezy, kde je hradba vidět zvenku nebo v řezu, legendu a README. **Vnitřní líc hradby a všechny vnitřní stavby zůstávají přesně stejné.** Hradby se nepřesouvají.
- **Staré režimy se nemění:** změny patří do `etapa0.py` (a do `kopec.py` pro terén), zapnuté jen s terénem `hill=1` (`svicov_hill`), ne do `draw.py`. Původní v1 bez `ETAPY` (sha256 `62e0f5e0…6748` z README) a starší režimy v `work/003-prirozeny-kopec/overeni/overeni.sh` musí dát stejné hashe jako před úpravou. `terrain.py` bez voleb musí dát stejné bajty.
- Spouštění: `~/.venvs/svicov/bin/python`, terén a v1/v2 podle `maps/nastroje/README.md`, v3 podle `work/004-etapa-3/result.md` (`ETAPY=etapa3.py … draw.py <teren> <v3>`). 1 j. = 0,12 m, plátno je 4× zvětšené, y roste k jihu, výšky terénu v krocích (≈ 1 m), výšky staveb v m od Z_REF.
- **Otisk před:** briefy a–c začnou zápisem `build/otisky-b.txt`: sha256 odevzdaných v1–v3 (excalidraw i náhledy), `git rev-parse HEAD`, datum a čas. Zatím se do `maps/svicov-plan-v*.excalidraw` nezapisuje. Pracovní výstupy patří do `work/007-hradby-teren/build/`, nové odevzdané soubory vytvoří až brief d.
- **Kontrola vnitřku po každém kroku:** skript `build/porovnej.py` (napíše ho brief a) porovná pracovní v1–v3 s odevzdanými a vypíše změněné prvky podle id. Mezi změněnými smějí být jen prvky hradby jádra (`zdivo-*` jádra), vrstevnice, legenda a prvky výřezů, kde je hradba nebo terén. Cokoli jiného je chyba.
- Čísla nevymýšlej. Co chybí, zvol nejmenší rozumnou hodnotu, popiš ji jako předpoklad a zapiš do `build/result-b.md` (oddíl „Nové předpoklady“). `ASSUMPTIONS.md`, kánon a `work/006-etapa-4/` neměň.
- Každý krok ≤ 10 min. Po každém kroku krátký zápis do `build/result-b.md` (co, čísla kontroly, výsledek `porovnej.py`). Necommituj. Po posledním kroku skonči. V panelu odpověz jen krátce: hotové kroky, splněná kritéria, cesta k `result-b.md`.

Předpoklad: brief a je převzatý. Všechny vzdálenosti se měří od **nového vnějšího líce paty**, ne od líce v `result.md`. Zesílení je asi 0,7–1,1 m, takže posuny z `result.md` se o ně zkrátí.

## P1 — vrstva úpravy u paty v `kopec.py`

Nová vrstva, jen s `hill=1`, za stávajícími vrstvami a před prohlubněmi. Terén u paty: počátek strmého boku nejvýš 1,0 m od líce paty (007-A4). Podélně se úprava plynule vytratí, takže nevznikne schod ani nový ostrý roh. Prohlubně (priority-flood) terén jen zvedají, proto ověř, že úpravu nezruší. Úpravu omez maskou podél zadaných úseků. Plochy `YARD`, `GARDEN`, předhradí, vnitřní cesta, koryto řeky a `PADS` zůstanou na hodnotách před úpravou.

## P2 — K05 a K06 (plošiny na severozápadě)

- K05, staničení 11,0–18,6 m (od bodu A v `result.md`): přiblížit zlom k patě.
- K06, staničení 0,5–10,1 m: totéž. Do už strmého K07 navázat plynulým obloukem. Severozápadní oblouk vrstevnic s R ≥ 5 m.

## P3 — zaoblení rohů

- K07/K08 (−102,3; −130,6 j.): posun horní hrany 0 m, vrstevnice +1 až +7 zaoblit na R ≥ 5 m a změnu vytratit před korytem. Nízký práh na protějším břehu se nehýbe.
- Vedlejší kontroly, posun 0 m: K08/K09 (hladiny +9 až +10, nezasahovat do srázu pod věží), K03/K04 (hladina +10, mimo opěrnou zeď a G1), R04/R03 (hladina +6, jen venku od zalomení, beze změny spádu cesty a hrany stájí). Zaoblit jen tam, kde to jde bez posunu zlomu. Co nejde, zapiš.
- **K12 se nemění** (zahrada, 007-A4, rozhodl designer).

## P4 — měření po

Pracovní terén a v1 do `build/`. `mer.py` přizpůsob tak, aby měřil od nového líce paty a očekával nový hash v1 (parametr nebo konstanta s komentářem; původní chování zůstane volbou, aby šlo měření před zopakovat). Výstup do `build/po/`. Tabulka před/po do `result-b.md`: úsek, první zlom před/po, plošina >3 m před/po, R rohů před/po.

## Kritéria přijetí

1. `build/otisky-b.txt` existuje. `mer.py` s původní volbou dává na odevzdané v1 stejné hodnoty jako `build/pred/`.
2. K05 (st. 11,0–18,6 m) a K06 (st. 0,5–10,1 m): první zlom do S je nejvýš 1,0 m od nového líce paty na všech stanicích a žádná stanice nemá plošinu od paty širší než 1,0 m.
3. Roh K07/K08: vrstevnice +1 až +7 mají R ≥ 5 m (metodou `rohy.csv`). U vedlejších rohů je R před/po zapsané, a kde je pod 5 m, je zapsaný i důvod.
4. K12 a zahrada: výšky terénu v `GARDEN` se neliší o víc než 0,01 kroku.
5. Mimo masku úprav se terén neliší (rozdíl výšek na mřížce ≤ 0,01 kroku). Mapa rozdílů je jako PNG v `build/`.
6. Cesta (`downhill steps on path` prázdné jako dřív), most, koryto, hladina a G1 beze změny. Výpis `terrain.py` před a po je v `build/`.
7. Nikde nevznikl nový ostrý roh vrstevnic (R < 5 m) do 4 m od paty, který nebyl už před úpravou. Seznam je v `result-b.md`.
8. `porovnej.py` na pracovní v1 hlásí změny jen u hradby jádra, vrstevnic a legendy. Staré režimy (bez `hill=1`) mají stejné hashe.

## Doplněk mastera po revizi 007a (2. 12. 2026)
- Pata u západního srázu K07/K08 leží asi 0,26 m od tučné vrstevnice zlomu; po úpravě terénu musí zlom zůstat **u paty**. U jižního ostění G1 se při ořezu ztratila původní tučná vrstevnice (je celá uvnitř paty): zkontroluj, že po úpravě vrstevnice u G1 dává smysl (zlom svahu u paty, ne zmizelý).
