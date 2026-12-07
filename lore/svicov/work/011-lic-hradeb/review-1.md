# Review 011-1 — vnější líc hradeb (příkos + krytí na +7)

Stav: HEAD `a6a5c50`, v4 `04ed686b…2f92`, základ HEAD~1 `e19d7e86…`. Nic jsem neopravoval.
**Verdikt: 0 blocking, 2 hurts, 4 minor.** Příkos je správně a v řezech na obranném líci nezůstal vodorovný odskok. Slabé je zobrazení krytí W.

## Blocking

Žádné.

## Hurts

**H1. A–A (3.1): krytí 60° není vidět.** `r-kryti-za-rezem` (`etapa3.py`, větev `prikos`) je tenká čárkovaná šikmina přes křížově šrafovaný řez pilířem a splývá se šrafou. Neviditelná je v renderu RS=1,2 i v nativním náhledu buildera `native-r-ramec.png`. Odkaz „Za řezem: krytí 60° mezi pilíři“ tak míří na nic. A–A je přitom místo s největší policí (0,42 m).

**H2. Pohledy zvenčí krytí W neukazují.** V 2.1 (pohled F) i 3.4 (pohled H) je na +7 pod nadezděním dál jen čára koruny; horní hrana krytí (asi +7,73) chybí a oba pohledy se proti základu v tomto místě nezměnily. Nikde tak není vidět, jak se krytí přerušuje v oknech sálu (hrot +7,9, krytí zasahuje do jejich výšky) a u pilířů. Řezy R1-6 a Rychta krytí mají, pohledy ne.

## Minor

- **M1.** 0.1 věž: popisek `t-prikos-popis` začíná přesně na svislé hraně hradby, písmeno „p“ se s ní kryje (světlý i tmavý). Polohu zdědil po starém popisku.
- **M2.** 2.1 pohled F: „příkos do +2,50“ stojí pod terénem pod popiskem směru, daleko od čáry +2,50 a bez odkazu. Nepozná se, ke které čáře patří.
- **M3.** A–A: popisek `r-t-pata-z` dál říká „stupňovaná pata pilíře na koruně hradby“. Odskoky 0,10 m (+7,7) a 0,07 m (+8,5) jsou šikmé (asi 45° a 55°), ne vodorovné, a návrh je nechává. Po uživatelově námitce ale slovo „stupňovaná“ na obranné straně mate.
- **M4.** Pro mastera, mimo rozsah 011: na obranné straně dál vystupuje dřevěná nadstavba věžičky na krakorcích (asi +8,0 až +8,6; pohledy F a H) a v půdorysu prevét na západní hradbě. Prevét jsem v žádném řezu ani pohledu nenašel, jeho profil proto posoudit nejde.

## Kritéria navrhu, oddíl 7

| # | Výsledek | Jak ověřeno |
|---|---|---|
| 1 | OK | `regrese-a.sh` rc 0; v1–v3 `.excalidraw` i oba PNG shodné, otisky OK |
| 2 | OK | vrcholy profilů všech šesti řezů z JSON: mezi patou v terénu a korunou jen (pata, z_toe), (líc, +2,50), (líc, +7). R1-6 začíná nad příkosem, má jen svislý líc a krytí |
| 3 | OK | vlastní přepočet z vrcholů, tabulka níže; shoduje se s `result.md` |
| 4 | OK (viz M1, M2) | věž i knihovna: jedna čára +2,50, staré čáry říms odstraněné |
| 5 | OK | zbývají `p-kota-t3` („+8,6 římsa“, okapní), `d-stit-t`, poznámka o v1–v3, čáry `c-rimsa`, `d-rimsa`; vše uvedeno nebo nad lícem či uvnitř |
| 6 | OK | půdorys: z prvků se liší jen `leg-koruna-t` a `leg-teren-007` |
| 7 | OK | po příkosu 0 m. „Před“ (A–A 0,63, B–B 0,54, C–C 0,51) odpovídá geometrii se spadem terénu; B–B jsem přepočetl (0,54), u A–A a C–C jen odhadl |
| 8 | částečně | vlastní rendery RS=1,2 světlé i tmavé; Excalidraw jsem sám nespouštěl, z nativních náhledů buildera jsem prošel jen rám r |
| 9 | OK | hash v README i `result.md` |

| Řez | Δ [m] | terén [m] | α | popisek |
|---|---|---|---|---|
| A–A | 0,63 | −2,44 | 82,7° | 83° |
| R1-6 | 0,64 | −1,00 | 79,7° | 80° |
| B–B | 0,79 | −1,32 | 78,3° | 78° |
| Rychta | 0,75 | −0,47 | 75,9° | 76° |
| C–C | 1,12 | −0,33 | 68,5° | 69° |
| D–D | 0,82 | −1,26 | 77,7° | 78° |

## Ostatní body briefu

- **Lezitelné plochy.** Prošel jsem řezy a pohledy v rámech 0.1, 2.1, 3.1–3.5, 3.8, 4.2, 4.3, 4.6, 4.7; 3.6 jen na výřezu hradby, 3.7, 3.9 a 4.4 (dvorní pohledy) jen v celkovém náhledu. Na obranném líci nezbyla vodorovná římsa ani odskok nad terénem kromě bodů v M4. Odskoky v základech jsou pod terénem. Odstupek v detailu jižního štítu (3.3), `c-rimsa`, štíty předhradí a parapet T1 nejsou lezitelný vnější líc.
- **Příkos a terén.** Pata navazuje na čáru terénu v A–A, B–B, C–C, D–D a Rychtě. Kóty paty 1,90 / 2,02 / 1,92 m sedí.
- **Krytí W, rozměry.** 60°, výšky 0,72 / 0,69 / 0,43 m. V řezech nezasahuje do ochozu ani okapů; k oknům viz H2.
- **Sdílené moduly.** Přepínač `CURTAIN_PROFILE` má výchozí `rimsy`, nastavuje ho jen `etapa4.py`; regrese potvrzuje beze změny.
- **Diff prvků.** 30 odebraných, 31 přidaných, 8 změněných, jen v dotčených řezech, pohledech a legendě. ID unikátní, indexy vzestupné. Rámy se nepohnuly, nové popisky nekříží rám ani jiný text (skript; M1 je dotyk na hraně).
- **Regenerace.** Dvakrát `04ed686b…2f92`; PNG RS=0,6 shodné s těmi v `maps/` (světlý i tmavý). Legenda i poznámka o v1–v3 jsou na místě.
