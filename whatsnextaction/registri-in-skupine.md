# WNA · AI in MCP registri ter skupine 📝

- Namen: novoletni val (✅ smer, Vladimir 26. 10.). Registri prinesejo povezave na stran in uporabnike, ki že uporabljajo
  Claude ali ChatGPT; skupine potrebujejo nekaj tednov sodelovanja, zato začnemo zdaj.
- Status: 📝 predlog Claude (pet 13. 11.), ⬜ potrditev (Vladimir). Izvedba prestavljena s pon 16. 11. na tor 17. 11.; `server.json` in besedila 📝 pripravljena (Claude, 17. 11.). Pogoje registrov sem preveril 13. 11. na spletu;
  večina virov je tretjih oseb, uradne strani preverim ob oddaji.
- Strežnik: `https://api.whatsnextaction.com/mcp` (FEAT-070: Streamable HTTP, OAuth 2.1 z dinamično registracijo
  klienta, 46 orodij po združitvi 19. 11., prej 78; vsak paket). Vodič: `https://whatsnextaction.com/help/connect-ai`.

## Pregled: kje vse objavimo, da WNA obstaja 📝 (13. 11.; ✅ = odločeno)

| Kdaj | Kje | Stanje |
|---|---|---|
| teče | TikTok, IG Reels, YouTube Shorts, LinkedIn QF (petkov video) · mail What's new · članki na whatsnextaction.com · ena splošna primerjalna stran (D6) | ✅ |
| pon 16. 11. | **Uradni MCP Registry** (→ GitHub MCP Registry, VS Code, PulseMCP) · Smithery · Glama · mcp.so · awesome-mcp-servers (PR) | ⬜ |
| po združitvi orodij ✅ (združeno 19. 11.) | **Claude Connectors Directory** · **ChatGPT apps** · awesome-remote-mcp-servers | ⬜ |
| konec nov / dec | **Google Play** (✅ do konca nov) · **App Store** (FEAT-108) · zagonski teden: video, QF, mail · personal članek začetek dec (✅ D4) | ⬜ |
| december | AlternativeTo · SaaSHub · Capterra · G2 · There's An AI For That · Futurepedia · Toolify | ⬜ |
| od zdaj, vrh okoli novega leta | Reddit: r/ClaudeAI, r/mcp, r/productivity, r/getdisciplined; r/gtd enkrat (prva omemba WNA po reviziji 7. 12.) | ✅ v polnem obsegu (Vladimir, 7. 12.); r/gtd ⬜ |
| od zdaj, vrh okoli novega leta (✅ Vladimir, 7. 12.) | **Skupine poleg Reddita:** Discord Productivity Cafe · Knowledge Workers Forum (Discourse) · Slack Productivity Geeks, The Productivity Shop, Switch · Lemmy c/productivity · uradni Claude Discord (kanal za predstavitev projektov) · Model Context Protocol Discord · r/claudecode Discord; enako pravilo kot Reddit: najprej pomoč, omemba WNA okoli novega leta po pravilih skupine | ⬜ |
| december (✅ Vladimir, 7. 12.) | **Newsletterji** (ena oddaja): Apptisan (obrazec) · Keep Productive Toolkits · Productive Stack | ⬜ |
| teden Product Hunta (✅ Vladimir, 7. 12.) | **Platforme za zagon:** Peerlist Launchpad · Microlaunch · Uneed · Fazier (pri zadnjih dveh preveri brezplačne pogoje) | ⬜ |
| **tor 5. 1. 2027** | **Product Hunt** ✅ (letni Pro −50 %, D5) · Show HN · Indie Hackers | ✅ datum |
| ne | X ✅ · plačani oglasi ✅ · Facebook GTD skupine · GTD Connect · skupnosti mam in ADHD (✅ Vladimir, 7. 12.) · študijski Discordi (Study Together) | ✅ |

## Kaj WNA že izpolnjuje in kaj manjka

| Zahteva (imeniki Claude, ChatGPT, Microsoft) | Stanje |
|---|---|
| Javni HTTPS, Streamable HTTP, OAuth | ✅ |
| Vsako orodje ima `readOnlyHint` / `destructiveHint` | ✅ (`wna_backend/backend_common/mcp/tool_catalog.cpp`) |
| Vsako orodje ima `title` (Claude review) | ✅ FEAT-138 zaključen 13. 11. (title + vse tri oznake) |
| Testni račun za pregled | ✅ demo račun (za pregled ločen, glej ⬜ 3) |
| Politika zasebnosti, pogoji, podpora | ✅ `/legal/privacy`, `/legal/terms`, hello@whatsnextaction.com |
| Logo, kratek in dolg opis | 📝 pripravim jaz (ikone v `brand/icons/`) |

## Ponedeljek 16. 11.: plan

| Ura | Kdo | Kaj | Trajanje |
|---|---|---|---|
| 9:00 | Claude | analitika #5 dan 3; besedila za vse registre (spodaj, "Besedila") | 1 h |
| 10:00 | ti + jaz | **1 Uradni MCP Registry** (DNS + objava) | 30 min |
| 10:30 | ti | **2 Smithery** · **3 mcp.so** · **4 Glama** | 30 min |
| 11:00 | ti | **5 Claude Connectors Directory**: preveri dostop in obrazec (oddaja, ko so `title` dodani) | 15 min |
| 11:15 | ti | **6 ChatGPT apps**: preveri dostop, test v Developer Mode | 30 min |
| 11:45 | ti | **7 Reddit**: račun in prvi komentarji | 20 min |
| popoldne | Claude | taski v WNA marketing; task za razvoj (`title` orodij) | |

Pozneje (ne v ponedeljek): Microsoft Copilot Connectors, imeniki AI orodij, Indie Hackers / Show HN ob native zagonu.
Brez oddaje: **Gemini** (ni javnega imenika, samo partnerstva in Enterprise) in **Mistral** (ni oddaje, uporabnik
doda strežnik z URL; to pokriva vodič "other MCP apps").

---

## 1 · Uradni MCP Registry (registry.modelcontextprotocol.io) ✅ objavljeno 17. 11. (`com.whatsnextaction/wna` 1.2.87, active)

Po združitvi orodij razvoj objavil **1.2.93** (19. 11., opis brez "GTD"); `server.json` se zdaj vzdržuje v `wna_deploy/mcp-registry/`, kopija tukaj ni več objavljena. Preverjeno 20. 11.: nič za narediti.

Zakaj prvi: iz njega se napajajo GitHub MCP Registry, galerija v VS Code, PulseMCP (ta trenutno ne sprejema
neposrednih oddaj) in deloma Smithery. Ime strežnika bo `com.whatsnextaction/wna`, lastništvo dokažeš z DNS.
`server.json` je od 19. 11. v `~/Documents/wna_deploy/mcp-registry/server.json` (stara kopija v `marketing/whatsnextaction/mcp-registry/` ima polje `_moved_to` in se ne objavlja več; opis in verzijo urejaj samo v wna_deploy).

1. V terminalu namesti orodje: `brew install mcp-publisher`
2. Ustvari ključ (zasebni ključ ostane pri tebi, nikomur ga ne pošiljaj):
   `openssl genpkey -algorithm Ed25519 -out ~/.wna-mcp-key.pem`
3. Izpiši vrednost za DNS: `echo "v=MCPv1; k=ed25519; p=$(openssl pkey -in ~/.wna-mcp-key.pem -pubout -outform DER | tail -c 32 | base64)"`
4. Pri ponudniku DNS za whatsnextaction.com dodaj **TXT** zapis na `whatsnextaction.com` (ime `@`, ne poddomena) z vrednostjo iz 3. koraka.
   Preveri čez nekaj minut: `dig TXT whatsnextaction.com +short` (zapis mora biti viden).
5. Prijava (en ukaz, kopiraj v celoti):
   `mcp-publisher login dns --domain whatsnextaction.com --private-key "$(openssl pkey -in ~/.wna-mcp-key.pem -noout -text | sed -n '/priv:/,/pub:/p' | sed '1d;$d' | tr -d ' :\n')"` (orodje okoljske spremenljivke ne bere, ključ gre z `--private-key`)
6. Objavi se samodejno z vsakim prod releasom (`gce/02_gce_deploy_prod.sh` → `mcp-registry/publish.sh`; verzija = verzija releasa, prijava z DNS ključem `~/.wna-mcp-key.pem`). Ročno: `~/Documents/wna_deploy/mcp-registry/publish.sh`.
   (`server.json` ✅ od 19. 11. v `~/Documents/wna_deploy/mcp-registry/server.json`: ime `com.whatsnextaction/wna`, ikona `https://whatsnextaction.com/icon-512.png`, nov opis ob naslednjem releasu: *Capture, clarify and plan your tasks from Claude or ChatGPT: inbox, next actions and projects.* Prva objava 17. 11. je bila verzija 1.2.87 s starim opisom.)
7. Preveri: `curl "https://registry.modelcontextprotocol.io/v0/servers?search=whatsnextaction"`; javi mi rezultat.
8. ⬜ Po naslednjem prod releasu: `curl -s "https://registry.modelcontextprotocol.io/v0/servers?search=whatsnextaction"` mora pokazati nov opis (brez besede GTD) in verzijo tega releasa.

## 2 · Smithery (smithery.ai) ⬜ preskočeno

Stanje 17. 11.: Smithery je 31. 10. 2026 ukinil račune, API in proxy; ostaja samo kot javni imenik v lasti
Arcade.dev s kuriranim izborom preverjenih strežnikov. Samostojne oddaje ni več, registracija na Arcade nas ne
uvrsti v imenik. 📝 Preskoči; morda nas povzame iz uradnega registra.

## 3 · mcp.so ✅ preskočeno (Vladimir, 17. 11.)

Stanje 17. 11.: oddaja oddaljenega strežnika samo plačljiva (39 $ enkratno, takoj objavljeno, verified,
dofollow povezava), brezplačne poti ni. Publika so razvijalci, ne personi A in B; plačilo krši načelo brez
plačanih kanalov.

## 4 · Glama (glama.ai/mcp) ✅ samodejno (17. 11.)

Glama sama povzame strežnike iz uradnega MCP Registryja: WhatsNextAction je v **glama.ai/mcp/connectors**
(`com.whatsnextaction`, OAuth Ready). Strežnik brez prijave pravilno vrne 401 z `WWW-Authenticate` (OAuth 2.1); ikona `icon-512.png` je dosegljiva.
Stran: https://glama.ai/mcp/connectors/com.whatsnextaction/wna
- ✅ Lastništvo (DNS TXT `_glama-claim`, 17. 11.), logotip G4, test profil z demo računom → zelena pika (18. 11.)
- TDQS **C 2,7/5** (78 orodij: Tool Count 2/5, Disambiguation 3/5, Naming 4/5, Completeness 4/5). ✅ (Vladimir, 19. 11.): arhitekt splanira združevanje orodij, pregledava skupaj; prompt `mcp-registry/prompt-arhitekt-orodja.md`
- Po združitvi (na prod 19. 11.): TDQS **A 4/5** na **46 orodjih** (Disambiguation 4/5, Naming 5/5, Tool Count 2/5, Completeness 4/5; vrzeli: priponke, seznam predlog)
- Značka za README: nimamo javnega repozitorija, preskočeno

## 4b · awesome-remote-mcp-servers (GitHub, punkpeye) ✅ PR odprt 23. 11.

PR #5654 (https://github.com/punkpeye/awesome-remote-mcp-servers/pull/5654), odprl Vladimir 23. 11.; checki uspešni, oznaki endpoint-ok, has-connector. Čaka merge.


`awesome-mcp-servers` je samo za strežnike z GitHub repozitorijem; oddaljeni sodijo v **awesome-remote-mcp-servers**
(3,5K zvezdic, isti avtor kot Glama). Pogoji: javni URL odgovori na `initialize` (CI preveri), javna registracija,
**obvezna Glama značka** (javno pokaže oceno TDQS, zdaj A), zvezdica na repozitoriju od računa, ki odpre PR.
Vnos (kategorija Workplace & Productivity, med Webtzm in xTiles):

```markdown
- [WhatsNextAction](https://whatsnextaction.com) `https://api.whatsnextaction.com/mcp`
  [![WhatsNextAction MCP connector](https://glama.ai/mcp/connectors/com.whatsnextaction/wna/badges/score.svg)](https://glama.ai/mcp/connectors/com.whatsnextaction/wna)
  🔐 - Capture to an Inbox, clarify into next actions and projects, plan Today and run a weekly review.
```

## Pravila imenikov za spremembe orodij (preverjeno 19. 11.)

- **Claude Connectors Directory** (claude.com/docs/connectors/building/after-publishing): spremembe orodij se ne
  oddajajo znova, samo deploy; imena orodij na strani imenika so del opisa → urejanje opisa, ki ga potrdi recenzent.
  Zahteve: `title` + oznake na vsakem orodju (✅ FEAT-138), ime ≤ 64 znakov, **branje in pisanje ločeno** (orodje
  z `method`, ki meša varne in nevarne operacije, je zavrnjeno). Community uvrstitev po samodejnem pregledu, brez
  testnega računa; Verified ročno, s testnim računom. Čas pregleda ni naveden. Omejitve števila orodij ni.
- **ChatGPT apps** (developers.openai.com/plugins/deploy): OpenAI vsak dan pregleda strežnik; nova ali spremenjena
  orodja so živa, ko prestanejo samodejne preverbe, stara definicija velja do takrat. Ponovna oddaja samo za
  spremembe opisa aplikacije. Zahteve: preverjena organizacija (QubForge), vse tri oznake eksplicitno, demo račun
  brez MFA s podatki, 5 pozitivnih in 3 negativni testni primeri, video, politika zasebnosti, podpora, žeton na
  `/.well-known/openai-apps-challenge`. Omejitve števila orodij ni; generični izvajalci prepovedani (→ code mode ne).
- Posledica: oddaja zdaj ne blokira poznejšega združevanja orodij.
- ✅ (Vladimir, 19. 11.): **Claude in ChatGPT oddaja počaka na združitev orodij** (po 10. 12.). 📝 awesome-remote-mcp-servers prav tako (značka kaže TDQS).

## 5 · Claude Connectors Directory (Anthropic) ✅ odobreno in objavljeno 23. 11. (community connector)

Odobreno 23. 11. (samodejni pregled, "community connector"); Vladimir objavil v portalu (status Published). Javna stran https://claude.ai/directory/whatsnextaction je javna od 23. 11. (oznaki New, Community; gumb "Sign in to add"). Verified oznaka: https://claude.com/docs/connectors/verification (pozneje).

Oddano 23. 11. 2026 z računa admin@qubforge.com (Pro mesečno 18 € + DDV, kupljeno za oddajo; ✅ Vladimir: odpoved po odobritvi, task 20. 12.). Avtor "QubForge d.o.o.", slug `whatsnextaction`, kategorija Productivity, 46 orodij, OAuth z DCR, vseh 7 izjav politike, opomba o navzkrižnih napotkih med orodji istega strežnika. Besedila: one-liner in opis kot spodaj v "Besedila", prilagojena na Claude, brez "Free plan available". Pregledovalci pišejo na admin@qubforge.com. Upravljanje: https://claude.ai/directory/manage/whatsnextaction

Prvotni napotki (ohranjeni):

Največji učinek, a s pregledom. V ponedeljek samo preveriš dostop in pogledaš obrazec; oddamo, ko razvoj doda `title`.
1. Odpri **claude.ai/directory/manage** s svojim računom.
2. Če stran pove, da potrebuješ Team ali Enterprise organizacijo, se ustavi in mi javi (viri si nasprotujejo).
3. Sicer izberi **MCP connector** in poglej polja obrazca (ne oddajaj). Naredi posnetek zaslona in mi ga pošlji;
   besedila prilagodim natanko poljem.
4. Za pregled bodo zahtevali testni račun: ⬜ 3 spodaj.

## 6 · ChatGPT apps (OpenAI)

✅ 21. 11.: preverjanje organizacije oddano kot Business (QubForge, tehnološke rešitve, d.o.o.; organizacija na platform.openai.com se prej imenovala "Personal"); ✅ Verified 21. 11.

Demo video (YouTube, neobjavljeno, za pregled OpenAI): https://youtu.be/SU8K7vNPZyk. Upravljanje: https://platform.openai.com/plugins/manage/plugin_asdk_app_6b02bac6eb0c81918bc0fdb4bf5c19aa. Javni URL v ChatGPT ⬜ (po Publish).

1. Odpri **platform.openai.com** → v meniju **Apps** (oz. *ChatGPT apps*).
2. Če zahteva preverjanje organizacije (Verify organization), ga začni; traja lahko nekaj dni.
3. V ChatGPT: **Settings → Apps → Advanced → Developer mode** vklopi, dodaj strežnik `https://api.whatsnextaction.com/mcp`,
   prijava z demo računom. Preizkusi dva ukaza: "What's on my Today list?" in "Add 'Call the dentist' to my inbox".
4. Posnetke zaslona **iz ChatGPT** shrani v Downloads (OpenAI zavrne posnetke, ki niso iz ChatGPT).
5. Obrazca še ne oddajaj; javi, kaj zahteva.

✅ **22. 11. oddano v pregled** (1.0.1; opomba OpenAI "brez cen v opisu" odpravljena). Recenzentski račun `chatgpt-review@whatsnextaction.com` (geslo v upravitelju gesel) mora ostati delujoč tudi po objavi. Po odobritvi Publish klikne Vladimir.

### Paket za oddajo 📝 (Claude, 22. 11.)

OpenAI aplikacije zdaj imenuje *plugins*: **platform.openai.com/plugins** → naloži ZIP. Paket: `whatsnextaction/chatgpt-plugin/whatsnextaction-chatgpt-plugin.zip` (vir v `chatgpt-plugin/whatsnextaction/`: `plugin.json`, `mcp.json` z OAuth DCR, `assets/logo.png`). Testni primeri spodaj so že v paketu.
V paketu NI (vpiše se v portalu): demo račun za recenzente (brez MFA), video posnetek (`demo_recording_url`, obvezen za pregled), žeton domene na `https://api.whatsnextaction.com/.well-known/openai-apps-challenge` (razvoj). Vir: developers.openai.com/plugins/deploy/submission.

### Testni primeri za obrazec 📝 (Claude, 22. 11.; EN, prilepi)

Pozitivni (aplikacija se mora odzvati; v oklepaju pričakovano orodje):
1. "Add 'call the dentist' to my WhatsNextAction inbox." → `create_stuff`; v Inboxu je nov element.
2. "What's on my Today list in WhatsNextAction?" → `list_items` (today); izpiše današnje akcije.
3. "Help me clarify my WhatsNextAction inbox, one item at a time." → `list_items` (inbox), nato `clarify_stuff` za vsak element po potrditvi.
4. "What am I waiting for from other people?" → `list_items` (waiting); izpiše Waiting For.
5. "Create a project 'Plan team offsite' with the first step 'Email Ana about dates'." → `create_project` + `create_action`; projekt z naslednjo akcijo.

Negativni (aplikacija se ne sme sprožiti):
1. "What's the weather in Ljubljana tomorrow?"
2. "Write a short poem about autumn."
3. "Book me a flight to London next Friday." (WNA ne rezervira; lahko kvečjemu zajame opomnik, če uporabnik to izrecno prosi.)

## 7 · Reddit (skupine)

Tvoj osebni račun, ne WNA. Prvih nekaj tednov samo pomoč, brez povezav.
1. Prijava na reddit.com (ali nov račun z imenom brez "WNA").
2. Pridruži se: **r/ClaudeAI**, **r/mcp**, **r/productivity**, **r/getdisciplined**.
3. V vsaki preberi pravila (desni stolpec), posebej o samopromociji; zapiši, ali imajo tedensko nit za promocijo.
4. Napiši 2–3 koristne komentarje (npr. kako nehaš pozabljati stvari, kako uporabljaš Claude za opravila), brez omembe WNA.
5. Ritem do novega leta: 2–3 komentarji na teden. Prva omemba WNA ✅ (Vladimir, 7. 12.) okoli novega leta, v vsaki skupini po njenih pravilih (tedenska nit za promocijo, kjer obstaja).

---

## Besedila 📝 (Claude, tor 17. 11.; vse EN, prilepi, kjer polje obstaja)

✅ (19. 11.): v besedilih za imenike (MCP Registry, Claude Connectors Directory, ChatGPT apps, Glama, awesome liste in podobni) **ni besede "GTD"** (pravna omejitev); ime ostane WhatsNextAction. Interno planiranje jo lahko uporablja.

- **Ime:** WhatsNextAction
- **Kratek opis (94 znakov, ≤ 100):** Capture, clarify and plan your tasks from Claude or ChatGPT: inbox, next actions and projects.
- **Kategorija:** Productivity
- **Tagi:** productivity, tasks, todo, next-actions, planning, inbox, projects, weekly-review
- **Logo:** `https://whatsnextaction.com/icon-512.png` (512 px) ali datoteka `whatsnextaction/brand/icons/wna-logo-card-G4-512.png`
- **URL strežnika:** `https://api.whatsnextaction.com/mcp` (Streamable HTTP, prijava z računom WhatsNextAction, brez API ključa)
- **Povezave:** stran `https://whatsnextaction.com` · vodič `https://whatsnextaction.com/help/connect-ai` · zasebnost `https://whatsnextaction.com/legal/privacy` · pogoji `https://whatsnextaction.com/legal/terms` · podpora `hello@whatsnextaction.com`

**Dolg opis:**

> WhatsNextAction is a calm task system: capture everything, clarify it into next actions, and review it every week. Connect it to Claude, ChatGPT or any MCP client and run your lists in plain language.
>
> What you can do:
> - Capture anything into your Inbox the moment it comes up.
> - Clarify inbox items into next actions, projects or dated tasks.
> - See what's due today and what to do next.
> - Track what you're waiting for and what you've delegated.
> - Run your Weekly Review together with your AI.
> - Work with projects, contexts, due dates, recurring actions and templates.
>
> Every tool is marked read-only or destructive, so your AI client can ask before it changes anything. Sign in with your WhatsNextAction account; your AI sees only your own lists. Free plan available.

**Primeri ukazov (kjer imenik sprašuje "example prompts"):**
1. Add "call the dentist" to my inbox.
2. What's on my Today list?
3. Help me clarify my inbox, one item at a time.
4. What am I waiting for from other people?
5. Let's do my weekly review.

## Odprto ⬜

1. Potrditev plana (Vladimir).
2. ✅ `title` na vseh orodjih (FEAT-138); po združitvi 46 orodij (19. 11.).
3. Testni račun za recenzente: demo račun (že ima podatke) ali nov ločen račun, da posnetki ostanejo čisti.
4. Microsoft Copilot Connectors: verjetno Partner Center; preverim po ponedeljku.

Viri (13. 11.): claude.com/docs/connectors/building/submission · openai.com/index/developers-can-now-submit-apps-to-chatgpt ·
modelcontextprotocol registry (mcp-publisher, DNS) · geekflare.com/guides/mcp-server-directories ·
github.com/tangency-labs/solidcraft/issues/8648 (Gemini, Mistral, Microsoft)
