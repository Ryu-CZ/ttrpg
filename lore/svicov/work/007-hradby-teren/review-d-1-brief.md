Reviewer: kolo 1, nic neopravuj, nečti úvahy buildera

# 007 brief d — revize, kolo 1 (regenerace v1–v3)

Zadání: `build-brief-d.md` (včetně doplňku mastera). Výsledek `build/result-d.md` čti až po vlastním měření. Zálohy nahrazených souborů: `build/pred-odevzdane/`.

Ověř nezávisle:
1. Kritéria 1–8 briefu d: sha256 `maps/svicov-plan-v1|v2|v3-*.excalidraw` + PNG (světlý/tmavý) proti tabulce v `result-d.md` a README; kopie `maps/svicov-tom-plan-teren.excalidraw` = v1, `maps/navrhy/svicov-zastavba-etapa1-2*` = v2 (bajtově). Původní v1 bez `ETAPY` dává `62e0f5e0…6748`.
2. Obsah: `git diff` proti HEAD u v1–v3 — změny jen hradba jádra, vrstevnice, legenda, poznámka, výřezy s hradbou/terénem; vnitřní zástavba, popisky a rozmístění beze změny (porovnej.py nebo vlastní skript). Žádné texty z rozpracované fáze (návrh, varianta, b/c/d) ve viditelných popiscích.
3. Vizuálně vyrenderuj v1, v2, v3 (světlé i tmavé PNG) a zblízka: SZ (K05/K06), roh K07/K08, G1, věž, A–A. Dva překryvy ohlášené builderem (popisek „zahrada“ × nový líc; vrstevnice × „prevét (etapa 1)“ ve v3 a značka A): posuď, zda jsou opravdu nechtěné a jak vážné; navrhni minimální opravu (posun popisku), neprováděj.
4. README (`maps/nastroje/README.md`): nové hashe, popis zesílení paty a úpravy terénu, výjimky G1/K13 a kritérium 7, odkaz na 007; sedí s realitou.
5. `mereni/tabulka.md`: čísla odpovídají plánu v1 v `maps/`.
6. `git status`: změněny jen povolené cesty.

Výstup `work/007-hradby-teren/review-d-1.md`. Zpráva: herdr agent prompt master 'reviewer: review-d-1 hotová, <počet>'.
