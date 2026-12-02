# 007c — ustupující římsy hradby

R0, R2 a R3 hotové podle [odpovědi mastera](answer-c.md); [soupis R1](soupis-c.md) je převzatý. Pracovní výstupy: [terén](teren-c.excalidraw), [v1](v1-c.excalidraw), [v2](v2-c.excalidraw), [v3](v3-c.excalidraw). Odevzdané plány a náhledy v `maps/` podle [otisků](otisky-c.txt) beze změny. Bez commitu.

## R0 — příčné profily

Ze schváleného b: příčné osy ze stejných funkcí jako řezy, průsečíky odečtené z vnějšího líce `v3-b.excalidraw`. [A–A](profil-c-AA.csv), [B–B](profil-c-BB.csv), [x–x](profil-c-xx.csv), [pod lávkou](profil-c-lavka.csv) a [u věže](profil-c-vez.csv). CSV po 0,10 m a navíc v obou polohách líce; výšky z finálního pole `Hill.H` po odvodnění, od `Z_REF`. U věže je měřicí profil v polovině 6m průmětu, kolmo ke skutečné hradbě, nikoli radiální řez věží.

`teren-c` přidává jen vzorkovací dlaždici finalizovaného pole, ne novou terénní úpravu: porovnány všechny uzly mřížky b (331 × 481), původní profily a zbytek souboru zůstal z b. [Log](teren-c.log). Rozdíl půdorysů b → c je u v1 nula (bajtová shoda).

## R2 — řezy a kóty

Hradba ustupuje dvakrát, pokaždé o polovinu rozdílu mezi patou a korunou. Kamenné krytí obou říms je v řezech nakloněno ven. A–A: 1,90 m k původnímu líci `_ci`, vnitřní přílož 0,90 m je stále samostatná a poloha pilíře je původní. B–B a x–x mají horní římsu +5,0; A–A a oříznutý řez pod lávkou +4,5. Řez pod lávkou zůstává oříznutý od +3,5; spodní římsa, pata i terén jsou zde mimo výkres, nikoli vynechané v modelu. Severní podélný náčrt a detaily věžičky se nerozšiřovaly. Ostatní nekreslené strany viz soupis R1.

| Řez | Koruna b → c [m] | Pata v plánu b [m] | Pata v kresbě c [m] | Římsy, vysoká hrana [m] | Terén u paty [m] | Odchylka zemní čáry od pole [m] | Mrtvý pás před → po [m] |
|---|---:|---:|---:|---|---:|---:|---:|
| A–A | 1,266 → 1,266 | 1,899 | 1,898 | +2,5 / +4,5 | −2,434 | 0,002 | 0,00 → 0,63 |
| B–B | 1,112 → 1,112 | 1,900 | 1,900 | +2,5 / +5,0 | −0,877 | <0,001 | 0,00 → 0,42 |
| x–x | 1,150 → 1,150 | 1,904 | 1,904 | +2,5 / +5,0 | −0,466 | 0,001 | 0,00 → 0,39 |
| Pod lávkou | 1,264 → 1,264 | 1,900 | mimo ořez | +4,5 viditelná | −0,996 | — | 0,00 → 0,36 |
| Hradba u věže | 1,137, jen měření | 1,899 | průmět | +2,5 / +5,0 | −0,327 | — | 0,00 → 0,37 |

Mrtvý pás je vodorovná vzdálenost od paty po první viditelný bod terénu. Oko +8,60 m přímo nad vnějším lícem koruny; před = původní svislý líc, po = obě římsy, v obou případech stejné pole b (izoluje účinek nové geometrie). Průsečík se vzorkovaným terénem je interpolovaný, nejde o přesnost skutečného zaměření. [Kontrola](kontrola-c.log) porovnává vygenerované prvky s plánem a s přesnými vzorky pole; po R2 nebyla potřeba žádná změna vnitřku.

## R3 — vnější pohledy

Vnější pohled na knihovnu a průmět hradby za řezem věží ve v2 i v3 mají zemní čáru na skutečné nové patě a obě římsy. V pohledu na knihovnu je horní římsa mezi konci knihovny na +4,5 a navazuje výškovým odskokem na +5,0 mimo tento úsek. Všech pět parapetů +4,8 je tedy 0,30 m nad horní a 2,30 m nad spodní římsou. Zemní čára a pata se v obou průmětech stýkají bez mezery na všech kreslených stanicích. Věž samotná včetně jejího příkosu, knihovní okna, prevét, nadezdění a ochozy jsou beze změny. SZ pohled je dvorní a vnější líc nezobrazuje.

Otevřeno v nativním Excalidraw: [v2, 980 prvků](v2-native-c.png), [v3, 5 160 prvků](v3-native-c.png). Kontrolované výřezy: [A–A](c-AA.png), [B–B](c-BB.png), [x–x](c-xx.png), [pod lávkou](c-lavka.png), [knihovna](c-knihovna.png), [věž](c-vez.png).

## Kritéria a regrese

1. **Splněno:** otisky před a soupis R1; výjimky rozsahu podle `answer-c.md`.
2. **Splněno:** plné řezy 1,898–1,904 m na patě, koruna shodná; kóty výšek podle rozhodnutí mastera.
3. **Splněno:** maximální rozdíl mezi řezem a plánem 0,001 m po zaokrouhlení; tabulka výše.
4. **Splněno:** pod knihovními okny 0,30 m; okna beze změn.
5. **Splněno:** nový terén, nejvýš 0,002 m od přesného vzorku v plných řezech; průměty mají společnou styčnou čáru s terénem.
6. **Splněno:** mrtvé pásy před/po v tabulce, podle výsledku se návrh neměnil.
7. **Splněno:** `porovnej.py --vyrezy-c` pro v1/v2/v3 proti odevzdaným 86/141/187 změněných ID, proti b 0/55/101, v obou sadách **0 mimo rozsah**. Logy `v?-c-diff{,-b}.log`. [Regrese](regrese-c.log): všech šest původních SHA-256 z b3 zachováno (včetně v1 bez `ETAPY` a terénu bez parametrů). Opakované kreslení v1–v3 ze stejného terénu dalo po bajtech stejné soubory.

## Nové předpoklady

- Převzaté rozhodnutí: horní římsa pod knihovními okny je o 0,50 m níž. Mezi římsami proto stejný vodorovný ústupek připadá na menší výšku; koruna zůstává stejná.
- Krycí kámen má v kresbě převýšení 0,08 m, dolní okraj je venku. Kóta římsy je vždy u horního okraje. Dlaždice výškového pole má rozteč 0,06 m; kromě pracovních řezů a pohledů se nepoužívá. Hloubky základů nejsou posudek, přidaná pata v řezu jde min. 0,20 m pod místní zemní čáru, pokud nebyla původní základová čára už níž.
- Žádný nový kánon ani změna terénu, provozních ploch nebo hradeb ve zmrazených souborech.

## Reprodukce

Z kořene projektu: příčné profily lze přepočítat `profily-c.py` a pracovní terén `teren-c.py` (oba z `build/`); běžný `terrain.py … hill=1` ukládá tutéž dlaždici přes `kopec.Hill.data()`. Staré terénní soubory bez dlaždice dál dávají původní výřezy. Příklad:

```sh
b=work/007-hradby-teren/build
py=~/.venvs/svicov/bin/python
"$py" -B "$b/profily-c.py"
"$py" -B "$b/teren-c.py"
for s in 1:etapa0 2:etapy_vez 3:etapa3; do
  ETAPY="maps/nastroje/${s#*:}.py" SCALE=4 "$py" -B maps/nastroje/draw.py "$b/teren-c.excalidraw" "$b/v${s%:*}-c.excalidraw"
done
"$py" -B "$b/zkontroluj-c.py"
sha256sum -c <(tail -n +3 "$b/otisky-c.txt")
```

## Poznámky mastera po revizi c-1 (2. 12. 2026)
- Nález 1: mrtvý pás A–A 0,63 m (tabulka) vs. ≈ 0,51 m hrubý přepočet reviewera – rozdíl vysvětlen sklonem terénu a krycím kamenem +0,08 m; řád a pořadí sedí.
- Nález 2: „před = 0,00 m" platí jen pro svislý líc pod okem; neznamená, že dnes nic není skryté.
- Nález 3: tloušťka paty pod lávkou se dokládá v řezech A–A a B–B (rozhodnutí `answer-c.md`).
- Žádná úprava výkresů; kolo 2 vynecháno (bez změn v obsahu, jen zápis).
