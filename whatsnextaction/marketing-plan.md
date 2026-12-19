# WhatsNextAction — marketinški plan

> Zadnja sprememba: 2026-10-20 (v5: stanje po zagonu)
> Legenda: ✅ odločeno (Vladimir) · 📝 predlog Claude (v pregledu) · ⬜ še ni definirano
> Ritem z drugima tokovoma: `../CLAUDE.md` (Strategija) · Arhiv (zagonsko zaporedje, kritični pregled 9. 9.): `../arhiv/`

## 1. Produkt in ponudba vrednosti ✅

**Ime:** WhatsNextAction (kratko WNA) · **Spletna stran:** whatsnextaction.com · **Lastnik:** QubForge d.o.o.

**Kaj je:** Spletna aplikacija za osebno produktivnost, zgrajena od temeljev okoli metodologije Getting Things Done (GTD) Davida Allena. Nič več, nič manj. **Projektirana za mobilne platforme** (mobile-first web); **native aplikacije načrtovane v 2–3 mesecih** (~nov–dec 2026).

**Problem, ki ga rešuje:** Ljudje nosijo preveč stvari v glavi — naloge, ideje, obveznosti, čakanja na druge — in nimajo sistema, ki bi mu zaupali. Obstoječe aplikacije so ali prezapletene, ali preveč preproste, ali pa GTD obravnavajo kot dodatek in ne kot temelj.

**Obljuba (s strani):** *Stress-Free Productivity — with a system you can trust.*

**Kako deluje (pet korakov = struktura aplikacije):**
1. **Capture** — vse iz glave v Inbox, brez filtriranja.
2. **Clarify** — voden čarovnik: je stvar izvedljiva? kaj je naslednji korak?
3. **Organize** — Next Actions, Projects, Calendar, Waiting For, Someday/Maybe, Reference.
4. **Reflect** — voden tedenski pregled (Weekly Review).
5. **Engage** — delo iz seznama Next Actions z mirno glavo.

**Ključne funkcije:** Inbox · Next Actions · Projects · Waiting For · Someday/Maybe · Calendar · Weekly Review (voden) · Context tags (@computer, @phone, @errands) · Reference files · ponavljajoče se akcije (Pro) · sinhronizacija med napravami.

**Razlikovanje:**
- *Methodology-driven:* GTD ni dodatek, ampak arhitektura aplikacije. Voden Clarify in Weekly Review sta tisto, česar generični task-managerji nimajo.
- *Minimalizem:* nič, česar GTD ne potrebuje.
- *Ustanovitelj = uporabnik:* zgrajeno iz lastne frustracije z obstoječimi orodji (zgodba "Why I Built This" na strani).

**Cenik (s strani, 7. 9. 2026):**
| Paket | Cena | Ključne omejitve |
|---|---|---|
| Free | 0 € | do 7 projektov, 10 tagov, reference samo za ogled, 50 MB |
| Pro | 9 €/mes (81 €/leto) | neomejeno, ponavljajoče akcije, polne reference, 250 MB |
| Team | 14 €/uporabnik/mes (126 €/leto) | kot Pro + delegiranje v ekipi, 1 GB/uporabnika |

Stanje 7. 9.: Free "Coming soon", Pro/Team "Contact Us". Od zagona 8. 10. samopostrežna registracija in samopostrežen nakup Pro in Team ✅ (delujoč nakup je bil pogoj za zagon; Vladimir, 20. 10.).

**Beta:** ~15 beta uporabnikov; množično mail obveščanje je implementirano. ✅

**Opombe Claude (za preverjanje) 📝:**
- "GTD®" / "Getting Things Done®" sta registrirani znamki David Allen Company → v vsebinah *"built around the GTD methodology"*, nikoli namig na uradno povezavo, nikoli "GTD app" kot ime produkta.
- `https://www.whatsnextaction.com` (z www) vrača napako SSL certifikata; gola domena deluje.

## 2. Ciljni trg in persone ✅

**Strateška odločitev:** prvi uporabniki so ljudje, ki GTD **še ne poznajo**. Proti GTD veteranom (OmniFocus, Nirvana, Todoist z GTD predlogo, Things) WNA v tem trenutku ni konkurenčen — te publike ne lovimo.

**Posledice:**
- V videih **ne vodimo s "GTD"**, ampak z bolečino: polna glava, pozabljene stvari. GTD se pojavi šele kot *"there's a proven method behind this"*.
- Žargon (Next Actions, Waiting For, Someday/Maybe, Weekly Review) v videih **prevajamo v vsakdanji jezik**. Aplikacija obdrži GTD imena, marketing ne.
- Pristajalna stran je danes napisana za GTD poznavalce (📝 pred zagonom prvi zaslon za novince).

### Primarni personi — A in B enakovredno ✅
Isti videi nagovarjajo obe; ton se izmenjuje. Po 4–6 tednih pogledamo, katera se odziva.

**A — "Preobremenjena Maja", 32–45, strokovnjak/-inja v službi + družina.** Vse v glavi, nekaj v Notes, nekaj na listkih. Je že poskusila Todoist/Notion — opustila po 3 tednih. Sprožilec: pozabljena stvar, ki je bolela. Kupi mir. Hitro preraste Free → naravni Pro kupec. Kje je: Instagram, LinkedIn, YouTube. Sporočilo: *"You don't need more discipline. You need a system you can trust."*

**B — "Ambiciozni Luka", 22–30, mladi profesionalec / podiplomec / freelancer.** Konzumira produktivnostne vsebine, preizkuša aplikacije, rad ima sisteme. Problem: preveč vhodov, premalo jasnosti o naslednjem koraku. Kupi občutek nadzora + minimalizem. Kje je: TikTok, YouTube Shorts, Instagram. Sporočilo: *"Everything in your head has a next action. The app helps you find it."*

### Sekundarna persona (faza 2, Team paket)
**C — vodja majhne ekipe (3–15 ljudi)**, ki delegira in izgublja pregled. Vstopna točka: Waiting For + delegiranje. Kanal: LinkedIn. Nagovarjamo, ko je B2C zagon stabilen.

### Anti-persona (namenoma ne)
GTD veterani z izdelanim sistemom; ljudje, ki iščejo "AI, ki bo delal namesto mene".

**Jezik:** vse vsebine samo v angleščini. ✅

## 3. Pozicioniranje in sporočila ✅

**Pozicijska izjava (interna):**
> Za ljudi, ki imajo preveč stvari v glavi in so že opustili vsaj eno "to-do" aplikacijo, je WhatsNextAction sistem za mirno glavo, ki ti za vsako stvar pove naslednji korak — ker ni še en seznam, ampak preverjena metoda, vgrajena v aplikacijo.

**Kategorija:** ne "task manager", ampak **"a system you can trust"** — mir, ne produktivnost.

**Tri jedrna sporočila (vsak video nosi natanko eno):**
1. **Vse iz glave.** *"Your head is for having ideas, not holding them."* → Capture/Inbox.
2. **Vsaka stvar ima naslednji korak.** *"Stuck? You don't need motivation — you need the next action."* → Clarify/Next Actions. Ime produkta je dobesedno to sporočilo.
3. **Sistem, ne disciplina.** *"You didn't fail the app. The app had no system."* → Weekly Review, Waiting For.

**Dokaz kredibilnosti (ne vodimo z njim):** "built on a method millions have used for 20+ years".

**Glas in ton:** miren, prvoosebni, inženirsko iskren. Brez hype-a, brez "10x", brez klicajev.

**Nikoli ne rečemo:** "AI-powered", "revolutionary", "the last app you'll ever need", "official GTD app", "GTD®" kot ime produkta.

**Tagline:** vodilni **(c) *Know your next action.*** — profili, napoved zagona, pristajalna stran. (a) *Stress-Free Productivity. With a system you can trust.* in (b) *Get it out of your head.* izmenično kot hook/zaključek videov: sporočilo 1 → (b), sporočilo 2 → (c), sporočilo 3 → (a).

## 4. Konkurenca in razlikovanje 📝

Ker ciljamo novince, **glavni konkurent ni aplikacija, ampak "nič"**: glava, Apple Notes, listki, zvezdice v mailu. Videi nikoli ne primerjajo WNA z drugo aplikacijo — primerjajo *kaos* s *sistemom*.

| Skupina | Predstavniki | Kje WNA zmaga | Kje WNA (še) izgubi |
|---|---|---|---|
| Generični task-managerji | Todoist, TickTick, MS To Do, Apple Reminders | vodena metoda brez nastavljanja | integracije, zrelost, radodarni Free paketi |
| "Premium" osebni | Things 3, Sunsama, Akiflow | cross-platform, cenejše | dizajnerska dovršenost |
| GTD-native | Nirvana, OmniFocus, FacileThings, Everdo | preprostost za novinca, Team paket | globina za veterane (zato jih ne ciljamo) |
| Vse-v-enem | Notion, Obsidian | nič za zgraditi, deluje prvi dan | fleksibilnost |

**Razlikovalna os:** (1) metoda vgrajena, ne priložena; (2) nič za nastaviti; (3) ustanovitelj-uporabnik z lastnim glasom.
**Ne trdimo**, da smo "boljši od Todoista"; konkurentov v videih ne omenjamo po imenu.

## 5. Cilji (KPI) ⬜

📝 Predlog ciljev in vzvodov do 10. 1. 2027: `plan-rasti-do-novega-leta.md` (13. 11.).
Ni definirano. 📝 Predlog Claude: pravi KPI se postavijo po januarskem vrhu (konec februarja 2027) na podlagi resničnih številk; do takrat vodilni kazalniki iz pogl. 11. Za leto 1 je pravi cilj aktivacija novincev (prvi teden vnese stvari, naredi Weekly Review), ne prihodek.

## 6. Kanali in taktike ✅

**Načelo:** izključno socialni marketing, brez plačanih oglasov. **X/Twitter izpuščen** (odločeno 9. 9.).

**Profili:** YouTube youtube.com/@WhatsNextAction (16. 9. 2026) · Instagram instagram.com/whatsnextaction (17. 9. 2026) · TikTok tiktok.com/@whatsnextaction (18. 9. 2026, Verified Business Account) · X x.com/whatsnextaction (18. 9. 2026, samo rezervacija, brez objav).

### Primarne platforme (petkov video)
| Platforma | Vloga | Opombe |
|---|---|---|
| **YouTube Shorts** | dolgoročno odkrivanje (iskanje + feed) | naslovi s ključnimi besedami; isti kanal kasneje daljše vsebine |
| **TikTok** | doseg za nov račun brez sledilcev | 7–20 s, hook v prvi sekundi, tekst na zaslonu |
| **Instagram Reels** | doseg + vizitka produkta | ista datoteka; profil s highlights |
| **LinkedIn** | pretvorba v Pro/Team | WNA videi gredo na stran QubForge (od Capture 16. 10.); ni ločene WNA strani; Vladimirjev osebni profil WNA ne prodaja |

**Nabor po objavi ✅:** en video tedensko, nabor platform zožan glede na to, komu je objava namenjena — ne vse povsod. (📝 A → LinkedIn + Instagram; B → TikTok + Shorts + Instagram; oba → vse štiri.) **Revizija 7. 12. ✅ (Vladimir):** nič ne zožamo, vsi videi gredo na vse štiri; zožanje prihrani le nekaj minut objave, TikTok nosi ~¾ dosega.

### Sekundarno (samo ob zagonih) 📝
Product Hunt (ob native zagonu).

**Reddit ✅ ne (Vladimir, 9. 10.):** r/gtd so GTD veterani (ni ciljna skupina), r/productivity in FB skupine brišejo promocijo, nov račun zahteva tedne sodelovanja. Ponovno pretehtati pri reviziji 7. 12. **Revizija 7. 12. ✅ (Vladimir): Reddit da, v polnem obsegu** za novoletni val: r/productivity, r/getdisciplined, r/ClaudeAI, r/mcp; osebni račun, do novega leta 2–3 koristni komentarji na teden brez omembe WNA, prva omemba WNA okoli novega leta (koraki v `registri-in-skupine.md` pogl. 7).

**Izpuščeno namenoma:** X, Reddit, Facebook skupine, Threads, Bluesky, Pinterest, Snapchat.

**Novoletni val ✅ smer (Vladimir, 26. 10.):** do decembra gradiva kanale in zalogo vsebin (petkovi videi); nato ciljano v productivity skupine po raznih medijih **pred novim letom in takoj po** (novoletne zaobljube). To odpira Reddit in skupine, ki sta zgoraj izpuščena: ⬜ katere skupine in mediji ter pravila sodelovanja, odločitev pri reviziji 7. 12. 📝 Do takrat naj bodo UTM in "kje si slišal za nas" urejeni, da bo val merljiv. 📝 Plan registrov (Claude, ChatGPT, MCP) in skupin s koraki: `registri-in-skupine.md` (13. 11., ⬜ potrditev).

### SEO in mreža (prvo leto) 📝 (Claude, 26. 10.; ⬜ odločitev pri reviziji 7. 12.)
✅ Cilj (Vladimir, 26. 10.): prvo leto je gradnja mreže in višje mesto na Googlu; cena in ponudbe pridejo na vrsto, ko bo vidnost.
- **Vsebina na whatsnextaction.com za iskanja bolečine:** persona GTD ne pozna, zato išče težavo ("too many things in my head", "how to stop forgetting tasks"), ne "GTD app". Vsak petkov video dobi kratek članek na isto temo (video vstavljen v članek).
- **Povezave na stran:** AlternativeTo, imeniki aplikacij, kasneje Product Hunt (native zagon) in imeniki MCP strežnikov (MCP server iz roadmapa).
- ✅ Spletna stran ima prostor za članke (Vladimir, 26. 10.); razvoj ni potreben.

## 7. Vsebinska strategija ✅ (podrobnosti 📝)

**Format ✅:** kratki AI-generirani videi (Higgsfield AI, animirano 3D), glas je AI glas **Julian** (ElevenLabs preset prek Higgsfielda). ✅ 24. 9. Vladimir: njegov glas in klon odpadeta. Vso vsebino izdela Claude. Vse v angleščini.

**Ritem ✅:** petek = 1 video tedensko. "What's new" ✅ (Vladimir, 26. 10.; prej pon/tor ob vsakem izidu): broadcast obstoječim uporabnikom enkrat na mesec, samo večje stvari. Javno aplikacijo razkrivamo teden za tednom, funkcijo za funkcijo v petkovih videih ✅ (Vladimir, 26. 10.); ločenih objav ob izidih ni. Prvi večji dogodek = napoved zagona ("It's out"), nato kratki klipi z mini funkcijami v nekaj sekundah (npr. "imaš veliko stvari v glavi — daj jih v platformo").

**Vsebinski stebri (razmerje čez leto) 📝:**
1. **Feature in seconds** (~40 %) — ena mini funkcija, en trenutek olajšanja, 8–20 s.
2. **Moment of relief** (~25 %) — situacija iz življenja; produkt se pojavi kot rešitev. Persona A.
3. **Method without jargon** (~15 %) — zakaj pet korakov deluje, brez "GTD" v prvi polovici. Persona B.
4. **Founder voice** (~10 %) — "why I built this", mnenja, iskrene omejitve.
5. **Proof** (~10 %) — citati uporabnikov, številke, "What's new".

**Letni lok po fazah (petkovi videi) 📝:**
- **Faza 1 · zagon in temelji (tedni 1–8):** *Get it out of your head.* "It's out", nato pet korakov v vsakdanjem jeziku, po eden na teden, potem Waiting For, Context tags.
- **Faza 2 · trenutki olajšanja (nov–dec):** *A system you can trust.* Situacijski videi (A); december: "Someday/Maybe za novo leto", "Weekly Review leta". Prvi citati beta uporabnikov. ✅ Citatov ne zbiramo, samo kar pride samo po mailu (Vladimir, 20. 11.).
- **Faza 3 · januarski vrh (jan–feb):** *Systems, not resolutions.* Največja sezona iskanja produktivnostnih aplikacij; najbolj metodološki del leta; serija Founder voice v 3 delih. Prva resna revizija strategije.
- **Faza 4 · globina in zaupanje (mar–apr):** *Your weekly 15 minutes.* Weekly Review kot ritual, konteksti, reference, ponavljajoče akcije (Pro). Zgodbe pravih uporabnikov. Mehki uvod Team paketa (LinkedIn).
- **Faza 5 · ekipe in delegiranje (maj–jun):** *Waiting for nobody.* Team na LinkedIn; na TikTok/Shorts ostane B2C. "Spring cleaning".
- **Faza 6 · poletje (jul–avg):** lahkotnejši ton; "back to work without dread" konec avgusta (drugi sezonski vrh).
- **Faza 7 · prvo leto (sept 2027):** "One year of WhatsNextAction", sinhrono s personal in QubForge.

**Sezonski vrhovi:** januar (največji), konec avgusta/september, december, april.

**Pravila za videe 📝:** pravi UI aplikacije nosi vsaj polovico vsakega videa (AI prizori = hook in prehodi); enak vizualni stil vsak teden; oznaka AI ✅ (Vladimir, 9. 10.): samo Instagram (realističen AI glas Julian; Meta izrecno zahteva); TikTok in YouTube brez, dokler so prizori animirani in glas ne posnema resnične osebe; pri realističnih prizorih povsod. Samodejni podnapisi ✅ nikjer, ker ima vsak video ključne stavke kot napis na zaslonu; LinkedIn nima oznake; nikoli deljenje TikTok povezave z vodnim žigom na druge platforme.

## 8. Go-to-market: beta → javni zagon ✅ (opravljen 8.–9. 10. 2026)

- **Dan zagona ✅:** zjutraj množični mail beta uporabnikom (~15): obvestilo o zagonu + **darilo Pro/Team za eno leto**; nato video "It's out" na vseh štirih platformah; QubForge objava predstavi produkt. Zaporedje z drugima tokovoma: `../arhiv/launch-sequence.md`.
- **Datum ✅ (21. 9.):** dva koraka. Tor 22. 9. registracija + beta mail; pon 28. 9. video "It's out" + QubForge objava; pet 2. 10. prvi tedenski video. Zamik ✅ (Vladimir, 8. 10.): broadcast čet 8. 10.; It's out pet 9. 10.; prvi tedenski video pet 16. 10. (`../koledar-objav.md`).
- **Pred zagonom (kar mora obstajati):** računi TikTok/Instagram/YouTube; video "It's out"; beta mail. 📝 Priporočeno: www SSL popravek, samopostrežna registracija namesto "Coming soon"/"Contact Us", prvi zaslon strani za novince, posnetki zaslona aplikacije za video.
- **Drugi zagon 📝:** native aplikacije (~nov–dec) = "Now in the App Store"; Product Hunt takrat (oz. začetek januarja).

## 9. Proračun in viri ✅ (stroški 📝)

**Viri ✅:** Higgsfield AI (video; Vladimir da dostop) · AI glas Julian (ElevenLabs preset prek Higgsfield; ✅ 24. 9., Vladimirov glas in klon odpadeta) · Claude (vsa vsebina: scenariji, videi, objave, maili) · orkestrator WNA (dostop za Claude — plan in stanje produkta) · admin aplikacija (delna analitika).

**Denar 📝 (mesečno, okvirno):** Higgsfield (vključno z glasom) deset do nekaj deset €; orodje za načrtovanje objav 0–30 €; skupaj ~30–120 €/mes. Namenoma brez plačanih oglasov, vplivnežev, agencij.

**Čas 📝:** Vladimir 4–6 h/teden (potrjevanje, objavljanje, komentarji, LinkedIn) + enkratno pred zagonom 15–25 h.

**Tedenski produkcijski cikel ✅:** pon scenarij + tekst objave → tor Vladimir potrdi → sre Higgsfield → čet glas + montaža (Claude, HyperFrames ✅ 12. 10.; ffmpeg rezerva) → pet objava. Klik "objavi" vedno Vladimir ali z njegovo potrditvijo za vsako objavo.

## 10. Časovnica in koledar ✅ (datumi ⬜)

- Ritem: petek video; "What's new" mesečni broadcast uporabnikom; personal in QubForge mesečno ob torkih ob 8:30 s 14-dnevnim zamikom.
- Faze 1–7 po pogl. 7.
- Zagon ✅ 8.–9. 10. 2026; datum native zagona ⬜ (uskladiti z orkestratorjem).
- **Revizijske točke 📝:** po 8 tednih (kateri persona/platforma se odziva → zožanje); konec februarja 2027 (po januarskem vrhu; postavitev KPI); maj 2027 (poletni ritem, Team push).

## 11. Merjenje in pregled 📝

- Analitika: delno že v admin aplikaciji (preveriti obseg ob dostopu do orkestratorja).
- Predlog: tedenska tabela v md — ogledi po platformi → kliki na stran → registracije → aktivirani (prvi teden vnese stvari + Weekly Review) → Pro. UTM po platformi; vprašanje "kje si slišal za nas" ob registraciji, če ga še ni.
- Pregled po revizijskih točkah iz pogl. 10.

### Zbirna tabela po tednih (dan 3; posodobi Claude ob vsaki analitiki)
| Video (objava) | TikTok | Instagram | YouTube | LinkedIn QF (prikazi) | Uporabniki WNA |
|---|---|---|---|---|---|
| It's out (9. 10.) | 254 | 7 | 56 | ni podatka | 22 |
| #1 Capture (16. 10.) | 232 | 40 | 65 | ni podatka (do 25. 10.: 77) | 24 |
| #2 Clarify (23. 10.) | 272 | 160 | 71 | 31 | 24 |
| #3 Next + Today (30. 10.) | 786 | 45 | 7 | 22 | 24 |
| #4 Waiting For (6./7. 11.) | 800 | 43 | 19 | 27 | 24 |
| #5 Context tags (13. 11.) | 723 | 42 | 42 | 33 | 33 (+9, vsi nepotrjeni; pravih +0) |
| #6 Weekly Review (20. 11.) | 738 | 28 | 24 | 51 | 40 (+7: 2 naša review računa, 1 nepotrjen, 4 potrjeni; vir videov 0) |
| #7 Christmas project (pon 30. 11.; prebrano pet 4. 12., dan 4) | 279 | 24 | 10 | 20 (5 ogledov, 1 klik, 1 reakcija) | ni prebrano |
| #8 Email to Inbox (pet 4. 12.; prebrano pon 7. 12., dan 3) | 252 | 30 | 34 | 11 (3 ogledi, 1 klik, 1 reakcija) | ni prebrano |
| #9 AI asistent (sob 12. 12.; prebrano sob 19. 12., dan 7) | 280 | 25 | 62 | 37 (15 ogledov, 0 klikov, 1 reakcija) | ni prebrano |

Povprečen ogled na TikToku: 6,6 s → 1,8 s → 1,5 s → 1,6 s → 1,4 s → 1,3 s → 1,39 s → 1,36 s → 1,91 s → 1,56 s.
- #9 (sob 19. 12., Claude, dan 7): TikTok 280 (7 min 37 s skupaj, 1,56 s, 0,3 % do konca, 1 všeček, 0 sledilcev, For You 96,6 %; večina odide pri 0:01) · IG 25 ogledov · YT 62, 29,8 % povprečno ogledano, 0 všečkov (3. od 10 po ogledih) · LinkedIn QF 37 prikazov, 15 ogledov, 0 klikov, 1 reakcija, 2,7 % angažiranost; stran 17. 11.–16. 12.: 250 prikazov (+18,3 %), 6 reakcij, 1 komentar, 1 repost. 📝 YT najboljši Short doslej (62, prej največ 42). LinkedIn QF drugi najboljši video (za #6 z 51). TikTok in IG na ravni #7–#8; odhod pri 0:01 ostaja.
- #8 (pon 7. 12., Claude): TikTok 252 (8 min 43 s skupaj, 1,91 s, 0,4 % do konca, 4 všečki, 0 sledilcev, For You 98,2 %; večina odide pri 0:01) · IG 30 ogledov, 12 gledalcev (57,1 % nesledilci), 3 všečki, 0 shranjenih, deljenj · YT 34, 1 všeček, 24,2 % nadaljevanje ogleda, 0 naročnikov; zadnjih 48 h 3 (2 iz iskanja) · LinkedIn QF 11 prikazov, 3 ogledi, 1 klik, 1 reakcija, 18,2 % angažiranost; stran 30 dni 301 prikazov (+24,4 %), 8 reakcij, 1 repost. 📝 TikTok spet v petek, a pod ravnjo ~730–800 iz #3–#6; najdaljši povprečni ogled od Capture (1,91 s). YT najboljši od #5. LinkedIn QF najnižji doslej.
- #7 (pet 4. 12., Claude): TikTok 279 (6 min 26 s skupaj, 1,36 s, 0 % do konca, 1 všeček, 0 sledilcev, For You 98,9 %; vsi ogledi prvi dan) · IG 24 ogledov, 14 gledalcev (66,7 % nesledilci), 2 všečka, 0 sledilcev · YT 10, 2 všečka, 33,3 % nadaljevanje ogleda, 0 naročnikov · LinkedIn QF 20 prikazov, 10 % angažiranost. 📝 Najslabši TikTok doslej (prej ~730–800): objava v ponedeljek namesto v petek. ⚠ Opis na TikToku se začne z "wna-chrisChristmas is a month away…" (pomotoma prilepljen del imena datoteke); popravi Vladimir v TikTok Studiu. #4: TikTok, IG in YouTube objavljeni sob 7. 11., prebrano na dan 2.

### Zagon "It's out": dan 1 (pet 9. 10. 2026, ~8 h po objavi; prebrano prek Claude in Chrome)
| Kanal | Metrika | Vrednost |
|---|---|---|
| YouTube Short | ogledi | 56 (rast v prvih ~6 h, nato ravno) · naročniki: brez podatka · angažiranost: premalo podatkov |
| TikTok | ogledi / skupni čas / povp. čas / do konca | 210 / 26 min 43 s / 7,75 s / 0,5 % · 1 všeček, 0 komentarjev, deljenj, shranjenih, sledilcev · promet 100 % For You · večina odide pri 0:01 · vrh 73 ogledov v 1. uri |
| Instagram Reel | ogledi / doseg | 1 / 1 (100 % sledilci) · 0 všečkov, komentarjev, shranjenih, deljenj, sledilcev |
| LinkedIn QubForge | reakcije / repost | 3 / 1 (Vladimir) · stran 23 sledilcev · prikazi: potreben admin pogled strani |
| LinkedIn osebno (deljenje) | prikazi / reakcije | 204 / 8 · sledilci profila 943 |
| Admin WNA | uporabniki / registracije danes / ta teden / DAU | 22 / 2 / 3 / 3 · opravljenih nalog danes 10 · Pro nakupi: na nadzorni plošči ni prikazano (preveri Stripe) |

Za primerjavo: personal #1 (15. 9.) danes 1.489 prikazov, 49 reakcij, 12 komentarjev.

### Zagon "It's out": dan 3 (pon 12. 10. 2026, ~3 dni po objavi; prebrano prek Claude in Chrome)
| Kanal | Metrika | Dan 1 → dan 3 |
|---|---|---|
| YouTube Short | ogledi | 56 → **56** (zadnjih 48 h: 0; rast samo prve ~6 h) · ohranjanje: premalo podatkov |
| TikTok | ogledi / skupni čas / povp. čas / do konca | 210 → **254** / 28 min 52 s / 6,64 s / 0,8 % · 1 všeček, 0 komentarjev, deljenj, shranjenih, sledilcev · For You 99,6 % · večina še vedno odide pri 0:01 |
| Instagram Reel | ogledi / gledalci | 1 → **7** / 7 (85,7 % nesledilci) · povp. ogled ~2 s · 0 interakcij, 0 sledilcev |
| LinkedIn QubForge | reakcije / repost | 3 / 1 → **3 / 1** · stran 20 sledilcev (dan 1 zapisano 23, verjetno napačno prebrano) · samodejni podnapisi še vedno vklopljeni |
| LinkedIn osebno (deljenje) | prikazi / reakcije | 204 / 8 → **363 / 9** · sledilci profila 943 → 942 |
| Admin WNA | uporabniki / registracije danes / ta teden / DAU | 22 / 2 / 3 / 3 → **22 / 0 / 0 / 2** (pon ~11:00; teden šteje od ponedeljka) · čez vikend nobene nove registracije · Inbox povp. 3,6 · uporabnikov s podatki 16 |

Za primerjavo: personal #1 (15. 9.) 1.497 prikazov, 49 reakcij, 12 komentarjev.

**Ugotovitve (📝 Claude):** zagonski val je po treh dneh izzvenel. TikTok edini še raste (algoritem ga počasi kaže naprej), YouTube in LinkedIn QubForge stojita. Nihče od gledalcev ni postal sledilec ali sprožil interakcije: video gledajo ~7 s od 32,6 s in odidejo. Potrditev lekcij za Capture: krajši video, hook v prvem kadru, vprašanje "tebi". LinkedIn osebno je edini kanal z resnim dosegom (363), a gre v kripto mrežo, ki ni ciljna skupina. Admin: od petka ni nobene nove registracije, torej ~680 ogledov in prikazov ni prineslo nobenega uporabnika; za Capture je ključno, da CTA in povezava v biu vodita naravnost na registracijo.

### Video #1 Capture: dan 3 (pon 19. 10. 2026, ~3 dni po objavi; prebrano prek Claude in Chrome)
| Kanal | Metrika | Capture dan 3 | "It's out" dan 3 |
|---|---|---|---|
| TikTok | ogledi / skupni čas / povp. čas / do konca | **232** / 6 min 57 s / **1,78 s** / 0,9 % · 2 všečka, 0 komentarjev, 2 shranjena, 0 sledilcev · For You 99,2 % · večina odide pri **0:01** | 254 / 28 min 52 s / 6,64 s / 0,8 % |
| YouTube Short | ogledi / naročniki / nadaljevanje ogleda / povp. trajanje | **65** / +1 / 15,2 % / **0:53** (video 0:20, ohranjanje do ~330 %: kdor ostane, ga vrti večkrat) · zadnjih 48 h: 7 · 100 % vir kratki videi | 56 / 0 v zadnjih 48 h |
| Instagram Reel | ogledi / gledalci / interakcije | **40** / 32 (92,5 % nesledilci) / 3 všečki, 0 shranjenih, deljenj, sledilcev | 7 / 7 |
| LinkedIn QubForge | reakcije / stran | **1** reakcija · stran 21 sledilcev · prikazi: admin pogled strani ni dosegljiv · ⚠️ obvestilo "Auto captions have been added to your video": samodejni podnapisi so se spet vklopili | 3 / 1 repost |
| Admin WNA | uporabniki / registracije ta teden / DAU | **24** (22 → 24 od 12. 10.) / 0 (teden od ponedeljka) / 1 · Inbox povp. 9,67 · uporabnikov s podatkoma 16 | 22 / 0 / 2 |

**Ugotovitve (📝 Claude):**
- **Instagram in YouTube sta zrasla** (IG 7 → 40, YT 56 → 65 z vrtenjem 0:53 na 20 s video in +1 naročnik). Format "kratko, napis od kadra 0" na teh dveh deluje bolje kot "It's out".
- **TikTok je slabši:** povprečen ogled 1,78 s (prej 6,64 s), odhod še vedno pri 0:01. Hook z obrazom in vrtincem listkov TikTok gledalca ne ustavi; pri 20 s videu to pomeni, da skoraj nihče ne vidi pravega UI.
- **Registracije:** +2 uporabnika od 12. 10. (iz admina ni razvidno, od kod; lahko tudi demo račun). Brez UTM in "kje si slišal za nas" vpliva videa ne moremo meriti.
- 📝 Predlog za Clarify (odloči Vladimir): na TikToku preizkusiti drug prvi kader, npr. pravi UI s 40 vnosi in velikim napisom "40 things. Now what?" od kadra 0, H6 pa za tem. Na YT in IG ostane potrjena različica. Tako dobimo neposredno primerjavo hooka.

### Video #2 Clarify: dan 3 (pon 26. 10. 2026, ~3 dni po objavi; prebrano prek Claude in Chrome)
| Kanal | Metrika | Clarify dan 3 | Capture dan 3 |
|---|---|---|---|
| TikTok (hook: pravi UI od kadra 0) | ogledi / skupni čas / povp. čas / do konca | **272** / 6 min 32 s / **1,45 s** / 0,7 % · 1 všeček, 0 komentarjev, deljenj, shranjenih · **+1 sledilec** · For You 99,6 % · večina odide pri **0:01** | 232 / 6 min 57 s / 1,78 s / 0,9 % |
| YouTube Short (hook: H6 3D) | ogledi / nadaljevanje ogleda / povp. trajanje | **71** / 11,8 % / **0:08** (video 0:22) · naročniki: brez podatka · zadnjih 48 h: 1 · 100 % vir kratki videi; skoraj vsi ogledi v prvih urah | 65 / 15,2 % / 0:53 |
| Instagram Reel (hook: H6 3D) | ogledi / gledalci / interakcije | **160** / 113 (79,2 % nesledilci) / 2 všečka, 1 komentar (žaljiv, skril Vladimir; ni pravi odziv), 0 shranjenih, deljenj, sledilcev · obiski profila 0 | 40 / 32 / 3 všečki |
| LinkedIn QubForge | prikazi / ogledi / kliki / reakcije | **31 / 4 / 3 / 1** (Vladimir) · Capture do 25. 10.: 77 / 21 / 13 · stran 30 dni: 188 prikazov, 6 reakcij, 1 repost · stran 21 sledilcev · podnapisov ni (Vladimir, 26. 10.; obvestilo "Auto captions have been added" je zastarelo) | 1 / 21 |
| Admin WNA | uporabniki / registracije ta teden / DAU | **24** (od 19. 10. **+0**) / 0 (pon dopoldne, teden od ponedeljka) / 0 · opravljeno ta teden 0 · stuff 126, akcije 566, projekti 39 · Inbox povp. 3,6 · uporabnikov s podatki 16 · sistem zdrav, verzija 1.1.56 | 24 / 0 / 1 |

**Ugotovitve (📝 Claude):**
- **Instagram raste** (40 → 160, 4×, 79 % nesledilci): edini kanal, kjer doseg z vsakim videom zraste. Edini komentar je bil žaljiv (Vladimir ga je skril).
- **A/B hook na TikToku ni pomagal:** pravi UI od kadra 0 ima 1,45 s povprečja, H6 pri Capture 1,78 s; odhod je v obeh primerih pri 0:01. Problem ni v sliki prvega kadra, ampak TikTok gledalcu v prvi sekundi ne da razloga, da ostane (verjetno brez zvoka ali premalo kontrasta/gibanja). Prvi sledilec na TikToku.
- **YouTube padel:** povp. 0:08 namesto 0:53; Capture so vrteli večkrat, Clarify ne. 71 ogledov skoraj vseh v prvih urah, potem 1 v 48 h: YouTube ga ni potisnil naprej.
- **LinkedIn QubForge** ostaja brez dosega (stran 21 sledilcev); podnapisi se vklopijo pri vsakem videu sami.
- **Registracije: 0 novih od 19. 10.** (24 uporabnikov). ~500 ogledov Clarify ni prineslo nobenega uporabnika; od zagona 9. 10. sta prišla samo 2. Brez UTM in "kje si slišal za nas" ne vemo, ali gledalci sploh pridejo na stran.

### Video #3 Next Actions + Today: dan 3 (pon 2. 11. 2026, ~3 dni po objavi pet 30. 10. po 18:00; prebrano prek Claude in Chrome)
| Kanal | Metrika | #3 dan 3 | Clarify dan 3 |
|---|---|---|---|
| TikTok (hook: roka s telefonom + POV napis) | ogledi / skupni čas / povp. čas / do konca | **786** / 21 min 02 s / **1,6 s** / 0,3 % · 3 všečki, 0 komentarjev, 1 deljenje, 0 shranjenih (vrstni red ikon v Studiu) · **+1 sledilec** · For You 97,9 %, profil 1,5 % · večina odide pri **0:01** | 272 / 6 min 32 s / 1,45 s / 0,7 % |
| YouTube Short (hook: H7 3D) | ogledi / naročniki / zadnjih 48 h | **7** / — / 0 · ohranjanje: premalo podatkov | 71 / 11,8 % / 0:08 |
| Instagram Reel (hook: H7 3D) | ogledi / gledalci / interakcije | **45** / 21 (80 % nesledilci) / 4 všečki, 0 komentarjev, shranjenih, deljenj · povp. čas **0:01** · obiski profila 0, sledilci 0 | 160 / 113 / 2 všečka |
| LinkedIn QubForge (1:1) | prikazi / ogledi / kliki / reakcije | **22 / 5 / 2 / 1** · Clarify zdaj 44 / 10 / 3 / 1 · stran 2. 10.–31. 10.: 229 prikazov, 8 reakcij, 1 repost | 31 / 4 / 3 / 1 |
| Admin WNA | uporabniki / registracije ta teden / DAU | **24** (od 19. 10. **+0**) / 0 (pon, teden od ponedeljka) / 1 · opravljeno ta teden 1 · stuff 131, akcije 685, projekti 42 · Inbox povp. 4,4 · uporabnikov s podatki 16 · sistem zdrav, verzija 1.2.71 · broadcast What's new poslan 2. 11. ob 9:41 | 24 / 0 / 0 |

**Ugotovitve (📝 Claude):**
- **TikTok skoraj 3× več ogledov** (272 → 786): domač začetek (roka s telefonom, POV napis) TikTok potisne dlje. Ljudje pa še vedno odidejo pri 0:01 (povp. 1,6 s), zato je doseg prišel iz algoritma, ne iz gledanja do konca.
- **Instagram je padel** (160 → 45): H7 3D hook ni deloval, povp. čas 0:01. Rast pri Clarify ni bila trend.
- **YouTube ga ni pokazal** (7 ogledov, 0 v 48 h): tretji video zapored z upadom (65 → 71 → 7).
- **LinkedIn QubForge** stoji (22 prikazov); stran ima v oktobru 229 prikazov skupaj.
- **Registracije: 0 novih od 19. 10.** (24 uporabnikov), ~840 ogledov #3 ni prineslo nobenega uporabnika. Problem ostaja isti: prva sekunda in pot od videa do registracije (UTM, "kje si slišal za nas", `/start`).


### Video #4 Waiting For: dan 3 (pon 9. 11. 2026; LinkedIn objavljen pet 6. 11. = dan 3, IG, TikTok, Shorts sob 7. 11. = **dan 2**; prebrano prek Claude in Chrome)
| Kanal | Metrika | #4 dan 3 | #3 dan 3 |
|---|---|---|---|
| LinkedIn QubForge (1:1) | prikazi / ogledi / kliki / reakcije / ER | **27 / 10 / 0 / 1** / 3,7 % · #3 zdaj 32 / 10 / 2 / 1 · stran 9. 10.–7. 11.: 268 prikazov, 9 reakcij, 0 komentarjev, 1 repost | 22 / 5 / 2 / 1 |
| TikTok (hook: "Three people") | ogledi / skupni čas / povp. čas / do konca | **800** / 18 min 43 s / **1,4 s** / 0,3 % · 2 všečka, 0 komentarjev, deljenj, shranjenih, sledilcev · For You 99,9 % · večina odide pri **0:01** | 786 / 21 min 02 s / 1,6 s / 0,3 % |
| YouTube Short | ogledi / naročniki / zadnjih 48 h | **19** / — / 0 · ohranjanje: premalo podatkov | 7 / — / 0 |
| Instagram Reel | ogledi / gledalci / interakcije | **43** / 18 (65,1 % nesledilci) / 2 všečka, 0 komentarjev, shranjenih, deljenj · povp. čas 0:02 · obiski profila 0, sledilci 0 | 45 / 21 / 4 všečki |
| Admin WNA | uporabniki / registracije ta teden / DAU | **24** (od 19. 10. **+0**) / 0 (pon, teden od ponedeljka) / 1 · opravljeno ta teden 3 · stuff 57, akcije 726, projekti 43 · Inbox povp. 5 · uporabnikov s podatki 16 · sistem zdrav, verzija 1.2.77 | 24 / 0 / 1 |

**Ugotovitve (📝 Claude):**
- **Vzorec se ponavlja četrti teden:** TikTok ~800 ogledov iz algoritma, odhod pri 0:01; IG ~45; YouTube skoraj nič; LinkedIn QF ~30 prikazov.
- **Hook "Three people" ni premaknil prve sekunde** (1,4 s proti 1,6 s pri #3). Vprašanje kot napis gledalca ne ustavi.
- **Registracije: 0 novih od 19. 10.** (3 tedne, ~3.000 ogledov skupaj). Videi prinašajo doseg na TikToku, ne pa ljudi v aplikacijo.

### Video #5 Context tags: dan 4 (tor 17. 11. 2026; vse štiri objavljene pet 13. 11.; analitika zamaknjena s pon na tor; prebrano prek Claude in Chrome)
| Kanal | Metrika | #5 dan 4 | #4 dan 3 |
|---|---|---|---|
| LinkedIn QubForge (1:1) | prikazi / ogledi / kliki / reakcije / ER | **33 / 8 / 0 / 1** / 3,0 % · #4 zdaj 47 / 15 · QF #2 zdaj 63 prikazov, 2 klika · stran 17. 10.–15. 11.: 308 prikazov (+224 %), 9 reakcij, 1 repost | 27 / 10 / 0 / 1 |
| TikTok (hook: "take out the trash") | ogledi / skupni čas / povp. čas / do konca | **723** / 15 min 51 s / **1,3 s** / 0 % · 3 všečki, 0 komentarjev, deljenj, shranjenih, sledilcev · For You 98,9 % · večina odide pri **0:01** | 800 / 18 min 43 s / 1,4 s / 0,3 % |
| YouTube Short | ogledi / naročniki / zadnjih 48 h | **42** / 0 / 9 · **vir v 48 h: 100 % iskanje v YouTubu** (prvič) · nadaljevanje ogleda 15,2 %, povlečeno stran 84,8 % | 19 / — / 0 |
| Instagram Reel | ogledi / gledalci / interakcije | **42** / 22 (71,4 % nesledilci) / 3 všečki, 0 komentarjev, shranjenih, deljenj · povp. čas 0:03 · obiski profila 0, sledilci 0 | 43 / 18 / 2 všečka |
| Admin WNA | uporabniki / registracije ta teden / DAU | **33** / 9 (od pon 16. 11.) / 2 · od tega **8 testnih** (example.com, test.com, "testuser…" od pon 11:10 dalje), **1 gmail** (tor 10:03, morda pravi), plus račun za pregled App Store (13. 11., Team) · opravljeno ta teden 23 · stuff 91, akcije 834 · Inbox povp. 11 · verzija 1.2.87 | 24 / 0 / 1 |

**Ugotovitve (📝 Claude):**
- **Peti teden isti vzorec:** TikTok ~700–800 ogledov, odhod pri 0:01 (1,3 s, najnižje doslej). Hook "take out the trash" prve sekunde ni premaknil.
- **YouTube: prvi promet iz iskanja.** 42 ogledov (2× več kot #4), zadnjih 48 h vseh 9 iz iskanja. Naslov z vsakdanjo bolečino deluje v iskanju, kar potrjuje V7 (članki z bolečino v naslovu).
- **LinkedIn QF raste počasi:** stran +224 % v 30 dneh (308 prikazov), a iz zelo nizke osnove.
- **Registracije: 9 novih, vsi nepotrjeni** (8 testnih, 1 gmail); pravih novih 0. ✅ Vladimir (17. 11.): verjetno recenzenti iOS aplikacije, ki so samo preizkusili registracijo brez potrditve e-pošte. Nepotrjeni računi niso uporabniki: tudi gmail račun je nepotrjen, zato je **pravih novih uporabnikov 0**. Od zdaj štejem samo potrjene račune.
- Merjenje vira (FEAT-137) bo prvič pokazalo, od kod pride en pravi uporabnik; do takrat ne vemo.

### Video #6 Weekly Review: dan 3 (pon 23. 11. 2026; vse štiri objavljene pet 20. 11.; prebrano prek Claude in Chrome)
| Kanal | Metrika | #6 dan 3 | #5 dan 4 |
|---|---|---|---|
| LinkedIn QubForge (1:1) | prikazi / ogledi / kliki / reakcije / ER | **51 / 14 / 1 / 1** / 3,92 % · #5 zdaj 48 / 12 · QF #2 zdaj 73 prikazov, 2 klika · stran 23. 10.–21. 11.: 339 prikazov (+145,7 %), 10 reakcij, 1 repost | 33 / 8 / 0 / 1 |
| TikTok (hook: "Friday, 5 pm") | ogledi / skupni čas / povp. čas / do konca | **738** / 17 min 38 s / **1,39 s** / 0,4 % · 2 všečka, 0 komentarjev, deljenj, shranjenih, sledilcev · For You 99,0 % · večina odide pri **0:01** | 723 / 15 min 51 s / 1,3 s / 0 % |
| YouTube Short | ogledi / komentarji | **24** / 0 · podrobnosti niso brane | 42 |
| Instagram Reel | ogledi / gledalci / interakcije | **28** / 16 (76,9 % nesledilci) / 4 všečki (eden nhozjan), 0 komentarjev, shranjenih, deljenj · povp. čas **0:01** · obiski profila 0, sledilci 0 · #5 zdaj 45 | 42 / 22 / 3 všečki |
| Admin WNA | uporabniki / registracije danes / DAU, WAU, MAU | **40** / 2 / 4, 9, 10 · novi od 17. 11.: claude-review@ in chatgpt-review@ (naša računa za pregled v registrih), testuser8899 (nepotrjen), **potrjeni**: helensaunders.42623@gmail (19. 11.), violetgill.26356@gmail (19. 11.), info@machos.si (22. 11.), katrinaflores.73411@gmail (23. 11., aktivna 16 min) · verzija 1.2.93 · **vir (30 dni, prvič izmerjen): Google Play 13 registracij, splet brez kampanje 75 obiskovalcev / 3 registracije / 1 aktiviran, App Store 1** · Email to Inbox 1 aktiven naslov | 33 (pravih +0) |

**Ugotovitve (📝 Claude):**
- **Šesti teden isti TikTok vzorec:** ~740 ogledov, odhod pri 0:01. Hook s časom ("Friday, 5 pm") prve sekunde ni premaknil.
- **LinkedIn QF: najboljši video doslej** (51 prikazov, 14 ogledov, prvi klik na videu). Stran v 30 dneh 339 prikazov.
- **YouTube pade** na 24 (#5: 42, ki je imel promet iz iskanja).
- **Instagram stoji** (28, odhod pri 0:01); obvestilo "Your email may not be secure" (23. 11.): Vladimir je dodal drug email na Meta račun.
- **Registracije prihajajo iz trgovin, ne iz videov.** Merjenje vira prvič kaže: Google Play 13 od 17 registracij v 30 dneh. Vzorec imen ime+priimek.5 števk@gmail (doralyons, helensaunders, violetgill, katrinaflores) je verjetno Googlov pregled ali testne naprave, ne pravi ljudje; ⬜ Vladimir preveri v Play Console (pre-launch report). Edini verjetno pravi novi: info@machos.si (slovensko podjetje, splet). Iz videov ni nobene registracije z UTM kampanjo.
