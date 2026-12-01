# HANDOFF (master, 1. 12. 2026) — práce přerušena kvůli přesunu PC
1. HEAD = 0f91615 (004/5b), pushnuto. Pracovní kopie: necommitnutá oprava 003/fix-3a.
2. fix-3a (`work/003-prirozeny-kopec/fix-3.md`): builder přepsal `maps/nastroje/sraz.py` (záloha diffu `fix-3a-sraz-wip.diff`), regenerace v1–v3 přerušena uprostřed. Mapy/PNG v pracovní kopii mohou být rozbité.
3. Další krok: znovu spustit buildera na fix-3a (dokončit regeneraci, měření, výřezy `kontrola/fix-3a/`, result.md), pak vizuálně porovnat s `uzivatel-nacrt-sraz-u-veze.png`. Při selhání: `git checkout -- lore/svicov/maps` a začít od diffu.
4. Hashe v1/v2 se kvůli terénu změní; README aktualizuje master po kontrole. Pak commit + push, potom fix-3b (běh 1 k převětu).
5. 004: revize 1 hotová (`work/004-etapa-3/review-1.md`, 9 nálezů, 4 blokující). Designer napsal `fix-r1.md` (8 kroků R1-1a…R1-8). Spustit až po commitu 003/fix-3; řádek 7 (vstupní terén) upravit na nový terén. Builderovi zadávat vždy jen jeden oddíl.
6. Pak revize 2 pro 004 a souhrn uživateli (otevřené volby: Přijímna, podloubí, most A).
7. Netknout: `maps/svicov-plan-etapa3-vize.excalidraw`, `maps/svicov-tom-plan*.excalidraw`, `lore/svicov/.claude/`. work/ je v .gitignore.
