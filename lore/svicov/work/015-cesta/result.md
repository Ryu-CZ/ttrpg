# 015 — cesta bez smyčky
- Výstupy: [BLEND](../../model3d/svicov.blend), [GLB](../../model3d/svicov.glb), [celá trasa](../../model3d/out/krajina.png), [předhradí](../../model3d/out/predhradi.png), [kontroly](../../model3d/out/kontroly.txt). Sestavení: `model3d/make.sh`.
- **565,75 m od konce říčního mostu k G1** (600,75 m včetně mostu), **+81,90 m**. Říční most zůstal na místě.
- Vnější příjezd **530,66 m / +76,00 m**, dva ostré obraty **143,8° a 149,7°**. Osa bez křížení a smyčky. U G1 zůstává jen padací pole **2,60 m** přes krátký terénní zářez, nikoliv nad cestou.
- Sklon v lomech terénní sítě: příjezd **0,38–16,31 %** (474,7 m v pásmu 12–16 %, nad 16 % jen 0,1 m); předhradí **13,52–17,85 %** na 35,09 m včetně padacího pole (**17,12 %**). Schod u napojení nejvýš **3 mm**.
- Vnější brána **−7,00 m**; vodorovné podlahy stájí **−5,85 m**, čítárny **−4,65 m** a bytu strážce **−3,20 m**. Zdi sledují svah; silnice se v půdorysu nekříží se zdivem.
- Širší jižní a JV bok přetvarován; místní zásah vozovky vůči novému svahu max. **5,49 m**, opěrné zdivo nad terénem max. **3,87 m**. Ze tří krajinných kamer už není vidět násyp nesoucí smyčku; jižní skalní rameno v pohledu od řeky zůstává místy hladké.
- **205/205 sítí jádra** shodných s 014b; nádvoří, koryta a západní sráz mimo vlastní patu bez rozdílu výšky. Nejmenší rezerva krytí kontrolované hrany paty **0,221 m**. Mapy ani kánon nezměněny.
- **Tři vizuální průchody**: dva poloviční náhledy a plný build. `make.sh` **rc 0**, **69,29 s**, manifold a ukotvení OK; GLB **29 120 776 B**. `test-smycky.sh` **rc 0**, 13/13 poruch zachyceno. Kontrolní sestavení 014 a 008 **rc 0**, SHA256 geometrie shodné s předchozími.
