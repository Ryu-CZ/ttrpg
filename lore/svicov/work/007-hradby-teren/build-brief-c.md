Builder: pi, openai-codex/gpt-6.2-sol, thinking medium — ustupující římsy v řezech a pohledech, kde je hradba vidět, aby souhlasily s novým plánem a terénem

# 007 — hradby a terén, brief c: Římsy v řezech a pohledech v1–v3 (R1–R3)

Výstup: `work/007-hradby-teren/build/result-c.md`.

## Společná pravidla (briefy a–d)

- Čti projektové `AGENTS.md`, `maps/nastroje/README.md`, `work/DECISIONS.md` (oddíl 007), `work/007-hradby-teren/result.md` (měření K1, přijaté masterem) a `work/ASSUMPTIONS.md` (řádky 007-A1 až 007-A4).
- Pracuj v hlavní kopii `/home/tomt/sandbox/ttrpg/lore/svicov`. Worktree `ttrpg-wt/b` nepoužívej. Briefy jdou za sebou (a → b → c → d) a každý začne až po převzetí předchozího masterem. Jinak zapiš `build/returned-c.md` s důvodem a skonči.
- **Zpětné doplnění etapy 0** (výjimka uživatele z 30. 11. 2026, rozhodnutí 007): v1, v2 a v3 se změnit smějí. Měnit smíš jen hradbu jádra (zesílení ven), terén u paty, výřezy, kde je hradba vidět zvenku nebo v řezu, legendu a README. **Vnitřní líc hradby a všechny vnitřní stavby zůstávají přesně stejné.** Hradby se nepřesouvají.
- **Staré režimy se nemění:** změny patří do `etapa0.py` (a do `kopec.py` pro terén), zapnuté jen s terénem `hill=1` (`svicov_hill`), ne do `draw.py`. Původní v1 bez `ETAPY` (sha256 `62e0f5e0…6748` z README) a starší režimy v `work/003-prirozeny-kopec/overeni/overeni.sh` musí dát stejné hashe jako před úpravou. `terrain.py` bez voleb musí dát stejné bajty.
- Spouštění: `~/.venvs/svicov/bin/python`, terén a v1/v2 podle `maps/nastroje/README.md`, v3 podle `work/004-etapa-3/result.md` (`ETAPY=etapa3.py … draw.py <teren> <v3>`). 1 j. = 0,12 m, plátno je 4× zvětšené, y roste k jihu, výšky terénu v krocích (≈ 1 m), výšky staveb v m od Z_REF.
- **Otisk před:** briefy a–c začnou zápisem `build/otisky-c.txt`: sha256 odevzdaných v1–v3 (excalidraw i náhledy), `git rev-parse HEAD`, datum a čas. Zatím se do `maps/svicov-plan-v*.excalidraw` nezapisuje. Pracovní výstupy patří do `work/007-hradby-teren/build/`, nové odevzdané soubory vytvoří až brief d.
- **Kontrola vnitřku po každém kroku:** skript `build/porovnej.py` (napíše ho brief a) porovná pracovní v1–v3 s odevzdanými a vypíše změněné prvky podle id. Mezi změněnými smějí být jen prvky hradby jádra (`zdivo-*` jádra), vrstevnice, legenda a prvky výřezů, kde je hradba nebo terén. Cokoli jiného je chyba.
- Čísla nevymýšlej. Co chybí, zvol nejmenší rozumnou hodnotu, popiš ji jako předpoklad a zapiš do `build/result-c.md` (oddíl „Nové předpoklady“). `ASSUMPTIONS.md`, kánon a `work/006-etapa-4/` neměň.
- Každý krok ≤ 10 min. Po každém kroku krátký zápis do `build/result-c.md` (co, čísla kontroly, výsledek `porovnej.py`). Necommituj. Po posledním kroku skonči. V panelu odpověz jen krátce: hotové kroky, splněná kritéria, cesta k `result-c.md`.

Předpoklad: briefy a a b jsou převzaté. Zemní čáry ve výřezech se berou z nového terénu.

## R1 — soupis

Projdi výřezy v2 a v3 (`etapy_zastavby.py`, `etapy_vez.py`, `etapa3.py`) a vypiš každý řez a pohled, kde je vidět vnější líc hradby jádra: pohled zvenčí na knihovnu (v2), řez věží (v2), řez A–A a podélný náčrt knihovny, řez B–B a pohled SZ křídla (v3) a další, pokud jsou. Ke každému uveď proměnné, které kreslí hradbu (např. `rez4b-hradba`, `_co`, `_ci`, `H_WALL`, `H_FOOT`, a ve v3 existující „west thickening“ `_pad_w`). Zapiš i to, jak se má nová pata k `_pad_w`. **Pokud by se zesílení zdvojilo nebo střetlo s pilíři knihovny, zastav se** (`build/returned-c.md`).

## R2 — řezy

Do každého řezu nakresli vnější líc paty (1,9 m na patě, 007-A1) a dvě ustupující římsy na +2,5 a +5,0 s kamenným krytím se spádem ven (007-A2). Nad +5,0 zůstává dnešní koruna. Vnitřní líc, ochoz a vnitřní stavby se nemění. Kóty říms a tloušťky.

## R3 — pohledy zvenku

Do pohledů zvenku (knihovna v2 a další ze soupisu) přidej linie říms a novou patu. Okna, prevét a nadezdění zůstávají. Pod oknem musí římsa ležet níž než parapet.

## Kritéria přijetí

1. `build/otisky-c.txt` existuje. Soupis R1 je úplný: každý výřez s hradbou je uvedený, nebo je u něj napsané, proč se nemění.
2. V každém řezu je tloušťka na patě 1,9 m ± 0,1 m a koruna nad +5,0 má stejnou tloušťku jako před úpravou (± 0,02 m). Výšky říms jsou +2,5 a +5,0 ± 0,05 m.
3. Řezy souhlasí s plánem: vzdálenost vnějšího líce paty od vnitřního líce v řezu se liší od plánu v místě řezu nejvýš o 0,1 m. Tabulka je v `result-c.md`.
4. Každá římsa leží aspoň 0,3 m pod parapetem okna, které je nad ní. Jinak je to zapsané jako nález a okno se nemění.
5. Zemní čára v řezech a pohledech je z nového terénu a pata na ní stojí (pata nad terénem nevisí, rozdíl ≤ 0,1 m).
6. Mrtvý úhel: v každém řezu změř vodorovnou šířku pásu u paty, který z cimbuří (oko +7 + 1,6 m, nad vnějším lícem koruny) není vidět, před úpravou i po ní. Tabulka je v `result-c.md`, nic se podle ní nemění.
7. `porovnej.py` na pracovní v2 a v3 hlásí změny jen u hradby jádra, vrstevnic, legendy a prvků výřezů s hradbou nebo terénem.
