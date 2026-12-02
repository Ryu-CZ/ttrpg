# Revize 006 brief c (c1 + c2), kolo 1

Reviewer: Claude Code (Sonnet 5.5). Nic neopravováno. Měřeno z `maps/svicov-plan-v4-etapa4.excalidraw` (j. = 0,12 m) a z vlastních renderů výřezů. Pozn.: před měřením jsem omylem přečetl začátek `build/result-c1.md` (tabulka ploch) a jednu řádku `result-c2.md`; čísla jsem proto kontroloval proti plánu, ne proti nim.

**Nálezy: 2 blocking, 3 hurts, 3 minor.**

## Nálezy (nejtěžší první)

1. `[blocking]` Nad vjezdem chybí dvorní stěna patra (hrázdění a převis 0,45 m) — c1, výřez 2. patra, západní čelo knih (vjezd), y ≈ −232 až −290 j. (asi 7 m) — hrázdění (`e4-p2-hrazda-*`) končí na y = −231,9 j. u začátku vjezdu. V pásu x 100–128 j. je jen přerušovaný čtverec pilíře (`zem-pilire`), žádná plná stěna ani vzpěry. Místnost „knihy (vjezd)“ 50 m² je tak otevřená do nádvoří. K3a žádá obrys patra i nad vjezdem a navrh § 3–4 dává převis vjezdu na pilíři.
2. `[blocking]` Byt strážce není v plánu přístupný — c2, výřez „Patra předhradí“, jihozápad — v patře není žádný znak dveří (id `e4c-b-dv*` neexistuje, dveře jsou jen v přízemí). Severní stěna strážce je plná a otvor schodů leží severovýchodně od jejího konce, ne u vchodu do místnosti. K4 žádá „dveře na osu schodů“. Prosím ověřit; pokud je otvor záměrný, musí ho plán ukázat.
3. `[hurts]` Výřezy c2 ořezávají budovu plochým řezem — c2, oba půdorysy, dole — jižní stěna stájí a skladu je useknutá na hraně výřezu a východní zeď končí rovně. V hlavním plánu v4 tato zeď pokračuje šikmo dál na jih. Sklad (56 m²) a stáje proto vypadají na jihu otevřené. Zeď má dojít do rohu, nebo se řez musí označit.
4. `[hurts]` Plochy se rozcházejí s tabulkou v navrh § 3 — c1/c2, popisky — ložnice 54,7 m² (potřeba ≥ 60 m² pro 12 lůžek × 5 m², tabulka 63), vjezd 50 (tabulka 56), strážce 10 (tabulka asi 20), sklad nad stájemi 56 (tabulka 45). Kánon dovoluje „obvykle 7, nejvýš 12“, takže 10–11 lůžek se vejde. Rozdíly má vysvětlit `result`, jinak jsou jen nepopsanou odchylkou od návrhu.
5. `[hurts]` Popisky překrývají obsah — c1 — „chodba 17 m²“ leží přes symbol schodů; „knihy v trojúhelníku“ zasahuje do šrafy zdi G2/SV; popisek „převis 0,45 m“ (x = 30 j. → 6880 px) leží mimo rámec výřezu (rámec začíná na 6960 px). „věžička S1“ a „ochoz na koruně hradby“ stojí 5–20 m od svých prvků.
6. `[minor]` Věž T1 má jen severní dveře (`dv-t1-sever`) — c1 — navrh § 4 žádá dveře ze severu i z jihu. Ochoz končí v rámu bez označení (slepě u dílny; k SZ křídlu pokračuje).
7. `[minor]` Komín kuchyně v patře je 0,72 × 0,54 m — c1, jizba, jižní stěna — pro dva průduchy (krb + athanor) je to těsné. Zdůvodnit, nebo zvětšit.
8. `[minor]` Tečkovaná „cesta“ vede přes místnost „strážce −3,6; 10 m²“ a přes její popisek — c2, patro. Cesta jde pod patrem a dosahuje dole vjezdu; označit „cesta pod patrem“.

## Ověřeno bez nálezu

- **v1–v3:** `regrese-a.sh` OK (excalidraw i světlé a tmavé PNG, včetně dodatku Rychta); v1/v2/v3 sha256 shodné s `otisky-a.txt`.
- **v4:** dva běhy dávají stejné sha256 `28b508ac…09a4` = soubor v `maps/`. Duplicitní id: 0. Texty ve výřezech se nepřekrývají mezi sebou (bbox). Výřezy c1 (x 6960–8040 px) a c2 (x 1850–3500, y 6800–7900 px) neobsahují cizí prvky a navzájem se neprotínají.
- **K3a:** převis čela proti líci přízemí 3,6–3,8 j. = 0,43–0,46 m; hrázdění 1,6 j. = 0,19 m; lom kuchyně/sklad zachován; zadní zeď 0,5 m na přizdívce. Zeď K3 má jedny dveře 0,9 m u hradby. Dveře ze S1 jsou po obou stranách K3. Věžička S1 má obrys 2,50 × 2,50 m (R 1,25 m).
- **K3c:** plocha trojúhelníku znovu spočtená z čar: 28,1 m² (sedí). Schody do T1: 14 nášlapů × 0,20 m, výška 3,2 m, šířka 0,9 m (rameno 7,5 j.). Ostatní plochy jsem z čar nepřepočítal spolehlivě (čáry mají mezery u dveří), berou se podle popisků.
- **K4 světlost pod převisem:** z vrstevnic (interpolace ±0,3 m) vychází čítárna 2,33–3,08 m, sklad J 2,40–2,75 m, sklad S 2,7–3,5 m; všude ≥ 2,2 m. Čítárna u vchodu je v líci zdi bez převisu. Nad čítárnou nejsou dveře do skladu ani ke strážci. Hrázděná je jen západní stěna.
- **Nic za vnějším lícem:** ve výřezech c1 a c2 nic nepřesahuje východní ani severní líc; patra stojí na zděných zdech.
- **Logika:** komín kuchyně je ≈ 13 m od knih za požární zdí K3; čítárna má krb na požární zdi a knihy v severní polovině; strážce nesousedí s čítárnou. Popisky jsou česky, „knihy“, bez tajemství DM. „(předpoklad)“ zůstává jen v hlavním plánu v4 (odstraní se v K9 podle rozhodnutí).

## Nezkoumáno

Statika převisu nad skladem (v návrhu neověřená) a řezy C–C a D–D (brief d).
