# Review 010-b2 — značky D–D, G, M a zrcadlení pohledů 4.4, 4.7

Výstup: `work/010-ramce-skupin/review-b2.md` (blocking/hurts/minor), pak `herdr agent prompt master 'reviewer: review-b2 hotová, N blocking, N hurts, N minor'`. Nic neopravuj; nečti úvahy buildera. Zadání: `build-brief-c.md`. Stav: HEAD, v4 sha `46c15a7c…6b1e`; předchozí verze `git show HEAD~1:…`.
1. Diff prvků proti předchozí: změněny jen značky D/G/M, štítek větrání a prvky 4.4 a 4.7; ID, indexy, počet 7110; každý prvek v rámu; mapa jinak beze změny.
2. **Orientace nezávisle z půdorysu:** z geometrie půdorysu a směru pohledu L a M (k východu → sever vlevo) odvoď pořadí prvků zleva doprava (T1, kuchyně, sklad, dílna; čítárna, sklad nad stájemi, strážce, brána) a porovnej s 4.4 a 4.7. Zkontroluj obě rozvinutá čela (které je které, sklon střechy/čárkované linie, štíty, okna, brána) proti půdorysu a řezu D–D, výškové úrovně (spád terénu klesá správným směrem!), komíny, požární zeď, popisky u správných prvků, texty nezrcadlené.
3. D–D: konec značky na konci řezu 4.6; čitelnost u štítků a schodiště. G a M bez kolizí.
4. Regenerace dvakrát (sha), `regrese-a.sh` rc 0, README hash, PNG rerender.
5. Zrakem RS=1,2 výřezy 4.4, 4.7, mapa u D, G, M; tmavý režim.
