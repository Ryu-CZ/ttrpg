# 005 — K6 + K7: integrace a otisky (master, 1. 12. 2026)

Krok ≤10 min, hlavní repo `/home/tomt/sandbox/ttrpg/lore/svicov` (ne worktree), základ HEAD.
1. `git apply --3way` postupně `work/005-most-pod-vezi/patches/K1.patch` … `K5.patch`. Konflikt zapiš a skonči.
2. Regeneruj terén a v1–v3 s PNG (i tmavé náhledy, pokud je README vede) postupem z oddílu 0 `work/004-etapa-3/result.md` přímo do `maps/`.
3. Porovnej SHA-256 v1 a v2 s `work/005-most-pod-vezi/r/K5.md` (musí se shodovat; v3 se liší, protože HEAD obsahuje navíc R3-2 a R3-3). Zapiš nové otisky v1/v2 do `maps/nastroje/README.md` (uživatel souhlasí se změnou) a ověř je skriptem/příkazem z README.
4. Výřez stejného místa (JZ most, plošina, brána, JV sráz) ve v1, v2 a v3 vedle sebe: `kontrola/K6/v1-v2-v3.png`.
5. `r/K6.md` ≤8 řádků: aplikace, hashe, shoda s K5, co se v README změnilo.
Necommituj.
