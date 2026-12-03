# Review 010a-1 — rámy skupin, číslování, sloučení g→c a j→k (v4)

Zadání pro reviewera; nečti úvahy buildera. Výstup: `work/010-ramce-skupin/review-1.md` (nálezy od nejzávažnějších, nebo „žádné nálezy“), pak `herdr agent prompt master 'reviewer: review-1 hotová, N blocking, N hurts, N minor'`. Nic neopravuj.

Zadání: `build-brief-a.md`, `navrh.md` oddíly 3, 8.4, 8.8–8.10. Zkoumaný stav: `maps/svicov-plan-v4-etapa4.excalidraw` (sha `a16d8bee…e563`, HEAD), `maps/nastroje/etapa4_rozlozeni.py`.
1. Kontrolní seznam 8.10 celý, nezávisle skriptem: polohy a rozměry 18 rámů dle 8.8, mapa beze změny podle ID proti předchozí v4 (`git show HEAD~1:maps/svicov-plan-v4-etapa4.excalidraw`, nebo commit před sloučením), 7026 prvků, ID unikátní, indexy vzestupné.
2. Každý prvek je celý v jednom rámu skupiny a celý v jednom rámu náhledu (obal bodů čar); g a j mají obsah uvnitř c a k, žádný „sirotek“ ve staré poloze, žádný prvek přes hranu rámu.
3. Mezery: skupinové rámy ≥128, nadpis k cizímu rámu ≥80, náhledy ≥56, podskupiny 112; nic se nepřekrývá.
4. Nadpisy: size 64, fontFamily 5, #1e1e1e, v čáře s mezerou; čára rámu skupiny je `#868e96`, tl. 2, plná; geometrie mezery sedí na šířku textu.
5. Titulky číslované 0.1…4.7 v pořadí čtení (navrh 8.7), bez „etapa N“, size 24; titulky g a j size 14,4.
6. Nezávislá regenerace: `cd maps/nastroje; ETAPY=etapa4.py ~/.venvs/svicov/bin/python -B draw.py ../../work/008-teren-sever/build/teren-s.excalidraw /tmp/x.excalidraw` a sha256; regrese `bash work/006-etapa-4/build/regrese-a.sh` rc 0; README hash v4.
7. Zrakem: celý PNG (světlý i tmavý) a výřezy RS=1,2 u všech pěti nadpisů, u g→c a j→k a u zmenšených rámů etapy 4 (p2, dvůr, e4c, d, předhradí): ořezané popisky, text přes hranu, nadpis přeškrtnutý čárou, tři úrovně rámů, detail oddělený od hlavní kresby, čitelnost nadpisů v tmavém režimu.
