# 014 + 014b — review 1 (jedno kolo, 8. 12.)

**Verdikt: nepřijímat.** 014b vytvořila skálu uvnitř nádvoří a tři kontroly (1, 2, 3) měří i vnitřní líc hradeb.
★ = pět oprav pro zbývající kolo. Pracnost: S < 1 h, M 1–3 h, L > 3 h (odhad).

## Blocking

1. ★ **Nádvoří je zasypané skalními hrboly** — `out/nadvori.png` proti verzi z commitu 0114a25 (rovný dvůr). Hrboly stojí u arkád, u schodů a v pravém rohu.
   Zadání: „nádvoří beze změny“. Příčina: `skala.py` `outline` není vyplněný půdorys, ale prstenec C (plocha 307 m², obvod 323 m; vyplněný má 1 215 m², obvod 147 m), takže dvůr je „outside“.
   Uvnitř jádra je asi 185 m² (z 908 m², včetně ploch pod stavbami) zvednuto o víc než 0,5 m proti 014. Žádná kontrola to nehlídá.
   Oprava: uzavřít mezeru u brány a vyplnit obrys (stačí `buffer(2).buffer(-2)`), přidat kontrolu „uvnitř jádra Z = 014“. **S–M**
2. ★ **Spojka předhradím je neprůjezdná:** terén leží 0,88 m nad vozovkou v ose (26,4; 3,8) i na obou krajích (podm. 5, mez 0,10 m).
   Od kola 2 beze změny. Oprava: vyříznout koridor `ward_profile` až po všech úpravách skály. **S**
3. ★ **Pohled od řeky zakrývá obří hladká stěna** přes pravou polovinu (`out/reka-zapad.png`). V 014 tam byla členitá skála a hrad na ostrohu, kamera se nezměnila.
   Zhoršení proti feedbacku 4; `result-skala.md` to zmírňuje na „cloní část stěny“. Oprava: najít, který zásah (násyp trasy nebo břeh) hmotu zvedl, a vrátit nebo rozlámat ji. **M**
4. ★ **„Sud“ a hladké bubliny skály:** vpravo od hradu v `udoli-jv` a `pred-mostem` stojí hladký šedý válec s rovným temenem, vlevo dole hladké čelo nad řekou.
   Je to nejnápadnější umělý tvar v pohledu, proti feedbacku 1 a 5. Oprava: omezit výšku, rozlámat šumem, obrůst lesem. **M**
5. ★ **Západní stěna je stále „roztavený vosk“** (`out/protisvah.png`: svislé žlaby po celé výšce; Strečno 03 má bloky, police a zeleň).
   Podm. 7: stupně 1/0/1 (mez ≥ 3), úsek 21,8 m. Feedback 4 nesplněn. Oprava: vodorovné lavice 1–4 m se stromy, méně svislého šumu. **L**
6. **Horní meze u líce** (podm. 3): +1,92 m v (−11,8; 12,6), pod prevétem +1,76 m. Maximum je na vnějším líci, ne ve dvoře.
   Oprava spolu s č. 1: mez aplikovat po obnově krytí pat, pod prevétem krýt základ jinak než terénem. **S–M**
7. **Styky c1–c10** (podm. 10): v `out/c4.png`, `c5.png` zubatý terén a díra k líci, v `c1`, `c8`, `c9` hladké „těsto“ a svislé stěny přes opěry a nízkou zeď.
   Část zmizí s č. 1; zbytek znovu prohlédnout. **M**
8. **Terasa a ostatní podmínky:** podm. 6: plocha 189,9 m² leží v x 152–164, y −7–18, z ≈ −46 a žádné ze 4 kol ji nezměnilo. **S**
   Podm. 8: stromy u 34 % pat (mez 50 %). **S**. Podm. 4: 5 z 56 výplní pod 2 m, nejhůř −4,48 m (čítárna). **M**

## Kontroly: měří to, co tvrdí? (`kontrola_skaly.py`, `povrch.py`)

9. **Podm. 1 a 2 — ne.** Ze vzorků leží 76 ze 139 uvnitř jádra. Jen vnější líc: odhalení medián 6,92 m, min. 5,31 m (projde),
   ale styk se skálou **77,8 %**, mez 40–70 % → hlášené „OK 69,8 %“ je ve skutečnosti **nesplněno**. Opravit s č. 1 a doladit. **S**
10. **Podm. 3 — částečně.** `limits` zahrnuje i dvůr. „Min. sklon pod prevétem 0,0°“ je minimum ze všech uzlů pásu, ne sklon líce; nic neříká. Měřit spádnicí od líce. **S**
11. **Podm. 4 — neprokazuje.** Směr ven se bere z chybného `outline`, vstupy se vyřazují podle názvů. Chce seznam oken s normálami. **M**
12. **Podm. 9 — kontrola je tautologie:** `podlozi.py` chráněné sítě nejdřív přepíše referencí a pak je s ní porovná.
    Výsledek ale platí: nezávisle porovnáno 284 sítí 014 × 014b, 0 rozdílů. Porovnávat před přepsáním. **S**
13. **Podm. 7** (zlom = skok sklonu 0,16 na 0,25 m) projde i šum; limit 20 m tím nic nezaručí. Počet stupňů je použitelný. **S**
14. **Podm. 10** v `kontroly.txt` nemá žádný výsledek, jen odkaz. **Podm. 12** hlásí „OK 12 cesta“, ale sklon mezi rameny a zářezy/násypy neprošly.
    „Mezi rameny“ se navíc měří v konvexním obalu celé trasy včetně hradu a rampy; 82,8° v (64,5; 1,3) není mezi rameny. Měřit pás mezi rameny a zvlášť svahy zářezů. **S**

## Hurts

15. `out/krajina.png` ořezává trasu: severní obrat u (207; 137) není vidět, takže přehled cestu neověřuje. Rozšířit záběr. **S**
16. Trasa: 707 m a 3 obraty vyhovují; závěrečná přímá je 59 m (cíl 30–40) a přichází od JJZ, ne od SSZ. Rozpor se zadáním má rozhodnout master. **—**
17. U rampy k G1 zůstává hluboký zářez s hladkými téměř svislými stěnami (`out/prehled.png`, SV a JV). Opěrná zeď nebo 45°. **M**
18. Les: JV svah je rovnoměrný rastr na hladkém podkladu a pod holou stěnou chybí porost; na Oravě 06 jde hustě až ke skále. **M**

## Minor

19. `srovnani.png` má rozbitou diakritiku v popiscích (čtverečky). **S**
20. `srovnani-skala.png`: `c6` (záběr z příkopu) se s fotkou Strečna porovnat nedá; chybí kamera na patu zdi zvenku. **S**
21. `pred-mostem`: opěrka u řeky vypadá jako bílá deska položená v trávě. **S**
22. GLB 29,39 MB z limitu 30 MB: další členění stěny narazí na mez. **—**

## Ověřeno v pořádku

- `maps/` a `ARCHITECTURE.md` beze změny od stavu před 014; stavební sítě 014b shodné s 014 (viz č. 12).
- `--teren=008` i `--teren=014` (`--kontrola`, v kopii): rc 0, SHA256 shodné s uloženými (`2af72aad…`, `0ebcda3a…`).
- Zbytky 013: zhoršilo se jen nádvoří (č. 1) a styky pat (č. 7). Čas plného kola (53 s) jsem nepřeměřoval.
