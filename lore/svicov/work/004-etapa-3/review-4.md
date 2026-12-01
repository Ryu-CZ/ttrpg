# Etapa 3 — revize 4 (vizuální kontrola R3-2)

Posouzeny výřezy `kontrola/r3-R3-2/` a celé v3 builderu (`/tmp/svicov-r3-2.J7MLoP/`, SHA-256 PNG `15b1f6c1…`, Excalidraw `24e8959f…`, shodné s `r3/R3-2.md`). Nové výřezy jsou v `kontrola/r3-rev4/`. U nálezu 1 jsem navíc změřil souřadnice ve scéně. Regrese generátoru se neověřovala.

## Nálezy

1. **[blocking] Pohled SZ křídla: venkovní schody a podesta jsou nakreslené před pilířem P1, podle půdorysu jsou za ním.** Pohled je z nádvoří přes řadu pilířů. V půdorysu leží schody celé uvnitř křídla: bližší hrana asi 1,0 m za zadním lícem P1, s pilířem se v pohledu překrývají asi 0,36 m; podesta jde za pilířem po celé jeho šířce (`pohled-p1.png`, `plan-vezicka-detail.png`; přepočet ze scény v3, šířka ramene 1,2 m). R3-1i kreslil zakrytou část čárkovaně, R3-2 ji nahradil bílými plnými stupni a plnou čarou podesty přes P1. Pohled tak odporuje půdorysu i podtitulu „kolmo na řadu pilířů“. Chyba je v zadání doplňku („stupně stojí před pilířem P1“), builder ho splnil. Správně: šrafa P1 vpředu, skryté části stupňů a podesty čárkovaně nebo vynechané; pokud mají stát před pilířem, musí se změnit půdorys.
2. **[hurts] Půdorys: dvorní dveře a dveře do mezipatra se dál pletou.** Odkaz „dveře z věžičky do mezipatra +3,8“ končí v plně kresleném otvoru, před kterým je dvorní podesta. Odkaz „dveře do dvora +1,5“ končí na rohu podesty, téměř v prodloužení její hrany, ne na dveřích. Obě křídla dveří, vnitřní stupně a obrysy se tu kryjí (`plan-vezicka-detail.png`).
3. **[minor] Legenda: „u věžičky: vnitřní schody… +3,8“ a „nižší pult nad sálem“ mají prakticky stejný vzorek** (`r3-R3-2/plan-legenda.png`).
4. **[minor] Nový dlouhý odkaz „uvnitř 10 stupňů“ vede přes hradbu, oranžovou trasu a zeď věžičky** a v hustých čárách se ztrácí; podestu +3,8, kterou jmenuje, neukazuje. S jiným odkazem se nekříží (`r3-R3-2/plan-vezicka.png`).
5. **[minor] Řez schodištěm: po smazání značky nemá kóta „podchozí výška 2,09 m“ nahoře žádný prvek**, není vidět, co výšku omezuje (`r3-R3-2/rez-vezickou.png` proti `r3-R3-1i/`).
6. **[minor] Posunutý popisek knihovny téměř naráží na šipku řezu A** u slova „přízemí“; nepřekrývá se (`r3-R3-2/plan-knihovna.png`).

## Nálezy 2–7 revize 3

| č. | stav | obrázek / poznámka |
|---|---|---|
| 2 odkaz „zamykací dveře“ | **ano** | `r3-R3-2/plan-vezicka.png`: odkaz končí na dveřích +7 |
| 3 popis dveří a schodů | **částečně** | tamtéž: texty rozdělené a úplné; odkazy a překryv kresby viz 2 a 4 |
| 4 šipka na schodech | **ano** | tamtéž: otevřená šipka a „nahoru“, 7 výšek zachováno |
| 5 legenda a dveře +3,8 | **částečně** | `r3-R3-2/plan-legenda.png` viz 3; popisek a kóta +3,8 v `r3-R3-2/pohled-sz-kridla.png` jsou |
| 6 cesta přes popisky | **ano** | `r3-R3-2/plan-brana.png`, `plan-knihovna.png`; viz 6 |
| 7 pracovní výrazy | **ano** | `r3-rev4/pohled-knihovny.png`, `podelny-naert.png`, `rez-prijimny-hlavicka.png`, `pohled-prijimny.png`, `poznamky.png`; uvedené výrazy tam nejsou |

## Nové překryvy a chybějící prvky

Překryv textu s textem ani zkřížené odkazy jsem ve výřezech a kontrolovaných pohledech nenašel. Proti `r3-R3-1i/` chybí v pohledu SZ křídla čárkované skryté hrany schodů (nález 1).

## Doplněk

- Šrafa P1 za stupni: neprosvítá, ale požadavek je chybný (nález 1).
- Osamělá čárkovaná značka v řezu věžičkou: odstraněna (následek viz 5).
