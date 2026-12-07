# Rozdíly a pracovní odhady

Model je pracovní vizualizace. Nic níže nemění schválený výkres ani lore.

| Podklad | Co je v modelu a kde ještě nesedí |
|---|---|
| F / 2.1, G / 3.3, H / 3.4 | F je odhadovaný starší pohled; pro výšku ustoupeného patra a věžičky mají přednost G/H. Ve F nesedí vrcholy a část hradby je při překryvu skryta. V G/H sedí hlavní obrysy střech; lancety jsou hranatými otvory, chybí část spojovací lávky a profil krytého ochozu. Venkovní stupně jsou zjednodušené. |
| A / 3.1 | Střecha odpovídá obálkou. Založení je na terénu, ne podle schematického základu; nejsou modelovány vnitřní pas, podlahy ani krov. |
| J / 3.7, B / 3.6 | Střešní obrys a podloubí navazují na podklad. V J vystupuje nepřimaskovaná knihovna vlevo; část za věžičkou je v kresbě podaná schematicky. V B nesedí pata a uvnitř není dřevěná konstrukce ani podlaží. |
| K / 3.9 | Hřeben a hlavní objem Rychty odpovídají. Dílčí tvar přístavku, jeho okna, spodní okraj střechy a polovalba jsou zjednodušené. Věž je v podkladu záměrně zkrácená, v překryvu je vidět průběh její skutečné siluety. |
| L / 4.4, C / 4.2, D / 4.6 | Rozvinutý průmět L ukazuje odchylku výšky pultu u vjezdu a nesedící detaily vstupů a oken; T1 má správnou výšku, otvory nejsou všechny ve shodě. V řezu C/D je sklon a úroveň podhledu čitelné, ale liší se hrany štítu, průběh příkosu/paty i detaily u zadní zdi. Stálá tloušťka krytiny je ODHAD. |
| M / 4.7 | Ověřený překryv hlavního západního pohledu, nikoli dvou rozvinutých detailů čel. Pulty v modelu sledují skutečný různě široký půdorys; viditelná horní hrana se proto od jednoduchých obdélníků výkresu liší. Přesné stupně štítů a některé otvory chybějí; hlavy komínů jsou zjednodušené. Požární zeď používá dole půdorys b, nahoře rozšíření c. |
| Půdorys a terén | Střechy shora překrývají zdi; modré hrany střech v překryvu nelze měřit proti půdorysnému řezu zdivem. Paty jsou 0,35 m pod terénem (ODHAD, ne základová dokumentace). Koruna a příkos jsou modelované odlišnou metodou než ve schematických řezech. Cimbuří má převzatou výšku, ale rytmus je pracovní. |
| Most a skalní hrana | Mostovka má doložený půdorys a niveletu; tloušťka nosovky, objemy opěr a vodní pás jsou ODHAD. Terén je původní mřížka 008 po 0,24 m, bez přemodelování svahu. Po vyhlazení normál a vypnutí prostorového cavity se pravidelné pruhy podstatně ztlumily. Ostré zlomy a místní zuby na strmém břehu zůstávají; kontrola hran neodhalila otevřenou síť. |

Další hlavní modelovací volby: přibližné tloušťky zdiva tam, kde chybí plášť, jednoduché otvory bez ostění a rámů, náhradní výšky některých podružných prvků (obruba, zídky; viz `vysky.py`). Číselná kontrola zatím nevyhodnocuje všechny kontakty nad terénem ani nechtěné průniky.
