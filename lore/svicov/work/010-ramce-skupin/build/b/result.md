# 010a-2 — opravy po review

[Výkres](po.excalidraw) · [světlý náhled](po-nahled.png) · [tmavý náhled](po-nahled-dark.png) (RS=0,6; 4870 × 6836 px).

- **H1:** V 3.5 je „D. Řez schodištěm věžičky“ ve velikosti 14,4. Původní „C. rozvinutý řez…“ zůstal; odkazy na sloučenou část j v návrhu nyní uvádějí D.
- **H2:** Věžička včetně j je na x=3856 (+56 j.), SZ křídlo a Rychta na x=5476 (+112 j.), Knihovna beze změny. Rám etapy 3 má šířku 4908 j.; obal plátna je (−992, −4528)–(7064, 6805).
- **M3:** „Detail stájí“ má velikost 14,4, stejnou horní hranu a ve výřezu zůstává čitelně nad kresbou.
- **M4:** README doplněno na obou místech; vydaný hash `a16d8bee…e563` zůstal.
- **M1:** Odhad 0,55 × velikost zůstal, protože v repozitáři není dostupný soubor písma pro font 5. Ve výřezu z rsvg je pravá mezera stále širší než levá, čára ale do nadpisu nezasahuje.

Výřezy RS=1,2: [nadpis etapy 3](vyrez-nadpis-3.png) · [část D v k](vyrez-k-cast-d.png) · [detail stájí v d](vyrez-d-detail-staji.png).

## Ověření

- [Skript](overeni.py) a [log](overeni.log): 7026 prvků, unikátní ID, přísně vzestupné indexy. Všech 1567 prvků mapy a legendy je beze změny. Vůči vydané v4 se prvky liší jen v požadovaných úpravách.
- Skupinové rámy mají mezery ≥128 j., podskupiny 112 j. včetně Knihovna | Věžička | SZ křídlo, mezi náhledy je minimum 56 j.
- [Regrese](regrese.log): `regrese-a.sh` skončil s rc 0; devět souborů v1–v3 se shoduje s vydanými soubory i s referenčními otisky.
- Dvě sestavení z `work/008-teren-sever/build/teren-s.excalidraw` byla bajtově shodná: [SHA-256](otisky.txt) `75ec0a62dc51fcdfc484b256b9f5a6fcbd9f54999817fe296c7032074bb93612`.
- Pro sloučení je připravený [upravený modul](etapa4_rozlozeni.py), použitý místo vydaného v dočasné sestavě. V `maps/` se změnil jen README ([kontrolní otisky](mapy-pred.sha256)); bez commitu.
