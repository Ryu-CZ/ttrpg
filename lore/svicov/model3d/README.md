# Svícov ve 3D

Hmotový model hradu (podle plánu v4) a krajiny. Výšky vůči nádvoří: vnitřní brána −1 m, hlavní brána −6 m, most −14 m, hladina −19 m. Cesta brána–most má 85 m a klesá 9 %. Náhledy: [přehled](out/prehled.png), [shora](out/krajina.png), [jih](out/jih.png), [východ](out/vychod.png), [západ](out/zapad.png), [cesta](out/cesta.png).

```bash
model3d/make.sh              # svicov.blend, svicov.glb, náhledy, out/kontroly.txt
model3d/make.sh --kontrola   # jen kontroly
model3d/make.sh --rychle     # poloviční náhledy do .cache/
```

Potřebuje Blender, `~/.venvs/svicov` (shapely, numpy) a Pillow v systémovém Pythonu.

| Soubor | Úloha |
|---|---|
| `export.py`, `budovy.py`, `plaste.py`, `vysky.py` | hrad z generátoru plánu (`../maps/nastroje/`) a kót v4 |
| `teren_017.py`, `plan_017.json` | terén, řeka, staré koryto, cesta, most; dosazení hradu na terén |
| `data/` | vstupní plán a výšková mřížka pro export |
| `stavba.py`, `nahledy.py` | Blender, náhledy |
| `prekryvy.py`, `kontrola_*.py`, `kontroly_blender.py`, `referencni-sit.json` | kontroly proti v4 |

Meze: hmotová studie. Sklon, zářezy a kolize cesty vlastní kontrolu nemají. Starší varianty krajiny (008–015) jsou v git tagu `pred-uklidem`.
