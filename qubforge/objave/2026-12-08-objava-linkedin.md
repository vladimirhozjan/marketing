# QubForge #3 · From idea to product

- Kanal: LinkedIn stran QubForge (Vladimir deli s svojega profila)
- Datum: ✅ objavljeno sre 9. 12. 2026 ob 10:14 (Vladimir); prvotni termin tor 8. 12. ob 8:30 je odpadel
- Tema: ✅ (Vladimir, pet 4. 12.) "How we build" brez AI: od prototipa do produkta; več časa je šlo za davčno-finančni del kot za jedro aplikacije
- Smer: ✅ (Vladimir, tor 8. 12.) objava kritizira evropsko in slovensko birokracijo, ki stoji pred ustvarjanjem in podjetništvom
- Ton: ✅ (Vladimir, tor 8. 12.) mehkejši, manj naštevanja, kaj vse je narobe z državo. DDV za 27 držav je bila lastna odločitev, da se s tem kasneje ne ukvarja več (pod pragom ni obvezen). Zaključek: brez tega dela tri mesece prej v produkciji, prej stranke in možnost zaslužka
- Vizual: ✅ (Vladimir, objavljeno sre 9. 12.) ena slika, temna QubForge (#0A0E1A, Inter): časovnica štirih faz kot vodoravni pasovi po dolžini (Foundations 4 · Core 5 · Money and tax 3 · Mobile 1), pas "Money and tax" poudarjen; brez imen ponudnikov. Objavljena slika: `qubforge/video/qubforge-03-timeline-1x1.png` (1200 × 1200, Claude, tor 8. 12.), vir `qubforge/video/src/timeline-source.html`. Alt besedilo: "Bar chart of four stages over thirteen months: Foundations 4 months, The core 5 months, Money and tax 3 months (highlighted), Mobile 1 month."
- Status: ✅ objavljeno sre 9. 12. 2026 ob 10:14 (Vladimir): https://www.linkedin.com/posts/qubforge_in-europe-a-small-company-meets-the-paperwork-activity-7536357610447511552-vZFN · besedilo osnutek 4 (Claude, tor 8. 12.), faze kot seznam z alinejami. Vladimir je objavo delil s svojega profila (sre 9. 12.). Alineja s stavkom "Two native apps took one month." popravljena v objavi (Vladimir, sre 9. 12.; preverjeno na javni strani)
- ✅ (Vladimir, pet 4. 12.) zgradba: ideja (s spletne strani) → uvodna faza → jedro → finance in davki → mobilne naprave; "has reached its full shape"; kratka pripomba, da evropske oblasti postavljajo podjetnikom veliko ovir
- Ocena iz git (Claude, pet 4. 12.; commiti wna_backend, wna_web, wna_deploy, wna_ios, wna_android): uvodna faza okt 2025–jan 2026 (~4 mes., malo commitov); jedro feb–jun 2026 (~5 mes., vrh feb–mar); finance in davki jul–sep 2026 (~3 mes.: v backendu jul 41/53, avg 21/26, sep 13/21 commitov o plačilih, računih, FURS, DDV; v webu avg 16/16), rep v okt–nov; zagon 8.–9. 10.; mobilne iOS 3. 11.–2. 12. in Android 13. 11.–1. 12. (~1 mes., 452 commitov). Prejšnja trditev "več časa kot jedro" iz gita ne drži (finance ~3 mes. proti jedru ~5 mes.), zato besedilo primerja s številkami mesecev
- ✅ meseci 4 · 5 · 3 · 1 (Vladimir, objavljeno sre 9. 12.; skupaj 13, v besedilu "thirteen months")
- ✅ (Vladimir, pet 4. 12.) WNA je prvi produkt in je pri koncu razvoja; ta del je temelj za nove produkte, ki prihajajo
- Dejstva v besedilu (Claude, preverjeno tor 8. 12.):
  - Davčno potrjevanje: račun, plačan z gotovino, potrdi FURS pred izdajo; obvezno od 2. 1. 2016 (ZDavPR), brez praga. Plačilo s kartico v spletni trgovini šteje kot gotovina (odgovor FURS 2016). Viri: https://www.gov.si/teme/davcni-postopek-in-davcno-potrjevanje-racunov/ · https://www.racunovodja.com/Clanek/8890
  - DDV po državi kupca je obvezen šele nad 10.000 € letne prodaje potrošnikom v drugih državah EU; pod pragom velja domači DDV. Besedilo praga ne omenja, ker je bila ureditev za 27 držav lastna odločitev. Vira: https://www.revenue.ie/en/vat/vat-on-services/electronic-services/vat-and-electronically-supplied-services/index.aspx · https://sede.agenciatributaria.gob.es/Sede/en_gb/iva/iva-comercio-electronico/iva-telecomunicaciones-servicios-electronicos.html
  - Predpostavka (objavljeno s tem stavkom, Vladimir, sre 9. 12.): trije meseci "Money and tax" vključujejo tudi običajno delo s plačili, zato besedilo pravi "Getting paid legally took three"

Pravila: brez pomišljajev, brez AI, brez cen, brez ponudnikov in infrastrukture, brez podpisa; "we"; brez primerjav z drugimi državami (ni preverjeno).

---

In Europe, a small company meets the paperwork before it meets its first customer.

At QubForge, it took us thirteen months to turn WhatsNextAction from an idea into a product.

- Foundations. Accounts, sync, the first screens. Four months.
- The core. Capture, clarify, projects, next actions, the weekly review. Five months.
- Money and tax. Payments, invoices, VAT, credit notes and refunds. Three months.
- Mobile. Native apps for iPhone and Android, with offline mode, widgets and watches. One month.

Two native apps took one month. Getting paid legally took three.

Part of that was our own choice. We set up VAT for all 27 EU countries from the start, so we never have to come back to it.

The rest comes with selling from Slovenia. Every invoice is confirmed by the tax office the moment it is issued, from the very first one.

A user sees none of it. We understand why the rules are there. Still, without that work we would have launched three months earlier, with customers and a chance to earn three months sooner.

That work is behind us now, and every product we build next will stand on it.

Try it free: whatsnextaction.com
