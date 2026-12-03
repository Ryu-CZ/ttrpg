# 008 — k rozhodnutí: východní doběh u vnitřní brány

Krok 1–2 hotov, bez zásahu do generátoru nebo map. [Otisky](build/otisky-008.txt) všech 12 odevzdaných souborů souhlasí. [Tabulka](build/diagnoza.md) má 12 normál po nejvýše 2,73 m; reprodukce: `~/.venvs/svicov/bin/python -B work/008-teren-sever/build/diagnoza.py`.

**Pás je ve výškovém poli, ne v ořezu vrstevnic.** První izolinie je ve v3 ve vzdálenosti 0,08–5,74 m od paty; ořez mění průsečík v měřených normálách nejvýš o 0,01 m. U nejhorší stanice K06 (1,25 m) je první metrový spád 0,67 m/m, ale celkový pokles do 5 m jen 0,88 kroku a téměř plochý pás měří 3,10 m. U K05 (15,01 m) má pás 2,95 m a výška v 5 m je 9,99 kroku už před 007 i po něm. Jde o mělké rameno původního kopce (`kopec.py:hill_land`), které úprava 007 udržela kolem +10: odkop v `Hill.A` k této hladině mizí a nepřekročí ji shora. Oblast přepočtu `sraz.py` leží na jihu; ořez pod zdivem v `draw.py` pás nevytváří.

**Co rozhodnout:** Je předepsaných ≥ 15 m doběhu myšleno podél líce na obou koncích K05/K06, nebo se může východní doběh stočit ven do svahu? Od krajního bodu K05 do průjezdu G1 je po referenčním líci přes K04–K01 jen **11,19 m**; do konce K04 **7,81 m**, už u počátku chráněného okolí G1 podle 007b. Patnáct metrů podél líce od konce K05 se tam bez zásahu do chráněného příjezdu nevejde.

1. **Doporučuji:** 15 m zachovat ve vnějším svahu, doběh stočit od G1 a u chráněného příjezdu ponechat nulovou změnu.
2. Pokud se 15 m má měřit **podél** líce, povolit na východě kratší doběh končící před chráněným příjezdem. Na západě ponechat 15 m.

Do potvrzení směru doběhu jsem opravu ani regeneraci neprováděl.
