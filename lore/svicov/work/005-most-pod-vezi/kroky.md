# 005 — kroky buildera (master, 1. 12. 2026)

Návrh: `navrh.md` (oddíl „Kroky buildera“). Každý krok zvlášť, ≤10 min. Společná pravidla:

- Pracuj ve svém worktree na commitu, který uvede master. Měň jen soubor(y) kroku.
- Terén a v1–v3 generuj do dočasné složky postupem z oddílu 0 `work/004-etapa-3/result.md`. Do `maps/` hlavního repa nic negeneruj.
- Výstup: patch proti základu do `work/005-most-pod-vezi/patches/K<n>.patch`, poznámka `r/K<n>.md` (≤10 řádků: co, čísla, SHA-256 v1–v3), výřez `kontrola/K<n>/` (světlý náhled). Absolutní cesty do hlavního repa `/home/tomt/sandbox/ttrpg/lore/svicov/work/005-most-pod-vezi/`.
- Necommituj. Bez odvodnění a jemného ladění. Při nejasnosti zapiš otázku do poznámky a skonči.

## Po revizi 1 (základ `03b62d7`, worktree čisté)

**K7 — zátoka po starém mostu (builder-codex, worktree a, ≤10 min).** Revize 1, nálezy 1 a 2 (`review-1.md`, `kontrola/rev1/v1-zbytky.png`). U řeky pod JV srázem zůstala plochá zátoka s rovným dnem a ostrými rohy po starém nájezdu a drobné ostrůvky vrstevnic. Rozšiř oblast srázu z K1 (`sraz.py`, případně stopy v `kopec.py`) až k břehu řeky, aby svah od koruny k vodě klesal souvisle a vrstevnice běžely husté a souběžné k VSV jako bílé čáry v náčrtu uživatele. Bez ostrůvků. Řeku, nový most a cestu neměň. Patch `patches/K7.patch`, poznámka `r/K7.md`, výřez před/po `kontrola/K7/`.

**L1 — popisky (builder-pi, worktree b, ≤10 min).** (a) Popisek „brána“ ve v1–v3 se dotýká zelené cesty (revize 1, nález 3): posuň ho z cesty. (b) Ve v3 u věžičky (revize 5 etapy 3, `work/004-etapa-3/review-5.md`): dvoje dveře nad sebou spoj do jednoho popisku „dveře nad sebou: +1,5 do dvora, +3,8 do mezipatra“ s jedním odkazem; dva dosavadní popisky dveří zruš. Patch `patches/L1.patch`, poznámka `r/L1.md`, výřezy `kontrola/L1/`.
