# Review 009-2 — doplnění vizuální kontroly

Kolo 1 (`review-1.md`): 0 blocking, 0 hurts, 4 minor (nadpis→rámeček 46 j. místo 56 a barvy už před 009 jsou záměrně přijaté; master je bere jako vědomé). Dokonči, co kolo 1 vynechalo. Výsledek do `work/009-rozlozeni-nahledu/review-2.md`, pak `herdr agent prompt master 'reviewer: review-2 hotová, N blocking, N hurts, N minor'`.

1. Zvětšené výřezy `RS=1.2` (`maps/nastroje/render.py`) v4: okolí všech čtyř nadpisů, styk mapy s rámečky etapy 3 vpravo a s `v-ramec` nahoře, a dolní řada etapy 4 (e4c, d, pohled-předhradí). Hledej ořezané popisky, text přes hranu rámečku, popisek oddělený od svého náhledu.
2. Tmavý PNG `maps/svicov-plan-v4-etapa4-nahled-dark.png`: prohlédni celý zmenšený a jeden výřez; čitelnost nadpisů.
3. Zkontroluj, že nadpisy v tmavém režimu nesplývají s pozadím (barva `#1e1e1e` se v dark renderu invertuje?).
Nic neopravuj.
