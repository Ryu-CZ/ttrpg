# R3-1 integrace (master, 1. 12. 2026)

Krátký krok (~10 min). Pracuj v hlavním repu `/home/tomt/sandbox/ttrpg/lore/svicov` (ne ve worktree), základ 89fd3ae.

1. `git apply --3way` postupně `work/004-etapa-3/patches/R3-1a.patch` a `R3-1b.patch` (oba mění jen `maps/nastroje/etapa3.py`). Při konfliktu ho vyřeš tak, aby zůstaly obě změny.
2. Regeneruj terén a v1–v3 s PNG postupem z oddílu 0 `work/004-etapa-3/result.md` přímo do `maps/`.
3. Ověř v1/v2 (Excalidraw i PNG) proti `maps/nastroje/README.md` (beze změny). Výřez pohledu SZ křídla a řezu věžičkou do `work/004-etapa-3/kontrola/r3-R3-1i/`.
4. Do `work/004-etapa-3/r3/R3-1i.md` ≤6 řádků: co se aplikovalo, konflikty, SHA-256 v1–v3, shoda.

Necommituj, neměň README ani nic jiného.
