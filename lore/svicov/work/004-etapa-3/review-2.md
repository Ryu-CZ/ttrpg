# Etapa 3 — revize 2

Posouzen commit `6458a8373d6e1c35b0b05579335ad31385062646`. Jen zjevné vady podle briefu; terén a odtok nejsou předmětem posouzení.

## Nálezy

1. **[blocking] Přístup z věžičky do mezipatra SZ křídla není dořešený.** V půdorysu je nový otvor +3,8, ale chybí podlaha krátkého průchodu mezi dříkem a čelem i její podepření. Není doložená podesta ve věžičce pro dva vstupy ve stejné výšce a její podchozí výška; nový otvor se navíc v půdorysu překrývá se vstupem z nádvoří pod ním, jehož výška není určena. Pouhý otvor a šířka 0,90 m proto neprokazují souvislou průchozí trasu. Viz `kontrola/r3-R1R/mezipatro-dvere.png`, `r3/R1-1c.md` (Otevřené 1–3) a `r3/R1-2.md` (bod 3). Je třeba doložit návaznost podest, podlah a světlých výšek; netvrdím, že je řešení fyzicky nemožné.
2. **[hurts] Pohledy si odporují v jižním štítu knihovny.** `kontrola/r3-R1R/pohled-prijimna.png` ukazuje zachovaný štít do +14,6 před ustoupeným patrem, zatímco `okno-c.png` ukazuje v témže místě jen zeď do +8,6 a nad ní patro. Podle `r3/R1-9.md` se navíc původní štít v plné tloušťce prolíná s patrem o 0,38 m; ztenčení štítu ani posunutí patra není vyřešeno. Nelze podle obou pohledů určit výslednou podobu ani návaznost konstrukcí.
3. **[hurts] Uzavření čela SZ křídla zasahuje mimo zakreslenou střechu.** Výplně odstranily oba původní průchozí otvory, ale část výplně u podpory o ploše asi 0,90 m² leží mimo obrys střechy. `r3/R1-2.md`, bod 1, uvádí potřebu rozšířit střechu nebo změnit dispozici; `kontrola/r3-R1R/celo-plan.png` a `celo-pohled.png` tak nepopisují tutéž dokončenou konstrukci.
4. **[minor] Kontrola v Excalidraw zůstává otevřená.** Revize 1, nález 9: `r3/R1R.md` výslovně potvrzuje pouze světlé SVG/PNG, nikoli zobrazení v aplikaci. Je tedy ověřena čitelnost náhledů, nikoli vykreslení a textová pole v Excalidraw.

## Stav nálezů revize 1

1. Opraven přístup z ochozu +7 do věžičky a dále do patra knihovny: sedm stupňů, otvor a výměny v `rez-schody.png`, návaznost podest v `trasa-naert.png`. Hrdlo 0,92–0,93 m namísto 1,00 m přijal master pro minimum 0,90 m (`r3/R1-1b-1.md`, `r3/R1R.md`). Výšky jsou doloženy kótami otvorů, nikoli úplným prostorovým modelem.
2. Oba otvory uzavřeny výplněmi od +3,8; viz však nový nález 3.
3. Obě okna v řezu B–B proříznuta: `okno-q.png`, `okno-w.png`; shoda os a výšek doložena v `r3/R1R.md`.
4. Popisky studny a věže jsou neutrální (`studna.png`, `okno-t.png`); staré znění je uvedeno v neveřejných pracovních poznámkách. Ve veřejném výkresu jsem požadované neveřejné údaje nezjistil.
5. Původní schodiště nahrazuje schodiště v Přijímně; původní zúžený nástup tím zanikl (`r3/H1d.md`, `r3/HR-3.md`).
6. Pás sálu za štítem zakryt nižším pultem (`pult-plan.png`, `pult-rez.png`, `pult-pohled.png`). Odtok neposuzuji.
7. Popisky štítu a jejich odkazy jsou ve výřezech `okno-v.png` a `okno-c.png` čitelné. Nový popisek chrliče leží blízko popisku podesty, ale v náhledu se nepřekrývají.
8. Odkaz v plánu vede na pohled SZ křídla a staré okénko je označeno jako etapa 2 (`odkaz-plan.png`, `pohled-etapa2.png`).
9. Nevyřešeno: viz nález 4.

## Ostatní kontrola

Přijímna vyplňuje zamýšlené průčelí, má přízemí a podlaží +3,8 a +7,0, kamna, vnitřní schodiště a lávku k věži. Řez a pohled ukazují nižší obal N2. SZ křídlo má otevřené nižší podloubí, mezipatro a patro, čtyři pole a pět opěráků; porovnané osy a okna řezu a pohledu odpovídají. Trasa Přijímnou a trasa ochoz–věžička–patro knihovny jsou v návrhu zakresleny; ověření úplné prostorové průchodnosti mezipatra chybí podle nálezu 1. Výřezy a hlavní popisky se při kontrole náhledů nepřekrývají. Přesná statika a jemné číselné odchylky nejsou předmětem tohoto review.

Nezávisle jsem podle příkazů v README a `result.md` vygeneroval nový terén, v1, v2 a dvě kopie v3 v `/tmp`. Excalidraw i světlé PNG v1 a v2 souhlasí bajtově s předanými soubory a SHA-256 v README. Obě v3 jsou v obou formátech totožné s předanými výstupy: Excalidraw `e9ba1ba4e13f8960d460d48d56cd58cfc2a5a029e0ed3aa11986707b475bc5de`, PNG `4084d3ec9e98c29dbd871c6ef91d8b173d757a7a1bdd4e59d2e245558c4f1b60`.
