Builder: pi, openai-codex/gpt-6.2-sol, thinking medium — textová změna a regenerace v3

# Přejmenování Přijímna → Rychta ve v3 (retroaktivně, jen texty)

Uživatel potvrdil 2. 12. 2026 název **Rychta** (`work/DECISIONS.md`). Výjimka z pravidla „v3 se nemění“: **jen texty** (stejný precedens jako úklid popisků 30. 11.–2. 12.). Geometrie, id a pořadí prvků beze změny.

1. `maps/nastroje/etapa3.py`: všechny viditelné texty „Přijímna“ → „Rychta“ (včetně skloňování: „v Přijímně“ → „v Rychtě“, legenda etapy 3, titulky řezu/pohledu `x-titul`, `y-titul`, popisek `e3-prijimna-t`). **Id a názvy proměnných nepřejmenovávej** (zůstávají `prijimna`). Komentáře a docstringy v angličtině nech nebo uprav na „Rychta (formerly working name Přijímna)“.
2. Regeneruj v3 (`ETAPY=etapa3.py`, příkazy podle `maps/nastroje/README.md`) a světlý i tmavý náhled; v1, v2 a jejich kopie se nesmí změnit (hash shodný).
3. Ověř skriptem (JSON): rozdíl v3 proti `HEAD` = jen texty prvků s původním slovem; 0 změn geometrie, id, pořadí; nikde ve viditelných textech v3 nezůstalo „Přijímn“ (grep), kromě případných historických poznámek v README.
4. README generátoru (`maps/nastroje/README.md`): nové sha256 v3 (+ PNG), jedna věta o přejmenování; `build/result-rychta.md` s novými hashi.
5. Pak v `maps/nastroje/etapa4.py` ověř, že v4 dědí texty z v3 jednou a bez duplicit (pokud v4 přejmenovává samo, zjednoduš, aby výsledek zůstal stejný); v4 přegeneruj; v4 musí mít v3 část shodnou s novou v3 (kromě změn etapy 4). Nový otisk v3 zapiš do `build/otisky-a.txt` jako dodatek „po přejmenování“.
6. Necommituj. Po dokončení: herdr agent prompt master 'builder: Rychta hotovo, viz work/006-etapa-4/build/result-rychta.md'.
