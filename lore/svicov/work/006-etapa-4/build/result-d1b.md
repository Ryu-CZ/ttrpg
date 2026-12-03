# K6 — řez D–D vjezdem (d1b)

Nakreslen podle [odpovědi mastera](answer-d1b.md). Modul `maps/nastroje/etapa4_rezy_d.py`; [pracovní v4](d1b/v4-d1b.excalidraw), [řez v Excalidraw](d1b/native-rez.png), [detail stájí](d1b/native-staje.png), [rovina a rám](d1b/misto.txt). Společný v4 a ostatní moduly nebyly měněny.

## Kritéria

1. **Ano:** v1–v3 a všechny náhledy 9/9 před i po, proti [vstupnímu otisku](d1b/otisky-d1b.txt) a [regresi](d1b/regrese-po.log).
4. **Ano v D–D podle odpovědi mastera:** nad cestou pod trámy **4,201 m** v (150; −260,000) j. (−0,199 m proti původnímu limitu 4,40 m, +0,201 m proti novému 4,00 m). Terén 007 je tu výš než návrh: **−0,751 m** místo odhadu −1,0 až −1,3 m. Pod průvlakem v jeho stopě je teoretická světlost nad terénem **4,016 m** v (150; −267,597) j. (+0,016 m proti původnímu i novému limitu 4,00 m). Pilíř v téže rovině je zobrazený; **průvlak není nad cestou**, v D–D je jeho jižní hrana 0,870 m severně od pásu cesty. 
   - Kontrola i mimo řez: pod trámy nad pásem cesty vyšlo nejméně **4,080 m** u dvorní čáry (118,5; −239,209) j.; na x = 121 j. **4,094 m**. **Pokud se podmínka 4,00 m vztahuje i na celou stopu průvlaku mimo cestu, nesplní se:** u kraje dvorního pilíře vychází 3,893 m; ještě ve volném poli hned východně od pilíře 3,916 m v (123,51; −270,668) j. Geometrii ani terén jsem nepřizpůsoboval. [Měření](d1b/overeni.log).
5. **Ano:** římsa severního štítu má vyšší severní hranu v líci štítu, nižší jižní hranu s kapnicí do dvora a označeným směrem odtoku. Nad ochozem nepřesahuje. Samotný pult klesá příčně k západu, do dvora.
8. **Ano:** společné kóty jsou shodné s c1 a c2 (rozdíl 0,00 m): podlaha knih +3,80 m, koruna/ochoz +7,00 m, podesta strážce a patro skladu −3,60 m. Podhled +3,45 m je z 006-A2 (návrh § 3), průvlak +3,10 m z 006-A7 (§ 4). Výškou cimbuří +8,00 m se řídí K1a a 006-A15.
   - **Stáje:** b2 reprodukováno: u severní hrany stájových dveří, v (228,082; 37,622) j., je modelová podlaha **−7,274 m** a konzervativní odečet pod schodnicí 0,15 m ve výšce **−4,550 m**. Světlost **2,724 m ≥ 2,40 m**, rozdíl proti b2 **0,000 m**. Stejná mřížka 007 a stejný odečet pod předchozím stupněm; proto je měrná hrana v nákresu čárkovaná.

## Geometrie, předpoklady a ověření

- Rovina x = 150 j. protíná střední pilíř 0,60 × 0,60 m. Vnějšek paty / vnějšek koruny / vnitřní líc hradby jsou y = −308,054 / −301,211 / −292,028 j. (šířky v řezu 1,923 / 1,102 m podle `MAIN` a `CURTAIN_CROWN`, K1a měří kolmo ke zdi). Severní podpora do y = −287,816 j.; osamělá zeď a přizdívka y = −230,522…−224,150 j. (`E4_NORTH`, `MAIN`, `E4_LINING`). Profil 007 má římsy +2,5 a +5,0 m; počátek výšek je Z_REF = 11,904412, mřížka `mrizka-b-po.npy` jako v b2.
- Průvlak 0,30 × 0,35 m převzat z 006-A7; půdorysná osa mezi pilíři pokračuje do zdi G2. Nové předpoklady: plášť střechy 0,25 m ve svislici, hlava štítu 0,25 m nad střechou, tloušťka krycí římsy 0,20 → 0,10 m, jižní přesah 0,10 m a severní 0; cimbuří 0,30 m (podle doplňku mastera). Čistý ochoz v řezu 0,80 m. Skryté založení nového zdiva je schematicky ukončeno na −2,00 m, bez statického posudku.
- [Dvojí generování má shodný SHA-256](d1b/hash.txt). [Kontrola](d1b/generovani.log): 72 nových prvků v rezervovaném rámu, id unikátní, indexy seřazené. [Import](d1b/native.log) a vizuální kontrola řezu i detailu přímo v Excalidraw. Bez zásahu vně líce do půdorysu (nová kresba je jen v samostatném výřezu).

Z `maps/nastroje/`:
```sh
ETAPY=etapa4.py E4_MODULES=jadro,predhradi,jadro_patro,predhradi_patro,rezy_d \
  ~/.venvs/svicov/bin/python -B draw.py ../../work/007-hradby-teren/build/teren-c.excalidraw \
  ../../work/006-etapa-4/build/d1b/v4-d1b.excalidraw
```
