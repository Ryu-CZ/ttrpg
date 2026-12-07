# 010b-2 + 010c — builder

Základ: HEAD, v4 sha `44636bb0…2771`. Nálezy: `review-b1.md`. Výstup: `work/010-ramce-skupin/build/d/` (`po.excalidraw`, `po-nahled(-dark).png` RS=0.6, `result.md`). Nekopíruj do `maps/`, necommituj, README neupravuj.

1. **H1:** jižní konec stopy D–D (`e4-rez-D-j` a jeho písmeno/číslo) přesuň na skutečný konec řezu 4.6, tj. k y −880 na x 600 (`etapa4_rozlozeni.py`). Štítkům `e3-vetrani-t`, `e3-sklad-t` se vyhni posunem značky/písmene o co nejméně; pokud to nejde bez posunu štítku, posuň štítek a napiš o kolik (mapa se jinak nemění).
2. **M1, M2:** písmeno a šipku M posuň mimo `e-cesta`, hrot G od `e3-odtok-pult-hrot` aspoň na 40 j., bez změny směru pohledu.
3. **010c:** pohledy 4.4 (`_e4v_court`) a 4.7 (`_e4v_bailey`) v `maps/nastroje/etapa4_pohledy.py` zrcadli vodorovně, aby odpovídaly pohledu k východu: **sever vlevo, jih vpravo** (4.4 z nádvoří, 4.7 od západu). Zrcadlí se geometrie (včetně dveří, oken, T1, čítárny, strážce, rozvinutých čel — čela přemísti na odpovídající strany a zkontroluj, které je severní a které jižní); texty se nezrcadlí, jen se přemístí ke svému prvku; podtitulky „Jih vlevo“ → „Sever vlevo“; popisky „jižní/severní čelo“ musí odpovídat. Obsah, rozměry a kóty beze změny, jen strany. Měřítko zůstává čitelné vlevo dole.
4. **M3 (jen ověř a napiš, neopravuj):** 3.5 a) popis „0,9 × 2,05“ proti nakresleným 78,8 × 205 j.; je to šikmý průmět, nebo chyba kresby?

Kritéria: ID unikátní, indexy vzestupné, počet prvků uveď (základ 7110); žádný prvek mimo body 1–3 nezměněn (diff proti v4, doložit skriptem); každý prvek uvnitř svého rámu; regrese `bash work/006-etapa-4/build/regrese-a.sh` rc 0; dvakrát stejný sha256; zkontroluj, že zrcadlení neovlivní jiné verze/moduly. Výřezy RS=1.2: mapa u D–D, G, M; 4.4 a 4.7 před i po. Po dokončení odpověz masteru jednou větou s cestou k result.md (`herdr agent prompt master 'builder: …'`).
