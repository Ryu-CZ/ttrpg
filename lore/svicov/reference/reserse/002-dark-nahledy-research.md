# 002 — rešerše tmavého režimu Excalidraw

Proveden pouze **Krok 1: researcher**. Datum ověření: **30. 11. 2026**.

Výchozí větev `excalidraw/excalidraw:master` při zahájení rešerše ukazovala na commit **`4a12effe9a774816dcdaf2cd9d40adf3c246c9b5`**, čas commitu **2026-11-30 16:43:44 UTC**. Závěrečný dotaz na GitHub API v **19:02 UTC** potvrdil stejný commit. Níže jsou odkazy připnuté k tomuto commitu; čísla řádků jsou skutečné řádky zdrojových souborů, nikoli číslování textu webovým prohlížečem. [Ověřený commit](https://github.com/excalidraw/excalidraw/commit/4a12effe9a774816dcdaf2cd9d40adf3c246c9b5).

## Zjištění

**Parametry `invert(93%) hue-rotate(180deg)` zůstávají, ale běžné plátno ani export už nelze popsat pouze jako CSS filtr přes hotový obraz. Aktuální renderer převádí barvy jednotlivých prvků a pozadí funkcí `applyDarkModeFilter`.** CSS proměnná s původním filtrem stále existuje; zvláštní použití filtru zůstává také u vložených SVG obrázků. Převod se proto nemá bez rozlišení aplikovat podruhé na celé výsledné PNG. Doklady jednotlivých cest jsou níže.

### Plátno editoru

| Co se převádí | Zdrojový soubor a řádky | Ověřené chování |
| --- | --- | --- |
| Čáry, obrysy, výplně a podklady šrafování | [`packages/element/src/shape.ts:199–255`](https://github.com/excalidraw/excalidraw/blob/4a12effe9a774816dcdaf2cd9d40adf3c246c9b5/packages/element/src/shape.ts#L199-L255) | `generateRoughOptions` převádí `strokeColor` a neprůhledné barevné výplně před předáním RoughJS. Výplň transparentního prvku vynechává. |
| Text | [`packages/element/src/renderElement.ts:677–682`](https://github.com/excalidraw/excalidraw/blob/4a12effe9a774816dcdaf2cd9d40adf3c246c9b5/packages/element/src/renderElement.ts#L677-L682) | Barva textu se nastavuje přes `applyDarkModeFilter(element.strokeColor, …)`. |
| Pozadí plátna | [`packages/excalidraw/renderer/helpers.ts:95–120`](https://github.com/excalidraw/excalidraw/blob/4a12effe9a774816dcdaf2cd9d40adf3c246c9b5/packages/excalidraw/renderer/helpers.ts#L95-L120) | `bootstrapCanvas` převádí `viewBackgroundColor` před vykreslením pozadí. `transparent` nevyplňuje. |
| Zapojení editoru | [`packages/excalidraw/components/canvases/StaticCanvas.tsx:59–71`](https://github.com/excalidraw/excalidraw/blob/4a12effe9a774816dcdaf2cd9d40adf3c246c9b5/packages/excalidraw/components/canvases/StaticCanvas.tsx#L59-L71), [`renderer/staticScene.ts:359–367`](https://github.com/excalidraw/excalidraw/blob/4a12effe9a774816dcdaf2cd9d40adf3c246c9b5/packages/excalidraw/renderer/staticScene.ts#L359-L367) | Editor volá `renderStaticScene`; ten předává téma a barvu pozadí do `bootstrapCanvas`. |
| Zachovaná CSS definice | [`packages/excalidraw/css/theme.scss:184–185`](https://github.com/excalidraw/excalidraw/blob/4a12effe9a774816dcdaf2cd9d40adf3c246c9b5/packages/excalidraw/css/theme.scss#L184-L185) | `.theme--dark` stále definuje `--theme-filter` s uvedenými parametry. Existence proměnné sama nepopisuje způsob kreslení běžných prvků. |

### Export PNG a SVG s volbou dark mode

Přepínač exportu je oddělený od pouhého vzhledu editoru: `getExportConfigFromAppState` odvozuje `theme` z **`exportWithDarkMode`**, zahrnutí pozadí z `exportBackground`. Samostatné exportní API má výchozí téma `light`. Pozadí zadává ve světlých barvách a teprve renderer je převádí. [Exportní nastavení, `scene/export.ts:525–543`](https://github.com/excalidraw/excalidraw/blob/4a12effe9a774816dcdaf2cd9d40adf3c246c9b5/packages/excalidraw/scene/export.ts#L525-L543), [volba pozadí a výchozí téma, ř. 586–596](https://github.com/excalidraw/excalidraw/blob/4a12effe9a774816dcdaf2cd9d40adf3c246c9b5/packages/excalidraw/scene/export.ts#L586-L596).

- **PNG:** `exportToCanvas` předává téma do stejného `renderStaticScene` jako editor. Hotový canvas se následně kóduje přes `toBlob` s PNG MIME typem. [Ř. 889–928](https://github.com/excalidraw/excalidraw/blob/4a12effe9a774816dcdaf2cd9d40adf3c246c9b5/packages/excalidraw/scene/export.ts#L889-L928), [ř. 1310–1335](https://github.com/excalidraw/excalidraw/blob/4a12effe9a774816dcdaf2cd9d40adf3c246c9b5/packages/excalidraw/scene/export.ts#L1310-L1335).
- **SVG:** export přidá obdélník s již převedeným pozadím a předá téma rendereru prvků. Text dostává převedenou barvu přímo do `fill`; běžné geometrické prvky využívají společný `ShapeCache` a výše uvedené RoughJS barvy. [Pozadí a předání tématu, ř. 1127–1182](https://github.com/excalidraw/excalidraw/blob/4a12effe9a774816dcdaf2cd9d40adf3c246c9b5/packages/excalidraw/scene/export.ts#L1127-L1182), [`renderer/staticSvgScene.ts:275–283`](https://github.com/excalidraw/excalidraw/blob/4a12effe9a774816dcdaf2cd9d40adf3c246c9b5/packages/excalidraw/renderer/staticSvgScene.ts#L275-L283), [text, ř. 824–832](https://github.com/excalidraw/excalidraw/blob/4a12effe9a774816dcdaf2cd9d40adf3c246c9b5/packages/excalidraw/renderer/staticSvgScene.ts#L824-L832).

**Výjimka obrázků:** při tmavém tématu filtruje canvas vložený obrázek tehdy, jde-li o SVG MIME typ; SVG export dává filtr jeho skupině. Běžné rastrové obrázky touto podmínkou neprocházejí. Filtrační řetězec je uložen jako `DARK_THEME_FILTER`. [Canvas, `renderElement.ts:576–578, 631–634`](https://github.com/excalidraw/excalidraw/blob/4a12effe9a774816dcdaf2cd9d40adf3c246c9b5/packages/element/src/renderElement.ts#L576-L634), [SVG export, `staticSvgScene.ts:670–677`](https://github.com/excalidraw/excalidraw/blob/4a12effe9a774816dcdaf2cd9d40adf3c246c9b5/packages/excalidraw/renderer/staticSvgScene.ts#L670-L677), [konstanta, `common/src/constants.ts:210`](https://github.com/excalidraw/excalidraw/blob/4a12effe9a774816dcdaf2cd9d40adf3c246c9b5/packages/common/src/constants.ts#L210).

## Přesný převod a kontrolní barvy

`applyDarkModeFilter` parsuje vstup pomocí `tinycolor2`, zachová alfu a provede v tomto pořadí:

1. Inverzi 93 % jednotlivých RGB kanálů: pro kanál `c` v rozsahu 0–255 vypočte `c × (1 − 0,93) + (255 − c) × 0,93`, ořízne a **zaokrouhlí už mezivýsledek**.
2. CSS matici otočení odstínu o 180° nad takto získanými hodnotami; výsledné kanály ořízne do rozsahu a znovu zaokrouhlí.
3. Výsledek zapíše jako hex, případně včetně alfy. Při `enable = false` vrátí původní řetězec.

Pro přesnou implementaci převzít koeficienty a pořadí operací ze zdroje, nikoli nahradit matici převodem přes HSV/HSL. V Pythonu se také nelze bez rozmyslu spolehnout na `round`: upstream používá `Math.round`; pro nezáporné hodnoty mu odpovídá `floor(x + 0.5)`. [Algoritmus, `packages/common/src/colors.ts:16–121`](https://github.com/excalidraw/excalidraw/blob/4a12effe9a774816dcdaf2cd9d40adf3c246c9b5/packages/common/src/colors.ts#L16-L121), [zápis hex a alfy, ř. 345–361](https://github.com/excalidraw/excalidraw/blob/4a12effe9a774816dcdaf2cd9d40adf3c246c9b5/packages/common/src/colors.ts#L345-L361).

Následující hodnoty byly **vypočteny spuštěním těl upstream funkcí `cssInvert` a `cssHueRotate` v Node.js**, nikoli odečtením pixelů screenshotu:

| Vzorek | Původní neprůhledná barva | Výsledek dark mode |
| --- | --- | --- |
| Bílé pozadí | `#ffffff` | **`#121212`** |
| Inkoust našeho plánu | `#1e1e1e` | **`#d3d3d3`** |
| Vrstevnice | `#9c6644` | **`#b48668`** |
| Voda | `#1971c2` | **`#56a2e8`** |
| Cesta | `#2f9e44` | **`#39994b`** |
| Kontrolní čistá černá | `#000000` | `#ededed` |

Upstream testy samostatně potvrzují převod bílé, černé a paletové černé; ověřují také zachování alfy. [Oficiální testy, `packages/common/src/colors.test.ts:14–25`](https://github.com/excalidraw/excalidraw/blob/4a12effe9a774816dcdaf2cd9d40adf3c246c9b5/packages/common/src/colors.test.ts#L14-L25), [ř. 65–98](https://github.com/excalidraw/excalidraw/blob/4a12effe9a774816dcdaf2cd9d40adf3c246c9b5/packages/common/src/colors.test.ts#L65-L98), [ř. 102–111](https://github.com/excalidraw/excalidraw/blob/4a12effe9a774816dcdaf2cd9d40adf3c246c9b5/packages/common/src/colors.test.ts#L102-L111). Tyto testy byly přečteny, nikoli spuštěny jako celý testovací balík.

## Důsledky pro Krok 2 — podklad pro buildera

Toto jsou doporučení z rešerše; implementace nebyla provedena.

- V `render.py` převádět při tmavém režimu skutečné barvy **před zápisem SVG**: obrysy, výplně, texty a barvu čar v šrafovacích vzorech. `none`, průhlednost a odkazy `url(#…)` zůstanou strukturálními hodnotami. Zachovat opacity; barvu nedopočítávat až z již složeného PNG. Oříznutí a zaokrouhlení jednotlivých barev jsou důvodem, proč nelze slíbit totožný výsledek pouhým globálním filtrem.
- Pozadí získat z `appState.viewBackgroundColor` se světlým výchozím bílým a převést stejnou funkcí. **Pro nynější bílé pozadí je tmavý výsledek `#121212`; `#1e1e1e` je vstupní barva inkoustu, nikoli náhradní pozadí.** Při exportu bez pozadí nevytvářet neprůhledný obdélník.
- Konkrétní barvy má dostat už SVG, které pak zpracuje `rsvg-convert`. Nevznikne závislost na podpoře CSS filtru v převodníku. Jednou převedené SVG znovu nefiltrovat.
- Při vypnuté volbě ponechat dosavadní světlou cestu. Krok 2 má ověřit čitelnost textu a šraf v nových náhledech, uvedené barevné vzorky a zachování hashů `.excalidraw`.

**Místní kontrola, pouze čtení:** `maps/nastroje/render.py:12` nyní vytváří bílý obdélník natvrdo; ř. 15–21 zapisují barvy obrysů, výplní a šraf; ř. 35–37 používají barvu obrysu pro text. Oba načtené klíčové soubory `.excalidraw` mají `viewBackgroundColor = #ffffff` a aktivní prvky pouze typů `line` a `text`. Obrazové výjimky proto při této kontrole nebyly jejich součástí. Stav je momentální snímek, nikoli pokyn zasahovat do souběžného úkolu 001.

**Mez ověření:** potvrzen je mechanismus a číselný převod barev. Nebyl spuštěn celý editor ani vytvořen nový export PNG/SVG. Místní renderer je zjednodušený; shoda barev sama o sobě neznamená pixelovou shodu geometrie, písma a vyhlazování s Excalidraw.

## Prameny a licence

Jediným podkladem pro závěry o Excalidraw je **primární zdrojový kód `excalidraw/excalidraw` v uvedeném commitu**, s přesnými soubory a řádky výše. Autor/původce: **Excalidraw**, repozitář uvádí **Copyright (c) 2020 Excalidraw**, licence **MIT**. [LICENSE:1–21](https://github.com/excalidraw/excalidraw/blob/4a12effe9a774816dcdaf2cd9d40adf3c246c9b5/LICENSE#L1-L21). Při převzetí podstatné části zdrojového kódu zachovat příslušné licenční oznámení.

**Archivované stažené zdroje: 0.** Soubory a GitHub API byly čteny do paměti, zdrojové kopie nebyly ukládány do projektu. Jediným výstupním souborem tohoto kroku je tento `research.md`.

### Nestaženo (Not downloaded)

- Celý repozitář a závislosti: pro zjištění mechanismu nebyly potřeba; neproběhl clone, instalace ani build.
- Starší UNPKG balíky a cizí renderery nalezené vyhledáváním: nepoužity k závěru o aktuálním masteru.
- První odhad cesty `packages/excalidraw/components/StaticCanvas.tsx` vrátil 404 a nebyl uložen; správný soubor je `components/canvases/StaticCanvas.tsx` a byl načten.

Závěrečná kontrola výstupu: `file` a `sha256sum`. Builderův krok, změny náhledů, `.excalidraw` a generátoru nejsou součástí tohoto výstupu.
