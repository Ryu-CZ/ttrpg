# AB-integrace (master, 1. 12. 2026)

Krátký krok (~10 min). Pracuj v hlavním repu `/home/tomt/sandbox/ttrpg/lore/svicov` (ne ve worktree).

1. `git apply --3way work/004-etapa-3/patches/AB-codex.patch` (patch obsahuje R2-1d i posun popisků; mění jen `maps/nastroje/etapa3.py`).
2. Regeneruj terén, v1, v2, v3 a PNG postupem z oddílu 0 `work/004-etapa-3/result.md` přímo do `maps/`.
3. Ověř: SHA-256 v3 Excalidraw = `0cb2e3356a8fa700533b05b7297170d024c742cf712e8777009437250a1c1bf3`, v3 PNG = `ee3a332906c84798b6d18803620c1a88d17fa117e8c8c76addd949102acfd26b` (z `r3/AB-codex.md`); v1/v2 Excalidraw i PNG podle `maps/nastroje/README.md`.
4. Do `work/004-etapa-3/r3/AB-integrace.md` napiš 5 řádků: co se aplikovalo, hashe, shoda ano/ne.

Necommituj, neměň README ani nic jiného. Při neshodě hashů napiš rozdíl a skonči.
