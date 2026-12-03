# 010a — builder: rámy skupin, nadpisy 64, číslování, sloučení g→c a j→k, zmenšené rámy

Rozhodnutí masteru (uživatel deleguje, požaduje nejlepší čitelnost a orientaci): schváleno **010a podle `navrh.md` oddílu 8 (8.7–8.10)**. Oddíl 5 je nahrazen oddílem 8.8. Otevřené otázky: rám **#868e96 tl. 2**, nadpis mapy **„Půdorys“**, A2 se nedělá.

Přečti: `navrh.md` oddíly 3, 4, 6, 8.4, 8.8, 8.9, 8.10 a `work/009-rozlozeni-nahledu/build-brief.md` (pravidla přiřazení podle obalu bodů, indexy, sha dvakrát stejné).

Výstupy (nic nekopíruj do `maps/`, necommituj, README nech):
- `work/010-ramce-skupin/build/po.excalidraw`, `po-nahled.png`, `po-nahled-dark.png` (RS=0.6 přes `render.py`, rsvg-convert jako dosud),
- `build/result.md`: skutečné počty prvků, tabulka rámů (levý horní roh, rozměr), mezery měřené skriptem (`build/overeni.py`, log), regrese `bash work/006-etapa-4/build/regrese-a.sh` rc=0, dvakrát stejný sha256, výřezy RS=1.2 kolem všech 5 nadpisů a kolem g→c a j→k.

Kritéria: (1) rámy skupin, nadpisy size 64 v čáře (mezera textu ±16), fontFamily 5, #1e1e1e; (2) polohy a rozměry náhledů podle tabulky 8.8; mapa beze změny podle id; (3) g a j bez vlastního rámu, obsah uvnitř c a k, titulky „Detail: jižní štít, svislý řez“ a „C. Řez schodištěm věžičky“ size 14,4; (4) titulky číslované 0.1…4.7 v pořadí 8.7, bez „etapa N“, size 24; (5) 7026 prvků, ID unikátní, indexy vzestupné; (6) mezery rámů skupin ≥128, nadpis k cizímu rámu ≥80, nic se nepřekrývá, zmenšený rám nepřetíná obsah; (7) v1–v3 beze změny, jen `etapa4_rozlozeni.py` (a případně titulky v modulech etapy 4, je-li to nutné; vypiš to v result.md).
Neřeš 010b (stopy řezů, šipky, měřítko k, e4c).
Po dokončení odpověz masteru jednou větou s cestou k result.md.
