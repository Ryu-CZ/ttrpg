# Revize 2 — Přirozený kopec

## Nálezy

1. **[hurts] U srázu pod věží končí některé vrstevnice v bílé ploše.** V obou náhledech je to nejlépe vidět na konci oblouku směrem k mostu. Mezi konci několika hnědých čar a nejbližším skalním tahem je viditelná mezera. Vrstevnice se ořezávají i podél spodního okraje skalní plochy, který je vykreslený jen přerušovanými tahy. Místy se tím ztrácí vazba konce vrstevnice na značku skalní stěny. [Detail v1](kontrola/oprava-1d/v1-sraz.png) · [Náhled v2](../../maps/svicov-plan-v2-etapa1-2-nahled.png) · [Ořez vrstevnic](../../maps/nastroje/draw.py#L159) · [Požadavek](../DECISIONS.md#L32)
2. **[minor] Vrstevnice zasahuje do popisku „stáje“.** V obou náhledech prochází tenká hnědá čára spodní částí slova u brány. Text zůstává čitelný. [Náhled v1](../../maps/svicov-plan-v1-jadro-nahled.png) · [Náhled v2](../../maps/svicov-plan-v2-etapa1-2-nahled.png)

V celých náhledech a dodaných výřezech jsem u mostu ani před bránou nenašel zjevný uzel vrstevnic. [Detail u mostu](kontrola/oprava-1d/v1-most-uzel.png)

## Nálezy z první revize

1. **Vyřešen.** Měření opravy 1a potvrdilo shodu H a H0 v pásu koryta v rámci tolerance na 391 421 vzorcích. Jižní úsek byl následně přeložen podle schválené varianty A. [Měření 1a](result.md#L201) · [Rozhodnutí o jižním úseku](../DECISIONS.md)
2. **Vyřešen.** Spodní hrana zdiva ve výřezu knihovny je oříznuta na −2,50 m. Kontrola shody vykazuje nulový přesah původního obrysu. [Detail paty](kontrola/oprava-1b/v2-vyrez-pata-detail-po.png) · [Kontrola shody](mereni/shoda.txt#L17)
3. **Vyřešen.** Na volné ploše předhradí za 2,5 m od osy cesty klesla nejvyšší změna na +0,145 kroku. Na všech 274 m² této plochy je změna v mezích. [Měření 1c](result.md#L271)
4. **Přijatelný podle rozhodnutí mastera.** Profil terasy byl výslovně vyřazen z oprav. [Rozhodnutí](../DECISIONS.md)
5. **Přijatelný podle rozhodnutí mastera.** U severovýchodního rohu je ve výřezu patrný těsný ohyb jedné vrstevnice. V celých náhledech obcházejí vrstevnice roh obloukem bez zjevného ostrého zlomu. [Výřez v2](kontrola/oprava-1c/v2-sv-roh-po.png) · [Rozsah opravy](fix-1c.md)
6. **Vyřešen.** Popisek „prevét z ochozu“ má po přesunu nulový počet průsečíků s vrstevnicemi. [Detail v2](kontrola/oprava-1b/v2-popisek-prevet-po.png) · [Měření 1b](result.md#L299)
7. **Vyřešen.** Samostatné vzorky H0 byly doplněny zpětně z původního generátoru uloženého v commitu `59a84bf`. [Vzorky H0](kontrola/vzorky-h0.csv) · [Postup odběru](kontrola/vzorky-h0.py)

## Most a příchod

V obou náhledech je čitelná varianta A. Řeka se proti proudu od mostu stáčí pod sráz věže. Příchozí od Voskovic musí přes úzký most, pak stoupá po východním rameni a před bránou mění směr. Poslední oblouk vede pod hradbou, kterou má příchozí po pravé ruce. Věž je blízko přechodu a z hradby lze přehlédnout závěr příchodu. Z hlediska obrany poloha i vedení cesty dávají smysl. [Varianta A](most.md) · [Náhled v1](../../maps/svicov-plan-v1-jadro-nahled.png) · [Náhled v2](../../maps/svicov-plan-v2-etapa1-2-nahled.png)

Rozměry mostovky přibližně 14 × 3 m a výška 7,25 m nad hladinou odpovídají proporcím zakresleného přechodu. Poloha pod věží se srázem proti proudu dává předpoklad pro zamýšlený výhled. Hodnocení vychází z půdorysů. Skutečné pohledové přímky po opravě 1d a založení opěr na nosné skále z nich potvrdit nelze. [Rozměry a předpoklady návrhu](most.md)

## Reprodukce

Spustil jsem [`overeni/regen.sh`](overeni/regen.sh) v dočasné kopii. Oba soubory Excalidraw i oba náhledy PNG se po regeneraci bajtově shodují s dodanými soubory. Začátky SHA-256 souhlasí s poslední tabulkou v [popisu výsledku](result.md#L314).

| Výstup | Excalidraw | Náhled PNG |
|---|---|---|
| v1 | `b86e5181fcac437e` | `d010c37492bd2157` |
| v2 | `2bf60835571a241f` | `30d48eaad5cd6d20` |
