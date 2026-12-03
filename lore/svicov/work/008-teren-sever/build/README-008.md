### Severní svah u paty (008, pouze `hill=1`)

`sever.py` přidává po stávajícím výpočtu terénu lokální odkop mělkého ramene u K05/K06. Profil vychází ze zaoblené obálky obou líců, na východě se doběh stáčí ven ze zdi do svahu a práh G1, K13, cesty a koryto se nemění. Ořez vrstevnic ani zdivo se nemění. Terén obsahuje dlaždici `svicov_hill.north_ground` pro D–D; se starým vstupem řez dál používá mřížku 007b.

Příkazy pro v1–v3 se nemění; v4 ze stejného terénu: `ETAPY=etapa4.py ~/.venvs/svicov/bin/python draw.py /tmp/svicov-teren.excalidraw ../svicov-plan-v4-etapa4.excalidraw`. Otisky a kontrola: [008](../../work/008-teren-sever/build/result.md).
