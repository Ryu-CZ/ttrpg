# Review 011-1 — vnější líc hradeb (příkos + krytí na +7)

Výstup: `work/011-lic-hradeb/review-1.md` (blocking/hurts/minor), pak `herdr agent prompt master 'reviewer: 011 review-1 hotová, N blocking, N hurts, N minor'`. Nic neopravuj; nečti úvahy buildera. Zadání: `navrh.md` (oddíly 1, 3, 5–7), `build-brief.md`. Stav: HEAD, v4 sha `04ed686b…2f92`, předchozí `e19d7e86…` (HEAD~1).
1. Kritéria navrhu oddíl 7 všechna, vlastním skriptem. Uživatelův požadavek: na vnějším líci obranné zdi žádná stupňovitá plocha, po které lze lézt — projdi VŠECHNY řezy a pohledy ve v4 (i ty mimo seznam, štíty předhradí, `c-rimsa`, pilíře, věž, brána) a hlas každý zbylý odskok/římsu na obranné straně.
2. Příkos: geometrie, sklony, kóty a popisky proti sobě i proti terénu; krytí W nezakrývá okna, ochoz ani okapy; co je řez a co pohled za řezem.
3. Shared moduly byly upraveny (`etapa0.py`, `etapy_*.py`, `etapa3.py`): `regrese-a.sh` rc 0, v1–v3 beze změny; přepínač dobře ohraničen.
4. Diff prvků jen v dotčených místech; rozložení 010 drží; regenerace dvakrát; README hash; legenda a poznámka o v1–v3.
5. Zrakem RS=1,2 všechny měněné náhledy, světlý i tmavý: kolize popisků, čitelnost.
