# Další práce

## Aktuální bod rozpracování

Uživatel chce přejít od obecného generativního popisu k historicky ukotvenému prostorovému návrhu. Líbí se mu vizuál, velikost a měřítko Sovince.

Klíčová verze v1 (29. 11. 2026, schválená uživatelem): `maps/svicov-plan-v1-jadro.excalidraw`. Obsahuje jádro hradu s kruhovou věží a vnitřní branou, předhradí se stájemi, vstupní bránu, opěrnou zeď u cesty, zahradu na skalním výstupku a navržený terén ve vrstevnicích. Původní románské zdivo je kreslené prázdné, mladší zdivo šrafované. Pracovní kopie je `maps/svicov-tom-plan-teren.excalidraw`, generátor a postup v `maps/nastroje/README.md`.

Schváleno 30. 11. 2026: měřítko 1 jednotka = 0,12 m a zástavba etap 1–2 (kuchyně se síní, Igorova dílna se sdíleným komínem, dvířka do zahrady, gotická knihovna u západní hradby). Výkres `maps/navrhy/svicov-zastavba-etapa1-2.excalidraw`, náhled `-nahled.png`, popis v ARCHITECTURE.md. Předlohy v `reference/goticke/` (plány v `ZDROJE.md`, fotky ve `foto/FOTKY.md`). Klíčová verze v2 (30. 11. 2026, schválená uživatelem): `maps/svicov-plan-v2-etapa1-2.excalidraw` s náhledem `-nahled.png`. Klíčové verze se nepřepisují; další stav jako nová v3. Výjimka (uživatel 30. 11. 2026): když doladěná věc patří do dřívější etapy (např. studna z etapy 0), smí se zpětně doplnit i do dřívějších klíčových verzí. Původní stav zůstává v git tagu.

Klíčová verze v3 (30. 11. 2026, git tag `svicov-plan-v3`) obsahovala v2 a výřez věže varianty B (řez a vstupní podlaží). Uživatel ji týž den sloučil do v2, protože šlo jen o vylepšenou v2: výřez věže je teď v `maps/svicov-plan-v2-etapa1-2.excalidraw` a soubor v3 je odstraněn. Ve v2 přibyl dřevěný ochoz ve výšce vstupu (+7 m) od schodů podél západní hradby ke dveřím věže; jde sundat (uživatel 30. 11. 2026). Změny, které patří do dřívějších etap, byly zároveň zpětně doplněny do v1 a v2: v1 má nový terén se strmým západním srázem a dravou řekou, která obtéká hrad z jihu na jihovýchod, s mostem a směrovkou do Voskovic (30. 11. 2026), věž B s vyvýšeným vstupem, studnu z ruiny, kolmé průchody bran a zaoblenou cestu; v2 navíc dřevěné schody na ochoz, rumpál, prevét, větší Igorovu dílnu a dřevěnou nadstavbu věžičky. Původní v1 a v2 jsou v git tazích.

Otevřené v plánu: jak se dřevěný ochoz ke dveřím věže sundává (není zakreslené); poloha jeskyně ve studni vůči hladině řeky (nádvoří 19 m nad řekou, studna asi 90 m); kdy přibude spodní vstup do věže; další etapy zástavby (písárna, ubikace, další knihovní křídla, cisterna, latríny); otvory a schodiště mimo knihovnu; fáze vzniku mladšího zdiva.

## Doporučený postup

1. Otevřít skutečný půdorys Sovince a vývojové schéma z REFERENCES.md. Vymezit a přibližně změřit nejstarší hradní jádro, zvlášť od pozdějších předhradí.
2. *(Z větší části splněno ve v1; chybí měřítko a palác.)* Vytvořit první přesný, ale schematický návrh původní románské tvrze Svícov na vlastním terénu. Použít historický hrad jako inspiraci, nikoli kopii. Předložit uživateli měřítko, vnější obrys, vstup, věž a palác; ověřit, že velikost vyhovuje.
3. Simulovat několik stavebních etap v rámci neměnné hradby. Pro každou určit půdorys, přibližné funkce místností, komunikace, vertikální rozšíření a důvod přístavby. Viz ARCHITECTURE.md.
4. Ověřit provoz při běžné přítomnosti sedmi lidí a dvanácti v maximálním vytížení. Užitečné odhady: místo pro knihy, lůžka, písárnu, vodu, kuchyň, základní hygienu, návštěvy a příjem knih. Přesná kapacita sbírky je zatím otevřená; zvolit transparentní předpoklady a provést výpočet.
5. Teprve poté aktualizovat vizuální prompt a vytvořit nový panoramatický pohled nebo architektonickou studii. Při použití obrázků důsledně respektovat rozměry a dispozici. Volitelně vytvořit 3D model v Blenderu na základě schválených půdorysů.

## Otázky pro další rozhodování

- Kdy přesně vznikla tvrz, řád a jednotlivé přestavby? Jak dlouho je Ramon lichem?
- Jaké budou přesné rozměry a vnitřní uspořádání schválené kruhové věže?
- Kterou část veřejné knihovny mohou návštěvníci využívat a za jakých podmínek?
- Jak katalogizovat obrovskou sbírku a zajistit její údržbu při malém personálu; jakou roli v tom hraje magie?
- Jakou obživu, řemesla, počet domů a historické vztahy mají Voskovice? Jak přesně se změnila krajina v důsledku Ramonova vlivu?
- Jak a proč se Ramonovy tajné jeskyně architektonicky vyvíjely, aniž by to šlo poznat zvenčí?
- Jak oddělit veřejnou verzi lore od DM poznámek, aniž by hráči získali informace, které jejich postavy neznají?

## Co nepřepisovat

Schválené názvy míst a osob, dvě motta včetně jejich umístění, velikost řádu, převažující podíl cestujících členů, původ Kvila, vztah ke Stefanii, tajemství Ramona a charakter jeho benevolentního krajinného vlivu.
