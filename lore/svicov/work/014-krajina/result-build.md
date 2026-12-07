# 014 — výsledek hmotové studie V-A

Výchozí `model3d/make.sh` staví Svícov na ostrohu nad řekou. [Pět pohledů vedle Strečna a Oravy](srovnani.png) · [Rohy c1–c10 před/po](rohy-pred-po.png) · [Číselné kontroly](../../model3d/out/kontroly.txt). Mapy a 2D podklady beze změny; studna ani jeskyně nejsou modelovány. Bez commitu.

## Krajina a pohledy

Terén 600 × 600 m zachovává ostroh, sedlo, protější terasu a hřebeny. Pravidelné vlny nahradil víceúrovňový šum se seedem 14014; odkrytá skála sleduje sklon. Osy řeky a potoka jsou vyhlazené, šířka koryt kolísá a břehy plynule navazují na terén. Les má 12 468 instancí z osmi prototypů; výsev vynechává vodu, vozovky a nejstrmější holé stěny. Náhledy pro iterace běžely v polovičním rozlišení; po srovnání jsem mimo jiné zaoblil východní hřbet u obzoru a posunul západní kameru výš nad břeh.

| Pohled | Posouzení proti fotografii |
|---|---|
| Od řeky ze Z / Strečno | Hrad ční přímo ze skály a drží siluetu. Hlavní rozdíl je jednolitější, méně zarostlé čelo a menší podíl řeky v popředí. |
| Údolí od JV / Orava | Věž i křídla jsou čitelná ve stejné siluetě; v modelu ale o pozornost soupeří terasy cesty a špičatý boční vrch. |
| Před mostem / Strečno | Cesta a zábradlí vedou pohled k mostu. Hrad je záměrně dál a výš: říční most neústí přímo do brány jako na referenční fotografii. |
| Z protějšího svahu / Orava | Hrad se čte jako koruna samostatného skalního čela. Po změně hřbetu za hradem nezůstala rovná svislá hrana v siluetě; skála je však stále plošnější než na fotografii. |
| Ptačí přehled / Orava | Čitelné obtočení ostrohu řekou a vazba hradu na hřbet. Serpentina je na Svícově řádově nápadnější než cesta v referenci. |

Dominance hradu se nejvíc blíží referencím v západním a protisvahovém pohledu. Všech pět kamer je nad terénem, od +2,63 m výš; západní je +14,87 m a vidí 3 z 5 kontrolních bodů hradu, ostatní 5 z 5. Rastr 1 536 paprsků na pohled nezasáhl svislé boky modelu. Je to kontrola těchto pěti záběrů, ne volné kamery.

## Geometrie, výsledky a odchylky

- Nádvoří je **90,000 m** nad hladinou v mostním profilu. Předhradí, vnější brána, stáje a čítárna jsou o 6 m níže; výšky střech jádra se nezměnily. Nízká zeď k bráně byla po snížení odstupňována, aby navázala na skálu, takže její koruna není pouhý tuhý posun.
- Serpentina **888,83 m**, min. R **9,00 m**, skutečná osa mezi zlomy sítě max. **9,02 % / 4,06 % v obratu**. Rampa G1 **151,80 m**, min. R **6,00 m**, max. **9,64 % / 3,26 % v obratu**. Pozemní vozovky jsou součástí sítě terénu, ne plovoucí vrstva; odchylka výšky osy od návrhu do 45 mm a 2 mm. Nad terénem jsou záměrně mostovky; pod horní rampou v křížení zbývá **8,13 m**.
- **Nesplněný sklon svahů mezi rameny:** nejvýše **70,2°**; nad 35° je **4 562 z 8 359** zkoušených uzlů mimo koridor vozovky. Zářezy a lokální opěrky jsou v pohledech stále zřetelné. Není to překročení podélného sklonu cesty.
- Geometrie prošla kontrolou incidence hran. U 58 základových sítí bylo změřeno 10 035 hran pat: nejmělčí kontrolovaná hrana je **0,221 m** pod terénem. Každá stavební hmota je dosažitelná z terénu po stycích plášťů do 17 mm; to není důkaz nulové spáry mezi všemi líci.
- **Rohy:** c2–c3 a c5 mají souvislejší paty; c1 a c8 změnil také nový průchod a mostek. V c4, c6–c7 a c9 zůstává viditelná hrana nebo tmavý styk. V c10 je část příkosu stále svisle proužkovaná. Nové detaily jsou ze stejných kamer, ale úplnou vizuální opravu všech c1–c10 nelze potvrdit.

## Sestavení

- Výchozí export: `model3d/svicov.blend`, `model3d/svicov.glb`; GLB **23 838 824 B** (limit 30 MB), plné kolo **42,07 s** (limit 90 s).
- `model3d/make.sh --teren=008`: **12,46 s**, kontroly prošly, geometrie má stejný SHA256 jako přijatá 013-3 (`2af72aadd3cbc282786af3c74fba5b9357ca700e1905b35aebf3169da255cb5e`). Oddělené výstupy `model3d/out/008/` a `model3d/svicov-008.*`.
