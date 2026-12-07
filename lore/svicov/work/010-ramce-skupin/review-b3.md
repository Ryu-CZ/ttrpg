# Review 010-b3 — opravy z review-b2

Zkoumáno: HEAD `69a69d8`, v4 sha `e19d7e86…7bd1`, proti `46c15a7c…6b1e`; jižní čelo i proti `44636bb0…`. Výsledek: **0 blocking, 0 hurts, 0 minor**. Nic jsem neopravoval.

## B1 — jižní čelo 4.7: opraveno

- Všech 11 prvků (včetně popisku) je proti `44636bb0` posunuto o stejných (+285,8; 0), tvary beze změny.
- Nízký okap je vlevo (západ), vysoká hrana pultu vpravo (východ). To odpovídá pádu pultů do předhradí.
- Osy oken jsou 1,65 a 5,25 m od levé hrany, jako v půdorysu (`e4c_gs`, měřeno od západu). Střed průjezdu je 2,9 m od levé hrany, stejně jako ve verzi před 010c.
- Řez D–D (4.6) to nepotvrzuje ani nevyvrací pro samotné čelo: je to podélný řez jiným křídlem. Jeho popisek uvádí stejný směr („Pult 30° k západu“).
- Severní čelo se nezměnilo.

## H1 — jižní D /4.6: opraveno

- „D“ je 1,6 j. od hrotu své značky, vpravo pod ním, a čte se s ní.
- Žádný text se nekryje: D–„sklad (etapa 3)“ 4,0 j., D–„větrání nahoře“ 7,8 j.
- „sklad (etapa 3)“ je o 23 j. níž, pořád uprostřed skladu. K „schody do knih“ zbývají 4 j.; na pohled se čtou jako dva štítky, liší se velikostí a odkazová čára vede od spodního ke schodišti.
- „/4.6“ je těsně u líce východní podpory (box 0,2 j.), v rastru se čáry nedotýká.
- Konec značky zůstal na y −880.

## m1 — popisek Š1: opraveno

Střed popisku i dveří Š1 je x 4781,4. S popiskem „sklad“ (o řádek výš) ani s „průvlak“ nekoliduje.

## Ostatní

- **Diff:** 7110 prvků, ID, pořadí a indexy beze změny. Změnilo se jen 14 prvků: 10 prvků jižního čela (popisek zůstal), 2 prvky značky D, `e3-sklad-t` a `e4-pohled-dvur-sachta-t`.
- **Rámy:** v 4.4 a 4.7 okraj aspoň 36 j.
- **Regenerace:** dvakrát `e19d7e86…7bd1`, shodné s `maps/`. `regrese-a.sh` rc 0. README má nový hash. Rerender PNG RS=0,6 světlý i tmavý je bajtově shodný.
- **Zrak:** jižní čelo, značka D a popisek Š1, světlý i tmavý režim (RS=1,2, u D navíc zvětšený výřez).

m2 z review-b2 (hrot přes líce přizdívky) nebylo v rozsahu této kontroly; značka se neposouvala.
