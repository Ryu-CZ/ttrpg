# SR · integrace vlny S, regenerace a měření

1. 12. 2026, builder, hlavní repo nad `9bcf1f2`. Návrh kresby, ne kánon. Necommitováno.

## Integrace

- `git apply --3way` na `etapa3.py` v pořadí S1, S2, S2b, S3, S4, S5a, S5b: **všech 7 čistě**. Z indexu jsem soubor vyňal, změny jsou jen v pracovní kopii.
- `draw.py`: třířádková úprava klíčů prvků z `r3/S5b.md` (schváleno masterem).
- Terén: z regenerace 003/3c (sha256 `9d01f285…dd45`); od `bcedb70` se měnil jen `etapa3.py`.

## Otisky

| Soubor | sha256 |
|---|---|
| `svicov-plan-v3-etapa3.excalidraw` | `b741659447ee6c1d43b7a3702a85a9a947903f8a0db51f992935076318599b6a` |
| `svicov-plan-v3-etapa3-nahled.png` (4481 × 4191) | `f64af15e2bd2b3d417e94b75b8130007aa450933ed85000bbee6caefc79f7e10` |
| `etapa3.py` / `draw.py` | `024aeefbb1f76b12…` / `8f17f42ed034d4d3…` |

- **v1 a v2:** nově vygenerované s upraveným `draw.py` do dočasného adresáře, `.excalidraw` i PNG souhlasí s `README.md` a se soubory v `maps/` (nezapisovaly se). Staré režimy (`overeni.sh`) jsem nespouštěl.
- Druhý běh v3 dal shodný `.excalidraw` i PNG.
- 4572 prvků; klíče `index` jsou jedinečné a vzestupné, 294 jich používá novou delší podobu. **Načtení v Excalidraw neověřeno.**

## Výřezy (`kontrola/r3-SR/`, světlé, z SVG)

`rez-bb.png`, `pohled-w.png`, `rez-prijimna.png`, `pohled-prijimna.png`, `mapa.png` (celá mapa, šířka 1600 px).

## Kolize okének

- 9 rámečků se nepřekrývá (nejmenší mezera 12 j.). Nová okénka q, w, x, y neleží přes mapu a nezasahují do nich cizí čáry.
- V q, w, x, y žádný prvek mimo rámeček, žádný text přes text ani přes čáru.
- **Zbývá:** v řezu B–B se stýkají kóty `q-kota-6` a `q-kota-7` (obě vedou na +7,0; známé z S1 a S2b).
- Okénko věže `t` zasahuje do plochy mapy jako dřív; vrstevnice dovnitř nevedou.

## Měření (z nakreslených prvků; skript `mereni.py`, výpis `vystup.txt`)

Měřítko každého okénka z jeho kót, odchylka kót od přímky nejvýš 0,004 m.

### Přijímna proti `navrh-r2.md` 5

| Prvek | Vyšlo | Návrh |
|---|---|---|
| Podlahy | ±0 / +3,8 / +7,0 | shodně |
| Okap (koruna zdí) / špička přesahu | +9,10 / +8,80 | +9,1 |
| Hřeben | +13,80 | ≈+13,8 |
| Nadezdívka nad +7,0 | 2,10 m | 2,1 m |
| Šířka podlaží +7,0 mezi líci | 5,91 m | 5,87 m |
| Kamna / hlava komína | +1,90 / +14,40 (0,60 nad hřebenem) | ≈1,9 / ≈+14,4 |
| Štít u věže, dveře v něm | do +11,00; +7,00 až +9,05 | +11,0; 0,9 × 2,05 |
| Okno věže | +12,20 až +13,60 | +12,2 až +13,6 |
| Lávka / vysoká hrana pultu | +7,00 / +5,50 | +7,0 / nejvýš +5,5 |
| Okna +3,8: parapet, hrot | +4,80, +6,30 | shodně (patka +5,8 neměřena zvlášť) |
| Okna +7,0: parapet, hrot | +7,90, +8,80 | shodně |
| Okno jizby a přístavku | +1,50 až +2,40 | parapet +1,5, výška 0,9 |

### SZ křídlo proti 2a-A

| Prvek | Vyšlo | Návrh |
|---|---|---|
| Oblouky: patka, vrchol | +1,80, +3,40 | +2,0 / +3,3; **změněno rozhodnutím mastera (S2b)** |
| Klenba | +1,80 až +3,40 | vrchol +3,4 |
| Mezipatro: podlaha, trámy | +3,80; strop +6,60 až +7,00 | shodně |
| Okna mezipatra / patra | +4,80 až +6,30 / +8,00 až +9,50 | shodně |
| Koruna dvorní zdi | +10,00 | +10,0 |
| Horní hrana pultu v řezu | +13,65 | ≈+13,9 („jako dnes“; dnešek je +13,65) |
| Opěráky: blok / příložka | do +7,00 (hlava +6,20) / do +6,00 (hrana +5,40) | jako 4c |

### Požadavky SR

| Požadavek | Výsledek |
|---|---|
| Podchozí výška ≥2,0 m na +7,0 po celé šířce | **splněno proti čáře střechy:** nejméně 3,21 m (u čelní zdi), u hradby 3,35 m, 0 z 401 bodů pod 2,0 m. Čára nemá tloušťku krovu; rezerva 1,21 m. |
| Štít +11,0 pod parapetem okna věže | **splněno:** 1,20 m pod +12,20 |
| Hřeben domu pod vrcholem štítu knihovny +14,6 | **splněno:** 0,80 m. V pohledu je ale knihovna ve stavu etapy 3 s hřebenem +16,60 (o 2,80 m výš). |

## Otevřené (z poznámek kroků, neopraveno)

1. Podklady srovnávají hřeben se štítem +14,6 (etapa 2), kresba 4b/4c má v etapě 3 +16,6. Styk střech neověřen (S5a).
2. Vrchol oblouků +3,4 je zároveň spodek trámu mezipatra, nad obloukem nezbývá výška na klenáky (S2b).
3. Hrot oken +7,0 (+8,80) leží v pohledu na hraně přesahu střechy (S5b).
