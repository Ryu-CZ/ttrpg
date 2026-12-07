# 011 — vnější líc obranných zdí (designer)

Uživatel (4. 12.): „V řezech jsou obranné zdi z vnější strany stupňovité (odsazené), což je z obranného hlediska chyba (útočníci by po nich lezli). Vnější líc má být svislý nebo zkosený (úkos/talus).“ Rozhodnutí o detailech uživatel delegoval na master; cíl je nejkvalitnější a věrohodný výstup.

1. Najdi všechna místa v v4 (řezy, pohledy, půdorys, terénní pata), kde má obranná zeď na vnější straně odskok; ke každému modul a řádek v `maps/nastroje/`, rozměr odskoku a proč tam dnes je (zesílení knihovny? odsazení patra? pata hradby „zesílena směrem ven“?). Odliš obranný líc od opěráků, přístavků a vnitřní (nádvorní) strany, kde odskok nevadí.
2. Dohledej románskou a gotickou praxi (kvalitní zdroje: odborné publikace, NPÚ, Historic England, HES, English Heritage, castellologie; žádné blogy): svislý líc, sokl/talus (batter), odsazení líce, kde se ustupuje dovnitř. U každého zdroje: ověřeno / sekundární / nenalezeno; odděl fakta od výkladu.
3. Pro každé místo navrhni opravu (svislý líc / talus se sklonem a výškou / ústup přesunout na vnitřní stranu), s dopadem na rozměry (tloušťky, plochy místností, kóty, půdorysnou stopu, terén teren-s) a na kánon. Nevymýšlej statiku; co neověříš, označ.
4. Které verze se mění: v1–v3 jsou zmrazené (neměň); oprava jen ve v4. Uveď, jak ji technicky provést bez zásahu do sdílených modulů pro v1–v3.
Výstup: `work/011-lic-hradeb/navrh.md` s pravidly pro buildera a kontrolním seznamem; `work/ASSUMPTIONS.md` doplň. Nic nestav. Po dokončení: `herdr agent prompt master 'designer: 011 hotovo – <shrnutí>'`.
