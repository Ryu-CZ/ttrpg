Builder: pi openai-codex/gpt-6.2-sol, thinking medium — jen měření z generátoru v3, žádné úpravy plánů

# 006 — měření pro návrh etapy 4

Kontext: `work/006-etapa-4/navrh.md`. Ověř několik čísel nezávisle na designérovi. **Nic neměň** v `maps/`, v kánonu ani v `navrh.md`. Generátor spouštěj z hlavní kopie `/home/tomt/sandbox/ttrpg/lore/svicov/maps/nastroje` jen pro čtení. Pracovní skripty a výstupy patří do `/home/tomt/sandbox/ttrpg/lore/svicov/work/006-etapa-4/mereni/`. Worktree `ttrpg-wt/b` má cizí neuložené změny: nesahej na ně a nepoužívej ho.

Postup: `~/.venvs/svicov/bin/python`, `draw.py` s `ETAPY=etapa3.py` (viz `maps/nastroje/README.md`), výstup do `mereni/`. Geometrie se dá vytáhnout přes `runpy.run_path('draw.py', run_name='__main__')`. 1 j. = 0,12 m, y roste k jihu.

## Co změřit (v m, na 2 desetinná místa)

1. **Vjezd:** světlá šířka sever–jih mezi osamělou zdí `center((117,−233),(175,−226),3.0)` a vnitřním lícem severní hradby, u x = 125, 150 a 170.
2. **Cesta:** vzdálenost severního okraje cesty (osa `ROAD_PTS` v `etapa0.py` + polovina šířky) od osamělé zdi mezi G2 a nádvořím. Kde by byl pilíř 0,6 × 0,6 m se středem 4,6 m severně od líce osamělé zdi (u x ≈ 121 a u x ≈ 150), jaká je vůle mezi okrajem cesty a pilířem?
3. **Sklad:** plocha uvnitř po přidání podpory 0,5 m podél hradby a přizdívky 0,4 m podél osamělé zdi. Návrh uvádí asi 37,5 m².
4. **Věžička S1:** kruh s vnějším poloměrem 1,6 m vepsaný do vnitřního úhlu dvorních líců u K3_NW (112,0; −176,2), tečný k oběma lícům. Jaká je vzdálenost od kliky rumpálu a od obruby studny (`WELL_C`, `WR_O` v `etapa0.py`)?
5. **Střecha:** horní hrana pultu 30° s okapem +6,8, přesahem 0,4 m za čelem převisu (líc přízemí + 0,45 m) a zadní zdí 0,5 m (líc zadní zdi = líc vyzdívky nebo podpory u hradby). Vypočti ji pro kuchyni (u nejširšího a nejužšího místa) a pro sklad. Návrh uvádí +10,7 a +11,3.

## Výstup

`work/006-etapa-4/mereni.md`: tabulka položka | návrh | změřeno | rozdíl | jak změřeno. Rozdíl nad 0,2 m (nebo nad 2 m² u ploch) označ **!**. Skripty nech v `mereni/`.

V panelu odpověz jen krátce: kolik položek sedí, kolik ne a cesta k `mereni.md`.
