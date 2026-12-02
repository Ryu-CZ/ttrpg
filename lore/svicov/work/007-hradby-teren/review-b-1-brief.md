Reviewer: claude (nativní), model sonnet — kolo 1, nic neopravuj, nečti úvahy buildera

# 007 brief b — revize, kolo 1 (terén u paty)

Zadání: `build-brief-b.md`, rozhodnutí `build/answer-b.md`, `answer-b2.md`, `answer-b3.md`. Výsledek `build/result-b.md` čti až po vlastním měření. Pracovní výstupy: `build/po/`, `build/teren-b-po.excalidraw`, `build/v1-b|v2-b|v3-b.excalidraw`, `build/mrizka-b-*.npy`, `mereni/mer.py`, `maps/nastroje/kopec.py`.

Zkontroluj nezávislým měřením (skripty si napiš sám, použij `~/.venvs/svicov/bin/python`):
1. Kritéria 1–8 briefu b, zvlášť K05/K06 (strmý bok do 1 m od paty), roh K07/K08 (R ≥ 5 m pro +1…+7, horní hrana nehnutá), vedlejší rohy, nové ostré rohy (R < 5 m do 4 m od paty), výjimky G1/K13 a b3 skutečně popsány.
2. Neporušeno: předhradí, zahrada, nádvoří, `PADS` (výška beze změny), cesta (`downhill steps on path` prázdné), most, koryto, hladina; vnitřek hradby a schody.
3. Vizuálně: vyrenderuj `build/v1-b.excalidraw` (světlé) a prohlédni si SZ (K05/K06), roh K07/K08, G1 zblízka; ostré zlomy, schody ve vrstevnicích, nesmysly.
4. Fyzikální věrohodnost: nový terén u paty (výška stěny nad terénem, svah) dává smysl pro pevnost kolem 1400.
5. Odevzdané `maps/svicov-plan-v*.excalidraw` a náhledy beze změny (sha256 podle `build/otisky-b.txt`).

Výstup `work/007-hradby-teren/review-b-1.md` (nálezy od nejzávažnějších, nebo „no findings“). Zpráva: herdr agent prompt master 'reviewer: review-b-1 hotová, <počet nálezů>'.
