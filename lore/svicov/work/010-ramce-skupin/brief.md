# 010 — vizuální oddělení skupin náhledů ve v4 (designer)

Uživatel: „zamysli se na vizuální oddělení groups, například rámeček kolem etapy ––––Etapa 4––––“.

Výchozí stav: v4 po 009 (varianta A, uživatel ji potvrdil, `work/009-rozlozeni-nahledu/navrh.md`, `maps/nastroje/etapa4_rozlozeni.py`). Skupiny 0–1, 2, 3, 4 jsou dnes jen nadpisy nad rámečky náhledů; mezery mezi skupinami jsou 56–152 j., etapa 3 sousedí s mapou na 56 j.

Úkol: navrhni, jak skupiny oddělit. Doporučení k ověření: jeden velký rámeček kolem každé skupiny s nadpisem „Etapa N“ zasazeným do horní čáry (styl fieldset / ––––Etapa 4––––: text s bílým pozadím přerušuje čáru). Zhodnoť i varianty (čárkovaná čára, jen podklad #f8f9fa, bez nadpisu v čáře) a rozhodni podle precedentu výkresových sad (viz zdroje Z1–Z4 v navrhu 009; nevymýšlej, když nic nenajdeš, řekni to).

Vstup do návrhu:
1. Styl: černobílý (#868e96 nebo #1e1e1e, tloušťka vs. rámečky náhledů, plná/čárkovaná), nadpis size 40 fontFamily 5; zda zachovat samostatné nadpisy, nebo je nahradit.
2. Odsazení: vnitřní okraj skupiny (padding) a mezera mezi skupinovými rámečky a mapou; spočítej nové cíle posunu rámečků/skupin tak, aby se nic nepřekrývalo a mezera skupinových rámečků k mapě i mezi sebou byla ≥ 80 j. Skupiny 3 a 4 nejspíš potřebují posun; uveď nové souřadnice a výsledný obal plátna (mapa se nehýbe).
3. Zda rámečkovat i mapu (Půdorys + legenda) jako pátou skupinu „Půdorys“.
4. Pravidla pro buildera (jak jedním vektorem posunout celé skupiny po 009, nové prvky, indexy) a kontrolní seznam pro reviewera.
Výstup: `work/010-ramce-skupin/navrh.md` (stručně, tabulka souřadnic). Nic nestav, nic nemaž. Po dokončení: herdr agent prompt master 'designer: 010 hotovo – <cesta>'.
