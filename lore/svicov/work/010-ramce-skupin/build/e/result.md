# 010c-2 — oprava po review-b2

[Výkres](po.excalidraw) · náhledy RS=0,6: [světlý](po-nahled.png), [tmavý](po-nahled-dark.png).

- **4.7, jižní čelo:** proti verzi před 010c (`44636bb0…2771`) pouze posun o 285,76 j. vpravo (odchylka nejvýše 0,04 j. vlivem zaokrouhlení). Okap je vlevo, vysoká hrana vpravo, osy oken 1,65 a 5,25 m od levého okraje. Průjezd má původní geometrii; severní čelo je beze změny.
- **D /4.6:** vlevo od osy by se celá dvojice vešla jen s písmenem příliš daleko od značky. Nad šipkou text procházel šrafou, proto je těsně pod hrotem napravo. Odstup od značky je 1,55 j. pro „D“ a 18,26 j. pro „/4.6“, od cizích textů nejméně 4 j. Kvůli tomuto odstupu se „sklad (etapa 3)“ posunul o 23 j. dolů. Značka samotná zůstala včetně konce na y −880.
- **4.4:** „Š1 schody do knih“ je pod osou dveří Š1, 14 j. od boxu „sklad“.

**Ověření:** 7110 prvků, shodná ID, pořadí a indexy. Diff proti HEAD mění jen 10 geometrických prvků jižního čela a čtyři textové boxy. Prvky náhledů a půdorysu jsou uvnitř rámů; nadpisy skupin a rejstřík beze změny. [Ověřovací skript](overeni.py) · [log](overeni.log) · [regrese v1–v3: rc 0](regrese.log). [Dva shodné SHA-256](otisky.txt): `e19d7e8620f5bb9b0fcbe3ff57b6f8a7cb63889e82cce2c593637d719aab7bd1`. [Postup sestavení](sestav.sh). Bez zápisu do `maps/`, změny README či commitu.

**Výřezy RS=1,2:** 4.7 jižní čelo [před 010c](vyrez-47-jih-pred-010c.png) / [po](vyrez-47-jih-po.png) · [mapa u D](vyrez-D-jih.png) · [popisky 4.4](vyrez-44-popisky.png).
