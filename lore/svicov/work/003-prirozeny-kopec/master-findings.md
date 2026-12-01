# Nálezy mastera na vysoké úrovni (30. 11. 2026, po stavbě 001)

Sonda `South.H()` po 40 j. přes celý list (work/001-potok-jih/overeni/model.py). Uživatel chce kontrolovat nelogičnosti na vysoké úrovni; tyto patří do návrhu 003 (celkový tvar kopce a údolí).

1. **Terén pod úrovní řeky mimo koryto.** Východně a severovýchodně od hradu (x ≥ 260, y −460 až 140) klesá terén na −10 až −19, sever kolem (−20; −460) na −10. Řeka je přitom −7 až −7,6 a odtéká na jihovýchodě. Voda by tekla tam, ne do řeky; svah by musel mít jiný odvod. Na plánu to není vidět jen proto, že se vrstevnice pod −7 nekreslí (`lmin=-7`). Navrhnout: řeka je nejnižší linie údolí, všechny svahy k ní spadají (nebo do přítoku, který do ní ústí a je zakreslený). Kontrola: žádný bod mapy mimo koryto pod místní hladinou, vrstevnice nikde neuzavírají prohlubeň.
2. **Protější terasa je dokonale vodorovná rovina v úrovni 0** po celé délce západní i jižní řeky (asi 100 m), zatímco řeka klesá. Skutečná terasa klesá spolu s údolím po proudu a není přesně rovná. Navrhnout mírný spád po proudu a drobné zvlnění, aniž by se změnila výška u opěry mostu (0).
3. **Hradní kopec vs. údolí:** jihovýchodně od stájí (x 260–420, y 180–340) je na hradní straně rovina −6, jen 1 krok nad řekou. Rozhodnout, zda to je niva na vnitřní straně meandru (pak logická, ale v dosahu povodní: nic tam nestavět) nebo ji zvednout.
4. Pravý úhel věž–zeď a kopírování lomů hradby: viz brief, body 1–3.
