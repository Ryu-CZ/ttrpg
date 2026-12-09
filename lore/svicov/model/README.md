# Svícov ve 3D

Hmotový model hradu (podle plánu v4) a krajiny. Výšky vůči nádvoří: vnitřní brána −1 m, hlavní brána −6 m, most −14 m, hladina −19 m. Cesta brána–most má 85 m a klesá 9 %. Náhledy: [přehled](nahledy/prehled.png), [shora](nahledy/krajina.png), [jih](nahledy/jih.png), [východ](nahledy/vychod.png), [západ](nahledy/zapad.png), [cesta](nahledy/cesta.png).

```bash
model/sestav.sh              # svicov.blend, svicov.glb, náhledy, nahledy/kontroly.txt
model/sestav.sh --kontrola   # jen kontroly
model/sestav.sh --rychle     # poloviční náhledy do .cache/
```

Potřebuje Blender, `~/.venvs/svicov` (shapely, numpy) a Pillow v systémovém Pythonu.

| Soubor | Úloha |
|---|---|
| `export.py`, `budovy.py`, `plaste.py`, `vysky.py` | hrad z generátoru plánu (`../plan/generator/`) a kót v4 |
| `teren.py`, `teren.json` | terén, řeka, staré koryto, cesta, most; dosazení hradu na terén |
| `teren_do_planu.py` | vrstevnice, řeka, cesta a most z modelu do 2D plánu |
| `data/` | vstupní plán a výšková mřížka pro export |
| `stavba.py`, `nahledy.py` | Blender, náhledy |
| `prekryvy.py`, `kontrola_*.py`, `kontroly_blender.py`, `referencni-sit.json` | kontroly proti v4 |

Meze: hmotová studie. Sklon, zářezy a kolize cesty vlastní kontrolu nemají. Starší varianty krajiny (008–015) jsou v git tagu `pred-uklidem`.
