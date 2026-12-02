# Review d-1 (reviewer, kolo 1)

Ověřeno: sha256 všech 9 souborů v `maps/` + 4 kopií (v1 = `svicov-tom-plan-teren`, v2 + 2 PNG v `navrhy/` bajtově shodné) proti `result-d.md`; v README jsou hashe v1/v2 + světlých PNG, v3 hash není (povoleno, je v `result-d.md`); původní v1 bez `ETAPY` = `62e0f5e0…6748` v README a `overeni.log` (exit 0, terén bez voleb `3557…c868`); `git status` čistý, `git diff 1ffcbb1 HEAD` mimo `maps/` a `work/007-hradby-teren/` mění jen `work/003-…/overeni.sh` (povoleno, 4 referenční řádky, popsáno); `porovnej.py` proti předchozímu commitu: v1 87, v2 142, v3 188 změn, **0 mimo rozsah** (s `--vyrezy-c`); `mereni/tabulka.md` bajtově shodná s `build/po/` a měřená na odevzdané v1 (`mer.py --plan`, staničení ukotveno na zálohu v `pred-odevzdane/`); K05 st. 11,0–18,6 i K06 mají zlom 0,00 m; vizuálně `kontrola/v1-zahrada`, `v1-poznamka`, `v3-K07-K08`. Dvakrát-generování a README-popis jsem znovu nespouštěl, beru z `opakovani-d.log`/`result-d.md`.

## Nálezy

1. [hurts] Popisek „zahrada“ (`popis-zahrada`, x 160,0; y −122,0 j., šířka 21,2 j.) — v1/v2/v3, `kontrola/v1-zahrada.png` — vnitřní líc zesílené hradby ho protíná u písmene „h“; je to opravdu nechtěné a v plánu viditelné. Minimální oprava: posunout popisek o ≈ +6 až +8 j. na východ do mezery mezi lícem a srázem (ověřit renderem), jen `x` tohoto prvku; je to popisek, ne hradba/terén, takže potřebuje souhlas mastera (mimo „povolené“ změny briefu).
2. [minor] V3: vrstevnice na západě procházejí/dotýkají se popisku `e1-prevet-t` („prevét (etapa 1)“, −116,4; −97,1 j.) a značky A — v mém výřezu `v3-K07-K08.png` je text čitelný a dotyk značky A jen těsný; nevážné. Oprava, pokud se bude dělat: popisek posunout o ≈ 3–4 j. dovnitř (na východ), značku A nechat.
3. [minor] Viditelná poznámka o terénu (v1–v3) má pracovní žargon: „(pracovní vysvětlení, ne kánon)“, „x; y v j. náčrtu → R v m“ a šest souřadnicových výjimek — pro mapu hráčů/DM je to příliš „rozpracovaný“ tón; věcně je to ale podle doplňku mastera (a–c). Zvážit zkrácení na odkaz „viz 007“.
4. [minor] README nevede hash v3 ani tmavých PNG (povoleno briefem); `result-d.md` je má, aby se dalo ověřit.

## Splněno
Kritéria 1–8 briefu d (kritéria 1 a 3 podle logů, ostatní ověřena nezávisle); žádné texty „návrh/varianta/b/c/d“ ve viditelných popiscích (nalezená slova „pracovna“ jsou kánonický název místnosti). Blokující nález žádný.
