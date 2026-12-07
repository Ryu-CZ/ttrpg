# Review 013-1 — hmotový 3D model

**6 blocking, 11 hurts, 6 minor.** Model jako celek drží (půdorys, hlavní hřebeny, věž, knihovna, SZ křídlo), ale má díry a vadné střechy. Kontroly je nehlásí.

Jak ověřeno: sestavení v kopii (10,7 s, rc 0, SHA256 geometrie shodný s dodaným), vlastní rendry asi z 50 pohledů, paprsky a analýza sítí v Blenderu, překryvy F–M a A–D, úmyslně rozbité kopie. V repu jsem přidal jen tento soubor. Souřadnice níže jsou v metrech modelu.

## Blocking

**B1. Smyčka projde i s hrubou chybou.**

| Úmyslná chyba v kopii | rc |
|---|---|
| hradba 5 m místo 7, špice věže 40 m místo 33 (`vysky.py`) | 0 |
| Rychta posunutá o 3 m | 0 |
| smazaná knihovna, Rychta a stáje + kvádr 40×40 j. ve výšce 50 m | 0 |
| všechny pultové střechy nahrazené krychličkou | 1, ale jen kvůli kótě T1 |
| díra v síti | 1 (správně) |

- Kóty: model se staví z `h(klíč)` a porovnává s týmž `h(klíč)`. „Výkres“ v protokolu není výkres.
- Obrysy v `solid(plan=True)`: polygon se porovnává sám se sebou (odtud IoU 1,00000).
- Nezávisle (proti prvkům excalidraw) se měří jen mostovka, obruba studny a požární zeď. Žádná budova.
- Paty: spodek je `terén − 0,35` a porovnává se s terénem. Zachytí nanejvýš tětivy.
- Chybí test visících těles a průniků, který zadání žádá. Překryvy nevyhodnocuje nic.
- Regenerace v4 hlídá jen to, že se nezměnil generátor, ne model.

**B2. Východnímu křídlu chybí zadní zeď patra.** Paprsek od východu nad hradbou (z = 7,6 a 9,0) projde při y = 9, 14, 16,3 a 18 jen střechou a skončí na Rychtě nebo knihovně. Zeď je jen v částech (y ≈ 12, 22–25). V řezu C–C chybí celá zeď 0,50 m od +3,80 do +10,98, v překryvu tam není červená. Z pohledu od východu je vidět dovnitř a pod střechu. Chyba modelu.

**B3. Střechy v předhradí zasahují do fasád.**
- „Pult nad branou – krytina“ klesá na **−4,11**, okap je −0,80. Krytina vede šikmo přes patro a okna strážce.
- Sýpka klesá na −1,56 (okap −0,80), čítárna na −0,62 (okap 0). Sýpce tím protíná horní část oken (nadpraží −1,25).
- `slope_z` prodlužuje rovinu i na druhou stranu od okapové linie. V M nesedí obrysy všech tří pultů.

**B4. Nad dvorní stěnou dílny je díra.** Stěna končí vodorovně na +3,35, pult stoupá podél ní do +5,5. Trojúhelník mezi nimi je otevřený: paprsek ve výšce 4,4–5,0 proletí až na hradbu o 8 m dál. V L je tam plocha uzavřená.

**B5. Hradba prorůstá pláštěm hlavní věže.** Na jižním líci věže je asi 8 svislých „přilepených lišt“ od příkosu k +7. Po skrytí kolekce Hradby zmizí. „Koruna hradeb jádra“ sahá na r = 7,32 m, plášť má 7,25 m. Je to vidět i v dodaném `most.png` a `JZ`.

**B6. Ortografické překryvy neukazují většinu otvorů.** Otvory jsou průchozí a za nimi stojí rovnoběžná stěna stejného odstínu, takže hrana nevznikne. `prekryv-K.png` nemá jediné okno Rychty, ačkoli v perspektivě okna jsou. Okna a dveře tedy nejde překryvem ověřit a přijetí 5 tím není splněné. Řešení: otvory vyplnit tmavou zapuštěnou deskou (barva `otvor` už v paletě je, nepoužívá se).

## Hurts

**H1. Hrot střechy nad vjezdem.** „Pult kuchyně a vjezdu“ vystoupá na **+12,52** u severovýchodního konce. L udává +11,28 u zadní zdi a nad vjezdem střechu spíš snižuje. Výška se počítá od nejbližšího segmentu průčelí. Chyba modelu.

**H2. Cimbuří stojí v oknech knihovny.** 7 zubů (`Cimbuří 2.21–2.27`) proniká pláštěm sálu a zakrývá horní části vnějších oken, s blikajícími plochami. F, H ani A tam cimbuří nemají.

**H3. Chybí krytí koruny.** Zadání ho jmenuje ve fázi 1. Šikmé krytí 60° na +7 (011-A3, F, H, detail v 3.1) v modelu není.

**H4. Knihovně chybí pilíře horního patra a šikmé hlavy opěráků.** G má na patře čtyři pilíře, A–A je ukazuje na obou stranách horní zdi, model tam má hladkou zeď. Opěráky mají v A–A, G a 3.7 šikmé hlavy (+6,2 až +7,0), v modelu jsou to hranoly s rovným vrškem. Chyba modelu, v ROZPORY.md neuvedená.

**H5. Střecha T1 má špatný tvar.** Jehlan nesedí na okapu: v rozích zůstávají vodorovné plošky a pata střechy je v L výrazně užší než věž. Špice +13 sedí. Příčina: výška `distance(boundary)` na trojúhelnících, které mají všechny vrcholy na obvodu.

**H6. Pult přístavku Rychty stoupá jinak než v K.** K: hrana +5,5 vodorovně od levého kraje a šikmo dolů k +4,0 u hlavního domu. Model: od +4,0 vlevo obloukem nahoru k domu.

**H7. Visící tělesa.**
- Stojky rumpálu začínají na +0,62, pod nimi nic (od obruby 17 cm).
- Prevét je 8 cm od hradby, bez krakorců.
- „Venkovní ochoz k prevétu“ je 14 cm od hradby.

**H8. Hlavní věž nemá vstup.** Lávka +7 končí na hladkém plášti. Vyvýšený vstup je v ARCHITECTURE.md i v 0.1 a zadání chce hlavní dveře.

**H9. Okna a dveře nevypadají jako otvory v domě.** Skrz T1, sýpku, čítárnu i východní patro je vidět obloha, uvnitř nic není. Okna knihovny a Rychty jsou obdélníky, výkres má lomené oblouky (u knihovny přiznáno, u Rychty ne).

**H10. Pohledy z výšky očí k ničemu neslouží.** `nadvori`: kamera (13; 26) je 0,9 m od zdi kuchyně, zeď zabírá většinu snímku. Není ve zdi. `most`: skála zakrývá hrad, věž je uříznutá, mostovka je jen šedý klín dole. Hnědé plochy v obou **nejsou obrácené normály** (orientace všech sítí je konzistentní), je to tónování studiového světla `paint.sl`, které ale mate.

**H11. Fasády křižují vodorovné čáry a blikající pruhy.** Zdi jsou naskládané z pásů jako samostatných objektů, každý dostane obrys. U podlahy východního patra a na korunách se plochy překrývají (šrafované moaré).

## Minor

- **M1.** Podhled východního patra zasahuje do hradby (v C–C vidět), pulty dílny a přístavku do hradby a věže.
- **M2.** Most je 0,5 m deska na dvou nízkých blocích, bez pilířů, vzpěr a zábradlí. Pod ní asi 8 m. Je to ODHAD, ale vypadá to nepodepřeně.
- **M3.** Terén má na strmých hranách pilovité zuby, u konců mostu také.
- **M4.** Střecha T1 je asi 68 samostatných úlomků, 12 s téměř nulovým objemem.
- **M5.** Protokol a texty: `Koruna hradeb jádra` je v `kontroly.txt` dvakrát (první záznam patří síti, která se pak nahradí). U F se skrývá celý terén a všechny hradby, ne „část hradby“, takže spodní polovina pohledu se neověřuje.
- **M6.** Po `--jen` zůstane starý `prehled.png`. Pro 0.1 (hlavní věž) není žádný překryv. GLB je bez barev (v README přiznáno).

## Shoda se 2D po stavbách

| Stavba | Výšky | Tvar střechy a hmoty | Pozn. |
|---|---|---|---|
| Hradby | +7 / +8 sedí v řezech | chybí krytí | H2, H3, B5 |
| Hlavní věž | z konstant, bez překryvu | odpovídá siluetě | H8, B5 |
| Knihovna | G, H, A sedí | střecha sedí | H4, H2 |
| Věžička | G, H, J sedí | sedí | |
| SZ křídlo | J, B sedí | sedí, podloubí dobré | |
| Rychta | hřeben, okap sedí | hlavní sedí, přístavek ne | H6 |
| Východní křídlo | C sedí, sever o 1,2 m výš | díra, hrot | B2, H1 |
| Dílna | +3,35 / +5,5 | díra | B4 |
| T1 | +10 / +13 | jiný tvar | H5 |
| Brána, stáje, čítárna | M nesedí | vadné pulty | B3 |
| Studna | obruba odhad | rumpál visí | H7 |

**Rozpor ve výkresech, ne chyba modelu:** F (2.1, „výšky odhadem“) má nižší hřeben a věžičku než G/H. Model drží G/H, to je správně. Zkrácená věž v K je záměr výkresu. Cimbuří v oknech knihovny (H2) tím ale vysvětlit nejde.

**Stavby ze zadání:** všechny jmenované hmoty v modelu jsou. Chybí prvky: krytí koruny (H3), pilíře horního patra knihovny (H4), vstup do věže (H8).

## 10 oprav pro další kolo (v tomto pořadí)

1. Kontroly proti nezávislému zdroji: obrysy **každé** stavby a kóty číst z prvků excalidraw (podle ID), měřit na hotové síti. Hlídat seznam povinných objektů. Přidat testy rozbité kopie, které musí skončit rc ≠ 0.
2. Přidat kontroly visících těles, průniků (hradba × věž, cimbuří × okna, střecha × fasáda) a mezer mezi korunou zdi a střechou.
3. Otvory vyplnit tmavou zapuštěnou deskou, aby byly vidět v překryvech i rendrech (B6, H9). Lomené tvary podle výkresu.
4. Doplnit zadní zeď a čela východního patra (B2).
5. Opravit pulty brány, sýpky a čítárny podle M (B3).
6. Uzavřít dílnu nad dvorní stěnou (B4) a opravit severní konec východní střechy (H1).
7. Oříznout hradbu věží s dostatečnou rezervou (B5) a odstranit cimbuří z knihovny (H2).
8. Opravit střechu T1 a pult přístavku (H5, H6).
9. Doplnit krytí koruny, pilíře patra, šikmé hlavy opěráků, vstup do věže, podepřít rumpál a prevét (H3, H4, H7, H8).
10. Sloučit pásy zdí do jedné sítě a přemístit kamery `nadvori` a `most` (H10, H11).
