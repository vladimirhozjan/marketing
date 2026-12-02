# Plan: združevanje orodij WNA MCP (arhitekt, 19. 11. 2026)

Predlog za pregled z lastnikom, točko za točko. Ni FEAT, ni sprememb kode.
Vir: `wna_backend/backend_common/mcp/tool_catalog.cpp`, `wna_orchestration/specs/api/api.md` §MCP Tool Catalog.

## Povzetek

- **78 → 46 orodij** (9 bralnih, 37 pišočih). Nobena združitev ne meša bralnih in pišočih ali destruktivnih in nedestruktivnih.
- **Največje združitve:** 16 list + `get_template_targets` → `list_items`; `defer` / `wait` / `set_due_date` → `change_action_state`;
  5 trajnih brisanj → `delete_item`; 3 premiki → `reorder_item`; 3 statistike → `get_overview`.
- **Code mode: ne** (potrjujem). Postopno razkrivanje: ne (imeniki pregledajo fiksen seznam). Samo boljši opisi: da, kot prvi korak.
- **Trud:** opisi S; združevanje M (katalog + usmerjanje + oznake asistenta FEAT-071 + testi + spec); eval M.
- **Odprto:** ali gre karkoli pred oddajo v imenike (odločitev 13. 11.) — glej vprašanja.

## Ugotovitve iz kode

- Katalog si deli vgrajeni asistent FEAT-071 (`user_service/.../assistant`: `tool_catalog()`, `find_tool`). Vsa orodja so torej
  tudi orodja asistenta; `tool_labels.cpp` (koraki, oznake sprememb, `needs_confirm`) je vezan na imena orodij in se spremeni skupaj.
- Infrastruktura že podpira eno orodje z več endpointi prek `selector` (`get_item`, `reorder_item`) — združevanje je mehansko poceni.
- `needs_confirm` asistenta je odvisen od argumentov (npr. `operation=trash`), oznake MCP pa so na orodje. Zato orodje z vsaj eno
  destruktivno operacijo ostane `destructiveHint: true` za vse operacije — to že velja za `change_action_state`.
- API nima endpointov za urejanje / brisanje komentarjev (ne v backendu ne v aplikacijah).

## Popis in predlogi

Oznake: R = bere (`readOnlyHint`), W = piše nedestruktivno, D = `destructiveHint: true`, O = `openWorldHint`.

### Bralna (28 → 9)

| Orodje | Oz. | Endpoint | Predlog |
|---|---|---|---|
| list_inbox | R | GET /inbox | → `list_items(list=inbox)` |
| list_next_actions | R | GET /nextActions | → `list_items(list=next)` |
| list_today | R | GET /today | → `list_items(list=today, date)` |
| list_calendar | R | GET /calendar | → `list_items(list=calendar, start, end)` |
| list_waiting | R | GET /waiting | → `list_items(list=waiting)` |
| list_someday | R | GET /someday | → `list_items(list=someday)` |
| list_completed | R | GET /completed | → `list_items(list=completed)` |
| list_archived | R | GET /archived | → `list_items(list=archived)` |
| list_trash | R | GET /trash | → `list_items(list=trash)` |
| list_overdue | R | GET /overdue | → `list_items(list=overdue)` |
| list_projects | R | GET /projects | → `list_items(list=projects)` |
| list_recurring | R | GET /recurring | → `list_items(list=recurring)` |
| list_tags | R | GET /tags | → `list_items(list=tags)` |
| list_project_templates | R | GET /projectTemplates | → `list_items(list=project_templates)` |
| list_project_actions | R | GET /project/action | → `list_items(list=project, project_id)` |
| list_project_completed | R | GET /project/{id}/completed | → `list_items(list=project_completed, project_id)` |
| get_template_targets | R | GET /projectTemplates/{id}/targets | → `list_items(list=template_targets, template_id)` |
| get_item | R | GET /{type}/{id} | ohrani |
| search | R | GET /search | ohrani; preimenuj `search_items` |
| get_engage | R | GET /engage | → `get_overview(kind=engage)` |
| get_stats | R | GET /stats/count | → `get_overview(kind=counts)` |
| get_completed_stats | R | GET /completed/stats | → `get_overview(kind=completion)` |
| get_horizons | R | GET /horizons | ohrani |
| get_canvas | R | GET /project/{id}/canvas | ohrani |
| list_comments | R | GET /{type}/{id}/comments | ohrani |
| list_project_members | R | GET /project/{id}/members | ohrani |
| list_connections | R | GET /connections | → `list_connections(status=accepted)` |
| list_pending_connections | R | GET /connections/pending | → `list_connections(status=pending)` |

`list_items`: en enum `list`, parametri, ki veljajo le za nekatere liste (`date`, `start`/`end`, `project_id`), so v opisu
navedeni po listi; napačna kombinacija → `invalid_arguments`. Odpravi prekrivanje next / project / today, ki ga je našla Glama.

### Stuff (5 → 4)

| Orodje | Oz. | Endpoint | Predlog |
|---|---|---|---|
| create_stuff | W | POST /stuff | ohrani |
| update_stuff | D | PUT /stuff/{id} | ohrani |
| clarify_stuff | D | POST /stuff/{id}/transform | ohrani |
| change_stuff_state | D | POST /stuff/{id}/{op} | ohrani; doda op `someday` |
| move_stuff_to | D | PATCH /stuff/{id} | → `change_stuff_state` (`completed` = obstoječi `complete`, `someday` = nov op) |

### Akcije (8 + convert_project → 5)

| Orodje | Oz. | Endpoint | Predlog |
|---|---|---|---|
| create_action | W | POST /action | ohrani |
| update_action | D | PUT /action/{id} | ohrani; prevzame `set_due_date` |
| change_action_state | D | POST /action/{id}/{op} | ohrani; doda op `defer` (type, date, time, duration) in `wait` (waiting_for) |
| defer_action | D | POST /action/{id}/defer | → `change_action_state(op=defer)` |
| wait_action | D | POST /action/{id}/wait | → `change_action_state(op=wait)` |
| set_due_date | D | POST /action/{id}/due | → `update_action(due_date, due_time)` — **preveriti**, da PUT z rokom ne spremeni stanja kot /due |
| delegate_action | D | POST /action/{id}/delegate | ohrani ločeno (drug človek; asistent vedno potrdi); opis: "samo čakaš na nekoga → `change_action_state(wait)`" |
| convert_action_to_project | D | POST /action/{id}/transform | → `convert_item(id, to=project)` |
| convert_project_to_action | D | POST /project/{id}/transform | → `convert_item(id, to=action)` |

### Projekti (4 → 3)

| Orodje | Oz. | Endpoint | Predlog |
|---|---|---|---|
| create_project | W | POST /project | ohrani |
| update_project | D | PUT /project/{id} | ohrani; prevzame `area_id` / `goal_id` |
| set_project_horizon | D | PUT /project/{id}/horizon | → `update_project` (strežnik pokliče oba PUT, ko sta poslana oba dela — **preveriti** obnašanje pri delni napaki) |
| change_project_state | D | POST /project/{id}/{op} | ohrani |

### Premiki, brisanja, komentarji

| Orodje | Oz. | Endpoint | Predlog |
|---|---|---|---|
| reorder_item | W | POST …/move | ohrani; doda `list=horizons`, `list=template_actions` (+ `template_id`) |
| move_horizon_item | W | POST /horizons/items/{id}/move | → `reorder_item(list=horizons)` |
| move_template_action | W | POST /projectTemplates/{id}/actions/{aid}/move | → `reorder_item(list=template_actions)` |
| delete_recurring | D | DELETE /recurring/{id} | → `delete_item(type=recurring)` |
| delete_horizon_item | D | DELETE /horizons/items/{id} | → `delete_item(type=horizon_item, move_to)` |
| delete_canvas_idea | D | DELETE /project/{id}/canvas/ideas/{iid} | → `delete_item(type=canvas_idea, project_id)` |
| delete_project_template | D | DELETE /projectTemplates/{id} | → `delete_item(type=project_template)` |
| delete_template_action | D | DELETE /projectTemplates/{id}/actions/{aid} | → `delete_item(type=template_action, template_id)` |
| add_comment | W | POST /{type}/{id}/comments | ohrani |

`delete_item` je edino orodje za trajno brisanje; opis pove, da stuff / akcije / projekti gredo samo v Trash
(`change_*_state` op `trash`) in se trajno ne brišejo. To odgovori na Glamino "nejasno trajno brisanje".

### Ponavljajoče, Horizons, platno, predloge (21 → 14)

| Orodje | Oz. | Endpoint | Predlog |
|---|---|---|---|
| create_recurring | W | POST /recurring | ohrani |
| update_recurring | D | PUT /recurring/{id} | ohrani |
| spawn_recurring_now | W | POST /recurring/{id}/spawn | ohrani; preimenuj `create_recurring_instance` |
| skip_recurring_instance | D | POST /recurring/{id}/instance/delete | ohrani (D, ne sme v isto orodje kot spawn) |
| add_horizon_item | W | POST /horizons/items | ohrani |
| rename_horizon_item | D | PUT /horizons/items/{id} | ohrani |
| mark_horizons_reviewed | W | POST /horizons/reviewed | ohrani |
| add_canvas_idea | W | POST …/canvas/ideas | ohrani |
| update_canvas_idea | D | PATCH …/canvas/ideas/{iid} | ohrani |
| save_project_as_template | W | POST /projectTemplates | ohrani |
| rename_project_template | D | PUT /projectTemplates/{id} | ohrani |
| add_template_action | W | POST …/actions | ohrani |
| update_template_action | D | PUT …/actions/{aid} | ohrani |
| new_project_from_template | W | POST …/instantiate | → `apply_template(id, title, outcome)` |
| add_template_to_project | W | POST …/append | → `apply_template(id, project_id)` |

### Ljudje (8, ostane)

| Orodje | Oz. | Endpoint | Predlog |
|---|---|---|---|
| invite_connection | D O | POST /connections/invite | ohrani |
| respond_to_connection | D | POST /connections/{id}/{op} | ohrani |
| remove_connection | D | DELETE /connections/{id} | ohrani |
| share_project | D | POST /project/{id}/share | ohrani |
| unshare_project | D | POST /project/{id}/unshare | ohrani |
| add_project_member | D | POST /project/{id}/members | ohrani (lastnik 19. 11.: brez `set_project_member`) |
| update_member_role | D | PATCH /project/{id}/members/{uid} | ohrani |
| remove_project_member | D | DELETE /project/{id}/members/{uid} | ohrani |

## Pravilo za oznake

Spec §MCP Tool Catalog dobi pravilo: orodje združuje samo operacije z enakimi oznakami. Unit test v
`mcp_tool_catalog_test.cpp` preveri, da imajo vse poti orodja isto metodo-razred (vse GET ali nobena). Seznam 16
"pure-add" orodij v specu se posodobi (`move_*` izgine, `apply_template`, `create_recurring_instance` pridejo).

## Preimenovanja

Samo `search` → `search_items`, `spawn_recurring_now` → `create_recurring_instance`. `new_project_from_template` in
`move_stuff_to` izgineta z združitvijo. `rename_*` ostanejo (glagol_samostalnik, jasen pomen).

## Vrzeli (Completeness)

- **Urejanje / brisanje komentarjev:** ne zdaj; ločen FEAT-147 (`wna_orchestration/features/later/`, roadmap Later) — lastnik 19. 11.
- **Trajno brisanje:** rešeno z `delete_item` in opisi (brez novih zmožnosti).

## Alternative

- **Code mode — zavrnem.** Izgubi oznake po orodju (imenika Claude in ChatGPT potrjujeta po oznaki), rabi peskovnik za tujo
  kodo na našem VM, asistent FEAT-071 bi rabil drug model izvajanja. Korist (manj konteksta) dosežemo s 46 orodji.
- **Postopno razkrivanje — zavrnem.** `notifications/tools/list_changed` odjemalci podpirajo neenotno, naš strežnik je
  brez stanja, imeniki pregledajo fiksen seznam. Claude ima iskanje orodij že na strani odjemalca.
- **Samo boljši opisi — sprejmem kot 1. korak.** Za vsako skupino prekrivanja "za X uporabi to, za Y uporabi Z". Brez
  spremembe vmesnika, brez tveganja za povezave. Popravi Disambiguation, ne Tool Count.

## Združljivost

- Odjemalci (Claude, ChatGPT, Glama) ob vsaki seji pokličejo `tools/list`; strežnik je brez stanja → nova imena se pojavijo
  sama. Povezave (OAuth) ostanejo.
- Uporabnikova "vedno dovoli" dovoljenja v Claudu so po imenu orodja → po spremembi spet vpraša. Sprejemljivo.
- **Tveganje imenikov:** objavljena aplikacija v ChatGPT in Claude Connectors Directory po spremembi orodij verjetno rabi
  ponovni pregled (**preveriti** v pravilih obeh). To je glavni argument, da združevanje gre pred oddajo ali da oddajo zamaknemo.
- Prehodna stara imena: ne predlagam (skrita imena nihče ne vidi; dodaten kod brez koristi).
- `server.json` (`~/Documents/wna_deploy/mcp-registry/`): verzija se nastavi sama ob prod releasu (`publish.sh`); Glama pobere iz registra sam.

## Testi

- Unit: katalog (oznake, edinstvena imena, pravilo enakih oznak), usmerjanje `tool_call` za vsak `list` / `op` / `type`,
  `tool_labels` asistenta (koraki, `needs_confirm` za `trash`, `delete_item`, `delegate_action`).
- Eval (nov, lokalno): ~20 tipičnih ukazov (zajem v Inbox, razjasni, Today, Waiting, projekt iz predloge, tedenski pregled,
  trajno brisanje idej) prek Claude API proti lokalnemu `/mcp`; merimo pravilno izbrano orodje in končno stanje v bazi;
  primerjava 78 vs 46. Isti nabor požene asistent FEAT-071.
- Glama: po izdaji ponovno oceni sama.

## Trud in časovnica

| Kos | Trud | Kdaj |
|---|---|---|
| A. Boljši opisi (prekrivanja, trajno brisanje) | S | zdaj, pred oddajo (lastnik 19. 11.: ni povezano z Androidom) |
| B. Združevanje 78 → 46 (katalog, usmerjanje, asistent, spec, unit testi) | M | zdaj, pred oddajo |
| C. Eval nabor | M | zdaj, skupaj z B |
| D. Urejanje / brisanje komentarjev | L | ne zdaj |

## Odločitve lastnika (19. 11.)

1. Vse zdaj, pred oddajo v imenike (ni povezano z Androidom).
2. En `list_items` za vseh 17 list.
3. `defer` / `wait` → `change_action_state`, `set_due_date` → `update_action`; `delegate_action` ostane ločen.
4. En `delete_item` za vseh 5 trajnih brisanj.
5. Komentarji: ne zdaj, ločen FEAT-147.
6. Ostale združitve in preimenovanja kot predlagano, razen `set_project_member` → 46 orodij.

---

# Dopolnitev 19. 11.: ocene Glame po orodjih (cilj: vsako orodje najmanj B)

Vir: https://glama.ai/mcp/connectors/com.whatsnextaction/wna. Ocene sem prebral za 76 od 78 orodij (pri
`update_template_action` in `wait_action` ocena ni potrjena), obrazložitve pa samo za tri orodja z oceno D. Glama dovoli
le kratke citate, zato so obrazložitve spodaj povzete.

## Ocene

- **A (9):** delete_canvas_idea, delete_horizon_item, delete_recurring, get_template_targets, list_connections,
  list_pending_connections, list_tags, set_due_date, skip_recurring_instance, unshare_project
- **B (~21):** add_canvas_idea, add_template_to_project, convert_project_to_action, defer_action, delegate_action, get_engage,
  get_horizons, get_stats, list_completed, list_inbox, list_overdue, list_project_members, list_today, list_trash,
  mark_horizons_reviewed, remove_project_member, reorder_item, respond_to_connection, save_project_as_template, search,
  set_project_horizon, spawn_recurring_now
- **C (~44):** vsa ostala, med njimi skoraj vsa `create_*`, `update_*`, `change_*_state`, `list_*` brez razlage
- **D (3):** create_action 1,9, create_project 1,8, remove_connection 1,9

Glama oceni vsako orodje v 6 dimenzijah (1–5, povprečje = TDQS): **Purpose** (kaj dela in kako se razlikuje od podobnih),
**Usage Guidelines** (kdaj ga uporabiti, kdaj ne, katera je alternativa), **Behavior** (stranski učinki, povratnost, kdo
je še prizadet), **Parameters** (pomen, oblika, privzete vrednosti in odvisnosti parametrov poleg sheme), **Conciseness**,
**Completeness** (ali agent uspe v prvem poskusu).

## Skupni vzrok za D in C

1. **Opis samo ponovi ime.** "Create an action.", "Create a project.", "Remove a connection." dobijo Purpose 2 in
   Completeness 1.
2. **Parametri v shemi nimajo opisov.** create_project ima 0 % opisanih parametrov, create_action 61 %. Pri `id` ni
   napisano, od kod agent dobi id.
3. **Opis ne pove, kdaj orodje uporabiti in kdaj ne.** Ni napisano, kdaj create_stuff, kdaj create_action in kdaj
   create_recurring, ali kdaj remove_connection in kdaj respond_to_connection.
4. **Opis ne pove učinkov.** Manjkajo privzete vrednosti, začetno stanje, kaj orodje vrne, ali je dejanje povratno in kaj
   se zgodi drugi osebi.
5. **Ni vzrok:** oznake (hints). Glama izrecno napiše, da oznake varnostni profil že pokrijejo.

Zakaj imajo nekatera orodja oceno A: njihov opis v enem stavku pove še posledico, npr. "its active instance stays as a
normal action" ali "without changing its state". Zato so brisanja ocenjena bolje kot dodajanja.

## Standard opisa (za vsako orodje)

V 2–4 stavkih in največ okoli 400 znakih, angleško:
1. **Kaj orodje naredi in kaj je rezultat:** v katero listo ali stanje gre element in kaj orodje vrne (npr. `id`).
2. **Kdaj ga uporabiti:** po imenu navedi alternativo ("For X use `<tool>`").
3. **Učinki:** ali je dejanje povratno (npr. "Trash, restorable with `change_*_state` restore") in kdo je še prizadet.
4. **Ključne privzete vrednosti in omejitve:** npr. Free cap projektov ali `scheduled_date` in `due_date` ne skupaj.

**Shema:** vsak parameter dobi `description` z obliko (`YYYY-MM-DD`), privzeto vrednostjo, odvisnostmi ("required with X",
"not together with Y") in pri id-jih z virom ("from `list_items` list=projects"). Vsaka vrednost enuma ima kratek pomen.

**Varovalo (unit test v `mcp_tool_catalog_test.cpp`):** vsak parameter ima `description`, noben opis ni enak naslovu, vsako
ime orodja, ki ga opis omenja, obstaja v katalogu, opis ni daljši od meje.

## Primer: trije D, prepisani

- **create_action:** "Create one action directly (already clarified). Lands in Next Actions unless `state` says otherwise;
  CALENDAR needs `scheduled_date` or `start_date`, WAITING needs `waiting_for`; `scheduled_date` and `due_date` are
  exclusive. In a personal project it inherits the project's tags. Returns the new `id`. To capture an unclarified thought
  use `create_stuff`; for a repeating action use `create_recurring`."
- **create_project:** "Create an active project (multi-step outcome). `outcome` is the done-state in one sentence.
  Optional link to your own Horizons area or goal (ids from `get_horizons`). Free tier has an active-project cap. Returns the
  new `id`; add actions with `create_action` (`project_id`). From a template use `apply_template`; from an existing action
  use `convert_item`." Plus opisi vseh 6 parametrov.
- **remove_connection:** "End an accepted connection (either side can). Not reversible: reconnecting needs a new
  `invite_connection`. In every project you both share, the non-owner leaves; their claimed action returns to the backlog;
  a project left with no other member becomes personal. Delegations already sent stay. `id` from `list_connections`. To
  decline a pending invitation use `respond_to_connection`."

## Kaj zahteva katero orodje (46 končnih)

| Orodje | Mora povedati poleg kaj dela |
|---|---|
| list_items | za vsak `list` en stavek pomena (next = naslednja akcija vsakega projekta + samostojne; project = vse akcije enega projekta; today = scheduled + due + ročno); kateri parametri veljajo za katero listo; vrstni red; ostranjevanje s `cursor` |
| get_item | od kod `id` po tipu; kaj vrne (komentarji in prilog ne) |
| search_items | najmanj 2 znaka; po čem išče; ni Reference; za liste raje `list_items` |
| get_overview | `kind`: engage (kaj delati zdaj), counts (števila list), completion (po dnevih) |
| get_horizons, get_canvas, list_comments, list_project_members, list_connections | kaj vrne; od kod id; `status` accepted/pending |
| create_stuff | zajem nerazjasnjenega v Inbox; `client_key` naredi ponovni klic varen; za razjasnjeno uporabi `create_action` / `create_project` |
| update_stuff | samo naslov in opis; za stanje `change_stuff_state`, za razjasnitev `clarify_stuff` |
| clarify_stuff | stuff izgine iz Inboxa in postane akcija / projekt; `outcome` obvezen za projekt; privzeto stanje next |
| change_stuff_state | pomen vsake operacije; trash je povraten (restore); someday ali complete brez razjasnitve |
| create_action | glej primer |
| update_action | pošlji samo polja, ki se spremenijo; rok tu, stanje ne; za premik stanja `change_action_state`, za drugo osebo `delegate_action` |
| change_action_state | pomen vsakega op (vključno z defer, wait, assign/unassign na deljenem projektu); kateri parametri za defer / wait; trash povraten |
| delegate_action | samo Team povezave (`list_connections`); druga oseba dobi akcijo; pri tebi gre v Waiting; samo čakaš → `change_action_state` wait |
| convert_item | to=project (outcome obvezen) / to=action (zaledne akcije gredo v Trash) |
| create_project | glej primer |
| update_project | delna posodobitev; na deljenem projektu `tags` in horizon samo tvoji; `area_id` / `goal_id` null počisti |
| change_project_state | pomen operacij; kaj se zgodi z akcijami projekta |
| add_comment | komu je viden (deljen projekt), največ 2000 znakov in 50 na element; ni urejanja / brisanja (FEAT-147) |
| reorder_item | `position` od 0; za katero listo kateri id; samo vrstni red, stanje ostane |
| delete_item | **trajno**, edino trajno brisanje; za vsak `type` posledica (glej delete_recurring / delete_horizon_item, ki imata A); stuff / akcije / projekti samo v Trash |
| create_recurring, update_recurring | RRULE primer; `date_type`; da ustvari primerke sam; urejanje ne spremeni obstoječega primerka (preveriti) |
| create_recurring_instance, skip_recurring_instance | kdaj (ni aktivnega primerka) / kaj ostane |
| add_horizon_item, rename_horizon_item, mark_horizons_reviewed | ravni; kaj pomeni "reviewed" (Weekly Review) |
| add_canvas_idea, update_canvas_idea | `parent_id`, `converted`; samo lastnik projekta |
| save_project_as_template, rename_project_template, add_template_action, update_template_action, apply_template | kaj se kopira (akcije, ne datumi, preveriti); apply_template: nov projekt ali dodaj v obstoječega (`project_id` iz `list_items` list=template_targets) |
| invite_connection | pošlje e-pošto na poljuben naslov; samo Team sprejme; ne-uporabnik dobi povabilo za registracijo |
| respond_to_connection | samo prejeta povabila; za umik ali konec povezave `remove_connection` |
| remove_connection | glej primer |
| share_project, unshare_project, add_project_member, update_member_role, remove_project_member | vloge write / read_only; samo Team povezave; unshare odstrani vse; remove_project_member na sebi = zapusti |

## Brez spremembe vmesnika in z združevanjem

- **Brez spremembe vmesnika (samo opisi in `description` v shemi):** vse točke standarda. To dvigne Purpose, Usage,
  Behavior, Parameters in Completeness, torej oceno po orodju. Imena, parametri in tipi ostanejo, zato povezave ne trpijo.
- **Z združevanjem (FEAT-148):** Tool Count, Disambiguation in Naming na ravni strežnika. Usage Guidelines po orodju se
  tudi popravi, ker je manj alternativ, ki jih je treba razlikovati.
- **Priporočilo:** opisov ne pišemo dvakrat (za 78 in nato za 46). Standard gre v FEAT-148 kot nova odločitev, opisi pa se
  napišejo neposredno za 46 orodij. Arhitekt (J2037) teče, zato je zdaj še pravi trenutek, preden pride slicer.
- **Tveganje za B:** obrazložitev za orodja s C nisem prebral (75 strani). Standard izhaja iz rubrike in treh obrazložitev za D.
  Po izdaji Glama oceni znova. Če katero orodje ostane pod B, ga popravimo posebej.
