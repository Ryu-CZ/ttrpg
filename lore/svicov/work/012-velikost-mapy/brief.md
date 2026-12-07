# 012 — velikost mapy proti náhledům (designer)

Uživatel (4. 12.): „Nemá být mapa (Půdorys) relativně větší než vložené náhledy kolem?“ Požadavky uživatele na celý list: čitelnost, přehlednost, snadná orientace v ploše, logické pořadí čtení. Rozhodnutí o řešení uživatel delegoval na master; cíl je nejkvalitnější výstup.

1. Změř dnešní poměry (plocha mapy vs. plátno, měřítko mapy vs. náhledů v j./m, velikost písma mapy vs. náhledů při pohledu na celek i zblízka).
2. Dohledej, jak to dělá kvalitní dokumentace (HABS, NPÚ, ISO, skutečné publikované sady hradů): poměr klíčového plánu k řezům a detailům, měřítka. Zdroje: ověřeno / sekundární / nenalezeno.
3. Navrhni, zda mapu zvětšit a o kolik (měřítko musí dávat smysl vůči měřítkům náhledů, např. stejné, nebo celočíselný poměr), co s legendou, písmem a čarami, a nové rozložení skupin (mezery jako v 010: skupiny ≥128, podskupiny 112, náhledy 56; pořadí 0–1 → 2 → 3 → 4; uživatel potvrdil variantu A „mapa uvnitř prstence“). Pokud je lepší mapu neměnit, řekni to a doluž.
4. Technicky: jen v4, hákem POST_LAYOUT (škálování mapy jako celku včetně textů), v1–v3 netknuté. Souřadnice, kontrolní seznam, pravidla pro buildera; dopad na značky řezů a rejstřík.
Výstup `work/012-velikost-mapy/navrh.md`. Nic nestav. Pak `herdr agent prompt master 'designer: 012 hotovo – …'`.
