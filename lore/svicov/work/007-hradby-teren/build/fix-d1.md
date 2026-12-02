# 007d — opravy po revizi d-1 (master, 2. 12. 2026)

Opravy ve generátorech (`maps/nastroje/`, ne ručně ve výkresech), pak znovu regenerace v1–v3, náhledů, kopií a README hashů jako v D1–D3. Zálohu odevzdaných (stav commitu `9001791`) ulož do `build/pred-odevzdane-d1/`.

1. **Popisek „zahrada“ (`popis-zahrada`)**: posunout o +6 až +8 j. na východ do mezery mezi vnitřním lícem a srázem; ověřit renderem, že ho nic neprotíná (v1, v2, v3). Povoluji jako výjimku z „nepřesouvat“.
2. **Popisek `e1-prevet-t` (v3)**: posunout o 3–4 j. na východ; značka A zůstává; ověřit render.
3. **Viditelná poznámka o terénu (v1–v3)**: zkrátit na věcný text pro mapu (pata hradby zesílena ven, terén u paty upraven; výjimka u G1: příjezd k bráně zůstává rovný; „podrobnosti a měření: 007“). Bez „pracovní vysvětlení, ne kánon“, bez souřadnicových výjimek a bez „x; y → R“ – to všechno zůstává jen v `result-b.md`, `result-d.md` a README generátoru.
4. README: doplň sha256 v3 a tmavých PNG všech tří verzí (master to povoluje).

Kritéria: `porovnej.py` 0 mimo rozsah proti commitu `9001791` (změní se jen 3 popisky/poznámka + hashe), původní v1 bez `ETAPY` `62e0f5e0…6748`, `overeni.sh` 0, čtyři kopie bajtově shodné, otisky v `result-d.md` aktualizované (oddíl „Opravy po revizi d-1“). Necommituj. Po dokončení: herdr agent prompt master 'builder: opravy d1 hotové'.
