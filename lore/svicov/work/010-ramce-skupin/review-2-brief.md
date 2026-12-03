# Review 010a-2 — ověření oprav po review-1

Výstup: `work/010-ramce-skupin/review-2.md`, pak `herdr agent prompt master 'reviewer: review-2 hotová, N blocking, N hurts, N minor'`. Nic neopravuj.
Stav: `maps/svicov-plan-v4-etapa4.excalidraw`, sha `75ec0a62…3612`, HEAD. Opravy z `review-1.md`: H1 (titulek „D. Řez schodištěm věžičky“), H2 (sloupce etapy 3: s,k x=3856; q,w,x,y x=5476; rám skupiny 3 šířky 4908), M3 (Detail stájí size 14,4), M4 (README).
1. Zopakuj nezávislý skript z review-1 (počty 7026, ID, indexy, mapa beze změny proti `git show HEAD~2:…` nebo před-010a v4, každý prvek celý v jednom rámu, mezery: skupiny ≥128, podskupiny 112 i mezi Knihovna|Věžička|SZ, náhledy 56, nadpis k cizímu rámu ≥80, plátno −992…7064 × −4528…6805).
2. Nezávislá regenerace v4 → sha, regrese `regrese-a.sh` rc 0, rerender PNG shodný s `maps/*-nahled*.png`, README sha a text.
3. Zrakem RS=1,2: nadpis skupiny 3 a styk s mapou, k (část D vs C: žádná dvojice „C.“, odkazy v textu), d (detail stájí), pohled na celý PNG: oddělení podskupin je vidět, tři úrovně rámů nikde.
4. Dosud nehlídané: čtenář dokáže z čísel 0.1…4.7 a mezer trasovat pořadí čtení; najdi cokoli, co ho zdržuje (např. osamělé tituly, nepřiřazené popisky vedle rámů).
