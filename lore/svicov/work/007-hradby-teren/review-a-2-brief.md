Reviewer: pi, claude-bridge/claude-sonnet-5-5 — kolo 2, nic neopravuj

# 007 brief a — revize, kolo 2

Ověř opravy po `review-a-1.md` podle `build/fix-a1.md` a oddílu „Opravy po revizi 1“ v `build/result-a.md` (čti ho až po vlastním měření). Vlastním měřením zkontroluj:
1. Nález 1: pata v SV rohu končí na líci RET; průnik paty s RET a s plochou za jeho východním lícem = 0 m² (v1, v2, v3). Vyrenderuj SV roh zblízka a přečti obrázek.
2. Nález 2: `leg-koruna`, `leg-koruna-t` ve sloupci legendy (x −800 / −688), řádkování shodné; v1, v2, v3. Vyrenderuj legendu.
3. Nález 3: zbytkové polygony pryč a viditelná geometrie beze změny (0 m² rozdílu u viditelných těles).
4. Nález 5 zapsán jako výjimka.
5. Regrese kola 1 stále platí: vnitřní líc, vůle k pásu cesty ≥ 0,50 m od okraje, G1 2,0 m, dvířka do zahrady, tloušťka paty (vzorky), odevzdané `maps/svicov-plan-v?-*.excalidraw` beze změny (`git status` v `maps/` bez změn v plánech).
6. Cokoli nového, co oprava rozbila.

Výstup `work/007-hradby-teren/review-a-2.md` (nálezy nebo „no findings“). Zpráva: herdr agent prompt master 'reviewer: review-a-2 hotová, <počet nálezů>'.
