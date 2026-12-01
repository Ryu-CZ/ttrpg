# 004 · srovnávací úkol pro builder (master, 1. 12. 2026)

Stejný úkol dělají dva buildery (codex a pi), každý ve svém worktree. Výsledky se porovnají. Pracuj jen ve svém worktree; do hlavního repa (`/home/tomt/sandbox/ttrpg/lore/svicov/work/004-etapa-3/`) zapisuj jen své výstupy se svou značkou `<X>` (`codex` nebo `pi`).

Kontext: `fix-r2.md`, `r3/R2-1d.md`, `r3/R2R.md`, `result.md` oddíl 0 (postup generování), `fix-r1.md` (pravidla).

1. Ve worktree (základ cbd6917) aplikuj `patches/R2-1d-na-11104e0.patch` na `lore/svicov/maps/nastroje/etapa3.py` (`git apply --3way`).
2. Popisek podesty ve věžičce (z R2-1) kříží odkazovou čáru popisku „dveře z věžičky do mezipatra +3,8“ (`r3/R2R.md`, bod 2). Posuň popisek nebo odkaz tak, aby se nekřížily a odstup textu od kresby byl ≥3 j. Nic jiného neměň.
3. Vygeneruj terén a v3 do dočasné složky (ne do `maps/`), vyrenderuj PNG.
4. Výstupy: patch obou změn proti cbd6917 `patches/AB-<X>.patch`; výřez okolí věžičky (podesta, schody ven, oba popisky) `kontrola/r3-AB-<X>/vezicka.png`; zpráva `r3/AB-<X>.md` (co jsi změnil, nejmenší odstupy popisků, počet křížení, SHA-256 v3 a PNG, čas začátku a konce).

Lokální commit ve worktree smíš udělat; nepushuj, v hlavním repu necommituj. Max ~15 min. Při nejasnosti zapiš do zprávy a skonči.
