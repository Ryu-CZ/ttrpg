Builder: pi, openai-codex/gpt-6.2-sol, thinking medium — d4

# 006 — brief d4: oprava řezu T1 podle review-d-2

Smíš měnit jen `maps/nastroje/etapa4_t1.py`, `build/result-d4.md`, `build/d4/`. Nezapisuj do `maps/svicov-plan-v4*`. Generuj jako v d3 (`ETAPY=etapa4.py … draw.py ../../work/008-teren-sever/build/teren-s.excalidraw <výstup>`); `regrese-a.sh` exit 0. Čti `review-d-2.md`, `build/result-d3.md`.
1. [hurts] Popisky v řezu E–E′ se nesmí krýt s okny, kótami ani čarou střechy („vjezd“, „3,00 m“, „sev. dveře“, „strážnice“, „6,00 m“, „2,85 m“): přesuň je mimo prvky, případně s odkazovou čárou. Ověř skriptem (obdélníky textů × prvky), překryvy 0.
2. [hurts] Schody v řezu: řež je celé (15 stupňů, 3,2 m, výška +3,80 → +7,00, šikmý průsek), dolní konec na podlaze +3,80, horní na desce +7,00 u otvoru; úhel a světlá výška 2,21 m u 3. nášlapu nakresli kótou.
3. [minor] Detail JV/JZ: výškové kóty s kótovacími čarami; štítek 0,50 m od zdi odsuň; dolní konec zdi uzavři.
4. Kontrola v nativním Excalidrawu: použij postup z `work/008-teren-sever/build/native.mjs`, výřez T1 ulož jako `build/d4/native-t1.png` a prohlédni.
Měření před/po v `result-d4.md` (D–D, ochoz, výhledy T1 beze změny). Po dokončení: `herdr agent prompt master 'builder: 006 brief d4 hotový, viz work/006-etapa-4/build/result-d4.md'`.
