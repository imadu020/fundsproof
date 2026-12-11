# FundsProof — Enhancement + SEO/Query Pass (11 Dec 2026)

Live: https://fundsproof.pages.dev/ (verified 200 before starting; 17 pages → 20 pages).
Live GSC/Bing query data was PARKED (websites login unavailable) — this pass used
keyword/competitor research instead. No ranking is promised; #1 is the aim.

## Headline correction (competitor cross-check → official source)
Ireland was shown as €12,000/year everywhere (calculator engine, homepage table,
cheapest table). Irish Immigration's own "Information on Student Finances" page
(checked 11 Dec 2026) states: immediate access to at least **€10,000** for the
academic year (course over 8 months); **€833/month or €6,665 total, whichever is
lesser**, for 8 months or less; six months of statements on headed paper; sponsor
rules; €10,000 education-bond alternative for degree students. Engine, tables,
FAQ and a new Ireland page now use the official figure; a dated correction entry
was added to /2026-change-log/.

## Queries targeted (evidence: competitor pages ranking for these intents)
Competitors inspected 11 Dec 2026: Khokhar Consultants "bank statement for
student visa" (Pakistan-focused, by-country table), jobsincanadadaily proof-of-
funds calculator (Canada-only), nextbench.ai bank-balance-by-country, GA Advisors
UK/USA F-1 guides, studyabroadcalc/visaora Ireland pages (both correctly
€10,000). Gaps closed: Ireland had a calculator entry but no page; USA F-1 (high
Pakistan search intent) had only a homepage note; no document-checklist tool.

- "Ireland student visa proof of funds / bank balance" → NEW /ireland-study-funds/
- "USA F1 visa proof of funds / how much bank balance / I-20" → NEW
  /usa-f1-proof-of-funds/ with an I-20 gap calculator (visitor's own I-20 total
  minus documented school funding minus funds available; no invented US figure)
- "bank statement checklist student visa / how many months of bank statements"
  → NEW /bank-statement-checklist/ builder (destination window, sponsor,
  large-deposit, loan, scholarship toggles; download .txt matches preview)
- "proof of funds calculator student visa" → homepage title made query-led:
  "Proof of Funds Calculator for Student Visa 2026 | FundsProof"
- Long-tail FAQ additions (visible + FAQ schema): Ireland amount; how many
  months of statements. Homepage "four questions" card section links checklist /
  whose-account / seasoning / cheapest (internal linking).

## SEO fixes
- All 20 meta descriptions trimmed to ≤160 chars (were 189–245); all titles
  ≤65 chars, unique, query-led (About/Whose-account titles shortened).
- og:image:alt + twitter:title/description added sitewide; canonical/OG/schema
  (WebApp/FAQ/Breadcrumb) already present and re-validated (all JSON-LD parses).
- Sitemap exact: 20 URLs, lastmod 2026-12-11; robots unchanged and correct.
- Footer internal links added for Ireland / USA F-1 / statement checklist.
- New pages: standard ad slots only (728 top / 300 mid / Native+300 bottom via
  existing keys); ads.js byte-untouched; no popunder/social bar added.

## Own-result verification
- Tests 73 → 92 passed, 0 failed (`node tests/tool.test.js`): Ireland
  12mo=€10,000, 6mo=€4,998, 8mo=€6,664 (lesser of 8×€833 and €6,665 cap),
  9mo=€10,000; I-20 gap/surplus/funding-cap arithmetic exact; checklist toggles
  add/remove sponsor/large-deposit items, carries visitor's own amount and the
  never-alter-a-statement warning; download is generated from the same array
  rendered in the preview.
- Honesty/halal: no fabricated-document help anywhere; checklist and USA pages
  explicitly warn never to alter a bank statement. No invented counts/ratings.

## Top how-to queries for the tutorial-video lane
1. How much bank balance is required for a student visa? (by country, 2026)
2. How to calculate proof of funds for a Canada study permit (family of 4)
3. UK student visa 28-day rule explained with dates
4. Germany blocked account: how to open and how much (€11,904)
5. Ireland student visa bank statement: €10,000 and the 6-month rule
6. USA F-1 visa: how much money to show on your I-20

## Deferrals
- Rendered-device (360/390/412px) pass remains owner-owed (sandbox has no
  layout engine); checklist tick rows set to 44px min-height by CSS.
- Page-mid/page-bottom still share one Adsterra key (console item, untouched).
- GSC query data still parked until the websites login is available.

## Ship record
- Commit 556f12c on master, pushed and ls-remote verified; live-verified 200
  with new content: /, /ireland-study-funds/, /usa-f1-proof-of-funds/,
  /bank-statement-checklist/, /sitemap.xml.
- IndexNow: 20 URLs submitted, HTTP 200 from both api.indexnow.org and Bing.
