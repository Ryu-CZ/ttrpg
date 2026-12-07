# 013 — hmotový model Svícova (v4)

První ověřený model: [Blender](../../model3d/svicov.blend) · [GLB](../../model3d/svicov.glb) · [kontaktní list](../../model3d/out/prehled.png) · [jak sestavit a otevřít](../../model3d/README.md).

Model obsahuje terén a řeku, most, hradby, hlavní věž, knihovnu s věžičkou, SZ křídlo, Rychtu, východní křídlo a T1, předhradí se stájemi, branou a čítárnou a studnu. Jde o vnější hmoty, nikoli o podlaží, vnitřní schodiště nebo stavební detaily. SZ a most jsem zkontroloval po zesvětlení Workbench. Terén, zdivo a střechy jsou odlišené, voda modrá; na skále u mostu zůstává několik ostrých zlomů.

| Ověření | Naměřeno |
|---|---|
| Dva plné běhy `model3d/make.sh` | 10,85 a 10,66 s; oba rc 0; shodný SHA256 geometrie |
| Jeden pohled `model3d/make.sh --jen SZ` | 4,92 s, rc 0 |
| Čistý import GLB v Blenderu 5.3 | 251 sítí; načetl se i terén |
| Uzavřenost sítí a vzorky pat u terénu | Bez zjištěné otevřené hrany či mezery ve vzorkovaných patách |
| Nezávislé obrysy ze souboru v4 | Mostovka 0,0006 m, studna 0,0008 m, přízemí požární zdi 0,0006 m (největší odchylka); regenerovaný v4 je bajtově shodný |
| Kóty | Zaznamenané kontroly vybraných hlavních kót jsou v toleranci 0,10 m; nejde o měření všech detailů |
| `git status --short -- maps` | Beze změn |

Prohlédl jsem překryvy [půdorysu](../../model3d/out/prekryv-pudorys.png), [F](../../model3d/out/prekryv-F.png), [G](../../model3d/out/prekryv-G.png), [H](../../model3d/out/prekryv-H.png), [J](../../model3d/out/prekryv-J.png), [K](../../model3d/out/prekryv-K.png), [L](../../model3d/out/prekryv-L.png), [M](../../model3d/out/prekryv-M.png) i řezy [A](../../model3d/out/prekryv-A.png), [B](../../model3d/out/prekryv-B.png), [C](../../model3d/out/prekryv-C.png), [D](../../model3d/out/prekryv-D.png). [Popis rozdílů](../../model3d/ROZPORY.md) · [číselný protokol](../../model3d/out/kontroly.txt).

**Přijetí zatím není úplné.** Odchylka do 0,20 m není nezávisle doložená pro každou stavbu, úplný test visících těles a průniků střech chybí a překryvy stále ukazují odchylky zejména u L/M a v detailech F. Nulový kód potvrzuje jen skutečně provedené kontroly.
