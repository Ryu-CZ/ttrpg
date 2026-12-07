# 012-2 — opravy po prvním review

[Pracovní v4](po.excalidraw) · náhledy RS 0,6: [světlý](po-nahled.png) / [tmavý](po-nahled-dark.png) · [výřezy RS 1,2](vyrezy/)

- **H1, M6:** legenda uvádí „půdorys ≙ 1 : 100; řezy a pohledy mají vlastní měřítka“, skupina nese jen nadpis „Půdorys“. Mezera v čáře odpovídá novému nadpisu. V README nástrojů opraveno měřítko a odstraněn zastaralý popis rozložení.
- **H2:** vzorky zdiva mají rozteč jako v půdorysu (16,8 j., u svislých šraf etapy 4 14,4 j.). Všechny čáry zůstávají uvnitř obdélníků. Mladší zdivo má hustší šikmé šrafy a uzavřený obrys, hrázdění řidší vzpěry mezi dvěma linkami. [Legenda](vyrezy/legenda.png)
- **M1:** odstraněn pouze útržek `vrst--3-10-0`, pokračování `vrst--3-10-0-o2` zůstalo. [Horní ořez](vyrezy/horni-orez.png)
- **Rejstřík:** vpravo od Etapy 2, řádky i nadpis velikosti 40, mezi etapami zvětšená mezera. Samostatný tenký šedý rám s nadpisem v čáře jsem ponechal: odděluje seznam od sousedních výkresů a drží jejich styl. Rám má od sousedních etap odstup 132 a 136 j. [Rejstřík](vyrezy/rejstrik.png)
- M2–M5 jinak beze změny. Vydaná v4 v `maps/` nedotčena, bez commitu.

## Ověření

[Regrese v1–v3](regrese.log) **rc 0**. Dva exporty v4 byly bajtově shodné, SHA-256 `b7f01574bc67d1cdb8990c4c1b7996ccda460f3b9096ae56c4b85e533a283959` ([otisky](sha256.txt)). [Kontrola](overeni.py) ([log](overeni.log)): 7 120 jedinečných ID, přísně vzestupné indexy, všechny náhledové prvky přesně shodné s předchozí v4, žádné nové kolize textů. Vizuální kontrola z výřezů `render.py`, nikoli nativního Excalidraw.
