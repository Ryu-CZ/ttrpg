## TEĎ: HR-1 až HR-3 (master, 1. 12. 2026) — builder v hlavním repu

Postup a měření: `fix-r1.md`, vlna H, tabulka „HR · jeden builder“. Patche jsou v `patches/`, poznámky ke krokům v `r3/`.

1. **HR-1:** v hlavním repu (HEAD bcedb70, terén je aktuální, nic negeneruj zvlášť) aplikuj na `maps/nastroje/etapa3.py` v tomto pořadí: H1a, H1b, H1c, H1d, H1g, H1f, H1h, pak H1e, H2a, H2b, R1-4, R1-8, R1-7 (`git apply --3way`). Při konfliktu: zapiš, který patch a kde, do `r3/HR-1.md` a skonči. Jedna regenerace v3 a světlého PNG postupem z oddílu 0 `result.md`. v1/v2 neměň a ověř, že jejich otisky sedí s README.
2. **HR-2:** výřezy do `kontrola/r3-HR/`: Přijímna celá (půdorys), dílna, SZ křídlo s opěráky, a celé jádro hradu (jeden přehledový výřez).
3. **HR-3:** měření podle tabulky do `r3/HR-3.md`.
4. Kontrolu popisků prozrazujících tajemství (R1-4) ověř hledáním v JSON v3.

Necommituj. Max ~15 minut. Na konci krátké shrnutí.
