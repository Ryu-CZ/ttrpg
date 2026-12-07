# Svícov v3D — hmotová studie poslední etapy (v4)

Z kořene repozitáře:

```sh
model3d/make.sh                    # modely, kontaktní list, překryvy a kontroly
model3d/make.sh --jen SZ most       # jen dva pohledy, bez přepisu modelů
model3d/make.sh --jen pudorys G C   # půdorys, pohled G a řez C–C
```

Potřebuje Blender 5.3 v `PATH`, existující `~/.venvs/svicov/bin/python` (závislosti generátoru, NumPy a Shapely s podporou constrained Delaunay) a systémové `python3` s Pillow a `rsvg-convert`. Nepotřebuje grafické okno. Zdrojový výkres ani terén se nemění. Do `.cache/` se ukládají mezivýsledky a logy.

Otevři `blender model3d/svicov.blend`. Prostředním tlačítkem otáčíš, kolečkem přibližuješ, Shift + prostřední tlačítko posouvá. Num7 zobrazí pohled shora (sever je +Y). Kolekce lze skrýt samostatně. `svicov.glb` je přenosný export bez materiálů, proto nenese barvy z Workbench.

- [Kontaktní list](out/prehled.png), [SZ](out/SZ.png), [od mostu](out/most.png).
- Překryvy `out/prekryv-*.png`: modře viditelné hrany modelu, červeně průnik s rovinou řezu. L je rozvinutý průmět, M ukazuje hlavní západní pohled.
- [Kontroly](out/kontroly.txt), [odchylky a odhady](ROZPORY.md), [výsledek 013](../work/013-3d-model/result.md).

Návratový kód kontroluje měřené obrysy (0,20 m), vybrané kóty (0,10 m), vzorkované paty a uzavřenost sítí. Nula není záruka shody všech staveb ani bezkoliznosti.
