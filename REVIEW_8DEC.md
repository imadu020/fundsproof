# FundsProof — Deep Review & Six-Axis Masterpiece Build (8 Dec 2026)

## Phase 1 summary (review before building)

- **Inventory:** 17 generated pages + 404, all produced by `build.py` (source of all HTML); JS in `assets/js/tool.js`, CSS in `assets/css/style.css`, ads in `assets/js/ads.js`. Calculator covers 11 destinations; seasoning planner, saved plan (localStorage), statement checklist and seasoning timeline all consume the engine's own stored outputs.
- **Honesty verdict: PASS.** No invented figures: the USA and Japan are deliberately excluded because neither government publishes a national figure; provider prices were not printed as a table because they go stale; every figure carries a checked date (5 December 2026) and a named official source. One factual error was found (below) and is corrected in Phase 2.
- **Arithmetic verdict: PASS.** Three scenarios hand-checked against the engine: (1) Germany 12 months = €992 × 12 = €11,904 ✓; (2) Canada family of 4 (spouse + 2 children) = IRCC table row 4 = CAD 43,572 ✓; (3) UK London 9 months + 1 dependant = £1,570×9 + £845×9 = £14,130 + £7,605 = £21,735 ✓. The frozen 15-figure test set passed unchanged.
- **The Canada 4-month error (found by competitor cross-check):** competitor/official cross-checking showed IRCC's current financial-support page requires bank statements for the past **6 months**; FundsProof described a 4-month working standard in the calculator's seasoning engine, the seasoning planner, the homepage and the Canada page. Corrected everywhere in Phase 2 (item A1).
- **Own-result test (Phase 1):** changing destination/family/months updated the user's own figure truthfully; the download, however, always re-snapshotted the current screen even when a saved plan existed — fixed in Phase 2 (item A4).

## Phase 2 — per axis

### 1. Working / correctness
- **A1 Canada 4 → 6 months everywhere:** seasoning engine `months: 4 → 6` in `tool.js`; homepage ("Canada reads six"), seasoning-planner table + meta description, Canada page body + meta description all corrected. The one remaining "four months" mention is inside the new dated change-log entry that records the correction itself. Dated entry added to `/2026-change-log/` ("December 2026 (correction) … checked against IRCC, December 2026"). Test updated: Canada deposit date for a 2027-06-15 application is now the engine's `addMonths(apply, −6)` = 2026-12-15.
- **A2 Have-vs-need shortfall (new):** optional "Funds you already have (in the destination currency)" input (`#fp-have`). Result shows total, have, and either "You still need X more" (gap) or "You have X more than the minimum — keep the buffer; rates move" (surplus), plus a brand-colour have-vs-need bar (width % = have/need, capped at 100). Have/gap/surplus lines are stored with the saved plan, shown in the saved-plan panel, and included in the .txt download. Arithmetic is exact integer arithmetic in the exported `shortfall()` helper; tests cover gap (11,904 − 5,000 = 6,904), surplus (15,000 − 11,904 = 3,096) and empty/null/undefined (feature hidden, returns null).
- **A3 Quebec:** calculator Canada result now carries an honest Quebec branch — MIFI figure **CAD 24,617 for one person from 1 January 2026**, stating Quebec uses its own amounts and dependant amounts differ, linking the official Gouvernement du Québec costs page (https://www.quebec.ca/en/education/study-quebec/required-conditions/costs-studies). No Quebec family rows invented. The Canada page gains the same note plus a one-row table with only that sourced figure.
- **A4 Download truthfulness:** "Download my plan" now downloads the **saved plan** when one exists (`resolveDownloadPlan(saved, current)` — tested); when none is saved it downloads the current figures and the file header says "current on-screen figures (not a saved plan)"; a saved download's header says "my saved proof-of-funds plan". Changing the apply-date field now immediately renders the seasoning engine's headline ("Money must be in by: …") inline under the field (`#fp-apply-hint`).
- **A5 Italy / Canada notes:** Italy result for months < 12 adds the pro-rata caution ("Italy publishes an annual amount for the first year of enrolment. If your course is shorter, confirm with your consulate whether a pro-rated amount is accepted before relying on the lower figure."). Canada result adds: "IRCC sets a first-year figure — a longer course does not raise the amount to show for year one."
- **A6 Germany provider fees:** Germany page and Germany calculator result now state, dated December 2026, that opening a blocked account costs provider fees on top of €11,904 — e.g. Expatrio ≈ €227 and Fintiba ≈ €277.80 in the first year (information only, no recommendation, no affiliate links) — plus: keep separate arrival cash for the first weeks, because blocked-account payouts start only after arrival and registration.
- **A7 Silent defaults:** result now prints "Course length used: N months" using the clamped value returned by the engine (input clamps 1–48), and a "1–48 months" hint sits under the months field. An empty/zero planning rate now shows "Add a planning rate to see the home-currency figure." instead of the conversion silently vanishing.

### 2. Honesty / disclosure
- **Privacy page** now discloses, in plain short paragraphs: (a) Google Analytics (G-2K72PP1KNB) loads on every page; (b) a saved plan is stored in the browser's localStorage on the user's own device and is never sent anywhere; (c) the first plan download per session may open a sponsored tab (Smartlink) and the download is never blocked or delayed by it.
- **Official sources hyperlinked** (rel="noopener", target="_blank") on every country page's source line and in the homepage sources table: GOV.UK student-visa money page, IRCC financial-support page, IND residence-permit-for-study page, esteri.it Study in Italy, Campus France, Auswärtiges Amt visa service, Spanish Ministry of Foreign Affairs, Swedish Migration Agency, Immigration New Zealand, Australian Home Affairs, Irish Immigration, and the Gouvernement du Québec costs page for the Quebec note.
- **Visible checked line:** every country page now carries "Figures checked 5 December 2026 against official sources" in the body (`.checked-line`), not only in the footer.
- About page grammar fixed: "not an consultancy" → "not a consultancy".

### 3. Interface / animation
- One motion system: `assets/js/reveal.js` adds scroll-reveal (IntersectionObserver, translateY 18px + opacity, single easing `cubic-bezier(.2,.7,.2,1)`, light 60 ms stagger) to section blocks on all pages. The `.reveal` class is added by JS only, so content is fully visible with JS off; the script returns immediately and CSS forces visible state under `prefers-reduced-motion`. The have-vs-need bar animates its width with the same easing (disabled under reduced motion). Hero still opens with the working calculator; the result panel is now the visual anchor (2px brand border + brand-tinted shadow `--sh-2`).

### 4. Mobile (release-blocking checks, arithmetic at 360 / 390 / 412 px)
- Nav links: `min-height:44px`, `display:inline-flex; align-items:center`, padding 10px 12px → every nav tap target ≥44px tall at all three widths.
- Checklist rows (saved-plan and sample-panel labels): `min-height:44px` with vertical centring → spouse/checklist tappable rows ≥44px.
- Tables: `build.py`'s `table()` now wraps every data table in `.table-wrap{overflow-x:auto}`; the calculator's JS-rendered result table is wrapped the same way. Page shell: `.wrap` is max-width 1180px with 24px side padding → content widths are 312px (360), 342px (390), 364px (412); no table can widen the page because overflow is contained inside `.table-wrap` (body already has `overflow-x:clip`). Widest table (homepage sources, 3 columns) scrolls horizontally inside its wrap instead of overflowing the viewport.
- Verdict: no 360/390/412px page-level overflow by CSS arithmetic; all primary tap targets ≥44px. (Rendered-device pass remains owner-owed — see deferrals.)

### 5. SEO
- Titles trimmed toward ≤70 chars without losing the honest keyword phrase: Sweden 118 → 53 chars, Italy 115 → 52, and Germany, UK, Australia, France, Netherlands, New Zealand, Spain, Canada, homepage, seasoning planner, cheapest and change-log titles were likewise shortened. All 17 titles remain unique; the longest remaining are About (83) and Whose Account Counts (82), left as accurate descriptive titles. Full measured list was verified by script after regeneration.
- JSON-LD: every `application/ld+json` block on every generated page was parsed with a script after regeneration — all valid.
- Sitemap `lastmod` updated to the build date (2026-12-08) for all pages.

### 6. Ads
- CLS reserves: `.ad-slot` now reserves `min-height` matching its format — leader (page-top) 90px, box formats (page-mid / page-bottom) 250px — and filled slots reserve the extra 23px of "Advertisement" label space. The existing responsive suppression (leader hidden ≤760px, with its reserve removed at that breakpoint) is intact.
- No Adsterra key, format or Smartlink wiring was changed (settled). **Noted from Phase 1:** page-mid and page-bottom share one Adsterra key (`c5b1dcd3…`) — left untouched; giving page-mid a distinct key is a console-sitting item owed from Imad's Adsterra account.

## Tests
- Before: 46 passed, 0 failed. After: **73 passed, 0 failed** (`node tests/tool.test.js`).
- New/updated coverage: Canada −6-month window (deposit date + seasoning text), shortfall gap/surplus/empty cases, Quebec figure + note presence (engine, Canada page), download-uses-saved-plan resolution logic, Germany provider-fee presence, privacy disclosures (GA ID, localStorage, sponsored tab), homepage shortfall input + apply-date hint presence. The 15 frozen figure assertions pass unchanged.

## Honest deferrals
- **Rendered-device pass is owner-owed:** mobile was verified by CSS arithmetic + source inspection in the sandbox (no headless layout engine); a real-device/Chrome pass at 360/390/412 remains for Imad's browser sitting.
- **Distinct page-mid Adsterra key is owed from the console** (page-mid/page-bottom share one key) — keys were deliberately not changed here.
- **Live Canada seasoning behaviour to be spot-checked** in a real browser after deploy (the engine change is unit-tested; the live DOM wiring of the seasoning planner with the 6-month window deserves one visual confirmation).
