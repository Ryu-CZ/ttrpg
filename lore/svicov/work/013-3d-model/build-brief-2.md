# 013-2 — opravy po review-1 (builder)

Čti `work/013-3d-model/review-1.md` celé. `brief.md` platí. Oprav **všechny blocking a hurts**, minor kde je to levné.
Pořadí:
A. **Nejdřív smyčka (B1, B6, H10):** očekávané obrysy a kóty čti nezávisle z prvků v4 excalidraw (podle ID) / textu kót, měř na hotové síti (ne ze stejné proměnné, kterou se stavělo); seznam povinných objektů; test visících těles, průniků (hradba×věž, cimbuří×okna, střecha×fasáda) a mezer zeď–střecha / chybějících stěn (paprsky). `model3d/test-smycky.sh`: rozbité kopie z tabulky B1 + díra ve zdi musí všechny dát rc≠0; dej jeho výpis do result. Otvory vyplň tmavou zapuštěnou deskou, ať jsou vidět v překryvech. Pohledy z výšky očí zaměř tak, aby ukazovaly hrad; neutrální světlo bez hnědého tónu.
B. Pak opravy tvaru v pořadí oddílu „10 oprav“ review.
Po A i B si výstupy sám prohlédni zblízka. Do result: tabulka nález → opraveno / neopraveno (proč). Nic v `maps/`, necommituj. Na konci `herdr agent prompt master 'builder: 013-2 hotovo, …'`.
