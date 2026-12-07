# Review 013-1 — hmotový 3D model

Výstup `work/013-3d-model/review-1.md` (blocking/hurts/minor, nejzávažnější první), pak `herdr agent prompt master 'reviewer: 013 review-1 hotová, N blocking, N hurts, N minor'`. Nic neopravuj. Zadání `brief.md`; `model3d/` (make.sh, out/, ROZPORY.md). Cíl uživatele: věrný hmotový model poslední etapy a rychlá smyčka vizuálního ověření.
Dělej vlastní rendry (smíš psát pomocné skripty do scratchpadu; Blender -b funguje) z mnoha úhlů a zblízka — nespoléhej na dodané. Hledej hlavně:
1. Hrubé chyby tvaru: díry, chybějící stěny/střechy, obrácené normály (hnědé plochy v „nadvori“), kamera ve zdi, visící tělesa, průniky, věci, které na hradě nedávají smysl (okna jako přilepené lišty apod.).
2. Shodu se 2D: překryvy F–M, A–D; u každé stavby výšky a tvar střechy proti řezům a pohledům. Rozliš chybu modelu od rozporu ve výkresech.
3. Stavby ze zadání, které chybějí.
4. Je smyčka poctivá? Neprojde kontrola i při chybě (zkus úmyslně rozbít kopii)? Jsou obrysy porovnány s nezávislým zdrojem, nebo model sám se sebou?
5. Seřaď 10 nejdůležitějších oprav pro další kolo buildera.
