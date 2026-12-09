# Svícov v3D — hmotová studie v4, krajina 017

Výchozí varianta je **017** (`teren_017.py` + `plan_017.json`): cesta od mostu s jedním obratem pod věží, dnešní řeka na západě a jihu (teče od severu), zerodované staré koryto na východě. Výšky vůči nádvoří: vnitřní brána −1 m, hlavní brána −6 m, most −13,7 m, hladina −19 m. Cesta brána–most 85 m, 9 %. Náhledy: [přehled](out/prehled.png), [shora](out/krajina.png), [jih](out/jih.png), [východ](out/vychod.png), [západ](out/zapad.png), [cesta](out/cesta.png). Ostatní krajinné obrázky v `out/` (c1–c10, protisvah, údolí…) patří variantě 015.

Meze 017: jde o hmotovou studii. Obecné kontroly (uzavřené sítě, ukotvení, hrad proti v4) procházejí; sklon, zářezy ani kolize cesty vlastní kontrolu nemají.

## Starší varianta 015

Z kořene repozitáře:

```sh
model3d/make.sh                              # 017: BLEND, GLB a kontroly
model3d/make.sh --teren=015                   # krajina V-A, přístup bez smyčky
model3d/make.sh --teren=014b --kontrola      # dřívější skalní revize s rampou
model3d/make.sh --teren=014 --kontrola       # výchozí podoba V-A před úpravou skály
model3d/make.sh --rychle --jen reka-zapad krajina # poloviční náhledy v .cache/rychle/out
model3d/make.sh --kontrola                   # jen číselné kontroly V-A
model3d/make.sh --teren=008                   # původní terén, výstupy v out/008 a svicov-008.*
model3d/make.sh --teren=008 --jen pudorys G C  # původní překryvy v4
model3d/test-smycky.sh                        # 13 úmyslných poruch 008 v dočasných kopiích
```

Potřebuje Blender 5.3 v `PATH`, existující `~/.venvs/svicov/bin/python` (závislosti generátoru, NumPy a Shapely s podporou constrained Delaunay) a systémové `python3` s Pillow a `rsvg-convert`. Nepotřebuje grafické okno. Zdrojový výkres ani mřížka 008 se nemění. Do `.cache/` se ukládají mezivýsledky a logy.

Otevři `blender model3d/svicov.blend`. Prostředním tlačítkem otáčíš, kolečkem přibližuješ, Shift + prostřední tlačítko posouvá. Num7 zobrazí pohled shora (sever je +Y). Kolekce lze skrýt samostatně. V-A má jednoduché materiály i v GLB; les sdílí osm prototypů přes `EXT_mesh_gpu_instancing`. Varianta 008 dál exportuje GLB bez barev.

- [015: přístup bez smyčky](../work/015-cesta/result.md), [přehled trasy](out/krajina.png) a [předhradí ve svahu](out/predhradi.png).
- [014b: skála a dřívější přístup](../work/014-krajina/result-skala.md), [pět srovnání s referencemi](../work/014-krajina/srovnani-skala.png).
- [Původní krajinné pohledy V-A vedle referencí](../work/014-krajina/srovnani.png), [rohy před/po](../work/014-krajina/rohy-pred-po.png), [výsledek a meze 014](../work/014-krajina/result-build.md).
- [Kontaktní list hradu](out/prehled.png), nádvoří [na sever](out/nadvori.png) a [na jih](out/nadvori-jih.png).
- Původní překryvy `out/prekryv-*.png` jsou z 013 s terénem 008: modře viditelné hrany modelu, červeně průnik s rovinou řezu. L je rozvinutý průmět, M ukazuje hlavní západní pohled, `vez` řez 0.1 bez vnitřních podlaží.
- [Kontroly](out/kontroly.txt), [odchylky a odhady](ROZPORY.md), [výsledek 013](../work/013-3d-model/result.md).

015 měří sklon osy na zlomech triangulace, kontroluje křížení trasy, místní zářezy a násypy vůči novému skalnímu boku a paty jádra proti terénu. U G1 zůstává krátké padací pole, nikoli most nad cestou. Kontroly v4 běží na vstupní geometrii před posunem předhradí; nejsou tvrzením, že V-A má stejný výškopis jako 2D.

`kontrola_v4.py` měří vstupní sítě proti obrysům nebo polohovým svědkům z v4 (0,20 m) a vybraným kótám (0,10 m). Zmrazený inventář a meze střech jsou regresní reference, ne nezávislá shoda s výkresem. `kontrola_krytiny.py` měří výšky nad krytinou, řez zadní zdí na +7,60, rovinnost pultů předhradí a sklon krytí koruny. `kontroly_blender.py` ověřuje fyzická spojení k terénu, vzorky styku zdi se střechou a vybrané nežádoucí průniky. Úplný test všech fasád a kolizí to není. Při `--jen` se kontaktní list aktualizuje z dostupných jednotlivých náhledů; ostatní pohledy se znovu nerendrují.
