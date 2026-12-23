# taaa.sa — context for Claude Code

Static site of مؤسسة طاء الرائدة للمقاولات العامة (owner: Eng. Mustafa Al Madan). GitHub Pages publishes `main`
(custom domain `taaa.sa`, file `CNAME`) about 90 s after a merge. No build step: every page is one self-contained HTML file.
The bot (repo mmsalmadan-lgtm/taa-bot) is the back end; read its CLAUDE.md for the data model and business rules.

## Layout
- Public company site (launched 3 Dec 2026, Arabic only, owner's choice): `index.html`, `structure/`, `finishing/`, `about/`,
  `join/`, `contact/`, `404.html`, `robots.txt`, `sitemap.xml` are GENERATED — edit `tools/site/build.py`, then run
  `python3 tools/site/build.py . --live` from the repo root (it also stamps the shared menu and footer into the hand-kept
  `price/` and `store/`). No demo pictures and no projects pages go live: the projects templates and demo images come back
  only with real projects, photos and each customer's consent. `python3 tools/site/build.py <dir>` (no `--live`) writes the
  review templates with demo pictures into `<dir>` for trying a section first — never commit that output.
- `a/index.html` — the CLIENT's quality approvals page (3 Dec 2026): token from the hash (then removed from the address bar),
  `POST …/bird-webhook/quality`; released areas only, each party's acceptance date and signed form (15-minute link), filter
  chips by trade. No findings, notes or names. noindex and in robots.txt.
- Home look (3 Dec 2026, Siteaware study, «بلا صور الآن»): faint vertical guide lines on light sections (`--gline`, off ≤620 px);
  the quality section is `.qa-wrap` = the four steps beside `PHONE`, a drawn WhatsApp chat of an inspection request labelled
  «مثال توضيحي». Photo slots: `photo(key, demo, alt)` renders `assets/photos/<key>.jpg` (hero, about, structure, finishing)
  only when the file exists — consented real photos only; nothing shows until then.
- `f/index.html` — the bot's web forms page (`FORM_PAGE` = https://taaa.sa/f/), opened from signed WhatsApp links.
- `d/index.html` — «لوحة متابعة طاء», the office dashboard (the main work here).
- `d/audit.html` — the old «تدقيق طاء» audit app's code with a data shim. It is NOT shown to users: the dashboard runs it in a
  hidden iframe (`audit.html?ro=1#<token>`, `?ro=1` makes its `set()` a no-op) and evaluates `SNIP` (model(), fcChart) inside
  it to get every audit figure (`AUD`: per-project P keyed by project name, forecast FC, alerts F, fund…). Change its maths
  only on purpose; it is the source of the forecast chart and alerts.

## API (bot edge function)
`API = https://zkbwrgulnsycqqfbwkee.supabase.co/functions/v1/bird-webhook/dash`, header `x-form-token` = the person's signed
12-h link from the bot menu (kind `dash`). GET → sections + projects for his roles. POST ops: `reg` / `save` (data panel,
parked until «تأكيد» in WhatsApp, suppliers excepted), `audit` (load audit state + `at`), `audit_save` (`state`, `base` =
the `at` it was loaded from; a newer save → **409**, the page drops its copy and asks to reopen). Allowed origins are in the
bot's `ORIGINS` (taaa.sa).

## Dashboard structure (d/index.html)
- `TABS`: home · proj (projects) · money «المالية والمحاسبة» (`MTABS`: rcv receipts+claims+`dueBlock`, cus custody, subs,
  cash `cashBox`, prof `profitCards`) · buy «المشتريات» (`BTABS`: req, log, sups `supsBox`) · site «التنفيذ والجودة» (`STABS`:
  q quality+defects, i inspections «الفحوصات» (insp, findings, gates, qaplan, bfqa — Phase 4), p pours, u units) · sales · rat · sys · data.
- Home = a brief overview only (owner's rule): waiting chips, KPI strip, forecast chart (`fcbox`, tips), top-3 alerts, health.
  Detail opens on click via `morePage` (fc / fund / alerts / coll / wait). Don't add long lists to home.
- Project record: header buttons (تعديل المشروع، مراحل التنفيذ), tabs inst (contracts + installments; a single contract does
  not repeat header numbers), exp, subs, docs, notes. `ptitle(p)` shows the project number badge (`.pcode`); search includes it.
- «المستندات» (`recTab "docs"`, `docsTab`): `p.docs` from the bot (RV / PO / GRN / supplier invoice / PV, newest first), filter
  chips by type (`docF`), one card each; «فتح PDF» → `openDoc` → `api({op:"doc", t, id, i})` → short-lived signed URL (the
  window is opened inside the click so it is not blocked; blocked → same tab). No `p.docs` = bot not yet deployed → a note.
- «المبيعات» (`salesView`, when `D.leads` comes from the bot; admin/pricing): KPI strip, status chips (`leadF`, `LST`), one card per
  quote request (`leadCard`): draft packages with net margin (<8% red, <10% amber), the 950–1,050 competitors' check, buttons for
  the draft quote / sales file / cost file (PDF, Excel) / quote sent and, under «التفاصيل والمخططات», each customer drawing (`openDoc` t lf/lq/ls/lc/lcx/lsent),
  facts, conflicts, open points, edit notes, log. Approval and sending stay in the bot card. Extra works follow as before.
- Project numbers: `S-yy-nnn` structural / `F-yy-nnn` finishing (e.g. S-25-003), made by the bot (`core/projcode.ts`).

## Editing in place (no separate entry section — owner's rule)
All audit data is edited where it is shown: `editForm(title, build)` (fields text/num/select/area/date/head; check, save, del)
→ `edLoad()` / `edSave()` via `api({op:"audit"|"audit_save"})`. Find the audit project with `aProj(S, p)` (by `p.aid`, name as
fallback). Constants: `ELEMENTS`, `EXPC`, `EL_STATES`, `INST_ST`, `WHEN`. The bot writes each save back into project.fin,
suppliers and settings.finance.

## Owner's UI preferences
Salesforce-like cards, 2 per row on a phone · accounting colours (`--acc*`), engineering colours (`--eng*`), alert colours kept
apart; `CATC` for expense categories · official Saudi riyal symbol (SAR font, U+20C1) for money · no information repeated on a
card or page · finance things live under المالية, purchases under المشتريات · mobile first (header buttons go under the title).
- An unknown input is «—» with «لم يُدخل», never «0 ⃁»; a total built on it says so (e.g. «الفائض قبل إضافة النقد» while
  `AUD.cashDone` is false — the audit counts cash as entered only when it is > 0). Cash on home comes from the audit (`A.cash`),
  the same figure as the funding page and the forecast.
- Navigation is in the browser history (`navSync` after every `draw`, `popstate` restores; same URL because the hash is the
  token): the phone's back gesture goes one step back. An open dialog is its own step (wrapped `showModal`/`close`).
- Touch targets ≥44px on `pointer:coarse`. Run `npx impeccable detect --json d/index.html` before a PR (must come back `[]`).

## Visual language «طاولة الرسم» (redesign 2026-11-13; surfaces, heads, status marks and buttons superseded by «لوح الموقع» below)
- Light only (owner: light background). Cool concrete page `--bg #F1F3F4`, white surfaces, the company navy `#1D2533` for text
  and actions (`--ui`), the logo red `--brand #C62026` only in the mark. Colour = meaning: ledger green, blueprint blue,
  red/amber alerts. `--faint` is the lightest text allowed (4.5:1 on the page).
- Type: Readex Pro (`--f-disp`) for titles and large figures, IBM Plex Sans Arabic (`--f-text`) for reading; both start with
  the "SAR" face so the riyal sign renders everywhere.
- Shell: `<aside class="side">` holds the header and the nav. ≥1080px it is a sticky side navigation (groups «الأقسام» /
  «الإدارة» from `TABS[].g`, icons from `ICO`); below that it is `display:contents` → top bar + sticky sideways pill strip.
- Page head `page(icon, title, sub, fam)` → `header.ph` (since 16 Nov: title over a hairline with a short family-colour stroke, see «لوح الموقع») (title may be a
  node, e.g. the project number badge). Sub-tabs are a segmented control; `.panel` is a separate surface under it.
- Home: `hero()` (date + greeting only, no figures), `startHere()` («ابدأ من هنا»: the waiting items in order, cash first while
  it is not entered), `ledger(K)` (the same KPI list grouped يدخل / يخرج / النقد), the forecast, then alerts + health.
- Projects: `.finder` (one search field + filter chips with counts) and a live result count.
- Motion: `main.enter` fades each new place in (set in `draw()` when the place changes; focus moves to `main`); the forecast
  bars rise once per session (`.intro`); dialogs are a bottom sheet on phones; buttons answer presses. All off under
  `prefers-reduced-motion`.
- Sign-in: brand above one card; activation shows numbered steps and a progress bar (`.auth.stepped`, not `.steps` — that
  class is the home step list).
- Verified on this redesign: every thousand-separated figure on home, projects, finance, subcontractors, a project's payments
  and the funding page is identical to the previous version, and the edit-in-place saves (stages, installment, contract, cash
  and fixed costs) produce the same audit state.

## «لوح الموقع» (16 Nov 2026, owner approved the direction from before/after of home and a project)
Owner's references: track3d.ai for layout and spacing, siteaware.com/platform for colours and cards. Borrowed as ideas only —
no logos, illustrations, wording or layouts copied. It is a layer at the end of the `<style>` block over «طاولة الرسم» above;
markup and JavaScript are unchanged.
- Page `--bg #F5F6F7`, white flat surfaces with hairline borders (`--line`), no lifting shadows; radii 6 / 8 / 10 px.
- One navy board per page: the FIRST page-level figure strip (`main>.kpis:not(.kpis~.kpis)`; later strips stay light) is `--board` navy with white labels; money in = mint
  `--b-in`, out `--b-out`, engineering `--b-eng`, warn/bad flags and negative figures (`.v.neg` → `--b-bad`) tinted for the dark ground. Nested `.kpis` stay light.
- A figure's family is a dot before its label (`.kpi .l::before`), not a side bar. A status is a 3-px rule across the TOP of its
  card (`.card.warn/.bad`, `.aq`, `.dcard`, `.dqc`, `.alx`, `.ovtodo`, wall tiles) — no coloured side stripes anywhere new.
- Page head `.ph`: title over a full-width hairline with a short family-colour stroke on it. Section titles (`.hsh`, `.fch2`,
  `.kh`, `.ovg h3`) sit over a hairline rule.
- Actions are pills (`.pbtn`, `.hbtn` navy; `.sbtn` outlined). Sub-tabs are an underlined row. Desk nav: the current place is a
  navy pill. The project overview's sections sit on the page (no box inside a box).

## English (2026-11-13)
- «English / العربية» button in the header (and on the sign-in card); the choice is kept per device (`localStorage taa.dash.lang`).
  English sets `<html dir="ltr" lang="en">`; layout uses logical properties (`text-align:start/end`, `inset-inline-*`).
- Only the interface is translated: `EN` (Arabic → English; `{n}` = a number/amount, `{x}` = any text such as a name) applied to
  every text node and placeholder/aria-label/title by a MutationObserver (`trTree`), the Arabic kept on the node and put back
  when switching back (`unTree`). Names, notes, installment names and other data stay as written.
- A new Arabic UI string shows in Arabic in English mode until it is added to `EN`. To find them: render every view with
  `taa.dash.lang=en` and list text nodes still containing Arabic (names and notes are expected to stay).
- Never put program logic on displayed text (option values, checks): the text may be English.

## Acting from the dashboard (2026-11-13)
- «بانتظارك» rows carry the bot's row ids (`sec("wait").data.ids`): each card is a button that opens `openChat(id, title)`, a sheet
  that talks to the bot through `POST op chat` — bot messages as bubbles (WhatsApp *bold* rendered, attachments as links),
  its buttons, list options and form links as controls, a text box for answers it asks for. A 428 `{pin:true}` asks for the PIN
  and resends. Closing the sheet after any action reloads the dashboard (`load(true)`). The rules live in the bot only.

## «المساعد» (2026-11-13)
- Tab `bot`: the bot as a page — `chatPanel("قائمة", {page:true})` starts at the bot's menu, kept in `ASSIST` while you move
  between pages; «القائمة من البداية» restarts. The same `chatPanel` is the sheet a «بانتظارك» item opens (`openChat`).
- 📎 sends a photo/video/PDF (`op chat {file}`); photos over 1.5 MB are shrunk on the device (long side 2000 px, JPEG 0.85).
- Executors sign in for this only: GET returns `chatOnly:true` → only the «المساعد» tab, no figures, office footer hidden.

## Phone alerts (web push, 2026-11-13)
- Header button «التنبيهات» → `pushDialog()`: turn on (`Notification.requestPermission` straight from the tap → `op push_key`
  → `pushManager.subscribe` → `op push_sub {sub, ua}`), test (`op push_test`), turn off (`push_unsub` + unsubscribe). iPhone
  without home-screen install gets the add-to-home-screen steps (`.isteps`); blocked permission gets the settings steps.
  `pushSync()` re-sends the subscription once a day per device; signing out unsubscribes the device.
- `d/sw.js` (scope /d/): shows the alert (icon-192, badge-96, tag "taa"), a tap focuses an open dashboard (postMessage
  `{go:"bot"}`) or opens `/d/?go=bot`. It caches nothing. `d/manifest.webmanifest` + `apple-touch-icon.png` make the
  dashboard installable (iOS 16.4+ needs that for alerts). Home-screen apps on iPhone have their own storage → sign in again
  there with the PIN.
- «المساعد» first asks `op inbox` (messages the bot sent while alerts were on, shown once, with their buttons) and shows the
  menu only when there is nothing new; each later visit appends anything new (`ASSIST.pull()`).
- Checked: `scratchpad rd/push.cjs` (mocked API, subscribe stubbed — headless Chromium has no push service) and a real
  push event delivered to sw.js through CDP (`ServiceWorker.deliverPushMessage`, needs `chromium.launch({channel:"chromium"})`).

## Phase 1: sources, data completion, recorded money (2026-11-13)
- Home ledger rows carry `est` (cash / collections / forecast / profit / vat): when `D.prov.missing[est]` is not empty the row shows
  «تقديري — ينقصه N بنود» (`.estm`, opens `more("dq:<cat>")`) and a warn flag it covers is not repeated. Under the ledger,
  `provBox()` («مصدر الأرقام ودقتها», a `<details>`): per figure its source and freshness (audit last save, Qoyod last sync, cash
  book), actual vs forecast, reconciled or not, and what it lacks. Source parts are joined by « · » so each part translates.
- «اكتمال البيانات» = `more("dq")` / `dqPage`: chips (not done / I can act / done), one card per item (kind, title, status, owner
  role), `dqDialog` (detail, evidence, owner names, affects, status select + note when `it.can`; admin sets the custody fee rate),
  `dqAdd` (admin/accountant), `histDialog(tbl,id)` (op history). The step «بيانات ناقصة أو غير مطابقة…» sits in «ابدأ من هنا».
- `edSave`: a 428 `{pin, reason, changes}` opens `moneyConfirm` inside the edit sheet (the changes, the reason when correcting, the
  PIN; the sheet's own buttons hidden meanwhile); 401 `{badPin}` asks again keeping the reason; «رجوع» cancels with nothing saved.
- The chat treats 401 `{badPin}` as a wrong PIN (asks again), not as a lost session.
- Checked with `scratchpad rd/p1.cjs` (mock `merge/dash_p1.json`).

## Phase 2: purchases and the budget (2026-11-13)
- The purchases section (bot `dash.ts`) now carries KPIs «التزامات مفتوحة», «مستحق للموردين», «طلبات باستثناء على الميزانية» and a
  «الميزانية» column (exception / within budget with what is left / no approved budget); rendered by the generic `cards()`.
  New statuses: partial (استلام جزئي), cancelled, closed (مغلق ✓). Checked with `scratchpad rd/p2.cjs` (mock `merge/dash_p2.json`).

## Phase 3: the home page answers five questions (2026-11-14, corrected after the owner's review)
- With `D.fc`, `D.home`, `D.fcMe` (money roles) `home()` → `home3()`: «ابدأ من هنا» = decisions ranked by money × urgency, the data
  queue step and «تحديث توقعات المشاريع» (`more("fcq")`); `answers()` (cash per scenario, risk by class, documented delays vs
  unverified progress vs missing reports, stuck items — forecast tiles carry «تقديري»); `w13Box()` (base scenario bars; the forecast
  page adds evidence-only dots and a scenario switch `FCS`); the ledger from `homeK(AUD)` with the base-scenario lowest and the
  estimated projects' profit; `provBox()`.
- Pages `p3Page`: fc13 (scenarios table, basis share bar `.bsb`, first-shortfall causes, weeks, receipts by class with entitlement/
  overdue/claim/evidence, payments with basis — spread work summed per project, excluded, missing → dq, assumptions, «إعدادات
  التوقع» `setDialog` → op fc_set), risk (one section per class with evidence and limits; how remaining cost was estimated and the
  benchmark's projects), behind (delays / unverified / no plan / reporting gaps / bottlenecks), blocked, decide, fcq (completion queue).
- Project overview `costCard()`: revenue, actual (parts), unpaid, committed (incl. blank sub agreements), uncommitted or «غير مقدّرة»,
  EAC («على الأقل» when a floor), profit; budget original / approved revisions / current + pending revision (approve/reject for an
  admin who did not ask: `budgetDec`); last forecast update; classes with evidence; buttons «تحديث التوقع» (`revDialog`: items
  «الوصف | الكمية | الوحدة | السعر» or one amount + basis, execution dates, payment days, collection date + evidence per instalment,
  reason, owner, review date → op fc_rev with `base` = docV) and «طلب تعديل الميزانية» (`budgetDialog` → op budget_rev).
- Checked with `scratchpad rd/p3.cjs` (mock `p3/dash_p3b.json` from `p3/gen2.mts`) at 390/1280/EN — no errors, no horizontal scroll;
  `rd/p3rev.cjs` fills and saves the revision sheet (mocked API) and checks the request body.

## Home rebuilt (owner shape brief, 14 Nov 2026)
- `home3()` (money roles, with `D.home`): `hero()`, then `.hsum` chips (decisions / missing on you / alerts, each jumps to its section), then
  «قرارات تنتظرك» (`D.home.decide` minus forecast-built kinds `HEST` cash/loss and alerts `HALERT` floor; 3 at most via `homeDec`, the rest
  → `more("decide")`; each button runs the record's own action through `doAct`: bot sheet / data item / budget / revision), «ناقص يمنع الأرقام
  الصحيحة» (my open data items, `kind!=="decision"`, by number of figures affected, progress bar), «تنبيهات موثوقة» (floor items, not repeated
  when the project already has a decision), then two folded `<details class="hest">`: «الأرقام الرئيسية» (ledger + provBox) and «أرقام تقديرية»
  (forecast decisions without the «تقديري:» prefix, `answers()`, `w13Box()`, the forecast queue link). Other roles keep the previous home.
- After the owner's review («محشو كلام، مافيه charts»): under the chips the recorded figures `homeNums()` (contracts, collected, remaining
  + due now, spent, cash) and `.hcharts` = `collChart()` (bars per project: length = contract, green = collected, amber = due now, value =
  remaining; tap opens the project) beside `w13Box` (estimate). Decision rows are one line (`homeDec`: title, kind · age · owner, amount,
  button; the cause opens in place from «السبب» on the short line — see below).
- After the Impeccable critique (14 Nov 2026), order: compact greeting (`.hero.sm`, one line with the date) → chips → `homeNums()` →
  `collChart()` → decisions → `w13Box` (estimate, after the decisions) → missing → alerts → folded. `openKnown(o)` (= `AUD.cashDone`, or a
  dated documented source) gates every cash verdict built on the forecast's opening balance: while unknown, `w13Box` shows «لا يمكن الحكم —
  الرصيد النقدي لم يُدخل» + «أدخل الرصيد» and labels the bars net flow from zero; `answers()` says «لا يمكن الحكم»; the folded lowest balance
  is «—». The folded ledger is «أرقام أخرى ومصدرها» and drops what the strip shows (collected, still with clients, spent, cash) — one
  source per figure on the page.
- Decision rows stay one line (owner's rule); the short line is a `<details class="hwhy">` whose «السبب» opens the full title and the cause
  in place (`.hcause`) — no hover tooltip, readable on a phone. Below 1080 px the account actions (language, alerts, PIN, sign out) sit in
  `#acctMenu`, a dropdown under «الحساب» (`#acctBtn`, `#ghA.open`); it closes on choosing an action (focus returns to «الحساب» after its
  dialog, `ACCT_BACK`), a tap outside (swallowed, so it never presses what lies under it), focus leaving it, Escape, crossing the breakpoint,
  and sign-out (`acctShut()` in `signedOut`). On the desk `#acctMenu` is `display:contents`; DOM order = screen order = focus order
  (update, language, alerts, PIN, sign out) — no CSS reordering.
- Header name (owner, 15 Nov 2026): «المهندس/المهندسة» shows as «م.» («Eng.» in English), after trimming spaces and direction marks;
  one helper `nameOf()` (load and language switch; `hero()` uses `nameClean()`); the name wraps instead of being cut — three lines at most on the desk (full name in the tooltip), two below 1080 px, where it shares
  the row with «الحساب».
- «مساحتي»: an empty «بانتظار اعتمادي» / «متأخر» section is not drawn (its chip already says «لا …»). Chips jump to the section that
  actually holds their first item (`secOf` — an overdue task with no update sits in «يحتاج تحديثاً منك») and move focus there; a count of
  0, or items no section shows, is a plain label (`.hchip.none`); the role chip always links (its section is always drawn). The overdue
  count is the overdue ids that resolve to cards. A person whose every role is exactly «المبيعات» or «التسعير وعروض الأسعار» (`CUST_ROLES`,
  the bot's admin.ts labels) gets no «0 مشاريع مسندة لك» line and no «لا مشروع مسند لك» banner; the bot still sends that gap as text —
  a bot-side code is the follow-up. On phones «مساحتي»'s one-column lists (`.hsec .clist`, `.hest-in .clist`) keep label | value side by side.
- Not built yet: ranking by «what it unblocks» (the bot ranks by money × urgency), one-press execution for decisions that have no action in
  the bot, and the same layout for non-money roles.

## «مساحتي» as each person's home (owner shape brief, 14 Nov 2026)
- Non-management roles land on `wsView`: `hero()` (greeting skips titles like «م.»), `.hsum` chips, then the role's first section (`WSROLE`,
  matched on `D.ws.who.roles` names: engineer «شغل اليوم» = cards whose go-action is `site`; accountant «الدفعات والتحصيل» = approvals + collection
  cards; procurement «طلبات اليوم» = `buy` cards + approvals; sales «عملاؤك» and pricing «عروض بانتظارك» from `D.leads`, `wsLead`), then for
  everyone: «بانتظار اعتمادي», «يحتاج تحديثاً منك» (no/stale update or missing), «متأخر», «مهام أخرى عليك», the gaps banners, and folded
  «كل بنودي» (the previous chips + full lists, `WSOPEN`). A card appears once; chips count all approvals/overdue wherever shown.
- «متابعة الفريق» moved to «مركز القيادة» → sub-tab `team` (`wsTeam`), shown when `D.ws.team`.

## Phase 4: inspections (2026-11-14)
- Sub-tab «الفحوصات» under «التنفيذ والجودة»: the bot's sections `insp`, `findings`, `gates`, `qaplan`, `bfqa`, drawn by the generic
  section cards (no special code). EN strings added. Checked with `scratchpad rd/p4.cjs` (mock `p4/dash_p4.json` from `p4/gen.mts`).
- After the owner's review: home ledger profit says how many projects rest on an unvalidated company ratio (`F.totals.benchmark`, left
  out of the total); risk page class `benchmark`; the forecast's «خارج التوقع» shows each excluded project's uncommitted amount.

## Consolidated spec stage 2 (2026-11-14)
- Home ledger profit row = «ربح المشاريع المشمولة فقط» with «N من M مشروعاً — ليس ربح المحفظة» (`F.totals.coverage`). Risk page: per company
  ratio its sources with completeness / comparability (admin «تأكيد» → `benchSrcDialog` → op `bench_src`), the minimum of sources, and
  «ما يشمله مجموع الربح المتوقع» (included, each group left out, contract evidence). fc13: a stress row under each scenario
  (`x.stress`) and «تعرّض غير مجدول» (`C.unscheduled`). «إعدادات التوقع» has `benchMin`. Checked with `rd/p3.cjs` on `p4/dash_s2.json`.

## Consolidated spec stages 4–5 (2026-11-14)
- Nav «المبيعات والعقود» (`TABS` sales, ids changes/leads/estimates/quotes/ccontracts/variations) with sub-tabs `SCTABS` / `SCT`
  (الفرص والعملاء = `salesView` · التسعير · عروض الأسعار · العقود · الأعمال الإضافية), drawn by `salesContracts(m)` from the bot's
  register sections (generic cards). Admin: «صلاحيات الاعتماد والموافقة الإلكترونية» → `salesSetDialog()` (prefilled from `D.salesSet`;
  sends only what changed) → op `sales_set`. Approval and sending stay in the bot's cards.
- Nav «المستندات والسجلات» (`TABS` docs, ids docreg/doccomplete/docmatrix, `ICO.docs`).
- Project «المستندات»: FILE cards show the review status; an admin (not the uploader) presses «مراجعة» → `reviewDoc(d)` → op
  `doc_review` (contract: «موقّع من الطرفين وكامل»). Upload adds event date and external reference.
- `q/index.html`: the CUSTOMER's quotation-acceptance page (`POST …/bird-webhook/accept`, token from the hash, then removed from the
  address bar): view → choice (accept / changes / decline) → name, capacity, consent tick, one-time code → receipt. Riyal symbol via
  the SAR font (copied from d/). No cost, margin or internal data on it.
- Checked with `scratchpad rd/s4.cjs` (mock `p4/dash_s4.json` from `p4/gen_s4.mts`, 390/1280/EN, no errors, no horizontal scroll, EN
  strings complete except names/data), `rd/ss.cjs` (settings dialog prefill + body), `rd/q.cjs` (acceptance flow, wrong code, missing
  consent, voided link, missing token).

## Consolidated spec v2 (15 Nov 2026): navigation and actions on records
- Navigation per spec §2: المبيعات والعقود · مقاولو الباطن والتعاقدات (`subc`, `SUBTABS`/`SUBT`, `subcView`: subreg, opps, offers, awards, and the
  certificates subk/certs as «المستخلصات والأداء») · المشتريات والمواد (`BTABS`: matreq, reqs+purchases, log, ownmat, suppliers) · التنفيذ والجودة
  (`STABS`: programme, lookahead, dailyplan+teams, ptasks+constraints, inspections, dreports, defects «التسليم والضمان», quality, pours, units) ·
  المالية ومراقبة التكلفة · المستندات والسجلات.
- Actions drawn from the bot (`cards()`): `s.data.add` → buttons above the cards; `s.data.rows[i].acts` → buttons in the card (`.cacts`);
  `actForm(s, def, row)` builds the form from `def.fields` (text/area/number/date/select/multi/bool/lines with `cols` and `opts`), prefills
  `row.data`, posts `op act {sec, act, row, data, opId, pin?}`; 428 `{pin}` asks the PIN; success → toast + `load(true)`. No rules here.
- Checked with `scratchpad rd/s6.cjs` (mock `p6/dash_s6.json` from `p6/gen_s6.mts`: the bot's own section builders on controlled test records)
  at 390/1280/EN: every new sub-tab, no horizontal scroll, an action form submitted (body checked). The only console errors come from the
  mock answering `op purchases`/`op matbudget` with `{ok:true}` (pre-existing boxes that expect real data).

## Project Command Center, rented labour, wall display (spec 14 Nov 2026, stage 1)
- Nav «مركز القيادة» (`TABS` cmd, shown when `D.cmd`; `cmdView`, sub-tabs `CTABS`/`CT`): العمليات الآن (`cmdNow`: counts, `syncBar` — field /
  figures / Qoyod times kept apart, old or missing says so in words —, interventions `ivCard`, the map note, project cards `cprojCard` →
  `cprojDlg`), خطة الأسبوع (`cmdWeek`, classes `WCLS`), بدء المشاريع (`cmdStarts`/`startCard`, checks ✓ ✗ ?), التنفيذ والتحصيل (`cmdColl`:
  `protPanel` with the 28-day `nearChart`, the ladder `ladder()`, queues of `rcvCard`; what is unknown on every receipt is said once),
  اجتماع الإدارة (`cmdReview`, an agenda). Statuses carry a glyph AND a word (`stBadge`, `glyph`), never colour alone.
- Interventions act through the generic `actForm` with the pseudo-section `ivSec()` = `{id:"cmdiv", data: D.cmd.iv}`; a derived item offers
  «متابعة كتدخل» (the «new» form prefilled from the record). Amounts appear only when the bot sent them (`cash.protection.floor` present).
- Nav «الموارد والعمالة» (`resView`, `RTABS`/`RT`): the bot's lsup/lwk/lreq/ltsh/linv sections, generic cards and actions.
- Wall display: a GET answer with `display` (role «display») → `wallStart` (body.wallmode, no nav) → `wallView`: rotating panels
  (`wallPanels`, 20 s, pause / next, progress rule off under reduced motion), open interventions always on the side, refresh every 5 min
  (`wallRefresh`), a stale banner when the data is older than 15 min, a screen wake lock. The bot strips amounts; the page shows none.
- `actForm`: a required select with no value starts on «— اختر —» (no silent first-option default).
- Checked with `scratchpad rd/cc.cjs` (mocks `p7/dash_cc.json`, `dash_cc_eng.json`, `dash_wall.json` from `p7/gen_cc.mts`: the bot's own
  command.ts/labour.ts on controlled records): 390/1280/EN, engineer view has no riyal sign, wall 1920×1080 + phone, rotation and pause,
  an intervention action body, no horizontal scroll, no console errors.

## Data quality (spec 14 Nov 2026, stage 1)
- With `D.quality` (money roles) the Command Center gets a sixth sub-tab «جودة البيانات» (`cmdQuality`) and `cmdNow` shows `qualityBox(C.quality)`:
  last field update / last financial reconciliation, missing inputs, discrepancies, violations, specific sentences. `cmdQuality`: figure cards
  (`traceDlg`: kind actual/calculated/estimated, rule, sources, excluded, assumptions, freshness, the open items that weaken it), freshness rows
  against the policy with connectivity apart, `policyDlg` (admin, PIN → op `quality_policy`), reconciliation results, the `q` issues of the
  register, the source-ownership list. Register cards and `dqDialog` show an item's `q` (type, violation vs review, record, impact, correction).
- English covers the page's own labels and the bot's fixed labels; issue titles, evidence and policy reasons come from the bot in Arabic.
- Checked with `rd/cc.cjs` (mock `p7/dash_cc.json` incl. quality from the bot's `quality.ts`): 390/1280/EN, trace and issue sheets open, no errors.

## Reconciliation questions (14 Nov 2026)
- The bot's section `asks` («أسئلة المطابقة») sits in «المستندات والسجلات» (generic cards and actions: new / resend / close). EN strings added.

## Operations coordinator (spec 14 Nov 2026, stage 1)
- With `D.cmd.coord` (the bot's core/coord.ts) the Command Center gets «المنسّق» (`cmdCoord`: state and template chips `COF`/`COT`, one card per open
  obligation — scope, owner, date, missing, consequence, backup, which module chases it) and «مخاطر قادمة» (`cmdRisks`: level counts, receipts
  affected — each once, amounts only for money roles —, risk cards with the latest action date, its basis, proposed actions and the limits of the
  conclusion in a `<details>`, «تقييم التنبيه» → act `coord.mark`, data needing verification kept apart, warning metrics, admin «سياسة المتابعة»
  → act `coord.policy` with PIN). Fixed labels are in `EN`; case and risk sentences come from the bot in Arabic.
- Checked with `scratchpad rd/co.cjs` (mocks `p7/dash_co_cc*.json` from `p7/gen_co.mts`: the bot's coord.ts on controlled records): 390/1280/EN,
  engineer view without amounts, a filter, a rating posted (body checked), the policy form prefilled, no errors, no horizontal scroll.

## Agent team (spec 14 Nov 2026, stage 1)
- With `D.cmd.agents` (the bot's core/agents.ts) the Command Center gets «فريق المساعدين» (`cmdAgents`): service health (last scheduler run, failed
  jobs) apart from the work's state, assignment issues, one card per agent (health glyph + word `AGH`, built status `AGB`, open cases by state,
  what it lacks, permissions in a `<details>`), the restricted list, and for an admin the controls (stop / resume / pause a scope / AI limit →
  acts `agents.*`, PIN) with the last changes. Agent texts come from the bot in Arabic.

## Agent control foundation, second stage (owner's review 14 Nov 2026)
- `cmdAgents`: readiness as FIVE stages per agent (`STG`, `a.stage`, labels `G.stages`) — never one «built» word; assignment = one card per ROOT
  cause (`G.issues[].cases`), the proposal per responsibility and what management confirmed (`G.owners`), act `agents.owners`; usage table per
  agent · workflow · model with tokens and an estimated USD cost («غير معروف» when tokens or price are missing — never 0); the scheduler's run
  cycles (`service.hist`), event vs periodic timing, what each pause mode still allows (`G.modes`), pilot readiness per project (`G.pilot`).
- `cmdCoord`: conflicts as banners; each case shows its communication owner, owning agent and handoffs, the REPORTED updates (always «غير متحقق»),
  and the buttons takeover / handoff / resume (acts `coord.*` from `K.acts`).
- Checked with `rd/ag.cjs` on mocks from `p7/gen_co.mts` + `p7/gen_ag.mts`: 390/1280/EN, engineer without admin buttons, no errors, no horizontal scroll.

## How to change and verify (the owner expects Claude to check its own work)
1. `git fetch && git checkout -B <branch> origin/main` (always from a fresh main — PRs are squash-merged).
2. Test locally: `python3 -m http.server 8765` in the repo + Playwright (Chromium is pre-installed), routing the API to mock
   `dash.json` / `prod_state.json` captured from production. Check phone width (390 px) and every tab you touched; read the
   console for errors. Never test a save against production.
3. PR via `gh api` → squash merge → wait ~90 s → fetch `https://taaa.sa/d/index.html` (from Supabase `pg_net` when the shell
   can't reach it) and confirm the new code is live; then compare the totals on the page with production data.
Known good totals (2026-11-09): contracts 14,259,433.75 · collected 7,751,477.43 · due now 201,663.50.

## Review and test levels (owner-approved after the 3-PR gstack pilot, 15 Nov 2026)
- **Level 1 — mock (every PR touching `d/`):** the local kit `CC/tools/taa-browse` (outside this repo; synthetic data only) serves
  this checkout with the API rewritten to a mock and drives gstack's headless browser as four synthetic accounts (owner, site
  engineer, accountant, sales) at phone width; compare against `origin/main` and prove each fix on the rendered page (roles,
  ownership, transitions, failure paths — not only screenshots). The kit refuses non-localhost URLs.
- **Level 2 — isolated staging:** none exists for the bot; no end-to-end tests until one exists and its isolation from production
  data, credentials, webhooks and external services is verified.
- **Level 3 — production, read-only:** after every merge, the kit's smoke script waits for the new code and checks the public pages
  (200, no console errors, sign-in loads on a phone). It never signs in or submits.
- **Review:** `/code-review` on every PR. gstack `/review` as a second reviewer only for PRs touching sign-in/sessions,
  roles/permissions, money/payments/contracts, or customer pages (`q/`, `f/`). At most two passes; an unresolved Critical/High is
  never merged; leftovers are listed in the PR body. Impeccable stays the design authority. Merge and deploy only with the owner's
  approval. gstack skills are invoked by hand only — no hooks, no `/ship`, `/land-and-deploy` or `/canary`.

## Open items
- «المستندات» tab and the bot behind it are live (2026-11-09; bot ebed7cd deployed). It lists documents issued from then on;
  older PO / GRN / PV have no stored PDF. Not yet checked with real data or against the known-good totals (needs a dash link).
- GET /dash is slow (~25 s) — cache or trim.
- Data still missing in the audit: salaries/fixed costs, input VAT and paid VAT (VAT due is inflated), petty-cash balance,
  existing client custody deposits.
- Custody fee %: set by management from the data-completion list (no fee until then); VAT on custody purchases (ask Amr).
- 8 projects have no contract date (year 2025 assumed for their numbers).
- Ahmed Zaki (S-25-003): see the reconciliation item in «اكتمال البيانات» (audit 600k vs Qoyod 450k).

## «الخريطة» — first tab of «مركز القيادة» (owner's brief 15 Nov 2026; server: taa-bot core/sitemap.ts)
- `cmdMap(m, M, wall)` draws `D.cmd.map` (or `D.display.map` on the wall) through ONE persistent site model (`ISO`, `isoMount`/`isoUpdate`/`isoRender`; a
  refresh updates it in place, the camera keeps its place). Isometric, metres; projects at their documented coordinates (`mapPlane`). Far out: lit
  beacons `.mk.mproj` (code, name, status colour AND drawn icon; overlapping plates collapse by priority red > yellow > grey > green). From
  `ISO_KM` px/m or on selection: each project's structure from its RECORDED stages (`isoStack`/`isoMode`): concrete (done), fresh concrete (a
  poured pour still curing), plywood formwork with protruding rebar (pour stages), faded grey = not done (owner 15 Nov: every stage shown, the ones not done faded — `isoFade`; plain = not started, fine dash = the audit says the
  floor is in progress but not which part (unk/work), red dashed outline = violation. Starter bars stay above poured columns until their slab is
  concrete. No machinery, nothing moves at rest; the ONLY stage animation is a recorded change formwork → concrete arriving with fresh data
  (`ISO.prev` vs now, 1.5 s: concrete rises, formwork goes). Reduced motion: no camera flight, no rise. Zoom: Ctrl/⌘ + wheel, two fingers,
  buttons, double-click (a plain wheel / one finger keep scrolling the page). Wall: beacons only, no controls. Phone (≤760 px): the details open
  in a bottom sheet (`isoSheet`, peek 42vh ↔ full). With Mapbox the markers are the same beacons and the panel shows `isoThumb` of the model.
  The model is a representation of the stage on a standard footprint, said on the page; not the drawings.
- Side: the alert list (red, yellow, grey) synchronised with the map, then «يحتاج تحديد الموقع» (admin: «تحديد الموقع» → `map.geo`). A chosen
  project replaces the side with `mapPanel` (colour reasons, progress only with an approved method — reported vs verified, levels with source,
  today's recorded work, pours with `mapPour`: readiness, conflict, the three inspection cards with their notes, the next action, obstacles, the next
  payment for money roles). Buttons = the server's `acts` for this person, through `actForm` (`mapAct`), PIN where required; the bot's own steps
  (signed forms, fix photos, «تمت الصبة») open the pour in «المساعد». Hover = tooltip (mouse only); tap/Enter opens; phones scroll to the panel.
- `wsAct` opens a map card's project and pour (`a.pid`, `a.pour`). The map tab hides the field-sync bar (the map has its own data time).
- ONE HEALTH: the wall's and the page's counters (`cmd.counts`) and the map colours are the same server value (`applyHealth`).
- Every map action row carries the pour version (`<pid>@<ver>~…`); a 409 (changed meanwhile) reloads the page. Violation box `.mviol`
  shows the lifecycle (open → ack → assigned → assessed → closed) with its history; no «لا ينطبق» anywhere.
- Admin «إعداد الخريطة الجغرافية» → `map.base` (public pk. token + style, PIN).
- Buildings everywhere (owner 15 Nov): no dots — each project is its building at every zoom (grid: enlarged far out, `isoMinPx`; Mapbox: the drawing
  marker sized from metres per pixel). ORIENTATION: `p.geo.bearing` (clockwise from north) + `len` × `wid` (m) from settings/geo~ (bot `map.orient`, admin + PIN)
  turn and size every drawing through `ISO_XF` (`isoXfOf`, `isoXY`; boxes draw the faces that face the viewer, `isoFaces`); the annex is at the back, the
  front edge (local y = 12) is the façade. Mapbox from `MAP3D_Z` (16.5): the same recorded structure as fill-extrusion layers (`isoSolids`, `mapGeo3D`,
  `isoLngLat`) at the true place, angle and size; selecting tilts to 55°. Tool «ضبط اتجاه المبنى» (`orientDialog`, panel, admin): satellite-streets view,
  fixed outline with the façade edge, angle / length / width, the corrected centre (≤ 300 m), PIN. Without Mapbox: angle on a turning preview.
  SHAPE: `p.geo.shape` (bot `map.shape`) replaces the standard 16 × 12 plan with the drawings own outline, columns, annex, plot and floor height
  (`isoPlanOf` → `ISO_PL`: centred on (8, 6), turned half a turn so the façade street is the front; beams between neighbouring columns on a grid line).
  Slabs on any outline: `isoPrism`/`isoGhostPoly`/`isoMeshPoly`/`isoPropsPoly`; Mapbox solids carry `ring`. Paste dialog «شكل المبنى من المخططات»
  (`shapeDialog`, admin, preview first, PIN, clear). The orient tool shows the real outline and hides length/width for a shaped project.
  WALLS: with `shape.walls[level]` and that floor's blockwork part (`blk`, from the audit) each floor gets its walls (`isoWallPieces`: solid between openings,
  under/over windows 0.9/2.2 m, over doors 2.1 m; `isoWalls`) — blockwork done = blocks (`ISO_MAT.blk`), otherwise dashed; `shape.fence` + `p.fence` = the
  boundary wall (2.5 m, gates open). No record → nothing drawn. STAGE STEPS «مراحل البناء» (panel, shaped projects; owner: «more detailed, by each stage»): `isoSteps(p)` = the stages in the order of work
  (dig, repl, foot, beam, fill, gslab, per floor cols then slab / blk / lnt IN THE ORDER THE RECORDS SHOW — done before in progress before not
  started, the usual order when all are done —, the parapet, fence) with states; concrete elements carry contractor phases `<key>@1/@2` (columns: rebar → formwork,
  slabs/beams: formwork → rebar; `isoPhaseMode` → modes rebar / form / site) then the pour; DETAIL: block courses on finished walls (`isoCourses`), lintels and
  shoulders over/beside every opening (`isoLintels`, audit lnt*, weight 1, optional), the roof parapet (الوارش, from the roof stage), a pump + mixer with the boom
  to the element ONLY while a pour is «pouring» (`isoTrucks`, static); SITE SET-UP: steps start with «السور المؤقت» / «لوحة المشروع» (p.setup from
  the bot); drawn as sheet panels on the plot edge (until the permanent wall) and the signboard as a long dark banner along the street frontage on the fence line (red mark + picture panel, as on the company's sites), or RED DASHED where the bot flags one missing
  (`isoSetupPieces`); panel «تجهيز الموقع» with «تأكيد / تحديث» → act map.setup (`mapAct`). MEP: slabs, beams and columns get a third phase
  «سباكة وكهرباء» (`isoMepOn`: conduits + sleeves; a conduit up each column); every phase's state comes from the element's own pour checks (`chk`) when one exists;
  REALISM (shape with column sections): columns at their schedule section, strip footings on lean concrete under the grade beams (`isoStrips`),
  bitumen on footings/necks/beams once the backfill is recorded (from the ground-beam step), ribbed slab phases (`isoRibbed`: deck on props and joists →
  block rows, ribs, hidden-beam bands, rib steel, top mesh → conduits → concrete with edge drop beams), stairs in each stairwell (`isoStairs`).
  REALISTIC 3D VIEW «عرض واقعي ثلاثي الأبعاد» (`real3d`, panel button for shaped projects): three.js r128 + OrbitControls (pinned, loaded on demand,
  `load3d`), `r3Build` turns the same `isoStack(p)` (stage cut included) into meshes — procedural textures (`r3Tex`: concrete, plywood, block courses,
  sand, corrugated sheet, hollow blocks), sunlight with shadows, ACES tone mapping, render on demand; previous / next through the same steps. `MAPV.cut {pid, key: step}` shows the building up to that step
  (`isoStepOf`), a blockwork step opens its floor (slab hidden), steps before the backfill show the footings in the open excavation. Earlier: FLOOR CUT `MAPV.cut {pid, key}` hid that floor's
  slab and everything above in `isoStack` — the drawing, the panel picture and the Mapbox solids alike.
  STAGES: `p.el` (the audit's states) drives the earthworks: dug and not backfilled → excavation floor (`pit`, gravel once «الإحلال» is done);
  «الدفان» done → an earth platform (`isoGrow` of the base outline, 0–1.0 m) that buries the footings (`hidden`), necks and beams rise out of it;
  «صبة الأرضية» (`gslab`, new audit element, weight 2, optional — `EL_OPT` mirrors audit.html OPT_EL; the edit form shows a missing optional stage as
  «غير مشمول», never «لم يبدأ») = a slab on the backfill. The panel levels list carries every stage in the order of work: earthworks, footings, beams, backfill + ground slab, floors, boundary wall.

## «مساعد المشروع» in the map panel (owner's requirement 16 Nov 2026; server: taa-bot core/passist.ts)
- `mapPanel` shows a one-line summary under the colour (verified of applicable, critical count) and `assistBlock(p.assist)` at the end of the panel; the
  Command Center project sheet `cprojDlg` shows the same block for EVERY project (finishing ones have no map). The block: the score WITH its calculation, counts per state, critical gaps first (red edge), the rest
  folded, each gap with its reason, sources of a conflict, the decision it affects, the person and the basis (or the assignment gap), follow-up state,
  due, replies (always «غير متحقق» until reviewed); known-and-verified folded; who was asked and when; decisions for the project manager / management;
  what does not apply. Admin: «بطاقة تفعيل التجربة» (recipients, exact first requests, not asked and why, allowed / not allowed, decisions) and the
  activate / stop buttons. Actions through `masAct` → `actForm` with `D.cmd.assist.acts` (sec `passist`); `wsAct` routes `a.sec === "passist"` there.
- Checked on the local end-to-end bot (`tools/taa-browse/localbot`, `/_tick` added, `PORT` env): block rendered, activation refused for a recipient
  outside the approved scope, 375 px without horizontal scroll. Strings are Arabic only (not yet in `EN`).

## Building-materials store (3 Dec 2026)
- `store/index.html` = taaa.sa/store («مواد»), built on the price page's shell (same head, header, footer, ticker); talks to the bot's
  `…/bird-webhook/shop` (catalog / order / view). The business now belongs to Rent a Tool — open changes and decisions are in the bot
  repo's `HANDOFF.md` (VAT on the fee, Ali Reda as recipient, RAT payment, brand name, switching it on). Menu link «مواد» on index, price and store.

## «خطة الحديد» and «مشاريعي» (23 Dec 2026; server: taa-bot core/steel.ts)
- One record, two places (owner): the PROJECT page holds the plan (`recTab "steel"` «الحديد», `steelView(panel, "proj", pid)`: request → call → receive);
  «المشتريات» ← «طلبات وأوامر الشراء» shows only what a project requested (`steelView(m, "buy")`: price, approve, issue, invoice, pay). `STPM` = the acts
  that belong to the project page. Buttons are the server's `row.acts` through `actForm`; prices only when the bot sent them; PDF = `openDoc` t `spo`.
- «مشاريعي» (`myProjects`, `mineP`, `MYROLES`): a site engineer / supervisor / MEP engineer lands on HIS projects (from `D.cmd.projects`, already limited by
  the bot) and opens each one: overview (`cprojBody`, shared with `cprojDlg`) and steel. No amounts. «مساحتي» stays as his second page.
- English mode takes the plan's own English names (`L2`). Checked on the real bot code on a local server (owner, supervisor, JR, finance, accountant).
- «المواد» (same day): the project tab holds every material, for structural and finishing projects. `steelView`: material chips (`MATF`), «كل المواد» = progress per
  material against its ceiling + what waits for this person + «مواد بلا حصر»; one material = its orders. Buttons «+ طلب مادة», «طلب زيادة», «لا نحتاج الباقي» come from the
  bot's acts. `actForm` lines: `fixed` (no add/delete), `hide` / `ro` columns, option labels in English as the third value.
