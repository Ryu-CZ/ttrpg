# 004 · paralelní buildery (master, 1. 12. 2026)

Kroky jsou v `fix-r1.md` (verze 3), oddíl „Vlna H“. Pravidla tamtéž. Doplňky mastera:

| Builder | Pane | Worktree | Kroky (po jednom, vždy čekej na další pokyn) |
|---|---|---|---|
| builder-a | wA:p9 | `/home/tomt/sandbox/ttrpg-wt/a` | HR-0, pak řetěz H1a → H1b → H1c → H1d → H1g → H1f → H1h |
| builder-b | wA:pA | `/home/tomt/sandbox/ttrpg-wt/b` | H1e, pak H2a |
| builder | wA:p6 | hlavní repo | 003/fix-3b; potom HR-1 až HR-3 (aplikace patchů a regenerace) |

- Pracuj jen ve svém worktree. Do hlavního repa (`/home/tomt/sandbox/ttrpg/lore/svicov/work/004-etapa-3/`) zapisuj jen: patch `patches/<krok>.patch`, poznámky a měření `r3/<krok>.md`, výřezy `kontrola/r3-<krok>/`. `result.md` ani nic jiného v hlavním repu neměň.
- Ve worktree smíš po každém kroku udělat lokální commit (`git commit` v detached HEAD), aby šel patch kroku vyrobit jako `git diff HEAD~1 HEAD -- lore/svicov/maps/nastroje/etapa3.py`. Nepushuj, nevytvářej větve na remote.
- **Terén:** builder-a v kroku HR-0 vygeneruje terén z commitu 57300d3 do `/home/tomt/sandbox/ttrpg/lore/svicov/work/004-etapa-3/teren/` a zapíše SHA-256 do `r3/HR-0.md`. Ostatní ho jen čtou (rychlé běhy do dočasné cesty `$T`). Výstupy v `maps/` nepřepisuj.
- Krok nad ~10 minut: zastav se, zapiš stav do `r3/<krok>.md` a skonči.

- **Terén pro HR-1 (master):** oprava 3b je commitnutá (70e91b3) a běží 3c (řez věže). HR-1 regeneruje v hlavním repu s aktuálním terénem; terén z HR-0 slouží jen rychlým běhům ve worktree.

## Vlna R1 (master, 1. 12. 2026) — worktrees přepnuté na d54b1ef

| Builder | Worktree | Kroky (po jednom, bez čekání, stop při kolizi/nejasnosti/>10 min) |
|---|---|---|
| builder-a | wt/a | R1-1a-1 → R1-1a-2 → R1-1a-3 → R1-1b-1 → R1-1b-2 |
| builder-b | wt/b | R1-1c → R1-2 → R1-3a → R1-3b |
| builder | wt/c (`/home/tomt/sandbox/ttrpg-wt/c`) | R1-6a → R1-6b → R1-6c → R1-9 |

**R1-9 (nový, master):** v pohledu na Přijímnu (S5) dej hroty oken horního podlaží pod přesah střechy (nejvýš okap +9,1 − 0,2 m) a ověř tvar jižního konce knihovny v pohledu proti 4a/4b/4c (patro ustupuje za jižní štít; štít spodní lodi +14,6). Zapiš rozdíl a oprav jen pohled S5.

Terén pro rychlé běhy: vygeneruj si ho jednou do svého scratchpadu z d54b1ef (starý `teren/` po 3c padá).
