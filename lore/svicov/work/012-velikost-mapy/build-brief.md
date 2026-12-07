# 012 — builder: Půdorys 2× a rozložení L1 (jen v4)

Rozhodnutí masteru: **varianta B (2×), rozložení L1**. Přečti `work/012-velikost-mapy/navrh.md` celý; drž oddíly 3–7. Mimo rozsah: bod 3 oddílu 8.
Základ: HEAD, v4 sha `a01b7aac…4428`. Python uprav v `maps/nastroje/` (hák POST_LAYOUT; v1–v3 netknuté). Výstup `work/012-velikost-mapy/build/`: po.excalidraw, náhledy RS=0.6 světlý i tmavý, result.md, ověřovací skript a log (kritéria oddílu 7), výřezy RS=1.2 (mapa celá po částech, okraje ořezu, značky řezů a pohledů, legenda a rejstřík, nadpisy skupin). v4 do `maps/` nekopíruj, necommituj, README neupravuj.
Navíc: regrese `bash work/006-etapa-4/build/regrese-a.sh` rc 0; dvakrát stejný sha; ID unikátní, indexy vzestupné; žádné kolize textů v mapě po zvětšení; ořez terénu nesmí useknout hrad, most, popisky ani šipku k Voskovicím. Pokud některé pravidlo návrhu nejde splnit, napiš to, neimprovizuj.
Po dokončení `herdr agent prompt master 'builder: …cesta k result.md'`.
