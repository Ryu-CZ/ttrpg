# 007b — vráceno po obnovení: jižní ostění G1

Doplněk briefu b vyžaduje, aby u G1 zlom svahu po úpravě zůstal viditelný u paty. P1 zároveň chrání výšky celého předhradí (`BAILEY`) a ploch prahů (`PADS`). Odpověď b povoluje výjimku jen u paty schodů na K07/K08, ne u G1.

Na převzaté patě K13 jsem zkontroloval první metr kolmo od líce v okolí jižního ostění:

| Stanice K13 [m] | První metrové okno | Plošina od paty [m] | Délka prvního metru uvnitř `BAILEY` | Max. vzdálenost okna od středu `PADS` G1 |
|---:|:---:|---:|---:|---:|
| 1,4876 | P | 8,75 | 1,00 m | 35,767 j. |
| 2,4793 | P | 7,50 | 1,00 m | 29,283 j. |
| 3,4710 (nejblíž ústí) | M | 0,00 | 1,00 m | 20,432 j. |

P = sklon menší než 0,15 kroku/m, M = 0,15–0,50. `PADS` G1 má plný poloměr 16 j. a doběh do 45 j. Výjimka pouze pro doběh G1 by nestačila: celý rozhodný metr na všech třech stanicích současně leží **uvnitř `BAILEY`**. Změna mimo chráněné plochy zde tedy nemůže vytvořit zlom u líce. Dvě plošiny nejsou artefakt dolaďování SZ: [kontrola předchozího plného běhu](result-b.md#stav-při-pauze) prokázala nulovou změnu výšek v předhradí i v okolí G1.

Ve výřezu K13 od 3 j. dovnitř po 16 j. ven je délka kreslené **+10** v odevzdané v1 **4,923 m**, po zesílení v a **1,201 m**, v posledním vykresleném pokusu b **1,200 m**. Kontura nezmizela v celém výřezu, ale většina je pod patou a zbytek nepředstavuje souvislý zlom u jižního ostění. Pouhé dokreslení čáry na chráněném, nezměněném poli by neodpovídalo výškám.

**Rozhodnutí pro mastera:**
1. **Doporučeno:** zachovat provozní předhradí a práh G1; přijmout ořez +10 a místní plošiny K13 jako výjimku. Dolaďování K05–K08 zůstane oddělené.
2. Pokud má být u K13 skutečný zlom u paty, vymezit malou výjimku výslovně **z obou ochran** (`BAILEY` a doběhu `PADS` G1), s chráněným plným prahem, průchodem a pásem cesty. Teprve podle ní ověřit, zda je řešení proveditelné.

Znovu spuštěné `zkontroluj-b.py` a `porovnej.py` ověřily pouze odloženou variantu; změny mimo rozsah 0, zmrazené soubory 9/9 podle SHA-256. Nejde o přijetí kritéria 7: hustší kontrola v [zápisu při pauze](result-b.md#stav-při-pauze) našla ostré body mimo bisektory. Po rozhodnutí zbývá tyto body odstranit a provést jediný plný běh `po` s finálními parametry. Generátor ani výkresy jsem po obnovení neměnil.
