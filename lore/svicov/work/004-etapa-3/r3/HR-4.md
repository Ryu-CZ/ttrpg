# HR-4 · popisky a šipka u Přijímny

1. 12. 2026, builder, hlavní repo nad `630b667`. Návrh kresby, ne kánon. Necommitováno.

## Změna (jen `maps/nastroje/etapa3.py`, sha256 `069351796b8144e9…`)

| Prvek | Nově |
|---|---|
| `e3-prijimna-t` | „Přijímna (etapa 3)“ v hlavním domě pod popiskem „síň“, písmo 4,5 (dřív 5; větší se mezi čáry nevejde) |
| `e3-pristavek-t` (nový) | „přístavek, sklad“ v přístavku |
| `vrst-vrchol` | jen „▲“ na dosavadním místě značky (x = 34,3) |
| `e3-vrchol-t` (nový) | „vrchol“ vlevo nahoře od značky, 3,0 j. od čelní zdi (dřív text ležel přes zeď) |
| `e3-odtok-dilna-osa`, `-hrot` | posunuté na pilíř mezi oknem a dveřmi dílny (u 121,5), končí na nádvoří 0,88 m před domem; mírně kratší |

- **Poloha značky:** ▲ byla součást textu „vrchol ▲“. x = 34,3 je spočítané z šířek 85 popisků změřených dříve v Excalidraw (odchylka odhadu nejvýš 0,015 výšky písma). V SVG náhledu, který má jiné písmo, se ▲ proti dřívějšku posunula asi o 2 j. Mezera za „▲ “ jen rozšiřuje textový rámeček.
- Vpravo od značky by mezi ní a slovem procházela cesta, proto je slovo vlevo nahoře.
- Šipka prochází zdivem pilíře (0,12 m od otvorů), okno, dveře ani jiné prvky než zdi dílny neprotíná. Odtok jinak neřešen.

## Kontrola

- Popisky domu leží celé ve své části, nejméně 1,1 j. od čar a textů; žádná vrstevnice je neprotíná.
- Proti commitu: 3459 → 3461 prvků, změněné jen prvky v tabulce. Druhý běh v3 `.excalidraw` shodný.
- v1, v2 a jejich PNG souhlasí s `README.md` (nezapisovaly se).
- Neveřejná slova (seznam z HR-3) v JSON v3: žádná.
- v3 `.excalidraw` `f830ffa779ac4c32933d470011e3a198bc1f27a43be85ae27a9d767864ad157d`, PNG `ed4e6be8a0a6c6ee8714c5e2e1828b4352124c44f609a6a135f6674084871ddf`.
- Terén z regenerace 003/3c jako v HR-1.
- Výřez `kontrola/r3-HR4/prijimna.png`, měření `mereni.py` a `vystup.txt`. V Excalidraw nekontrolováno.
