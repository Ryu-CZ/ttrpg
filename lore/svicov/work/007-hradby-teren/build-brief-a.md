Builder: pi, openai-codex/gpt-6.2-sol, thinking medium — geometrie zesílení hradby ven v plánu; musí přesně navázat na bránu, věž a mladší zdivo, aniž by se pohnul vnitřní líc

# 007 — hradby a terén, brief a: Zesílení hradby ven v plánu (Z0–Z3)

Výstup: `work/007-hradby-teren/build/result-a.md`.

## Společná pravidla (briefy a–d)

- Čti projektové `AGENTS.md`, `maps/nastroje/README.md`, `work/DECISIONS.md` (oddíl 007), `work/007-hradby-teren/result.md` (měření K1, přijaté masterem) a `work/ASSUMPTIONS.md` (řádky 007-A1 až 007-A4).
- Pracuj v hlavní kopii `/home/tomt/sandbox/ttrpg/lore/svicov`. Worktree `ttrpg-wt/b` nepoužívej. Briefy jdou za sebou (a → b → c → d) a každý začne až po převzetí předchozího masterem. Jinak zapiš `build/returned-a.md` s důvodem a skonči.
- **Zpětné doplnění etapy 0** (výjimka uživatele z 30. 11. 2026, rozhodnutí 007): v1, v2 a v3 se změnit smějí. Měnit smíš jen hradbu jádra (zesílení ven), terén u paty, výřezy, kde je hradba vidět zvenku nebo v řezu, legendu a README. **Vnitřní líc hradby a všechny vnitřní stavby zůstávají přesně stejné.** Hradby se nepřesouvají.
- **Staré režimy se nemění:** změny patří do `etapa0.py` (a do `kopec.py` pro terén), zapnuté jen s terénem `hill=1` (`svicov_hill`), ne do `draw.py`. Původní v1 bez `ETAPY` (sha256 `62e0f5e0…6748` z README) a starší režimy v `work/003-prirozeny-kopec/overeni/overeni.sh` musí dát stejné hashe jako před úpravou. `terrain.py` bez voleb musí dát stejné bajty.
- Spouštění: `~/.venvs/svicov/bin/python`, terén a v1/v2 podle `maps/nastroje/README.md`, v3 podle `work/004-etapa-3/result.md` (`ETAPY=etapa3.py … draw.py <teren> <v3>`). 1 j. = 0,12 m, plátno je 4× zvětšené, y roste k jihu, výšky terénu v krocích (≈ 1 m), výšky staveb v m od Z_REF.
- **Otisk před:** briefy a–c začnou zápisem `build/otisky-a.txt`: sha256 odevzdaných v1–v3 (excalidraw i náhledy), `git rev-parse HEAD`, datum a čas. Zatím se do `maps/svicov-plan-v*.excalidraw` nezapisuje. Pracovní výstupy patří do `work/007-hradby-teren/build/`, nové odevzdané soubory vytvoří až brief d.
- **Kontrola vnitřku po každém kroku:** skript `build/porovnej.py` (napíše ho brief a) porovná pracovní v1–v3 s odevzdanými a vypíše změněné prvky podle id. Mezi změněnými smějí být jen prvky hradby jádra (`zdivo-*` jádra), vrstevnice, legenda a prvky výřezů, kde je hradba nebo terén. Cokoli jiného je chyba.
- Čísla nevymýšlej. Co chybí, zvol nejmenší rozumnou hodnotu, popiš ji jako předpoklad a zapiš do `build/result-a.md` (oddíl „Nové předpoklady“). `ASSUMPTIONS.md`, kánon a `work/006-etapa-4/` neměň.
- Každý krok ≤ 10 min. Po každém kroku krátký zápis do `build/result-a.md` (co, čísla kontroly, výsledek `porovnej.py`). Necommituj. Po posledním kroku skonči. V panelu odpověz jen krátce: hotové kroky, splněná kritéria, cesta k `result-a.md`.

## Z0 — výchozí stav a měření před

- `build/otisky-a.txt` (viz společná pravidla).
- **Měření před:** spusť `~/.venvs/svicov/bin/python -B work/007-hradby-teren/mereni/mer.py --vse` beze změn skriptu a ulož kopii `mereni/tabulka.md`, `stanice.csv` a `rohy.csv` do `build/pred/`. Hodnoty musí souhlasit s `result.md`.
- Napiš `build/porovnej.py` (porovnání prvků podle id, viz pravidla) a ověř ho na nezměněné v1 (0 změn).
- Pro každý úsek K01–K13 z `result.md` zjisti dnešní tloušťku hradby (z `draw.py`: `C1` = 9,5 j., `C2` = 8,0 j., `face(..., 8.0)`, `center(..., 7.0)` a další) a co přiléhá k vnějšímu líci: G1 a průchod, věž, mladší zdivo (`GATEB`, `ENTR`, `RET`, `STAB`), dvířka do zahrady, prevét (`PREVET`), cesta (`ROAD`), příchod k mostu, skalní hrana. Tabulka do `result-a.md`.

## Z1 — pata na severu a západě (K01–K09)

V `etapa0.py`, jen se `svicov_hill`: k tělesu `MAIN` přidej zesílení na vnějším líci, tak aby tloušťka na patě byla 1,9 m (007-A1). Přídavek = 1,9 m − dnešní tloušťka úseku. Těleso je stejného druhu jako hradba (stejná šrafa a styl líců, nepravidelnost líce jako u `MAIN`). Věž, příčné zdi a mladší zdivo se nezesilují.

## Z2 — pata na jihu a východě (K10–K13) a napojení

Stejně pro K10–K13. Napojení:
- **na cizí těleso** (věž, mladší zdivo, stáje): zesílení končí na jeho líci bez mezery a bez překryvu;
- **u volného konce:** náběh 45° zpět do starého líce, nikdy volné čelo do průchodu;
- **G1:** průchod zůstane na ose a na šířce, jen se prodlouží o zesílení, ostění sleduje nový líc;
- **dvířka z kuchyně do zahrady:** otvor projde i novou patou;
- **prevét:** zesílení pod ním zůstane, jen zapiš vodorovnou vůli mezi vnějším okrajem arkýře a líci paty a obou říms (+2,5 a +5,0, 007-A2).

## Z3 — značení v plánu a kontrola v1

Vnější líc koruny (dnešní vnější líc) se kreslí jako tenká čárkovaná čára uvnitř tělesa, s položkou v legendě „líc koruny hradby (nad římsami)“ (007-A3). Vygeneruj pracovní v1 do `build/` a změř.

## Kritéria přijetí

1. `build/pred/` obsahuje měření před a souhlasí s `result.md` (tabulka bajtově, nebo s výpisem rozdílů = 0).
2. Vnitřní líc hradby je v pracovní v1 shodný s odevzdanou v1 (Hausdorffova vzdálenost vnitřních prstenců jádra ≤ 0,01 j.).
3. Tloušťka na patě je 1,8–2,0 m u každé stanice K01–K13, kde zesílení je. Výjimky (napojení, náběhy, mladší zdivo) jsou vyjmenované v tabulce s důvodem.
4. Žádný překryv zesílení s věží, mladším zdivem, stájemi, cestou ani příchodem k mostu (0 m²). Nejmenší vůle ke každé cestě je zapsaná v m. Pod 0,5 m se builder zastaví (`build/returned-a.md`).
5. Průchod G1 má po celé délce světlou šířku jako dnes (± 0,05 m). Dvířka do zahrady procházejí celou tloušťkou.
6. Vůle prevétu proti líci paty a říms je zapsaná. Pokud padá na římsu (vůle < 0,3 m), je to zapsané jako nález, nic se nemění.
7. `porovnej.py` na pracovní v1 hlásí změny jen u prvků hradby jádra a legendy.
8. Původní v1 bez `ETAPY` a v1 ze starého terénu (`OLD`, bez `hill=1`) dávají stejný sha256 jako před úpravou.
