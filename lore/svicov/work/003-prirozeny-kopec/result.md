# 003 — přírodní kopec: výsledek stavby (1. 12. 2026)

Nové v1 a v2 jsou vygenerované s `hill=1` a připravené k review. Nezávislé review neproběhlo. Commit ani push není.

Terén je návrh kresby, ne kánon. Výšky jsou ve vrstevnicových krocích; metry svisle a sklony v % platí jen při pracovním převodu 1 krok = 1 m. Vodorovně 1 j. = 0,12 m.

## Výstupy

| Soubor (v `maps/`) | SHA-256 |
|---|---|
| `svicov-plan-v1-jadro.excalidraw`, kopie `svicov-tom-plan-teren.excalidraw` | `181db253ad42e25009bd3ce7d66ef15bdd14057557c92776055b942c9859b662` |
| `svicov-plan-v1-jadro-nahled.png` | `160e907bcf9972b078c5660f76dd6b6c75365eb53c2e5923cb47df84084f3fcb` |
| `svicov-plan-v2-etapa1-2.excalidraw`, kopie `navrhy/svicov-zastavba-etapa1-2.excalidraw` | `a8a3e949eeaf45ac8fa05fd7fc7f24c94479aaac0d6a47030dfd5f41a70b884a` |
| `svicov-plan-v2-etapa1-2-nahled.png`, kopie `navrhy/…-nahled.png` | `9ad017ca3f3e21eb606b64f853cebddc5500e9886ec8b2a75d6a9888735a92ca` |

Změny v `maps/nastroje/`: nový `kopec.py`; `terrain.py` (volba `hill=1`, výpis, `svicov_hill`); `etapa0.py` (čtení `svicov_hill`, kontrola `ROAD`); `etapy_zastavby.py` a `etapy_vez.py` (zemní čáry výřezů); `README.md`. `jih.py` a `draw.py` beze změny.

## Příkazy

```bash
cd maps/nastroje
python3 terrain.py ../svicov-tom-plan.excalidraw /tmp/svicov-teren.excalidraw t=0.6 gdrop=1.0 west=3 river=1 lmin=-7 kfar=0.2 kbank=0.4 south=1 hill=1
ETAPY=etapa0.py ~/.venvs/svicov/bin/python draw.py /tmp/svicov-teren.excalidraw ../svicov-plan-v1-jadro.excalidraw
ETAPY=etapy_vez.py ~/.venvs/svicov/bin/python draw.py /tmp/svicov-teren.excalidraw ../svicov-plan-v2-etapa1-2.excalidraw
```

Náhledy a kopie: `maps/nastroje/README.md`. Kontroly (z `work/003-prirozeny-kopec/`, Python z venv):

| Skript v `overeni/` | Výstup |
|---|---|
| `overeni.sh` (asi 5 min) | `mereni/regrese.txt` |
| `mereni.py` (kritéria 3–9, 12–14) | `mereni/mereni.txt`, `vyrezy.csv`, `niva-polygon.csv` |
| `hladina.py` (10) | `mereni/hladina.txt` |
| `shoda.py` (1, 8, 16) | `mereni/shoda.txt` |
| `rezy.py` (15) | `rezy/R01–R15` (PNG, SVG, CSV), `kontrola/` plány a ΔH |
| `excalidraw.mjs`, pak `popisky.py` (17) | `kontrola/v?-*.png`, `v?-excalidraw.json`, `mereni/popisky.txt` |

## Stav kritérií

| # | Stav | Shrnutí |
|---|---|---|
| 1 | splněno | baseline uložena; chráněné soubory a refs beze změny |
| 2 | splněno s poznámkou | přírodní vrstva nezávisí na zdech; blízko koryta a na provozních plochách zůstává H0 |
| 3 | kout splněn; SV roh k posouzení | západní pravý úhel zmizel; u G1 je ostřejší zlom |
| 4 | splněno | podél zdi se kříží hladiny 10 a 11 |
| 5 | splněno | S, studna i vnitřní elipsa dvora drží |
| 6 | splněno, strmý úsek u G1 | cesta nikde neklesá |
| 7 | splněno s odchylkou | stavby beze změny; v předhradí zůstala vyplněná sníženina |
| 8 | splněno s odchylkou | řeka a most beze změny; pás H = H0 je 6 j. místo 8 j. |
| 9 | splněno | skalní bok strmý, bez plošiny |
| 10 | splněno | žádný vzorek pod hladinou mimo koryto |
| 11 | **vynecháno rozhodnutím uživatele** | jen vizuální kontrola |
| 12 | splněno částečně | terasa klesá; místy pod cílovým sklonem; jiné konstanty než v zadání |
| 13 | splněno | niva 315 m² v kontrolním okně |
| 14 | splněno | výřezy z téhož pole, odchylka ≤ 0,0032 m |
| 15 | splněno | plány, ΔH, řezy R01–R15 s CSV; mapa odtoku vynechána s bodem 11 |
| 16 | splněno | všechny hashe souhlasí |
| 17 | splněno s poznámkou | ověřeno v Excalidraw; popisek „prevét“ kříží víc čar |
| 18 | tento dokument | review zbývá |

## Naměřené hodnoty

**1.** `baseline/`: kopie map, manifest 412 souborů, git refs, hashe 001. Změněno 13 souborů: 12 v povoleném rozsahu a `work/DECISIONS.md` (zápis mastera). HEAD `59a84bf` a refs shodné. Samostatné výškové vzorky baseline uložené nejsou; H0 počítá nezměněný `jih.py` a je v každém CSV řezů.

**2.** Přírodní vrstva: `crown`, `hill_land`, `valley_floor`, `natural` v `kopec.py`; bez `CORE`, zdí a kruhu věže, bez šumu. Parametry: `WIDTH=200` (povoleno 175–200), `K_SOUTH=0,000032`, podpora (55; −105) 250×340, `RHO_IN=0,70`, `FLANK_N/E/S/W=60/30/14/0,15`. H0 (včetně šumu tlumeného podle `CORE`) vstupuje do pole do 20 j. od osy řeky a na provozních plochách. Plány bez zdí: `kontrola/*-bez-zdi.png`.

**3.** Největší lom vrstevnice (změna směru na ±8 j., dál než 20 j. od osy):

| Okno | 001 | nyní | podíl > 45° |
|---|---|---|---|
| kout věž–zeď | 87,3° u (−33; −18) | 52,6° u (−139; 7), skála u řeky | 2,75 → 0,20 % |
| západní zeď | 44,7° | 40,6° | 0 → 0 % |
| sever a SZ | 88,7° u (244; −240) | 111,6° u (235; −247) | 0,59 → 0,80 % |

SV zlom leží vně rohu hradby, kde přírodní bok navazuje na zachované předhradí. Existoval i v 001, nyní je ostřejší. Řezy R02.

**4.** Čára 1,5 j. vně líce, úsek (−98; −142) → (−81; −48), stanice 0–11,6 m: 9,18 až 11,24; kříží 10 (0,48 m) a 11 (1,44 m). Celá čára k věži (21,1 m): 9,18–12,02, hladiny 10, 11, 12. Dvojice bodů přes zeď: `mereni.txt`.

**5.** S = 12,6 (odchylka 0) a je to nejvyšší bod listu. Studna H = H0 = Z_REF = 11,904412280476. Elipsa 42×56 j.: mimo cestu |H−H0| = 0; doběh cesty ≤ 0,024; pás cesty ≤ 0,019. Uvnitř `CORE` 1043 m², z toho budovy a zdi 361 m² (obrysy přibližné), volný dvůr 681 m², z něj cesta 76 m².

| Sklon [%] min / medián / p95 / max | 001 | nyní |
|---|---|---|
| volný dvůr mimo cestu | 2,4 / 5,3 / 5,3 / 333 | 0,0 / 5,7 / 21,5 / 281 |
| pás cesty | 0,8 / 5,3 / 5,3 / 68 | 0,0 / 5,0 / 5,8 / 70 |

Plocha volného dvora se sklonem ≤ 10 % klesla z 99 % na 84 %. Mimo chráněnou elipsu dvůr klesá s temenem.

**6.** Aᵥ → most → G → G1 → G2 → konec: 111,75 m, krok ≤ 0,012 m. Pokles proti dosaženému maximu 0 (001: 0,131 u (196,3; 69,2)). XY shodné. Vnější cesta: |H−H0| ≤ 1,8e−15 na přesné ose (1,2e−6 na zaokrouhlené lomené čáře exportu). Vnitřní: H−H0 −0,145 až +0,140, konce shodné. Průměrný sklon vnější 16,5 %, vnitřní 11,7 %. Nejstrmější 1 m: vnější 20 %, vnitřní 113 % u G1 (001: 142 % a protispád −2 %). Největší rozdíl sousedních vzorků 0,026 (001: 0,131). Řez R05.

**7.** Obrysy, otvory, podlahy, schody a ochoz beze změny (274 prvků zdiva v2, 227 v1).

- Prahy, |H−H0| ve středu: dveře a pata schodů ≤ 0,026; G 0; G2 0,02; G1 0,14 (profil cesty).
- V okruhu 0,48 m: dvířka do zahrady 0,28 (tam má H0 spád 1,05 kroku), G1 0,19, G 0,13 (odstraněný skok), ostatní ≤ 0,07.
- Přibyl práh věžička–knihovna (−28,4; −223,6) v `PADS`.
- Zahrada ≤ 0,036; převýšení skalní hrany se liší nejvýše o 0,07.
- **Odchylka:** předhradí mimo cestu až +0,49 u (177,5; −195,5). Je to výplň sníženiny; |ΔH| > 0,15 na 5 m² z 345 m², > 0,3 na 1,6 m².
- Okraj pásu cesty v předhradí až 0,31: příčný sklon se srovnává k výšce cesty (±1 m plně, doběh do ±2,5 m).
- Věžový plášť H−Z_REF: vně −0,96 až +0,53, uvnitř −0,52 až +0,28. Kreslené podlahy zůstávají ±0.

**8.** `svicov_south` a osa řeky shodné s 001, `jih.py` beze změny. Pás d ≤ 6 j.: H−H0 = 0 (41 970 bodů). Dno nestoupá (≤ 5e−15) a není nad hladinou. Rozdíl při ±1e−5 j. na d = 0, 6, 8: ≤ 1,4e−5. Most 14×3 m, opěry 0, pod mostovkou H−H0 0 do d = 15 j., na celé ploše −0,0021 až +0,0017.
**Odchylka:** 001 měnil koryto do 8 j. V pásu 6–8 j. se nyní terén jen zvedá (až 0,104), protože H0 tam na severu leží až 0,104 pod hladinou a bod 10 to mimo koryto nedovoluje. Pás není rozšířený.

**9.** Řez y = −140 (R01), okraj koryta x = −135, líc x = −98,1: spád 14,01 na 4,38 m (001: 12,77). Sklon min / medián / max 259 / 310 / 360 % (001: 275 / 279 / 340). Žádný úsek < 10 % ani protispád na boku. Rameno líc → x = 43: medián 6,1 %, místní protispád 0,8 %.

**10.** Základní mřížka 154 008, posunutá 153 189, zahuštění 41 701 a podél osy 50 678 vzorků: **0 pod hladinou**. Nejmenší rezerva 3,2e−7 na hraně koryta (d = 8,000) u (−111,9; −230,9). Sever (y < −380), východ i SV: 0; SV rezerva ≥ 3,11. Bod (−20; −460) leží v korytě (d = 1,09, H = H0). Stav 001 na základní mřížce: 9365 vzorků pod hladinou, až −12,49.

**11. Vynecháno rozhodnutím uživatele** (`work/DECISIONS.md`). Vizuálně na náhledech a v Excalidraw žádné jezírko. Vrstevnice mají dvě malé uzavřené smyčky na hladině 4: vyvýšenina u (221; 89) a smyčka u (175; 67), kde zaplavení na mřížce 0,25 j. dává hloubku 0,002 kroku. Oprava priority-flood zůstala: 719 z 159 211 uzlů, nejvíc 0,50 u (176; −190), plus jemná okna. V pásu cesty se neuplatní. Nezávisle ověřená není.

**12.** H(Aᵥ) = 3e−12. Horní plocha 1743 m² (d ≥ 60 j.): sklon min / medián / p95 / max 0,13 / 1,56 / 2,08 / 2,77 %, sm. odchylka 0,52; **8,9 % plochy pod 0,5 %**. H − L 6,97–7,87.

| Podélný spád po proudu [%] | min / medián / max |
|---|---|
| západ, 70 j. od osy | **0,37** / 0,75 / 0,83 (1 z 5 úseků pod 0,4) |
| západ, 100 j. | 0,43 (1 úsek) |
| jih, 70 / 100 / 140 j. | min 0,58 / 0,51 / 0,48; max 1,16 / 1,20 / 1,18 |

Žádný 20j. úsek nestoupá; na západě v kroku 2 j. je vzestup 0,0014 kroku. Banka 994 m², medián 138 %; přechod u mostu 160 m², max 3,7 %. List ukazuje na západě jen krátký kus terasy (R06 má 8 m).
**Odchylka od předpisu:** `M_NORTH/WEST/SOUTH/EAST` = 0,0012 / 0,00048 / 0,001 / 0,0013; příčný spád 0,0018 slábne za d = 145–205 j. na 0,0003; zvlnění ±0,042. Cílem bylo, aby voda tekla k řece a ne k okraji listu. Po zrušení bodu 11 to nedokládám.

**13.** Plocha 0,6 ≤ H−L ≤ 1,5 (d ≥ 14 j.) v okně x 260–420, y 180–340: jedna část, 315 m², 6 vrcholů, `niva-polygon.csv`. Na krajích ji omezuje i okno. V okně na hradní straně 85,5 % v pásmu, 14,5 % výš, minimum 0,64. H −6,74 až −5,86, medián sklonu 4,1 % (001: 0,8 %). Tři profily od řeky stále stoupají. O povodňové bezpečnosti to nic neříká.

**14.** Knihovní pohled: 98 bodů, rozdíl export × (H − Z_REF) ≤ 0,0032 m. Řez věží: 36 bodů, ≤ 0,0006 m. `vyrezy.csv`, R14, R15.
Změněné prvky v2: `p-teren` (profil), `p-teren-s*` (posun; `s24` vypuštěna, na strmém místě), `pohled-hradba` (spodek sleduje zem, nejníž −2,71 m místo vodorovných −2,5), `rez-hradba` (ořez nad zeminou), `t-teren` (jen západně od zdiva), nové `t-teren-v` a `t-podlaha`, `t-teren-s*` (posun; `s10–13` a `s25–29` vypuštěny uvnitř zdiva). Pod spodkem zdiva v řezu zbývá rezerva 0,10 m. Podlahy, kóty a texty beze změny. Knihovní profil má u u ≈ 126 j. ostrý zářez (roh hradby (−98; −142)).

**15.** `kontrola/`: celý list, kout a sever před/po, se zdmi i bez; `delta-H.png` s polohami řezů (ΔH −7,40 až +21,04). `rezy/`: R01 západ, R02 kout, R03 sever–jih, R04 studna–řeka, R05 cesta, R06–R09 terasa, R10–R12 sever, SV, východ, R13 niva, R14–R15 výřezy.

**16.** `regrese.txt`, vše OK: bez ETAPY `62e0f5e0…`, předjižní v1/v2 `5fa2cb8d…` / `cbf448f3…`, 001 v1/v2 `b7ddb754…` / `1da82ced…`; `hill=1` dvakrát shodně a shodně s odevzdanými; kopie shodné; `hill=1` bez `south=1` nebo `river=1` končí chybou. Formát obou plánů v pořádku (unikátní id a indexy, bez rastru).

**17.** excalidraw.com v headless Chrome for Testing 151; prošly jen GET na excalidraw.com, ostatní požadavky zablokované. v1 442 a v2 917 prvků, žádný nezmizel ani se nezměnil. Světlý styl (002 dokončený není). Značka vrcholu na stejném místě. Popisek „prevét“ kříží 9 vrstevnic (001: 6); „dřevěné schody“ 0 (001: 1). Popisky neposouvám, jsou chráněné.

## Nálezy mastera

| Nález | Vypořádání |
|---|---|
| 1. terén pod řekou | bod 10: 0 vzorků; bod 11 vynechán |
| 2. vodorovná terasa | bod 12: klesá po proudu, s uvedenými odchylkami |
| 3. rovina u stájí | bod 13: skloněná niva 0,6–1,5 nad hladinou |
| 4. pravý úhel a kopírování hradeb | body 2–4: západ vyřešen, SV roh k posouzení |
| starý protispád cesty | bod 6: odstraněn |

## Další odchylky v provedení

- Boky se za rho 0,70 ohýbají dolů od N (různě na S, V, J) místo doběhu k základu do 1,00. Důvod z ladění: doběh dělal čitelný strmý prstenec. V konečném stavu to neměřím.
- Přechod ke skále je podle vzdálenosti od osy (8–20 j.), ne podle výšky 3–7 kroků. Výškový přechod nechával uzel vrstevnic u (−92; 0).
- Rozdíl H0 na okraji předhradí doznívá do 48 j. Vnější cesta na hradní straně drží jen vozovku a most, okolí přechází do přírodního boku.

## Známé meze

- Ostré zlomy vrstevnic: SV mezi bokem a údolní obálkou, u rohu hradby u G1, východně od hradní opěry mostu. Menší hranatosti u jižní cesty.
- Strmý úsek cesty u G1 je v H0; v mezi ±0,15 ho odstranit nejde.

## Otázky pro designera

1. G1: ponechat strmý úsek, nebo povolit větší úpravu cesty než 0,15?
2. Předhradí: ponechat vyplněnou sníženinu (+0,49), nebo vrátit H0 a přijmout malou kapsu?
3. Terasa: stačí tento stav, nebo vrátit konstanty ze zadání, když bod 11 odpadl?
4. SV roh u G1: vyhladit, nebo je zlom u opevnění přijatelný?
5. „prevét“: smí se popisek posunout z vrstevnic?

## Oprava 1 (1. 12. 2026): zastaveno na konfliktu

Opravu jsem neprovedl. Nález 1 koliduje s kritériem 10 a `fix-1.md` pro takový případ ukládá skončit. Mapy, skripty a hodnoty výše se nezměnily (v1 `181db253…`, v2 `a8a3e949…`).

### Konflikt: pás H = H0 do 8 j. × suchý terén od 8 j.

Požadavky:

- Nález 1: pro d < 8 j. přesně H0, žádná změna terénu.
- Kritérium 10: pro d > 8 j. nic pod místní hladinou L (tolerance 1e−6). Pás se pro to nesmí rozšířit.
- Spojitý terén na hraně pásu.

H0 leží místy na hranici d = 8 pod hladinou. Spojitá výška má těsně za hranicí stejnou hodnotu jako na ní. Má-li být uvnitř H0, bude tedy i kousek za hranicí pod L. Všechny tři požadavky naráz splnit nejde.

| Měření H0 na d = 8 (krok 0,25 j.) | Hodnota |
|---|---|
| vzorků na hranici | 12 725 |
| H0 < L | 660, z toho na listu 426 (protější strana 359, hradní 67) |
| nejnižší H0 − L | −0,1043 kroku u (−135,6; −180,9) |
| rozsah na listu | x −153 až −11, y −460 až −132 |

Review 1 uvádí, že zvýšení uvnitř pásu není pro bod 10 nutné, protože kontrola pás vynechává. Pro vzorky uvnitř pásu to platí, pro spojitost na jeho hraně ne.

Možnosti (rozhoduje master):

| | Co se stane | Co se poruší |
|---|---|---|
| A | H = H0 do 8 j., za hranicí plynulý náběh nad hladinu | kritérium 10: úzký pruh za 8 j. až 0,105 kroku pod hladinou; šířku určí náběh |
| B | současný stav: H = H0 do 6 j., v 6–8 j. jen zvednutí (≤ 0,104) | nález 1 |
| C | H = H0 do 8 j., na hranici skok na hladinu | spojitost: schod až 0,104 kroku |

### Další zjištění před zastavením

- **Sklon cesty (brief bod 6), nejasnost.** 20,63 % je maximum příchodu Aₙ–G z úkolu 001 a ten je beze změny. Platí-li mez i pro vnitřní cestu, jde o druhý konflikt: u G1 stoupá H0 o 1,16 kroku na 0,6 m, takže při povolené úpravě ±0,15 zůstane i na 1 m nejméně 86 % (nyní 113 %). Prosím potvrdit, že mez platí jen pro příchod k bráně.
- **Nález 3 vypadá proveditelně.** V H0 je u (177,75; −195,75) prohlubeň hluboká 0,167 kroku, 1,2 m², celá pod zdivem. Výplň omezená na 0,15 by nechala nejvýš asi 0,02 kroku pod zdivem. Ověřeno jen místním zaplavením H0 (okno x 130–235, y −225 až −120), ne na opraveném modelu.
- Nálezy 2, 4, 5, 6, 7 a skalní sráz pod věží jsem neřešil a na konflikty neprověřil.

### Uložené před opravou

`kontrola/pred-opravou-1/`: kopie `nastroje/`, obou map, náhledů a kopií, `manifest.sha256`. Důkazy: `konflikt-hladina.py` (`.txt`, `.csv`) a `sonda-predhradi.py` (`.txt`).

## Oprava 1a (1. 12. 2026): varianta A, dokončení

Kód v `maps/nastroje/` jsem neměnil. Přegeneroval jsem v1, v2, náhledy a kopie. Všechny jsou bajtově shodné se stavem před spuštěním.

| Soubor (v `maps/`) | SHA-256 |
|---|---|
| v1 `.excalidraw` a kopie `svicov-tom-plan-teren` | `08fc3d9a5fd252068194645bd67e48679a2f9434d4589714cfc426eef10485ec` |
| v1 náhled | `8429a6aa95ba101c5c4b1f887774587c81f110ad144ae3c8deac71f29f22482f` |
| v2 `.excalidraw` a kopie v `navrhy/` | `62aa208afdedbdd17574ef08c38f8d7e18ca42792d669177900d2a4cfab6bc85` |
| v2 náhled a kopie v `navrhy/` | `8a9203deddab435b9162635fdeb93a77a23ce52c15c3793799e13a59e018ebc3` |

Ověření jedním během `overeni/pas.py` (`mereni/pas-1a-overeni.txt`, `mereni/pas-pod.csv`):

| Měření | Hodnota |
|---|---|
| d ≤ 8: max abs(H − H0), 391 421 vzorků | 0,00 kroku (tolerance 0,001): splněno |
| za d = 8: nejnižší rezerva H − L | −0,10431 kroku u (−135,186; −182,563): splněno (≤ 0,105) |
| za d = 8: vzorků pod hladinou | 18 797 z 1 097 966 |
| největší šířka pásu od d = 8 | 2,950 j. (0,354 m) u (−112,143; −251,222), mez 4 j. |
| pod hladinou, kde H0 na d = 8 pod ní neleží, nebo hlouběji než tam | 0 |
| skok na d = 8 / d = 12 (± 1e−5 j.) | 1,13e−05 / 1,28e−05 kroku |

- **Nález 1:** opraven (varianta A).
- **Nález 7:** opraven; `kontrola/vzorky-h0.py` a `vzorky-h0.csv` (z commitu `59a84bf`). Skript jsem znovu nespouštěl.
- **Odchylka 0,00003 kroku u (−112; −230):** přijatelná podle mastera. V tomto běhu se neukázala. Starý `mereni/pas.txt` (3,09e−05) je z 01:02:00, `kopec.py` se měnil ještě 01:02:33.
- Snímky nejnižší rezervy `kontrola/v1-pas-nejnize.png` a `v2-pas-nejnize.png` jsou z předchozího běhu; mapy se od té doby nezměnily.

Neúplné a neaktuální:

- Běh `pas.py` ukončil můj limit 580 s (kód 124) v poslední části, v porovnání se stavem před opravou. Hodnoty výše byly hotové před tím. `mereni/pas.txt` se proto nepřepsal.
- `overeni.sh`, `hladina.py` a ostatní kontroly jsem nespouštěl.
- Horní oddíly tohoto dokumentu (hashe, kritéria 8 a 10) a hashe v `maps/nastroje/README.md` popisují stav před opravou 1a.

## Oprava 1d — hrubý tvar (1. 12. 2026)

Jen krok 1 podle `fix-1d.md` a `most.md` (varianta A). Návrh kresby, ne kánon. Čeká na kontrolu mastera.

- Kód: nová vrstva 8 `maps/nastroje/sraz.py` nad stavem 1a (volá ji `kopec.py`, `terrain.py` předává kresbě novou osu řeky a cestu). V přestavované oblasti se pevné výšky (koryto, cesta, hrana, pata, výběžek) prokládají na mřížce; mimo ni je terén beze změny. Generování: `overeni/regen.sh` (asi 3 min).
- Sráz: hrana (−45; 91) → (94; 104) na dnešní výšce 10,5–10,8; pata o 5–6 kroků níž. V řezu x = 31 klesá z 10,5 (y 126) na 4,5 (y 155): 6 kroků na 3,5 m. Na východě vyznívá u brány, na západě v dosavadním západním srázu.
- Výběžek: oblá lavice 4,5 → 1,5 po (31; 233), pod ní stěna k řece (8,4 kroku na 1,4 m).
- Řeka: nová osa J0 → (−45; 217) → (−5; 239) → (31; 253) → (78; 292) → (102; 312,35); hladina u J0 a u mostu beze změny. Pás mezi novou a starou osou leží ve výšce dna; protější břeh a most beze změny.
- Příchod Aₙ → G: 27,98 m, 0 → 3,863, maximum 15,56 %, průměr 13,81 %, bez protispádu (osa, kroky 0,5 m; po šířce neměřeno). Starou přímou cestu nahradil.
- Kontroly: `overeni.sh` vše OK; v přestavované oblasti žádná prohlubeň hlubší než 0,02 kroku (přepad po mřížce).

| Výstup (`maps/`) | SHA-256 (začátek) |
|---|---|
| v1 / náhled | `8db4833e3e4e78b7` / `473372ea7e055dcb` |
| v2 / náhled | `a4e2539e8e11fea3` / `24108ff9990be7d2` |

Známé, na krok 2: sráz nemá značku skalní stěny (vrstevnice běží těsně u sebe); vrstevnice se sbíhají do uzlu nad řekou jihozápadně od mostu (kolem x 10–40, y 240–270) a východně od něj tvoří oblý hrb; drobné zuby vrstevnic na západě a u řeky; vnitřní cesta neměněna a neměřena; výhledy z `most.md`, zvětšené snímky a řezy neudělány; hashe v `maps/nastroje/README.md` neaktualizovány; prohlížen jen náhled v1, ne Excalidraw.

## Oprava 1d — krok 2 (1. 12. 2026)

Návrh kresby, ne kánon. Kód: `sraz.py` (`FACES`), `terrain.py` (předává `svicov_rock`), `draw.py` (`rock_edge`, vrstevnice oříznuté stěnou). Výšky ani cesty se neměnily.

1. **Sráz pod věží:** značka „skalní hrana“ (jako u zahrady, tahy přes celou výšku stěny) od (−42; 99) k (97; 102), po hraně asi 18 m, kroky 5–10. V x = 31 je 5 kroků na 2,7 m, tedy asi 62°: **není téměř svislá**, značka se opírá o zadání kroku 2.
2. **Uzel JZ od mostu:** zvolena skalní stěna nad řekou (terén už tam svislý je, rozestup by znamenal přestavbu). Od (−31; 206) k (61; 243), asi 13 m, kroky −6 až 1. V x = 31 je 8 kroků na 1,0 m (asi 83°).
3. Uvnitř obou stěn vrstevnice nejsou, končí na jejich obrysu (mezi tahy zůstávají drobné mezery). Ořez pod mostem a zdivem je jako dřív.
4. **Vnitřní cesta G → konec** (`overeni/cesta.py`, krok 0,1 j.): 74,34 m, 3,8634 → 12,5357; průměr 11,67 %, maximum na 1 m 112,9 % u G1 (stejné jako po 1a). Změna proti H0 −0,145 až +0,140 kroku, proti 1a 0 až +0,0017: **mez ±0,15 splněna**. **Protispád 0,0016 kroku** v prvních 0,11 m za G (po 1a nebyl): interpolace na mřížce u konce nové cesty; neopraveno.
5. **Kontroly:** `overeni.sh` vše OK (staré režimy beze změny, determinismus, kopie).

| Výstup (`maps/`) | SHA-256 (začátek) |
|---|---|
| v1 / náhled | `5156bb7dda64c58c` / `956581bd644d7c70` |
| v2 / náhled | `44a2dfc2141d21fd` / `34ad44c67d5d6755` |

Snímky (`kontrola/oprava-1d/`, kreslené `render.py`, ne Excalidraw): `v1-sraz.png`, `v1-kout-vez-zed.png`, `v1-most-uzel.png`, `v1-brana-cesta.png`, `v1-vnitrni-cesta.png`.

Neuděláno: kontrola v Excalidraw, `mereni.py`, řezy, hashe v `maps/nastroje/README.md`. Pozor: `model.py` při čtení z mezipaměti vrací terén bez vrstvy `sraz.py` a klíč mezipaměti ji nezahrnuje.

## Oprava 1c — předbraní a SV roh (1. 12. 2026)

Návrh kresby, ne kánon. Čeká na kontrolu mastera.

1. **Předbraní (nález 3).** `sonda-predhradi.py` měří prohlubeň v H0 na uloženém stavu před opravou (0,167 kroku, celá pod zdivem), ne dnešní H − H0. Doplněn proto `overeni/predhradi.py` (volná plocha bez zdiva v2, mřížka 0,5 j.). Před opravou: za ±2,5 m od cesty 0,67 m² nad 0,15, max +0,303, vše z odvodňovací výplně. Úprava: `kopec.py`, `_cap_fill` omezuje výplň v předbraní mimo cestu na H − H0 ≤ 0,145 (doběh 6 j. vně polygonu a u cesty).

| H − H0 na volné ploše | před | po |
|---|---|---|
| za ±2,5 m: max / plocha nad 0,15 | +0,303 / 0,67 m² z 274 | +0,145 / 0 |
| za ±1 m: max / plocha nad 0,15 | +0,305 / 13,83 m² z 376 | +0,305 / 13,16 m² |
| bod revize (177,5; −195,5), pod zdivem | +0,490 | +0,145 |

- **Zůstává:** v pásu 1–2,5 m od cesty až +0,31. Je to příčné srovnání k cestě (vrstvy 1–6, odvodnění 0), neměněno. Bod 1 je tedy splněn, jen pokud se pás do 2,5 m počítá k cestě.
- **Prohlubně** (`mereni/predhradi-prohlubne.txt`, okno x 130..195, y −215..70): na volné ploše max 0,103 kroku (0,10 m² nad 0,05); pod zdivem 0,296 u (177,5; −195). V náhledu v1 a výřezu předbraní v2 jezírko není vidět.

2. Terasa: vypuštěna, beze změny.
3. **SV roh (nález 5):** neměněno. V dodaných mapách (`v1/v2-sv-roh-po.png`) vrstevnice roh obcházejí oblým lomem; zjevný ostrý zlom nevidím (prohlédnuto `render.py`, ne Excalidraw). Surové pole bez ořezu (`kontrola/sever-po-se-zdmi.png`, starší stav) tam těsný ohyb má.

- **Rozsah změny:** v mapách se liší jen 10 prvků vrstevnic u (157..176; 57..67), v1 i v2. Cesta, řeka, most, značky srázu a zdivo mají stejnou geometrii. Kopie shodné.
- **Neuděláno:** `overeni.sh`, `mereni.py`, kontrola v Excalidraw, hashe v `maps/nastroje/README.md`.

| Výstup (`maps/`) | SHA-256 (začátek) |
|---|---|
| v1 / náhled | `b86e5181fcac437e` / `d010c37492bd2157` |
| v2 / náhled | `3cb28d9c76fe4b6d` / `04bd45444c039c8e` |

Snímky: `kontrola/oprava-1c/` (`v1`/`v2`, `predbrani`/`terasa`/`sv-roh`, `pred` = eea676c, `po`).

## Oprava 1b — výřez knihovny a popisek prevétu (1. 12. 2026)

Návrh kresby, ne kánon. Čeká na kontrolu mastera. Srovnáno proti d822b5e (poslední přijatý stav po 1a, 1c, 1d). Necommitováno.

1. **Výřez knihovny (nález 2).** `etapy_zastavby.py`: `pohled-hradba` je zdola oříznutý na −2,50 m (jen `hill=1`). Kde terén leží výš, zdivo dál končí na terénu.
2. **Kontrola shody.** `overeni/shoda.py`: `pohled-hradba-` a `rez-hradba-` už nejsou v zemní masce. Nově se měří, zda nový obrys nepřesahuje obrys z 001: u obou prvků 0 j.² a 0 m pod spodní hranou. Prvek se od 001 liší (zakrytí terénem), ale jen úbytkem.
3. **Popisek (nález 6).** `e1-prevet-t` posunut o (+224; −104) j. výkresu do nádvoří, mezi dřevěné schody a kuchyni. Protíná 0 vrstevnic (dříve 9, v 001 6) a žádnou jinou čáru ani popisek.

- **Rozsah změny:** ve v2 se proti d822b5e liší jen `pohled-hradba-lic-0-0` a `e1-prevet-t`; počet prvků 1011. Vrstevnice a 121 prvků skály/srázu (včetně legendy) shodné. v1 a náhled v1 bajtově beze změny.
- **Zůstává 1:** čára terénu `p-teren` v jednom místě klesá na −2,71 m, takže mezi ní a patou zdi je trojúhelníková mezera do 0,21 m (`v2-vyrez-pata-detail-po.png`). Terén neměněn.
- **Zůstává 2:** popisek je od prevétu oddělený hradbou a stojí vedle popisku schodů; bez odkazové čáry může být vazba slabší. Nejbližší místo bez křížení, které sonda našla, je uvnitř hradeb.
- **Shoda:** „ostatní“ ve v2 jsou `e-cesta-vnejsi`, `e-reka-0` (v1 i v2, neměněny touto opravou) a `e1-prevet-t` (záměrný posun, proto i „texty shodné: False“). Refs se od stavu před stavbou liší (HEAD d822b5e).
- **Spuštěno:** `regen.sh`, `shoda.py`, `popisky.py` (šířky textů z dřívějšího měření v Excalidraw; texty se nezměnily).
- **Neuděláno:** `overeni.sh`, `mereni.py`, nová kontrola v Excalidraw, hashe v `maps/nastroje/README.md`.

| Výstup (`maps/`) | SHA-256 (začátek) |
|---|---|
| v1 / náhled | `b86e5181fcac437e` / `d010c37492bd2157` |
| v2 / náhled | `2bf60835571a241f` / `30d48eaad5cd6d20` |

Snímky: `kontrola/oprava-1b/` (`v2-vyrez-knihovny`, `v2-vyrez-pata-detail`, `v2-popisek-prevet`; `pred` = d822b5e, `po`).

## Oprava 2 — konce vrstevnic u srázu (1. 12. 2026)

- `maps/nastroje/draw.py`: u srázu pod věží (`sraz`) nová tenká plná čára `skala-pata-sraz` (šířka 1,5) po patě a obou bocích, tedy po obrysu, kterým se vrstevnice už ořezávaly (varianta a). Ořez, terén, řeka, most, cesta a výšky beze změny. Druhý sráz (`reka`) beze změny.
- `maps/nastroje/etapa0.py`: popisek „stáje“ posunut o 6 jednotek (asi 0,7 m) na sever (`LABEL_MOVE`).
- Kontrola: ve v1 i v2 má všech 12 konců vrstevnic na obrysu srázu mezeru nejvýš 0,01 jednotky k patě nebo hraně. Výřezy v `kontrola/oprava-2/` (renderováno z SVG náhledu); v Excalidraw nekontrolováno.
- `overeni/regen.sh` skončil s kódem 0. Aktualizovány i kopie v `maps/` a `maps/navrhy/`. Hashe v `maps/nastroje/README.md` neaktualizovány.

| Výstup (SHA-256, začátek) | Excalidraw | Náhled PNG |
|---|---|---|
| v1 | `1f89ce5b750e1b1b` | `9424e6b096b2e31c` |
| v2 | `c90013b5ccaed848` | `5b836c746bc0550d` |

## Oprava 3a: sraz až ke zdivu (1. 12. 2026)

Návrh kresby, ne kánon. Čeká na kontrolu mastera. Necommitováno. Z generátoru se měnil jen `maps/nastroje/sraz.py`. Výšky jsou ve vrstevnicových krocích, 1 krok ≈ 1 m (odhad).

### Provedeno

- **M** (vnější pata zdiva) se skládá z konstant generátoru: prstenec `TC`, `TR_O`, líc běhu 2, vstupní zeď a jižní líc brány. Od nakresleného zdiva se na oblouku věže liší nejvýš o 0,04 m a na běhu 2 o 0,05 m (u brány neměřeno).
- **CROWN** i horní hrana čočky `sraz` jsou M + 1 j. (0,12 m). Výška koruny je H1.
- **Pata čočky a body FOOT** jsou posunuté na sever, výšky FOOT beze změny.
- **NORTH** vede po CROWN. `_ARC` a body (171;67), (150;64), (137;50) jsou pryč. Oblast se nekříží.
- `SHOULDER`, `BRINK`, `FACES` `reka`, řeka, cesta, most, `EAST` a `WEST` beze změny.

### M (j. náčrtu, západ → východ)

(−21,42; 66,91) (−18,66; 71,26) (−15,53; 75,36) (−12,06; 79,18) (−8,28; 82,69) (−4,21; 85,86) (0,11; 88,68) (4,65; 91,12) (9,39; 93,16) (14,28; 94,79) (19,30; 95,99) (24,40; 96,77) (29,55; 97,10) (34,70; 97,00) (39,83; 96,45) (44,90; 95,47) (49,86; 94,07) (54,68; 92,24) (59,33; 90,01) (63,78; 87,39) (67,98; 84,40) (71,91; 81,06) (75,55; 77,40) (78,86; 73,45) (81,82; 69,22) (84,40; 64,76) (86,60; 60,10) (112,00; 54,00) (137,00; 48,00) (139,80; 47,35) (139,80; 48,20) (171,20; 55,50) (170,50; 65,50) (187,00; 67,70)

- **Západní konec:** prstenec pod úhlem 150°. CROWN tam začíná v (−22,27; 67,44) a hranice oblasti jde dál na (−48; 62). Zbytek prstence k běhu 1 zůstává pro 3b.
- **Napojení běhu 2 na prstenec:** (86,60; 60,10), úhel 22,8°.
- **Roh:** líc běhu 2 se se vstupní zdí potkává v (139,8; 47,35), ne přesně v (140; 45).
- **Východní konec:** okraj cesty, M (187,00; 67,70), CROWN (186,30; 68,62). Čočka končí u rohu (x ≈ 139); podél vstupní zdi a brány je jen koruna.

### Mezera, výšky, vrstevnice

Mezera je nejkratší vzdálenost bodu M od horní hrany čočky. Hustě po 0,06 m: **oblouk věže nejvýš 0,128 m, běh 2 nejvýš 0,175 m** (cíl ≤0,2 splněn). Od nakresleného líce zdiva k hraně čočky nejvýš 0,153 / 0,181 m.

| Bod | Mezera (m) | Hladin M–hrana v poli | Výška na M | +1,0 m | +3,0 m | Pata čočky od M (m) |
|---|---|---|---|---|---|---|
| věž 150° (konec) | 0,12 | – | 11,28 | 10,74 | 9,53 | – |
| věž 140° | 0,12 | 0 | 11,20 | 10,10 | 7,31 | 1,38 |
| věž 130° | 0,12 | 0 | 11,12 | 9,68 | 6,00 | 2,57 |
| věž 120° | 0,12 | 0 | 11,06 | 9,47 | 6,00 | 3,59 |
| věž 110° | 0,12 | **1** | 11,01 | 9,32 | 5,71 | 3,77 |
| věž 100° | 0,12 | 0 | 10,99 | 9,24 | 5,59 | 3,67 |
| věž 90° (jih) | 0,11 | 0 | 10,98 | 9,12 | 5,43 | 3,59 |
| věž 80° | 0,11 | 0 | 11,00 | 9,16 | 5,23 | 3,52 |
| věž 70° | 0,11 | **1** | 11,03 | 9,21 | 5,31 | 3,43 |
| věž 60° | 0,11 | 0 | 11,09 | 9,35 | 5,48 | 2,91 |
| věž 50° | 0,11 | 0 | 11,17 | 9,50 | 5,86 | 2,36 |
| věž 45° (JV) | 0,11 | 0 | 11,21 | 9,61 | 5,81 | 2,17 |
| věž 40° | 0,11 | 0 | 11,25 | 9,74 | 5,89 | 2,06 |
| věž 30° | 0,11 | 0 | 11,35 | 10,25 | 7,47 | 1,88 |
| běh 2, (99,3; 57,0) | 0,12 | 0 | 11,27 | 10,12 | 7,07 | 1,69 |
| běh 2, (112,5; 53,9) | 0,12 | 0 | 10,55 | 9,52 | 7,12 | 1,42 |
| běh 2, (124,4; 51,0) | 0,12 | 0 | 9,76 | 8,77 | 7,21 | 1,12 |
| běh 2, (136,5; 48,1) | 0,12 | 0 | 8,50 | 7,46 | 6,90 | 0,27 |
| u rohu (138,4; 47,7) | 0,12 | 0 | 8,23 | 7,16 | 6,76 | 0,14 |
| vstupní zeď 12 % | bez čočky | – | 6,91 | 6,87 | 7,11 | – |
| vstupní zeď 50 % | bez čočky | – | 3,94 | 5,01 | 6,29 | – |
| vstupní zeď 88 % | bez čočky | – | 3,89 | 4,18 | 4,87 | – |
| brána 10 % | bez čočky | – | 3,93 | 4,21 | 4,20 | – |
| brána 50 % | bez čočky | – | 3,90 | 3,96 | 3,80 | – |
| brána 85 % | bez čočky | – | 3,89 | 3,80 | 3,52 | – |

- **Vrstevnice mezi M a hranou (cíl 0):** v kresbě 0 (v1, v2, v3), uvnitř čočky také 0. **V poli výšek cíl splněn není úplně:** místy tudy prochází 1 hladina, protože koruna s výškou H1 podél zdi klesá (11,35 → 10,98 na oblouku, 11,3 → 8,2 na běhu 2) a celé hladiny tak musejí pás protnout. Nevykreslí se, úseky jsou kratší, než `draw.py` kreslí, nebo pod zdivem.

### První vrstevnice pod korunou (vzdálenost od M)

| Místo | V poli (pod šrafami) | První kreslená na kolmici |
|---|---|---|
| jih (90°) | 10 v 0,58 m | 4 v 6,76 m (pata čočky 3,59 m) |
| JV (45°) | 11 v 0,34 m | 7 v 2,36 m |
| vstupní zeď 12 / 50 / 88 % | – | 7 v 1,76 m / 4 v 0,23 m / 4 v 0,59 m |
| brána 10 % | – | 4 v 0,22 m |
| brána 50 a 85 % | – | do 7,2 m žádná |

Konce vrstevnic na obrysu čočky (hladina: vzdálenost od M v m). Západ: 11: 0,51; 10: 1,17; 9: 1,66; 8: 2,08; 7: 2,50; 6: 3,00; 5: 3,70. Východ: 5: 3,17; 6: 2,74; 7: 2,32; 8: 2,03; 9: 1,89 a 1,43. Mezera k obrysu nejvýš 0,005 j.

### Změny proti stavu před 3a (HEAD)

| Bod | Výška na M: dřív → nyní | +1,0 m | +3,0 m |
|---|---|---|---|
| věž 130° | 11,12 → 11,12 | 11,01 → 9,68 | 10,76 → 6,00 |
| jih | 10,98 → 10,98 | 10,85 → 9,12 | 10,55 → 5,43 |
| JV | 11,21 → 11,21 | 11,10 → 9,61 | 10,86 → 5,81 |
| běh 2 střed | 9,79 → 9,76 | 9,17 → 8,77 | 8,58 → 7,21 |
| vstupní zeď 12 % | 6,90 → 6,91 | 6,48 → 6,87 | 7,51 → 7,11 |
| vstupní zeď 50 % | 3,94 → 3,94 | 4,23 → 5,01 | 6,19 → 6,29 |

- **Sraz pod jižním bodem:** dřív 5,94 kroku na 3,40 m vodorovně, nyní 6,37 na 3,47 m.
- **Šířka čočky** (sever–jih v daném x, v j., dřív → nyní):

| x | −20 | −10 | 0 | 15 | 31 | 45 | 60 | 75 | 85 | 95 | 105 | 115 | 125 | 135 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dřív | 33,3 | 32,4 | 30,5 | 29,3 | 28,3 | 27,7 | 27,9 | 29,3 | 29,1 | 20,6 | – | – | – | – |
| nyní | 33,8 | 36,5 | 33,4 | 30,3 | 28,9 | 28,8 | 30,0 | 28,4 | 28,5 | 18,9 | 13,0 | 11,2 | 8,9 | 2,7 |

- **Terén:** změna >0,01 kroku v 8645 uzlech, x −82 … 204, y 50 … 252. Největší pokles 5,98 v (16; 126), největší zdvih 1,18 v (150; 60).
- **Prvky map:** liší se vrstevnice a skála `sraz`; ve v2 a v3 navíc zemní čára řezu věže (`t-teren-v`, `t-teren-s30`).

### Výřezy a porovnání s náčrtem

`kontrola/fix-3a/`: `v2-vez-hradba-brana`, `v3-vez-hradba-brana`, `v2-jizni-pata`, `v2-napojeni-beh2`, `v2-roh-brana`, `v2-rez-veze-teren`, `porovnani-nas-vlevo-nacrt-vpravo`. Renderováno z SVG, **v Excalidraw nekontrolováno**.

Kde se výsledek od náčrtu ještě liší:

1. **U zdiva jsou šrafy, ne souběžné vrstevnice.** Hladiny 5–10 pod jižní patou skrývá čočka, první vrstevnice pod ní je až 6,8 m od zdiva. V náčrtu vrstevnice kopírují oblouk věže.
2. **Západ od 150°:** čočka končí téměř svislou hranou a linie podél zdi k převětu chybí (3b).
3. **Pod patou čočky** jsou vrstevnice plošší a řidší, ne vnořené oblouky tvaru U jako v náčrtu (`SHOULDER` a `BRINK` se neměnily).
4. **U vstupní zdi a brány** vrstevnice sbíhají od zdi zhruba k jihu s ohybem ve tvaru J, v náčrtu jdou ve vnořených obloucích od hradby.
5. **Kreslená vlnovka hrany** (`draw.py`, neměněn) je od líce zdiva 0,09–0,33 m, medián 0,19 m; do 0,2 m je jen 59 % bodů. Cíl ≤0,2 splňuje hrana čočky, ne všechny obloučky.
6. Obrys paty čočky je viditelně lomený.

### Otevřené body pro mastera a designera

- **Řez věže:** terén na straně srázu teď klesá 2,6 m na 1,5 m od líce (dřív 0,17 m), na −3,4 m. Nakreslený základ končí asi v −1,0 m a terén pod něj klesá už asi 0,35 m od líce. Je potřeba rozhodnout o založení věže (např. na skále); stavební tvary se neměnily.
- **Žlab u vstupní zdi:** uprostřed zdi terén od ní stoupá (3,94 → 6,29 na 3 m), voda by stála u zdi. Bylo tak i dřív (3,94 → 6,19), teď stoupá blíž u zdi. Odvodnění se podle zadání neřešilo.

### Regenerace a hashe

Mapy z přerušené session neodpovídaly poslední úpravě `sraz.py` (jiné hashe), proto se v1–v3, náhledy (i tmavé v1, v2) a kopie vygenerovaly znovu: `overeni/regen.sh` a postup `ETAPY=etapa3.py` z `work/004-etapa-3`.

| Soubor (`maps/svicov-plan-…`) | HEAD (začátek) | Nyní |
|---|---|---|
| `v1-jadro.excalidraw` | `1f89ce5b750e1b1b` | `68766436b8150b12` |
| `v1-jadro-nahled.png` | `9424e6b096b2e31c` | `edfc87631a14fc0f` |
| `v2-etapa1-2.excalidraw` | `c90013b5ccaed848` | `b4b0ff74a8346ea9` |
| `v2-etapa1-2-nahled.png` | `5b836c746bc0550d` | `de62e9414bc587d8` |
| `v3-etapa3.excalidraw` | `8172a3dcfc13a04e` | `8f4c2c8dd7989486` |
| `v3-etapa3-nahled.png` | `51ee0ccbaf8b7323` | `bdbd92e40b325867` |

Kontrola `overeni/overeni.sh` **skončila s kódem 1**:

- V pořádku: tři staré režimy, shoda dvou běhů, odevzdané v1/v2, náhledy a kopie, pojistky voleb.
- Chyba: „v1 / v2 south bez hill (001)“, čekáno `b7ddb754…` / `1da82ced…`, vyšlo `082f534a…` / `18e9db77…`. Skripty z HEAD dávají tytéž dva hashe, takže chyba není z 3a. Příčina (snad posun popisku „stáje“ z opravy 2) neověřena.
- v3 `overeni.sh` nekontroluje; generovala se jednou.
- `maps/nastroje/README.md` neměněn.

Měření: `kontrola/fix-3a/mrizka.py <grid.pkl>`, pak `mereni.py <grid.pkl>`; výpis pro v1 je ve `vystup.txt` (v2 a v3 vyšly shodně).

## Oprava 3a2: vrstevnice místo šraf na srazu u věže (1. 12. 2026)

Návrh kresby, ne kánon. Čeká na kontrolu mastera. Necommitováno.

- **Změna:** jen `maps/nastroje/draw.py`. Plocha `sraz` už neořezává vrstevnice a nekreslí hranu, šrafy ani patu `skala-pata-sraz`. Plocha `reka` a skalka v zahradě beze změny. `sraz.py` ani terén se neměnily (soubor terénu je bajtově shodný s 3a).
- **Prvky map proti 3a:** u v1–v3 ubylo 58 prvků skály `sraz`, jinak se liší jen vrstevnice.
- **Porovnání:** `kontrola/fix-3a2/porovnani.png` (v2 vlevo, náčrt vpravo; výřez a měřítko jako u 3a). Renderováno z SVG, v Excalidraw nekontrolováno.

### Vrstevnice končící na zdivu

Na věži a na hradbě k bráně dohromady **9 čar s 10 konci**:

| Zdivo | Konce | Hladiny |
|---|---|---|
| věž (jižní oblouk) | 2 | 11 (úhel 109°), 11 (úhel 77°) |
| hradba, běh 2 | 3 | 11, 10, 9 |
| vstupní zeď | 5 | 8, 7, 6, 5, 4 |
| navíc jižní líc brány | 2 | 4, 4 |

Čára 11 od věže (77°) končí druhým koncem na běhu 2. Jedna čára 4 spojuje vstupní zeď s bránou. Počítáno od úhlu 150° k východu; západní část (3b) v počtu není. V okolí srazu (x −40 … 190, y 45 … 170) nezůstal žádný konec vrstevnice volně v ploše.

### Rozestup prvních tří vrstevnic pod věží

Paprsky z líce věže po 5° mezi úhly 45° a 135°:

| Míra | Nejmenší | Největší |
|---|---|---|
| kolmo od vrstevnice k další | 0,38 m (60°) | 0,60 m (135°) |
| po paprsku | 0,38 m (60°) | 0,63 m (135°) |
| od zdiva k první vrstevnici | 0,11 m (110°) | 0,62 m (105°) |

Pod jižní patou (90°) jsou to hladiny 10, 9, 8 ve vzdálenosti 0,52, 1,02 a 1,53 m od M.

### Slité čáry

**Žádné.** V okolí srazu nejsou dvě různé vrstevnice blíž než 0,30 m (stejné pro v1, v2, v3).

### Hashe a kontrola

| Soubor (`maps/svicov-plan-…`) | 3a | 3a2 |
|---|---|---|
| `v1-jadro.excalidraw` | `68766436b8150b12` | `b75b7a8492466101` |
| `v1-jadro-nahled.png` | `edfc87631a14fc0f` | `46e57f72c5c87b54` |
| `v1-jadro-nahled-dark.png` | `10e6f27549894587` | `031c09807b84b018` |
| `v2-etapa1-2.excalidraw` | `b4b0ff74a8346ea9` | `5a3833a617ec4a91` |
| `v2-etapa1-2-nahled.png` | `de62e9414bc587d8` | `a2cb3d7a018c8877` |
| `v2-etapa1-2-nahled-dark.png` | `69d8b323bfe0f577` | `f76816e2f1043aab` |
| `v3-etapa3.excalidraw` | `8f4c2c8dd7989486` | `72e90fe723190ea1` |
| `v3-etapa3-nahled.png` | `bdbd92e40b325867` | `89050942cfcc4741` |

- `overeni/overeni.sh` skončil s kódem 1 jen kvůli stejným dvěma řádkům „south bez hill (001)“ jako u 3a. Ostatní řádky prošly, odevzdané v1/v2, náhledy a kopie souhlasí. v3 nekontroluje.
- `maps/nastroje/README.md` neměněn.
- Otevřené body z 3a (založení věže v řezu, žlab u vstupní zdi) trvají. `kontrola/fix-3a/mereni.py` platí jen pro mapy 3a (hledá hranu `sraz`).
- Měření 3a2: `kontrola/fix-3a2/mereni.py <mapa>`, výpis pro v1 ve `vystup.txt`.

## Oprava 3b: sraz podél věže na západě a běhu 1 k převětu (1. 12. 2026)

Návrh kresby, ne kánon. Čeká na kontrolu mastera. Necommitováno. Výšky ve vrstevnicových krocích (1 krok ≈ 1 m, odhad).

### Provedeno (jen `maps/nastroje/sraz.py`)

- **M** nově začíná v rohu u převětu (−81; −48), jde po vnějším líci běhu 1 (`etapa0.EXT_W`) k napojení na prstenec (−12,05; −5,79) a po prstenci k úhlu 150°. Východně od 150° je shodná s 3a. CROWN = M + 1 j., výška H1.
- **Body M mezi napojením a 150°:** (−15,58; −1,90) (−18,75; 2,28) (−21,55; 6,72) (−23,96; 11,39) (−25,95; 16,24) (−27,51; 21,25) (−28,63; 26,38) (−29,30; 31,59) (−29,52; 36,83) (−29,28; 42,07) (−28,58; 47,28) (−27,44; 52,40) (−25,86; 57,40) (−23,85; 62,25).
- **Oblast:** `NORTH` končí na CROWN u rohu (bod (−48; 62) zrušen). Nový `WEST`: (−88; −37) (−92; −15) (−92; 10) (−92; 35) (−90; 62) (−87; 90), dál beze změny (−84; 130) (−80; 152) (−74; 170). Mezi zdivem a CROWN není volný pás.
- **FOOT:** západní bod bez pevné výšky posunut z (−70; 92) na novou hranu (−87; 90), aby čára dál vyznívala do zachovaného terénu; jinak by uvnitř oblasti držela starou plošinu. Pevné výšky beze změny.
- **Čočka `sraz`:** `foot` neměněn, horní hrana se odvozuje z M; čočka je platná (od 3a2 se nekreslí).
- Řeka, `SHOULDER`, `BRINK`, `reka`, cesta a most beze změny.

### Vrstevnice na zdivu (v1; v2 a v3 stejné)

| Zdivo | Konce | Hladina |
|---|---|---|
| běh 1 | **1** | 12, (−27,3; −14,7) |
| západní bok věže (napojení až 150°) | **1** | 12, (−17,4; −0,4) |
| západní hradba za rohem u převětu | 1 | 11, (−84,0; −59,6), stejně jako před 3b |

Oba konce hladiny 12 patří jedné krátké čáře v koutě u napojení (už před 3b).

**Cíl „končí na zdivu“ splněn jen zčásti.** Koruna má podle zadání výšku H1 a ta je od rohu po 150° jen 11,10 až 12,06. Žádná další celá hladina ji tedy neprotíná; hladiny 10 a nižší běží podél zdiva a pokračují po západním svahu na sever. Aby jich na běhu 1 končilo víc, musela by výška koruny směrem k převětu klesat (rozhodnutí designera, neděláno).

### Rozestupy od zdiva (m, hladiny 11 / 10 / 9)

| Kolmice | 11 | 10 | 9 |
|---|---|---|---|
| běh 1 u rohu | 0,60 | 1,67 | 2,43 |
| běh 1, ⅓ délky | 0,88 | 1,85 | 2,74 |
| běh 1, ⅔ délky | 1,72 | 3,20 | 4,64 |
| věž 200° | 1,29 | 2,70 | 4,17 |
| věž 180° | 0,56 | 1,51 | 2,45 |
| věž 160° | 0,47 | 1,17 | 2,00 |

Směrem k převětu se vrstevnice sbíhají.

### Nejmenší rozestup a slité čáry

- **Do 3 m od zdiva:** 0,27 m u (−97; −38), hladiny 9/10.
- **Celá západní oblast** (x −100 … 5, y −75 … 100): 0,17 m u (−100; 63), hladiny 0/−1, na břehu řeky; stejné jako před 3b.
- **Slité (blíž než 0,10 m): žádné.**
- **0,10–0,20 m:** jen u řeky, x −100 … −99: hladiny −1/0 (y 60 … 65) a 0/1 (y 0 … 13).
- **0,20–0,30 m:** pruh x −100 … −89 na západním svahu (y −10 … 100) a sbíhání u rohu (x −100 … −90, y −56 … −10).

### Porovnání, hashe, kontrola

- `kontrola/fix-3b/porovnani.png` (v2 vlevo, náčrt vpravo; výřez a měřítko jako 3a2). Renderováno z SVG, v Excalidraw nekontrolováno.
- V mapách se proti 3a2 liší jen vrstevnice. Východně od x = 20 (y 40 … 180) se posunuly nejvýš o 0,10 m, protože se terén v oblasti počítá najednou. Tabulky 3a2 jsem znovu neměřil.

| Soubor (`maps/svicov-plan-…`) | 3a2 | 3b |
|---|---|---|
| `v1-jadro.excalidraw` | `b75b7a8492466101` | `3ec7faa4afca611e` |
| `v1-jadro-nahled.png` | `46e57f72c5c87b54` | `ad1f16a5404f4649` |
| `v1-jadro-nahled-dark.png` | `031c09807b84b018` | `668e266105dbe294` |
| `v2-etapa1-2.excalidraw` | `5a3833a617ec4a91` | `7f4cb40ef216046b` |
| `v2-etapa1-2-nahled.png` | `a2cb3d7a018c8877` | `d9f4831d7609188e` |
| `v2-etapa1-2-nahled-dark.png` | `f76816e2f1043aab` | `aaf0792233a72c35` |
| `v3-etapa3.excalidraw` | `72e90fe723190ea1` | `57e1932cdbab7d5a` |
| `v3-etapa3-nahled.png` | `89050942cfcc4741` | `28cee18b20b9fd70` |

- `overeni/overeni.sh`: kód 1 jen kvůli dvěma známým řádkům „south bez hill (001)“; ostatní prošly. v3 nekontroluje. `README.md` neměněn.
- Měření: `kontrola/fix-3b/mereni.py <mapa>`, výpis pro v1 ve `vystup.txt`.

## Oprava 3c: založení věže na skále v řezu (1. 12. 2026)

Návrh kresby, ne kánon. Čeká na kontrolu mastera. Necommitováno.

### Změny

- `maps/nastroje/etapy_vez.py` (jen `hill=1`): na straně srazu má věž v řezu šikmý sokl (příkos) po líci až k terénu a pod ním základ. Zemní čára začíná u paty příkosu a vede do 2 m od líce (dřív 1,5 m). Popisek „založeno na skále, příkos (návrh)“ s odkazovou čarou. Strana nádvoří beze změny.
- `maps/nastroje/kopec.py`: `tower_line` prodloužena z x = 8,75 na 9,25 m, aby profil dosáhl 2 m od líce. Bylo to nutné navíc k zadání; výškové pole se tím nemění.

### Hodnoty

Terén je z profilu `vez` generátoru. Výšky jsou v metrech řezu proti ±0 nádvoří (1 krok pole ≈ 1 m, odhad). Řez vede osou vstupu, strana srazu tedy míří asi k JV.

| Veličina | Hodnota | Původ |
|---|---|---|
| terén u líce | −0,73 | terén |
| nejnižší terén do 2 m od líce | −4,31 | terén |
| sklon příkosu | 75° od vodorovné | zvoleno |
| horní hrana příkosu | +1,00 | zvoleno |
| pata příkosu | −1,92 | průsečík s terénem |
| výška příkosu | 2,92 | z hodnot výše |
| předstup paty před líc | 0,78 | z hodnot výše |
| spodek základu | −4,90 | terén −0,5, zaokrouhleno dolů na 0,1 |
| hloubka základu pod terénem u líce | 4,17 (pod patou příkosu 2,98) | z hodnot výše |

Sklon a horní hranu nelze odvodit z terénu, jsou to návrhové volby (konstanty `TAL_DEG`, `TAL_TOP`).

**Pro designera:** základ je kreslený jako plný blok s vodorovným spodkem. Zda má být na skále spíš odstupňovaný nebo mělčí, se z modelu terénu určit nedá (model nerozlišuje skálu a zeminu).

### Hashe a kontrola

| Soubor (`maps/svicov-plan-…`) | 3b | 3c |
|---|---|---|
| `v1-jadro.excalidraw` | `3ec7faa4afca611e` | beze změny |
| `v1-jadro-nahled.png` | `ad1f16a5404f4649` | beze změny |
| `v1-jadro-nahled-dark.png` | `668e266105dbe294` | beze změny |
| `v2-etapa1-2.excalidraw` | `7f4cb40ef216046b` | `74b0f911cbba813c` |
| `v2-etapa1-2-nahled.png` | `d9f4831d7609188e` | `c13351f325820110` |
| `v2-etapa1-2-nahled-dark.png` | `aaf0792233a72c35` | `04a7fb428d56bf65` |
| `v3-etapa3.excalidraw` | `57e1932cdbab7d5a` | `4f520234cbca5d1d` |
| `v3-etapa3-nahled.png` | `28cee18b20b9fd70` | `f52df5d233e27feb` |

- Ve v2 a v3 se mění jen prvky řezu: obrys `rez-vez`, `t-teren-v`, jedna zemní šrafa a nový popisek s čarou. Popisek ani čára nic neprotínají.
- `overeni/overeni.sh`: kód 1 jen kvůli dvěma známým řádkům „south bez hill (001)“; ostatní prošly. v3 nekontroluje. `README.md` neměněn.
- Výřez `kontrola/fix-3c/rez-veze.png` (v2, z SVG náhledu; v Excalidraw nekontrolováno).
