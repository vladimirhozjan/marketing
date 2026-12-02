# Prompt za arhitekta: združevanje orodij MCP 📝 (Claude, 19. 11. 2026)

Kopiraj vse pod črto v sejo arhitekta (`~/Documents/wna_orchestration`).

---

Naloga: pripravi plan, kako zmanjšati in izostriti nabor orodij WNA MCP strežnika (`https://api.whatsnextaction.com/mcp`,
`wna_backend/backend_common/mcp/tool_catalog.cpp`, `specs/api/api.md` §MCP Tool Catalog). To je načrtovanje, ne
implementacija: rezultat je predlog, ki ga z lastnikom pregledava točko za točko, kaj ima smisel in kaj ne. Ne odpiraj
FEAT-a in ne spreminjaj kode, dokler lastnik ne potrdi.

## Zakaj

Glama (imenik MCP, ki nas samodejno povzame iz uradnega MCP Registryja) je 17. 11. ocenila kakovost definicij orodij
(TDQS) s **C, 2,7/5** na 78 orodjih:
- Tool Count **2/5**: "78 tools is far beyond the commonly manageable range ... could be consolidated."
- Disambiguation **3/5**: `wait_action`, `delegate_action` in `change_action_state` vsa premikajo v Waiting ali druga
  stanja; `set_due_date` je podmnožica `update_action`; `list_next_actions` se prekriva z `list_project_actions` in
  `list_today`.
- Naming Consistency **4/5**: odstopajo `new_project_from_template`, `search`, `spawn_recurring_now` (sicer verb_noun).
- Completeness **4/5**: manjka urejanje in brisanje komentarjev; nejasna semantika trajnega brisanja.

Glama oceni tudi vsako orodje posebej (A–D), na primer `create_action` D, `create_project` D, `remove_connection` D,
`list_today` B, `search` B, `delete_canvas_idea` A. Seznam z ocenami je na
https://glama.ai/mcp/connectors/com.whatsnextaction/wna; poglej, zakaj imajo pišoča orodja D, in to vključi v predlog.

Ocena Glame je postranska. Glavni razlog je, da agent v Claudu in ChatGPT pri 78 orodjih pogosteje izbere napačno
orodje ali porabi več konteksta. Konec novembra oddajamo v Claude Connectors Directory in ChatGPT apps.

## Kaj naj plan vsebuje

1. **Popis**: vseh 78 orodij v tabeli (ime, kaj dela, bere/piše/briše, kateri endpoint kliče, ali ga uporablja tudi
   vgrajeni AI asistent FEAT-071, če si deli katalog).
2. **Skupine prekrivanja** in za vsako predlog: združi (npr. stanja akcije v en `change_action_state` z razširjenimi
   operacijami; `set_due_date` v `update_action`; liste v en `list_actions` s filtrom), ohrani ločeno z razlogom, ali
   odstrani. Ciljno število orodij z utemeljitvijo (okvirno ~40–45, ni zahteva).
3. **Pravilo za oznake**: po združevanju mora vsako orodje še vedno imeti pošten `readOnlyHint` / `destructiveHint` /
   `openWorldHint` (FEAT-138, D1). Ne združuj bralnih in pišočih ali destruktivnih operacij v eno orodje, ker imenika
   Claude in ChatGPT pokažeta uporabniku potrditev po oznaki.
4. **Preimenovanja** za dosledno verb_noun, samo kjer se splača.
5. **Vrzeli** iz Completeness (komentarji, trajno brisanje): dodati ali zavestno ne.
6. **Alternative, ki jih oceniš in zavrneš ali sprejmeš z razlogom**:
   - *Code mode* (2–3 orodja, agent piše kodo proti WNA API; Cloudflare Code Mode, Anthropic "code execution with
     MCP"): moja ocena je ne, ker izgubi oznake po orodjih in zahteva peskovnik za tujo kodo. Preveri.
   - Dinamično ali postopno razkrivanje orodij (manjši osnovni nabor, ostalo na zahtevo), če ga odjemalci podpirajo.
   - Samo boljši opisi (za prekrivajoča orodja "za X uporabi to, za Y uporabi Z") brez spremembe vmesnika.
7. **Združljivost**: kaj se zgodi z obstoječimi povezavami (Claude, ChatGPT, Glama test profil), ali rabimo prehodno
   obdobje s starimi imeni, nova različica v `server.json` za uradni registry (`~/Documents/wna_deploy/mcp-registry/`, objavi se z vsakim prod releasom).
8. **Testi**: kako preverimo, da agent z novim naborom pravilno opravi tipične GTD tokove (zajem v Inbox, razjasni,
   Today, Waiting, projekt iz predloge, tedenski pregled).
9. **Trud in časovnica**: S/M/L po kosih. Velja ✅ odločitev 13. 11.: do konca novembra samo FEAT-137 in Android, nove
   razvojne postavke po 10. 12. Predlagaj, kaj (če sploh kaj) je tako poceni, da gre pred oddajo v imenike, in kaj po
   10. 12.

## Oblika odgovora

Najprej kratek povzetek (5 vrstic): ciljno število orodij, največje združitve, priporočilo glede code mode, trud. Nato
tabela popisa in predlogov. Vprašanja lastniku v formatu MADR, eno naenkrat.
