# 006b1 — K1d: věžička, schody z kuchyně a svod

**Výstupy:** `maps/nastroje/etapa4_jadro.py`, [pracovní půdorys jen s jádrem](b1/v4-jadro.excalidraw), [detail ve skutečném Excalidraw (200 %)](b1/native.png), [měření](b1/overeni.log) a [regrese](b1/regrese.log). Do hlavního v4 ani do dřívějších etap jsem nezapisoval.

| Prvek | Rozměry a kontrola | Zdroj |
|---|---|---|
| Věžička S1 | Vnější poloměr **1,25 m**, zeď **0,40 m**, vnitřní průměr **1,70 m**, obrys **4,908 m²**. Střed **(101,7757; −178,3290) j.** leží přesně 1,25 m od obou dvorních líců vedle `K3_NW`. Vůle **1,673 m** od kliky (mez 1,60 m), **1,419 m** od nominální obruby studny (mez 1,40 m; od kreslené **1,427 m**). Dveře jsou pouze z nádvoří; dveře na +3,8 m patří do K3c. | Brief K1d, 006-A13, návrh §§ 7 a 11; líce, studna a klika z v3. |
| Schody z kuchyně | Šířka **0,90 m**, převýšení **4,00 m**, **20 výšek po 0,20 m**. Nášlap **0,1155 m**, **19 nášlapů**, délka ramene **2,194 m**, sklon **60,00°** podle výšky a nášlapu. Rameno **1,975 m²**, s dolní podestou **2,785 m²**. Schody i podesta leží v půdorysu kuchyně; od otvoru do skladu **0,642 m**, od otvoru do dvora **4,839 m**, překryv obou **0 m²**. | Brief K1d, 006-A18, návrh § 3 (+3,8 m); výškový předpoklad níže. |
| Svod | Z **(102; −173,5) j.** na **(107,0995; −166,9554) j.**, přesun **0,996 m**. Od okraje značky k obrysu věžičky **0,137 m**, ke vstupnímu otvoru **0,996 m** a ke křídlu s obloukem **1,904 m**. Starý svod (osa, šipka, vyústění a popisek) nahrazen, ostatní odtoky beze změny. | Brief K1d, návrh §§ 3 a 7, původní `OUTLET` ve v3. |

## Nové předpoklady

- **Vchod věžičky:** světlost **0,90 m** jako u dvorních dveří skladu ve v3; západní otvor s otevíráním ven, aby křídlo nezabíralo šachtu. Středové vřeteno se značkou o poloměru **0,12 m** a deset paprsků pouze značí točité schody, neurčují počet stupňů ani konstrukci.
- **Schody z kuchyně:** pata na **−0,20 m** (střed rozsahu podlahy −0,40 až 0,00 m z návrhu § 1); dolní podesta **0,90 × 0,90 m**, odvozená ze šířky ramene. Schody vedou kolmo k požární zdi západně od dveří skladu; přesná poloha je předběžná (osa **2,028 m** od dvorního rohu, měřeno podél štítu). Nákres neověřuje podchodnou výšku ani konstrukci otvoru v patře.
- **Svod:** poloha značky na straně kuchyně **1,10 m** jižně od bodu dotyku po dvorním líci a **0,22 m** před lícem. Poloměr **0,12 m** je rozměr značky, ne trubky či žlabu. Zapojení do žlabu se v přízemí nekreslí.

## Kritéria přijetí

1. **Ano:** v1–v3 před i po K1d **9/9** shodných (Excalidraw + světlé a tmavé PNG), proti [vstupnímu otisku](b1/otisky-b.txt) i [otisku a s dodatkem po přejmenování Rychta](otisky-a.txt).
2. **Ano:** samostatný běh `E4_MODULES=jadro` dvakrát shodný SHA-256 `9d444035d48ee1d98ebe6ea3a3155df4cc0a302a4b423ae898b134567bdb0744`. Běh se stavem druhého modulu dostupným při předání také dvakrát shodný ([otisk](b1/spolecny-otisk.log)); kombinovaný výkres jsem neuložil.
3. **Ano:** G1, G2 i plocha za vnějším lícem hradby **0 m²**; ověřeno i proti užší obálce uvnitř jádra.
4. **Ano:** rozměry, jednotky a zdroje výše; kresba ověřena [přímo v Excalidraw](b1/native.log), kde se otevřelo **5324 prvků**. Zblízka zkontrolovány obě napojení věžičky, vstup, svod, rameno i popisky.
5. **Ano:** popisky česky, jméno Rychta zachováno, žádná tajemství.

Z kořene projektu: `~/.venvs/svicov/bin/python -B work/006-etapa-4/build/b1/overeni.py`. Pro samostatný výkres z `maps/nastroje`:

```bash
E4_MODULES=jadro ETAPY=etapa4.py ~/.venvs/svicov/bin/python -B draw.py \
  ../../work/007-hradby-teren/build/teren-c.excalidraw \
  ../../work/006-etapa-4/build/b1/v4-jadro.excalidraw
```

## Poznámky mastera po revizi b-1 (2. 12. 2026)
- Schody z kuchyně mají sklon 60° (nášlap 0,1155 m, 20 × 0,20 m): jsou to strmé půdní schody, přesně jak chtěl uživatel („jako půdní schody“, 006-A18). Přijato, není to hlavní schodiště; hlavní cesta ubytovaných do jizby = tyto schody nebo S1 věžička.
