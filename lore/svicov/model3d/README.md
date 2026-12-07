# Svícov v3D — hmotová studie poslední etapy (v4)

Z kořene repozitáře:

```sh
model3d/make.sh                    # modely, kontaktní list, překryvy a kontroly
model3d/make.sh --jen SZ most       # jen dva pohledy, bez přepisu modelů
model3d/make.sh --jen pudorys G C   # půdorys, pohled G a řez C–C
model3d/make.sh --kontrola         # jen číselné kontroly, bez renderů a exportů
model3d/test-smycky.sh             # 13 úmyslných poruch v dočasných kopiích
```

Potřebuje Blender 5.3 v `PATH`, existující `~/.venvs/svicov/bin/python` (závislosti generátoru, NumPy a Shapely s podporou constrained Delaunay) a systémové `python3` s Pillow a `rsvg-convert`. Nepotřebuje grafické okno. Zdrojový výkres ani terén se nemění. Do `.cache/` se ukládají mezivýsledky a logy.

Otevři `blender model3d/svicov.blend`. Prostředním tlačítkem otáčíš, kolečkem přibližuješ, Shift + prostřední tlačítko posouvá. Num7 zobrazí pohled shora (sever je +Y). Kolekce lze skrýt samostatně. `svicov.glb` je přenosný export bez materiálů, proto nenese barvy z Workbench.

- [Kontaktní list](out/prehled.png), [SZ](out/SZ.png), [od mostu](out/most.png), nádvoří [na sever](out/nadvori.png) a [na jih](out/nadvori-jih.png).
- Překryvy `out/prekryv-*.png`: modře viditelné hrany modelu, červeně průnik s rovinou řezu. L je rozvinutý průmět, M ukazuje hlavní západní pohled, `vez` řez 0.1 bez vnitřních podlaží.
- [Kontroly](out/kontroly.txt), [odchylky a odhady](ROZPORY.md), [výsledek 013](../work/013-3d-model/result.md).

`kontrola_v4.py` měří hotové sítě proti obrysům nebo polohovým svědkům z v4 (0,20 m) a vybraným kótám (0,10 m). Zmrazený inventář a meze střech jsou regresní reference, ne nezávislá shoda s výkresem. `kontrola_krytiny.py` měří výšky nad krytinou, řez zadní zdí na +7,60, rovinnost pultů předhradí a sklon krytí koruny. `kontroly_blender.py` ověřuje fyzická spojení k terénu, vzorky styku zdi se střechou a vybrané nežádoucí průniky. Úplný test všech fasád a kolizí to není. Při `--jen` se kontaktní list aktualizuje z dostupných jednotlivých náhledů; ostatní pohledy se znovu nerendrují.
