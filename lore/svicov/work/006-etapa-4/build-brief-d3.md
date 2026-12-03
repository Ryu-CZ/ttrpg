Builder: pi, openai-codex/gpt-6.2-sol, thinking medium — d3

# 006 — brief d3: oprava řezu věží T1 (review-d-1, nález 1 + 6)

Smíš měnit jen `maps/nastroje/etapa4_t1.py`, `etapa4_rezy_c.py`, `etapa4_rezy_d.py`, `build/result-d3.md`, `build/d3/`. Nezapisuj do `maps/svicov-plan-v4*` ani `etapa4.py`. Generuj `ETAPY=etapa4.py ~/.venvs/svicov/bin/python -B draw.py ../../work/008-teren-sever/build/teren-s.excalidraw <výstup>` z `maps/nastroje` (terén je teď 008; regrese `bash work/006-etapa-4/build/regrese-a.sh` musí dál dát exit 0). Čti `review-d-1.md`, `build/result-d2.md`, `build-brief-d2.md`.

1. **[blocking] Řez věží E–E′.** Dnešní osa vede úzkou severní špicí (světlá šířka 0,9 m) a střecha nad ní je zavádějící. Veď řez po delší ose trojúhelníku (např. od JZ ke SV, nebo od jižního k severnímu rohu), aby ukazoval strážnici, schody, dveře a okna. Střechu odvoď z reálného půdorysu: stanová střecha nad trojúhelníkem, hřeben/vrchol +13, korunu zdí +10; uveď výsledný sklon a světlé výšky v kótách. Výšky ok proti stolu/podlaze +7,0 uveď. Půdorys +7 a výhled (SV výjimka, parapety +7,00) se nesmějí změnit.
2. **[minor] Kosmetika:** C–C: kótu „+7,05 vazný trám“ odveď tak, aby neprotínala čáru střechy. D–D: odkazové čáry u seznamu kót vlevo, měřítko popiš správně. T1 detail JV/JZ: přidej měřítko a kóty, nebo zruš „(4×)“.
3. Měření před/po v `result-d3.md` (kóty se nesmí zhoršit: D–D ≥ 4,0 m, ochoz C–C 0,56 m, výhledy T1).
Po dokončení: `herdr agent prompt master 'builder: 006 brief d3 hotový, viz work/006-etapa-4/build/result-d3.md'`. Kresba musí zůstat česky, v měřítku, bez tajemství DM, nic za vnějším lícem.
