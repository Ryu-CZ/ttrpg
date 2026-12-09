# 016: most na JZ pod věží (uživatel 9. 12.) — návrh trasy

## Platná rozhodnutí (nesmí se porušit; rozpor hned nahlas)
- 005 (`work/DECISIONS.md`, náčrt `work/005-most-pod-vezi/uzivatel-nacrt-most-pod-vezi.png`): most JZ pod věží, kde je řeka
  nejblíž pod srázem; cesta na východ po lavici pod věží, pak na SV k bráně; starý most na JV neexistuje; platí od etapy 1.
- 9. 12.: strmější 14–18 % (krátce 18), nejvýš 1 obrat, žádná smyčka ani křížení; skálu pod věží lze přetvarovat.
- 015: žádný násyp/opěrka vyšší než ~6 m; předhradí smí stoupat po svahu; jádro hradu, jeho výšky a nádvoří se nemění.
- 014b: skála integrovaná se zdí (hrana skály 0–1,5 m před lícem), co nejvíc využít terén.
- Kánon (řeka ≈90 m pod nádvořím), `maps/`, 2D výkresy beze změny.

## Úkol
Navrhni novou trasu v souřadnicích modelu (`model3d/`: cesty.py, krajina.py, skala.py): poloha mostu, lomové body a výšky,
délka, sklony po úsecích, kde je obrat, jak se napojí na G1/předhradí, co se stane s údolím a řekou (smí se řeka u věže
přisunout nebo zvednout/snížit mostovka?), kde se musí tesat nebo přisypat (výšky). Ověř převýšení výpočtem, ne odhadem.
Když se při daných mezích trasa nevejde, řekni to a nabídni nejmenší úlevu (číslem) — neobcházej rozhodnutí.
Lidé by to stavěli po terénu: lavice vytesaná ve skále, krátké opěrky, případně dřevěný můstek přes žlab.

## Výstup
`navrh.md` (≤60 řádků, s tabulkou bodů), jeden obrázek půdorys + podélný profil `trasa.png`, `build-brief.md` pro buildera
(číslovaná kritéria; strojové kontroly: most v JZ kvadrantu pod věží, směr úseků, max sklon, obraty, bez křížení; mutace v test-smycky.sh).
Necommituj. Hotovo: herdr agent prompt master 'designer: 016 hotovo'.
