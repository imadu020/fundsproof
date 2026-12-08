#!/usr/bin/env python3
"""FundsProof — student-visa proof-of-funds calculator + seasoning planner.
Run: python3 build.py. Colour: hard deep amber #F57F17 on pure white.
Figures checked 5 Dec 2026: Germany (BAfoG-linked €992/mo), IRCC table from
1 Sep 2026, UK Statement of Changes HC 584 (rates from 30 Nov 2026), France
Decree 2026-526 (€877.50 from 1 Aug 2026), Australia LIN 19/198 amounts
(10 May 2024), Irish Immigration guidance (€12,000 + 6-month statements),
IND study amounts 2026 (€1,130.77/mo higher education), MAECI Italy
€10,179.85/yr (AY 2026/27-2027/28), INZ NZ$20,000/yr, Migrationsverket
SEK 10,656/mo (2026), Spain 100% IPREM = €600/mo (consulate checklists).
Host (planned): fundsproof.pages.dev"""
import json, os

BASE = "https://fundsproof.pages.dev"
ROOT = os.path.dirname(os.path.abspath(__file__))
CHECKED_LONG = "5 December 2026"
INDEXNOW_KEY = "5dcfadfc119b2d416798ed4c28a2063b"
ACCENT = "#F57F17"
NAME = "FundsProof"

LOGO = ('<svg width="26" height="26" viewBox="0 0 64 64" aria-hidden="true">'
        '<path d="M17 11a4 4 0 0 1 4-4h15l11 11v35a4 4 0 0 1-4 4H21a4 4 0 0 1-4-4z" fill="#fff"/>'
        '<path d="M36 7l11 11H36z" fill="#F57F17"/>'
        '<path d="M24 35l6 6 11-13" stroke="#F57F17" stroke-width="6.5" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>')

FAVICON_SVG = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">'
               '<rect width="64" height="64" rx="14" fill="#F57F17"/>'
               '<path d="M17 11a4 4 0 0 1 4-4h15l11 11v35a4 4 0 0 1-4 4H21a4 4 0 0 1-4-4z" fill="#fff"/>'
               '<path d="M36 7l11 11H36z" fill="#F57F17"/>'
               '<path d="M24 35l6 6 11-13" stroke="#F57F17" stroke-width="6.5" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>')

NAV = [("/", "Calculator"), ("/seasoning-planner/", "Seasoning planner"),
       ("/germany-blocked-account/", "Germany"), ("/uk-28-day-rule/", "UK 28-day rule"),
       ("/2026-change-log/", "2026 changes"), ("/about/", "About")]

SISTERS = [
    ("ScholarPath", "S", "#008000", "https://web.scholarpath.workers.dev", "Scholarships for Pakistani students, checked by a person, with deadlines and eligibility"),
    ("Scholarship Deadline Wire", "W", "#00693C", "https://scholarship-deadline-wire.pages.dev", "Verified scholarship closing dates and final-week checklists"),
    ("PakCalc", "P", "#FFB800", "https://pakcalc.pages.dev", "Pakistan income tax and salary calculators for 2026-27"),
    ("PaperChain", "C", "#0D47A1", "https://paperchain.pages.dev", "Apostille and attestation chain builder: the exact ordered steps for your document and your two countries"),
    ("Family Rights Atlas", "F", "#37474F", "https://family-rights-atlas.pages.dev", "Spouse and dependant rights abroad: who can join you, and who can work or study"),
]

def sisters():
    cards = "".join(
        f'<a class="sister-card" style="--sc:{c}" href="{u}">'
        f'<span class="sister-mark">{m}</span><span class="sister-body"><strong>{n}</strong>'
        f'<span>{d}</span></span><span class="sister-go">Open →</span></a>'
        for n, m, c, u, d in SISTERS)
    return f"""<section class="sisters">
  <p class="eyebrow">Keep exploring</p>
  <h2>Related sites</h2>
  <div class="sister-grid">{cards}</div>
</section>
"""

def head(title, desc, path, extra="", noindex=False):
    robots = "noindex, follow" if noindex else "index, follow"
    canon = "" if noindex else f'<link rel="canonical" href="{BASE}{path}">'
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="{robots}">
<meta name="google-site-verification" content="4cG-Xgdo_r61ClE7yeh8MrbAPYSqcxFUXi9z2Y-alfo">
<meta name="msvalidate.01" content="1E87C6B7FD19545AFC1FB12AB9DDC39A">
<script async src="https://www.googletagmanager.com/gtag/js?id=G-2K72PP1KNB"></script>
<script>
window.dataLayer = window.dataLayer || [];
function gtag(){{dataLayer.push(arguments);}}
gtag('js', new Date());
gtag('config', 'G-2K72PP1KNB');
</script>
{canon}
<meta property="og:site_name" content="{NAME}">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{BASE}{path}">
<meta property="og:image" content="{BASE}/assets/og.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="{ACCENT}">
<link rel="icon" type="image/svg+xml" href="/favicon.svg">
<link rel="icon" type="image/x-icon" href="/favicon.ico">
<link rel="icon" type="image/png" sizes="48x48" href="/favicon-48.png">
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png">
<link rel="icon" type="image/png" sizes="16x16" href="/favicon-16.png">
<link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/css/style.css">
{extra}</head>
"""

def header(current):
    links = "".join(
        f'<a href="{u}"{" aria-current=\"page\"" if u == current else ""}>{t}</a>' for u, t in NAV)
    return f"""<body>
<header class="site-header">
  <div class="wrap header-in">
    <a class="logo" href="/"><span class="logo-mark">{LOGO}</span>{NAME}</a>
    <nav class="main-nav" aria-label="Main">{links}</nav>
  </div>
</header>
<main class="wrap">
"""


# ------------------------------------------------------------ fleet directory
# "All our websites" — the complete live fleet (FLEET_DIRECTORY_SPEC, 5 Dec 2026).
# Live since 5 Dec 2026: excluded from its own directory; all other 45 fleet sites listed.
DIRECTORY = [('Study & Scholarships',
  [('ScholarPath', 'https://web.scholarpath.workers.dev', 'Scholarships for Pakistani students'),
   ('Scholarship Deadline Wire',
    'https://scholarship-deadline-wire.pages.dev',
    'Verified scholarship deadlines, dated'),
   ('Meritwala', 'https://meritwala.pages.dev', 'MDCAT merit calculator'),
   ('GradeHisab', 'https://gradehisab.pages.dev', 'GPA & CGPA calculator'),
   ('Typing Test Hub', 'https://typingtesthub.pages.dev', 'Typing speed test & courses')]),
 ('Travel & Visas',
  [('ETA Atlas', 'https://eta-atlas.pages.dev', 'ETA, ESTA & ETIAS checker'),
   ('Arrival Atlas', 'https://arrival-atlas.pages.dev', 'Digital arrival forms guide'),
   ('Travel Rules Wire', 'https://travel-rules-wire.pages.dev', 'Travel rules, dated changes'),
   ('Descent Atlas', 'https://citizenship-atlas.pages.dev', 'Citizenship by descent checker'),
   ('Work-Abroad Finder', 'https://work-abroad-finder.pages.dev', 'Work abroad by passport & age'),
   ('UAE Fines Hub', 'https://uae-fines-hub.pages.dev', 'UAE fines & overstay costs'),
   ('Gulf Settlement Wire',
    'https://gulf-settlement-wire.pages.dev',
    'Gulf gratuity & settlement rights'),
   ('PaperChain', 'https://paperchain.pages.dev', 'Apostille & attestation chain builder'),
   ('CanIPackIt', 'https://canipackit.pages.dev', 'Food & customs packing checker'),
   ('Family Rights Atlas',
    'https://family-rights-atlas.pages.dev',
    'Spouse & dependant rights abroad'),
   ('CertRoute', 'https://certroute.pages.dev', 'Vaccine certificate checker')]),
 ('Creator Tools',
  [('CreatorFlow', 'https://creatorsflow-ai.pages.dev', 'Free tools for YouTubers'),
   ('SubtitleFlow', 'https://subtitleflow-ai.pages.dev', 'Subtitle tools & converters'),
   ('Creator Money Wire', 'https://creator-money-wire.pages.dev', 'YouTube pay & policy news'),
   ('YT Earnings', 'https://yt-earnings.pages.dev', 'YouTube money calculator'),
   ('PriceMyDeal', 'https://pricemydeal.pages.dev', 'Brand-deal price calculator'),
   ('CutMint', 'https://cutmint.pages.dev', 'Auto video editor in your browser'),
   ('SoundMint', 'https://soundmint-b7t.pages.dev', 'Beat maker & voice studio'),
   ('ToonMint', 'https://toonmint.pages.dev', 'Cartoon & animation maker'),
   ('PhotoMint', 'https://photomint.pages.dev', 'Photo editor & ID photos'),
   ('GuestMint', 'https://guestmint.pages.dev', 'Record podcast guests remotely'),
   ('ClipMint', 'https://clipmint-580.pages.dev', 'Shorts clipping & captions service')]),
 ('Money & Pakistan Tools',
  [('PakCalc', 'https://pakcalc.pages.dev', 'Pakistan income tax calculator'),
   ('BijliHisab', 'https://bijlihisab.pages.dev', 'Electricity bill calculator'),
   ('PhoneHisab', 'https://phonehisab.pages.dev', 'Mobile PTA tax calculator')]),
 ('Everyday Tools',
  [('Data File Workbench', 'https://datafileworkbench.pages.dev', 'Convert & clean data files'),
   ('PDF Tools Hub', 'https://pdftoolshub.pages.dev', 'PDF tools in your browser'),
   ('Image Tools Hub', 'https://imagetoolshub-38j.pages.dev', 'Image tools in your browser'),
   ('Text Tools Hub', 'https://texttoolshub.pages.dev', 'Word counter & text tools'),
   ('DraftMint', 'https://draftmint.pages.dev', 'Writing tools & word finder'),
   ('Datemint', 'https://datemint.pages.dev', 'Age & date calculators'),
   ('Qraftly', 'https://qraftly.pages.dev', 'QR code maker'),
   ('PehchanPhoto', 'https://pehchanphoto.pages.dev', 'ID photo maker')]),
 ('Fun & Entertainment',
  [('Playpocket', 'https://playpocket.pages.dev', '200 free browser games'),
   ('Dreamland', 'https://dreamlandhd.pages.dev', 'Free legal movies & anime'),
   ('Dreamland Audio', 'https://dreamland-audio.pages.dev', 'Free audiobooks read aloud'),
   ('AniMint', 'https://animint.pages.dev', 'Anime charts, seasons & manga'),
   ('Anime Watch-Order Wire',
    'https://anime-watch-order-wire.pages.dev',
    'Anime watch orders & filler skips'),
   ('Whirlpop', 'https://whirlpop.pages.dev', 'Spin wheel & name picker'),
   ('PartyMint', 'https://partymint.pages.dev', 'Multiplayer party games on phones')]),
 ('Hub', [('WebMint', 'https://webmintpk.pages.dev', 'All our sites in one hub')])]


def directory():
    def esc(s):
        return s.replace("&", "&amp;")
    groups = ""
    for gname, entries in DIRECTORY:
        links = "".join(
            f'<li><a href="{u}"><strong>{esc(n)}</strong> — {esc(l)}</a></li>'
            for n, u, l in entries)
        groups += f'<div class="fleet-group"><h3>{esc(gname)}</h3><ul>{links}</ul></div>'
    return ('<section class="fleet-dir" id="all-our-websites">\n'
            '  <p class="eyebrow">The fleet</p>\n'
            '  <h2>All our websites</h2>\n'
            '  <p class="small">Every free tool and guide in the WebMint fleet — one family, no sign-ups.</p>\n'
            f'  <div class="fleet-grid">{groups}</div>\n'
            '</section>\n')
def footer():
    return f"""{sisters()}
</main>
<footer class="site-footer">
  <div class="wrap">
    <p><strong>{NAME}</strong> — the student-visa proof-of-funds calculator. Tables tell you a country's figure; FundsProof works out <em>your</em> figure — your course length, your family, your currency — and the date your money must be in the account. An independent planning tool, not a government website.</p>
    <p class="foot-links"><a href="/">Calculator</a> · <a href="/seasoning-planner/">Seasoning planner</a> · <a href="/canada-proof-of-funds/">Canada</a> · <a href="/australia-funds/">Australia</a> · <a href="/france-877-50/">France</a> · <a href="/italy-10179-85/">Italy</a> · <a href="/netherlands-study-funds/">Netherlands</a> · <a href="/new-zealand-student-funds/">New Zealand</a> · <a href="/sweden-maintenance-requirement/">Sweden</a> · <a href="/spain-iprem/">Spain</a> · <a href="/cheapest-destinations/">Cheapest doors</a> · <a href="/about/">About</a> · <a href="/privacy/">Privacy</a> · <a href="/#all-our-websites">All our websites</a> · <a href="https://araplhn.org/4/ca97e425e17595dd5180cf6df5787025" target="_blank" rel="sponsored noopener">Sponsored</a></p>
    <p class="foot-note">Planning figures, not immigration advice. Amounts checked on {CHECKED_LONG} against official sources named on each page. Exchange rates shown are editable planning rates, not live rates. The figure your visa office applies on the day you submit is the one that counts.</p>
  </div>
</footer>
<script src="/assets/js/ads.js" defer></script>
<script src="/assets/js/reveal.js" defer></script>
</body>
</html>
"""

AD_TOP = '<div class="ad-slot leader-slot" data-slot="page-top"></div>\n'
AD_BOT = '<div class="ad-slot" data-slot="page-bottom"></div>\n'

def schema_webapp(path, desc):
    data = {"@context": "https://schema.org", "@type": "WebApplication",
            "name": NAME, "url": BASE + path, "description": desc,
            "applicationCategory": "FinanceApplication",
            "operatingSystem": "Any", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}}
    return f'<script type="application/ld+json">{json.dumps(data)}</script>\n'

FAQ_ITEMS = [
    ("How much money do I need in a blocked account for Germany in 2026?",
     "€11,904 for one year — €992 a month, the BAföG-linked rate, unchanged since September 2024. The Opportunity Card route uses €1,091 a month (€13,092 a year)."),
    ("What is the UK student visa 28-day rule?",
     "The full amount you must show — living costs (up to 9 months at £1,570 a month in London or £1,203 outside, for applications from 30 November 2026) plus any unpaid tuition — must sit in the account for 28 consecutive days, and the closing balance date on your evidence must be within 31 days before you apply. One dip below the amount restarts the count."),
    ("How much proof of funds does Canada require in 2026?",
     "CAD 23,448 in living expenses for a single student for the first year, for applications on or after 1 September 2026, in all provinces except Quebec. Larger families follow IRCC's table, up to CAD 62,054 for a family of seven, plus CAD 6,318 per additional member. Tuition and travel come on top."),
    ("How much bank balance is required for an Italy student visa in 2026/27?",
     "€10,179.85 for the year, for university-enrolment visas for the 2026/27 and 2027/28 academic years, according to the Italian Ministry of Foreign Affairs (MAECI). The money must come from lawful, traceable sources — your own funds or family up to the fourth degree of kinship."),
    ("How much money do I need to study in the Netherlands in 2026?",
     "The IND study norm for higher professional education (hbo) and university study is €1,130.77 a month in 2026 — €13,569.24 for a year. The norm for secondary and vocational (mbo) study is €928.58 a month."),
    ("How much money do I need to study in New Zealand?",
     "Immigration New Zealand requires NZ$20,000 for each year of tertiary study, or NZ$1,667 for each month if your course is shorter than a year — plus tuition fees and enough for outward travel."),
    ("Is there a fixed proof-of-funds amount for a US student visa?",
     "No. The United States sets no national figure. The amount that governs an F-1 application is the total printed on the Form I-20 issued by your school, which is why FundsProof does not list a USA figure."),
    ("Whose bank account counts for a UK student visa?",
     "Yours, or a parent's or legal guardian's — with a birth certificate proving the relationship and the parent's written consent. A sibling's, uncle's or family friend's account does not count for the UK, however genuine the support."),
]

def schema_faq():
    data = {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q,
                            "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ_ITEMS]}
    return f'<script type="application/ld+json">{json.dumps(data)}</script>\n'

def faq_block():
    items = "".join(f"<h3>{q}</h3><p>{a}</p>" for q, a in FAQ_ITEMS)
    return h2("Proof of funds — the questions students actually ask") + items

def schema_page(title, desc, path):
    data = {"@context": "https://schema.org", "@type": "WebPage", "name": title,
            "description": desc, "url": BASE + path,
            "isPartOf": {"@type": "WebSite", "name": NAME, "url": BASE + "/"}}
    return f'<script type="application/ld+json">{json.dumps(data)}</script>\n'

def h2(t): return f"<h2>{t}</h2>"
def p(t): return f"<p>{t}</p>"
def ul(items): return '<ul class="notes">' + "".join(f"<li>{x}</li>" for x in items) + "</ul>"
def note(t): return f'<div class="note-box"><p>{t}</p></div>'
def warn(t): return f'<div class="warn-box"><p>{t}</p></div>'
def table(head_cells, rows):
    th = "".join(f"<th>{c}</th>" for c in head_cells)
    trs = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f'<div class="table-wrap"><table class="data"><thead><tr>{th}</tr></thead><tbody>{trs}</tbody></table></div>'

def schema_breadcrumb(title, path):
    label = title.split(" \u2014 ")[0].split(" | ")[0]
    data = {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": NAME, "item": BASE + "/"},
                {"@type": "ListItem", "position": 2, "name": label, "item": BASE + path}]}
    return f'<script type="application/ld+json">{json.dumps(data)}</script>\n'


SOURCE_LINES = {
  "/uk-28-day-rule/": 'Source: <a href="https://www.gov.uk/student-visa/money" target="_blank" rel="noopener">GOV.UK student visa money page</a>.',
  "/australia-funds/": 'Source: <a href="https://immi.homeaffairs.gov.au/visas/getting-a-visa/visa-listing/student-500" target="_blank" rel="noopener">Australian Home Affairs \u2014 Student visa (subclass 500)</a>.',
  "/france-877-50/": 'Source: <a href="https://www.campusfrance.org/en" target="_blank" rel="noopener">Campus France</a>.',
  "/netherlands-study-funds/": 'Source: <a href="https://ind.nl/en/residence-permits/study/residence-permit-for-study" target="_blank" rel="noopener">IND \u2014 residence permit for study</a>.',
  "/spain-iprem/": 'Source: <a href="https://www.exteriores.gob.es/en/ServiciosAlCiudadano/Paginas/index.aspx" target="_blank" rel="noopener">Spanish Ministry of Foreign Affairs (IPREM / BOE basis)</a>.',
  "/new-zealand-student-funds/": 'Source: <a href="https://www.immigration.govt.nz/new-zealand-visas/visas/visa/full-fee-paying-student-visa" target="_blank" rel="noopener">Immigration New Zealand \u2014 student visa</a>.',
  "/italy-10179-85/": 'Source: <a href="https://www.esteri.it/en/servizi-consolari-e-visti/ingressosoggiornoinitalia/visto-di-studio/" target="_blank" rel="noopener">Italian Ministry of Foreign Affairs \u2014 Study in Italy (esteri.it)</a>.',
  "/sweden-maintenance-requirement/": 'Source: <a href="https://www.migrationsverket.se/English/Private-individuals/Studying-in-Sweden.html" target="_blank" rel="noopener">Swedish Migration Agency \u2014 studying in Sweden</a>.',
  "/germany-blocked-account/": 'Source: <a href="https://www.auswaertiges-amt.de/en/visa-service" target="_blank" rel="noopener">German missions / Ausw\u00e4rtiges Amt</a>.',
  "/canada-proof-of-funds/": 'Source: <a href="https://www.canada.ca/en/immigration-refugees-citizenship/services/study-canada/study-permit/get-documents/financial-support.html" target="_blank" rel="noopener">IRCC financial support page</a>.',
}

PAGES = []
def reg(path, title, desc, body, schema="page"):
    PAGES.append((path, title, desc))
    if schema == "app":
        extra = schema_webapp(path, desc)
    elif schema == "appfaq":
        extra = schema_webapp(path, desc) + schema_faq()
    else:
        extra = schema_page(title, desc, path)
    if path != "/":
        extra += schema_breadcrumb(title, path)
    if path in SOURCE_LINES:
        body = body + '<p class="checked-line">Figures checked 5 December 2026 against official sources. ' + SOURCE_LINES[path] + "</p>"
    html = head(title, desc, path, extra) + header(path) + AD_TOP + body + AD_BOT + (directory() if path == "/" else "") + footer()
    out = os.path.join(ROOT, path.strip("/"), "index.html") if path != "/" else os.path.join(ROOT, "index.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w") as f: f.write(html)

CALC_HTML = """
<section class="tool" id="calculator" aria-label="Proof of funds calculator">
<p class="eyebrow">Calculator</p>
<h2>Work out your figure</h2>
<div class="tool-grid">
  <div class="field"><label for="fp-dest">Destination</label>
    <select id="fp-dest">
      <option value="germany">Germany</option><option value="canada">Canada</option>
      <option value="uk">United Kingdom</option><option value="france">France</option>
      <option value="australia">Australia</option><option value="ireland">Ireland</option>
      <option value="netherlands">Netherlands</option><option value="spain">Spain</option>
      <option value="italy">Italy</option><option value="newzealand">New Zealand</option>
      <option value="sweden">Sweden</option>
    </select></div>
  <div class="field" id="fp-tier-row" style="display:none"><label for="fp-tier">UK study location</label>
    <select id="fp-tier"><option value="london">London</option><option value="outside">Outside London</option></select></div>
  <div class="field" id="fp-deposit-row" style="display:none"><label for="fp-deposit">Accommodation deposit already paid to your university (UK, optional)</label>
    <input type="number" id="fp-deposit" value="0" min="0"></div>
  <div class="field"><label for="fp-months">Course length (months)</label>
    <input type="number" id="fp-months" value="12" min="1" max="48"><p class="small">1–48 months</p></div>
  <div class="field"><label for="fp-have">Funds you already have (in the destination currency, optional)</label>
    <input type="number" id="fp-have" min="0" placeholder="Leave empty if none yet"></div>
  <div class="field"><label for="fp-spouse">Spouse / partner coming?</label>
    <span><input type="checkbox" id="fp-spouse"> Yes, my spouse is coming</span></div>
  <div class="field"><label for="fp-children">Children coming</label>
    <input type="number" id="fp-children" value="0" min="0" max="8"></div>
  <div class="field" id="fp-school-row" style="display:none"><label for="fp-school">Of those, school-age (Australia)</label>
    <input type="number" id="fp-school" value="0" min="0" max="8"></div>
  <div class="field"><label for="fp-tuition">First-year tuition still to pay (destination currency, optional)</label>
    <input type="number" id="fp-tuition" value="0" min="0"></div>
  <div class="field"><label for="fp-home">Show the total in</label>
    <select id="fp-home"><option value="PKR">PKR — Pakistani rupees</option><option value="INR">INR — Indian rupees</option><option value="BDT">BDT — Bangladeshi taka</option><option value="NGN">NGN — Nigerian naira</option><option value="USD">USD — US dollars</option></select></div>
  <div class="field"><label for="fp-rate"><span id="fp-rate-label">Planning rate</span></label>
    <input type="number" id="fp-rate" step="any" min="0"></div>
</div>
<div class="result" id="fp-result" aria-live="polite"></div>
<div class="tool-grid">
  <div class="field"><label for="fp-apply-date">Planned application date (optional — saved with your plan for its seasoning timeline)</label>
    <input type="date" id="fp-apply-date"><p class="small" id="fp-apply-hint" aria-live="polite"></p></div>
</div>
<div class="plan-bar">
  <button type="button" class="btn" id="fp-save">Save this plan on this device</button>
  <button type="button" class="btn btn-ghost" id="fp-download">Download my plan (.txt)</button>
</div>
<p class="small">Your saved plan stays in this browser, on this device only — nothing is sent anywhere, and there is no account. FundsProof is a planning tool: guidance only, not official or financial advice.</p>
<div class="plan-panel" id="fp-plan" aria-live="polite"></div>
</section>
<script src="/assets/js/tool.js"></script>
"""

SEASON_HTML = """
<section class="tool" aria-label="Seasoning planner">
<h2>When must the money be in?</h2>
<div class="tool-grid">
  <div class="field"><label for="fs-dest">Destination</label>
    <select id="fs-dest">
      <option value="germany">Germany</option><option value="canada">Canada</option>
      <option value="uk">United Kingdom</option><option value="france">France</option>
      <option value="australia">Australia</option><option value="ireland">Ireland</option>
      <option value="netherlands">Netherlands</option><option value="spain">Spain</option>
      <option value="italy">Italy</option><option value="newzealand">New Zealand</option>
      <option value="sweden">Sweden</option>
    </select></div>
  <div class="field"><label for="fs-date">I plan to apply on</label>
    <input type="date" id="fs-date"></div>
</div>
<div class="result" id="fs-result" aria-live="polite"></div>
</section>
<script src="/assets/js/tool.js"></script>
"""

def build():
    sample_panel = (
      '<div class="sample-panel" aria-label="Worked example of a saved plan">'
      '<p class="eyebrow">Worked example</p>'
      '<div class="sample-head"><strong>Example saved plan — Germany</strong>'
      '<span class="chip">Example — not a real user\u2019s plan</span></div>'
      '<div class="table-wrap"><table class="data"><tbody>'
      '<tr><td>Living costs — 12 months at €992</td><td><strong>€11,904</strong></td></tr>'
      '</tbody></table></div>'
      '<p class="big-figure">Total to show: €11,904</p>'
      '<p class="small">≈ PKR 3,892,608 at the planning rate saved with this plan (1 EUR = 327 PKR). Planning rate only — check today\u2019s real rate before you rely on the figure.</p>'
      '<ul>'
      '<li><label><input type="checkbox" disabled><span>Living costs — 12 months at €992: €11,904</span></label></li>'
      '<li><label><input type="checkbox" disabled><span>Total to show: €11,904</span></label></li>'
      '<li><label><input type="checkbox" disabled><span>Get your money-in date: run the seasoning planner for Germany</span></label></li>'
      '</ul>'
      '<p class="small"><strong>Seasoning:</strong> No seasoning rule — but the money moves first</p>'
      '<p class="small">This worked example is built from the calculator\u2019s own Germany figures, in the same format a saved plan uses. It is an example of what your plan will look like — not a real user\u2019s result.</p>'
      '</div>')
    closing_band = (
      '<section class="closing-band">'
      '<p class="eyebrow on-deep">FundsProof</p>'
      '<h2>Your number, not a table\u2019s.</h2>'
      '<p>Work out the exact figure for your course, your family and your currency — and the date the money must be in the account.</p>'
      '<p><a class="btn btn-light" href="#calculator">Work out your figure</a></p>'
      '<p class="fine">Planning figures, not immigration advice. Amounts checked on 5 December 2026 against official sources named on each page; the figure your visa office applies on the day you submit is the one that counts.</p>'
      '</section>')
    body = ('<section class="hero-band"><p class="eyebrow on-deep">Student visa money, worked out for you</p>'
      "<h1>How much money must be in the account? Your <span class=\"hl\">number</span>, not a table's.</h1>"
      '<p class="lede">Every country publishes a figure. None of them is your figure — yours depends on your course length, your city, and who is coming with you. FundsProof does the arithmetic the tables leave to you, then counts backwards to the date the money must land.</p>'
      '<p class="hero-free"><strong>Free — no sign-up, no account.</strong> Your figure updates the moment you change a field.</p>'
      '<div class="proof-row">'
      '<div class="stat"><span class="num">11</span><span class="lab">Destinations in the calculator</span></div>'
      '<div class="stat"><span class="num">5</span><span class="lab">Home currencies shown — PKR, INR, BDT, NGN, USD</span></div>'
      '<div class="stat"><span class="num">0</span><span class="lab">Sign-up or account needed</span></div>'
      '</div>'
      '<p class="proof-note">Figures checked 5 December 2026 against official sources — IRCC, the UK Home Office, the IND, MAECI and the others named in the table below.</p>'
      + CALC_HTML
      + sample_panel
      + '</section>'
      + '<div class="ad-slot ad-after-hero" data-slot="page-mid"></div>\n'
      + '<section class="band band-white"><p class="eyebrow">Timing</p>'
      + h2("Then the second question: by when?")
      + p("Having the amount is half the test. The UK wants it held for 28 days in a row; Ireland reads six months of statements; Canada reads six. The <a href=\"/seasoning-planner/\">seasoning planner</a> counts backwards from your application date and tells you the day the money story must begin.")
      + '</section>'
      + '<section class="band band-tint bleed"><p class="eyebrow">Official figures</p>'
      + h2("The figures, and where each comes from")
      + table(["Destination", "The official figure", "Source basis"], [
        ["Germany", "€992 a month — €11,904 a year, blocked account", "<a href='https://www.auswaertiges-amt.de/en/visa-service' target='_blank' rel='noopener'>BAföG-linked rate, unchanged through 2026</a>"],
        ["Canada", "CAD 23,448 for one person, first year (family table to 7+)", "<a href='https://www.canada.ca/en/immigration-refugees-citizenship/services/study-canada/study-permit/get-documents/financial-support.html' target='_blank' rel='noopener'>IRCC amounts from 1 September 2026</a>"],
        ["United Kingdom", "£1,570 a month London / £1,203 outside, up to 9 months", "<a href='https://www.gov.uk/student-visa/money' target='_blank' rel='noopener'>Statement of Changes HC 584, from 30 November 2026</a>"],
        ["France", "€877.50 a month — €10,530 a year", "<a href='https://www.campusfrance.org/en' target='_blank' rel='noopener'>Decree 2026-526: 47% of the SMIC, from 1 August 2026</a>"],
        ["Australia", "A$29,710 a year + A$10,394 partner + A$4,449 per child", "<a href='https://immi.homeaffairs.gov.au/visas/getting-a-visa/visa-listing/student-500' target='_blank' rel='noopener'>Legislative instrument amounts, from 10 May 2024</a>"],
        ["Ireland", "€12,000 a year for living costs", "<a href='https://www.irishimmigration.ie/' target='_blank' rel='noopener'>Irish Immigration guidance, with 6-month statements</a>"],
        ["Netherlands", "€1,130.77 a month for higher education — €13,569.24 a year", "<a href='https://ind.nl/en/residence-permits/study/residence-permit-for-study' target='_blank' rel='noopener'>IND study amounts 2026 (mbo: €928.58 a month)</a>"],
        ["Spain", "€600 a month — 100% of the IPREM; family adds 75% / 50%", "<a href='https://www.exteriores.gob.es/en/ServiciosAlCiudadano/Paginas/index.aspx' target='_blank' rel='noopener'>Spanish consulate checklists (Ministry of Foreign Affairs)</a>"],
        ["Italy", "€10,179.85 a year for university enrolment", "<a href='https://www.esteri.it/en/servizi-consolari-e-visti/ingressosoggiornoinitalia/visto-di-studio/' target='_blank' rel='noopener'>MAECI rules for academic years 2026/27 and 2027/28</a>"],
        ["New Zealand", "NZ$20,000 a year (NZ$1,667 a month under a year)", "<a href='https://www.immigration.govt.nz/new-zealand-visas/visas/visa/full-fee-paying-student-visa' target='_blank' rel='noopener'>Immigration New Zealand student fund requirements</a>"],
        ["Sweden", "SEK 10,656 a month + SEK 4,440 partner + SEK 2,664 per child", "<a href='https://www.migrationsverket.se/English/Private-individuals/Studying-in-Sweden.html' target='_blank' rel='noopener'>Swedish Migration Agency maintenance requirement, 2026 applications</a>"],
      ])
      + note("<strong>The USA is not in the calculator, on purpose.</strong> The US sets no national figure: the amount that rules your F-1 application is the one printed on your Form I-20 by your school. Any site quoting a single 'USA proof of funds' number is inventing it. <strong>Japan is out for the same reason:</strong> the Immigration Services Agency sets no fixed yen amount — your school sets its own benchmark when it sponsors your Certificate of Eligibility.")
      + '</section>'
      + '<section class="band band-white"><p class="eyebrow">Questions</p>'
      + faq_block()
      + '</section>'
      + closing_band)
    reg("/", "FundsProof — Student Visa Proof-of-Funds Calculator",
        "Work out YOUR student-visa proof of funds across 11 destinations: course length, dependants and city in — the exact figure out, in EUR/GBP/CAD/AUD/NZD/SEK and in PKR, INR, BDT or NGN, plus the date the money must be in the account.",
        body, "appfaq")

    body = ('<section class="hero"><p class="kicker">The seasoning planner</p>'
      "<h1>When must the money be in the account?</h1>"
      '<p class="lede">"Seasoning" is the part of proof of funds nobody warns you about: most countries do not just ask how much — they ask how long it has been there, and they read the story backwards from the day you apply.</p></section>'
      + SEASON_HTML
      + h2("The rules, country by country")
      + table(["Destination", "The seasoning rule"], [
        ["United Kingdom", "The full amount held for <strong>28 days in a row</strong>; the statement's closing balance dated within 31 days before applying. One dip below the amount restarts the count."],
        ["Ireland", "<strong>Six months</strong> of bank statements. Funds should be visible and explained across the whole window."],
        ["Canada", "Officers look for funds genuinely available over time; <strong>six months</strong> of statements (or a GIC) is the working standard IRCC's guidance points to."],
        ["France", "No fixed holding period in the decree; consulates commonly read the <strong>last three months</strong> of statements."],
        ["Germany", "No seasoning rule — instead the full €11,904 must already sit in the blocked account, with the blocking confirmation issued, before the visa appointment."],
        ["Australia", "No fixed holding period in the instrument. The test is genuine access and a believable source for the money."],
        ["Netherlands", "No fixed holding period published by the IND. The test is that the study norm amount is genuinely available to you — your own account, a financier in the Netherlands, or a scholarship."],
        ["Spain", "No fixed holding period in the national rule. Consulates publish their own evidence lists — several ask for the <strong>last six months</strong> of bank statements, others three — so the money story should be visible well before you file."],
        ["Italy", "No fixed holding period. Consulates judge the <strong>family's overall finances</strong> — account activity, income and assets — not a balance photographed on one day; a one-off deposit with no history is the classic problem."],
        ["New Zealand", "No fixed holding period published by INZ. Funds must be from a source INZ can confirm and genuinely available; some applicants are directed to transfer a year of funds into the Funds Transfer Scheme after approval in principle."],
        ["Sweden", "No fixed holding period. The Migration Agency tests that maintenance for the <strong>whole permit period</strong> is covered by bank assets, a scholarship, a grant or loan, a sponsor or employment income."],
      ])
      + warn("<strong>The deposit that kills applications:</strong> a large sum landing in the account shortly before applying, with no paper trail, is the single most common seasoning failure in every system above. If the money is a gift, a property sale or a loan, the document proving it (gift deed, sale deed, loan letter) is part of your proof — gather it the week the money moves, not the week you apply."))
    reg("/seasoning-planner/", "Seasoning Planner — When Must Your Visa Money Be In?",
        "Count backwards from your application date: the UK's 28-day rule, Ireland's six months of statements, Canada's six months, Germany's blocked-account timing — your money-in date, worked out.",
        body, "app")

    body = ('<section class="hero"><p class="kicker">Germany</p>'
      "<h1>Germany's blocked account: €11,904, released at €992 a month</h1>"
      '<p class="lede">Germany does not ask to see a bank balance and trust you. It asks you to lock a year of living money in a special account that pays it back to you monthly.</p></section>'
      + h2("The amount")
      + p("The student figure is <strong>€992 a month — €11,904 for the year</strong>, linked to the BAföG student-support rate and unchanged since September 2024, through 2026. The Opportunity Card (Chancenkarte) and several other routes use a higher figure: <strong>€1,091 a month — €13,092 a year</strong>. The amount follows the visa route, not the provider.")
      + h2("How it works")
      + ul([
        "<strong>Open the account</strong> with a provider the German missions recognise in practice (the Federal Foreign Office endorses no provider — acceptance rests on the mission recognising the confirmation).",
        "<strong>Transfer the full amount plus a buffer.</strong> Providers add a transfer buffer (around €100) and their own setup and monthly fees; the cash that actually leaves your account in year one is more than €11,904. Transfer a little extra against exchange-rate movement — a statement that lands €30 under the line at the embassy is a refusal, not a rounding error.",
        "<strong>Get the blocking confirmation</strong> (Sperrbescheinigung) once the money arrives, and file it with your visa application.",
        "<strong>Draw €992 a month</strong> after arrival, once the account is activated with a German current account. You cannot draw faster — that is the point of the block.",
        "<strong>Refused visa?</strong> The deposit is yours and is refunded; only the provider's fees are gone.",
      ])
      + h2("The mistakes that cost people")
      + p("Transferring exactly €11,904 and watching fees and exchange movement eat the margin. Opening the account after booking the visa appointment, leaving no time for the transfer to land. And assuming a parent's ordinary bank statement can substitute — for the student route, the blocked account (or a formal obligation declaration, or a scholarship) is the proof the mission is built around.")
      + p("<strong>Provider fees (checked December 2026):</strong> opening a blocked account costs provider fees on top of €11,904 — e.g. Expatrio ≈ €227 and Fintiba ≈ €277.80 in the first year (information only, no recommendation, no affiliate links). Keep separate arrival cash for the first weeks, because blocked-account payouts start only after arrival and registration.")
      + note("Provider fees change constantly and differ by provider — compare them on the providers' own pages on the day you open the account. FundsProof deliberately prints no provider price table: it would be stale before it was read."))
    reg("/germany-blocked-account/", "Germany Blocked Account 2026 — €11,904 (€992 a Month)",
        "Germany's student blocked account explained: €11,904 for the year at €992 a month, the Chancenkarte's €13,092, the blocking confirmation, buffers and fees, and the mistakes that cause refusals.",
        body)

    body = ('<section class="hero"><p class="kicker">United Kingdom</p>'
      "<h1>The UK 28-day rule, with worked examples</h1>"
      '<p class="lede">The UK money test is two tests: enough money, and the same money, sitting still, for 28 days in a row.</p></section>'
      + h2("The amounts (applications from 30 November 2026)")
      + table(["Where you study", "Per month", "Maximum (9 months)"], [
        ["London", "£1,570", "£14,130"],
        ["Outside London", "£1,203", "£10,827"],
      ])
      + p("These rates, set by Statement of Changes HC 584, apply to applications made on or after 30 November 2026; earlier applications use £1,529 / £1,171. You show living costs for each month of your course up to nine months, <em>plus</em> any tuition still unpaid on your CAS. A deposit paid to your university for its own accommodation can be deducted, capped at the London monthly figure.")
      + h2("The 28 days, exactly")
      + ul([
        "The <strong>full required amount</strong> must be in the account for <strong>28 consecutive days</strong>. Not an average — every single day's balance at or above the line.",
        "The 28 days are counted back from the <strong>closing balance date</strong> on your evidence, and that date must be <strong>within 31 days before you apply</strong>.",
        "One dip — a rent payment, a fee, a transfer out — <strong>restarts the 28 days from zero</strong>. This is the rule's sharpest edge and the reason the money should sit in an account nothing else touches.",
      ])
      + h2("A worked example")
      + p("A student applying on <strong>15 February 2027</strong> for a 12-month master's outside London, with £9,000 of tuition still unpaid: living costs are capped at 9 months — £1,203 × 9 = <strong>£10,827</strong> — so the account must hold <strong>£19,827</strong> without dipping for 28 days ending on a closing-balance date between 15 January and 15 February 2027. Money that lands complete on 10 January is safe for a statement closing on 7 February or later; money that lands on 25 January cannot support an application before late February, whatever the balance says.")
      + p("Run your own dates through the <a href=\"/seasoning-planner/\">seasoning planner</a> — it counts the 28 days backwards from any application date you give it.")
      + warn("<strong>Whose account?</strong> For the UK the money must be in <em>your</em> account or a <em>parent's or legal guardian's</em> (with a birth certificate and their written consent). A sibling's, uncle's or family friend's account does not count, however genuine the support — see <a href=\"/whose-account-counts/\">whose account counts</a>."))
    reg("/uk-28-day-rule/", "UK Student Visa 28-Day Rule — £1,570 London / £1,203 Outside",
        "The UK student visa money rule in full: £1,570 a month in London and £1,203 outside from 30 November 2026, up to 9 months, plus unpaid tuition — held for 28 consecutive days. Worked example and the dip rule.",
        body)

    body = ('<section class="hero"><p class="kicker">Canada</p>'
      "<h1>Canada proof of funds: CAD 23,448 and the family table</h1>"
      '<p class="lede">Canada publishes its living-cost figure as a family table, updated every year. Since 1 September 2026 the single-student figure is CAD 23,448 — and it is only one of three things you must show.</p></section>'
      + h2("The IRCC table (applications on or after 1 September 2026)")
      + table(["Family size (including you)", "Living expenses for the first year"], [
        ["1", "CAD 23,448"], ["2", "CAD 29,192"], ["3", "CAD 35,888"], ["4", "CAD 43,572"],
        ["5", "CAD 49,419"], ["6", "CAD 55,736"], ["7", "CAD 62,054"], ["Each additional member", "+ CAD 6,318"],
      ])
      + p("The table covers all provinces and territories <strong>except Quebec</strong>, which sets its own amounts through its own ministry. The figure that applies is the one in force on the day you <em>submit</em> — an application filed on 31 August 2026 was judged against CAD 22,895; one filed a day later needs CAD 23,448.")
      + h2("Living costs are one of three piles")
      + ul([
        "<strong>Living expenses</strong> — the table above, for the first year.",
        "<strong>Tuition</strong> — your first year's fees, on top. Proof you have already paid part of them strengthens the file but does not shrink the living figure.",
        "<strong>Transportation</strong> — the cost of getting you (and your family) to Canada and back, on top again.",
      ])
      + h2("How students prove it")
      + p("IRCC accepts a mix: a Canadian bank account in your name, a <strong>GIC</strong> (Guaranteed Investment Certificate) from a participating Canadian institution, an education loan letter, scholarship proof, and bank statements — with officers looking for funds genuinely available over a period, which is why <strong>six months of statements</strong> is the working standard. A sponsor's letter must state their employment, their relationship to you, their own dependants and the amount of support — a bare 'I will support him' letter carries little weight.")
      + h2("Quebec uses its own amounts")
      + table(["Quebec (MIFI)", "Living expenses"], [["1 person (from 1 January 2026)", "CAD 24,617"]])
      + p("Quebec sets its own amounts through MIFI: CAD 24,617 for one person from 1 January 2026. Dependant amounts differ from the IRCC table above — do not apply the federal family rows to Quebec. Source: <a href=\"https://www.quebec.ca/en/education/study-quebec/required-conditions/costs-studies\" target=\"_blank\" rel=\"noopener\">official Quebec (Gouvernement du Québec) costs of studying page</a>.")
      + note("Canada also caps and selects: the proof-of-funds figure gets your file <em>considered</em>; it does not speak to the study-permit cap or your institution's attestation letter. Keep the three questions separate when you plan."))
    reg("/canada-proof-of-funds/", "Canada Proof of Funds 2026 — CAD 23,448 & IRCC Family Table",
        "Canada's proof of funds from 1 September 2026: CAD 23,448 for a single student, the full family-size table to 7+, what tuition and travel add, the GIC route, and the six-month statement standard.",
        body)

    body = ('<section class="hero"><p class="kicker">Australia</p>'
      "<h1>Australia student funds: A$29,710 plus family, school and travel</h1>"
      '<p class="lede">Australia’s figure is a stack, not a number: your living costs, your family’s living costs, school costs for school-age children, travel — and your course fees on top of all of it.</p></section>'
      + h2("The stack (amounts in force since 10 May 2024)")
      + table(["Component", "Per year"], [
        ["You — living costs", "A$29,710"],
        ["Spouse or partner", "+ A$10,394"],
        ["Each dependent child", "+ A$4,449"],
        ["School costs — each school-age child", "+ A$13,502"],
        ["Travel — per person", "A$2,000 (the figure used in Home Affairs worked examples)"],
        ["First annual course fee", "Your actual fee, on top"],
      ])
      + p("For a stay under 12 months the living components are calculated pro-rata. There is an alternative to the stack: instead of evidencing funds, an applicant can rely on a parent's or spouse's <strong>annual income</strong> — the thresholds are A$87,856 with no secondary applicant and A$102,500 with family members, shown through official tax documentation.")
      + h2("The October 2026 change that matters more than the figures")
      + p("From <strong>2 October 2026</strong>, most students can no longer include family members in the application at all — inclusion is restricted to defined exemptions, such as PhD students and certain sponsored or scholarship students — and family members can no longer be added later as subsequent entrants. If you are planning an Australian application with a spouse, the eligibility question now comes before the money question; the <a href=\"https://family-rights-atlas.pages.dev\" target=\"_blank\" rel=\"noopener\">Family Rights Atlas</a> tracks it.")
      + h2("What officers actually test")
      + p("The instrument sets no fixed holding period. What is tested is <strong>genuine access</strong>: that the money is really available to you, from a believable source. Education loans from recognised financial institutions are an accepted part of the picture in many markets; a large recent deposit with no story behind it is the standard problem, in Australia as everywhere."))
    reg("/australia-funds/", "Australia Student Visa Funds — A$29,710 + Family Amounts",
        "Australia's subclass 500 financial stack: A$29,710 living, A$10,394 partner, A$4,449 per child, A$13,502 school costs, A$2,000 travel — plus the 2 October 2026 restriction on including family.",
        body)

    body = ('<section class="hero"><p class="kicker">France</p>'
      "<h1>France: €877.50 a month — the 2026 rise, explained</h1>"
      '<p class="lede">For over twenty years the French student figure was €615 a month. On 1 August 2026 it jumped by 43% — and it now moves automatically with the minimum wage.</p></section>'
      + h2("What changed")
      + p("Decree No. 2026-526 of 22 June 2026 rewrote the rule: a non-EU student must now show monthly means of at least <strong>47% of the gross monthly SMIC</strong> (France's statutory minimum wage) in force on the day the application is filed. At the SMIC in force since 1 June 2026 (€1,867.02), that is <strong>€877.50 a month — €10,530 over twelve months</strong>. The old €615 threshold, unchanged since 2002, applied to applications filed up to 31 July 2026.")
      + h2("Why this figure will keep moving")
      + ul([
        "The threshold is a <strong>percentage, not a number</strong>: every SMIC revaluation — at least yearly, sometimes mid-year — raises it automatically, with no new decree.",
        "The figure that governs your file is the one in force <strong>on your filing date</strong>, not the decision date.",
        "It applies at <strong>renewal</strong> too: a student who entered on the old €615 documents must show the current figure when the residence card is renewed.",
      ])
      + h2("How students prove it")
      + p("The decree changed the amount, not the accepted proofs: a bank balance covering the year, a scholarship certificate stating amount and duration, a guarantor's signed commitment with their income evidence, or lawful employment income in France. Consulates commonly read the last three months of statements — a balance assembled the week before filing invites the obvious question.")
      + warn("<strong>Agency pages still quoting €615 are describing a dead rule.</strong> If your budget was built on €615 a month, it is €3,150 a year short before you have paid a single fee."))
    reg("/france-877-50/", "France Student Visa Funds 2026 — €877.50 a Month",
        "France's student proof of funds rose from €615 to €877.50 a month on 1 August 2026 under Decree 2026-526 — now set at 47% of the SMIC, so it rises automatically. Who it hits, renewals included.",
        body)

    body = ('<section class="hero"><p class="kicker">Compare</p>'
      "<h1>The cheapest doors: lowest proof-of-funds figures, honestly compared</h1>"
      '<p class="lede">"Cheapest" here means one thing only: the smallest living-cost figure a government will accept as proof. It is not the cheapest place to live, and it is never the only cost.</p></section>'
      + table(["Destination", "Living proof required", "In euros, roughly"], [
        ["Spain", "€600 × 12 = €7,200 a year (100% of IPREM)", "€7,200"],
        ["Italy", "€10,179.85 a year (university enrolment)", "€10,180"],
        ["France", "€877.50 × 12 = €10,530 a year", "€10,530"],
        ["New Zealand", "NZ$20,000 a year", "≈ €10,800"],
        ["Germany", "€992 × 12 = €11,904 a year (blocked account)", "€11,904"],
        ["Sweden", "SEK 10,656 × 12 = SEK 127,872 a year", "≈ €11,900"],
        ["Ireland", "€12,000 a year", "€12,000"],
        ["United Kingdom (outside London)", "£1,203 × 9 = £10,827 maximum", "≈ €12,400"],
        ["Netherlands", "€1,130.77 × 12 = €13,569.24 a year", "€13,569"],
        ["Canada", "CAD 23,448 for the first year", "≈ €14,500"],
        ["Australia", "A$29,710 a year", "≈ €16,800"],
        ["United Kingdom (London)", "£1,570 × 9 = £14,130 maximum", "≈ €16,300"],
      ])
      + p("Euro conversions are planning approximations at December 2026 rates — the ranking, not the decimal, is the point. Three honest warnings belong on any such table. <strong>First</strong>, the UK figures cap at nine months while others run twelve, so the UK rows flatter themselves. <strong>Second</strong>, tuition is excluded everywhere and dwarfs these figures at most universities. <strong>Third</strong>, a low proof figure attached to a country where you cannot legally work enough hours, or cannot bring your family, or cannot stay afterwards, may be the most expensive door on the list. Proof of funds is the entry ticket, not the journey.")
      + note("Destinations whose figures FundsProof could not verify against an official or primary source are not in this table. A shorter honest table beats a longer invented one."))
    reg("/cheapest-destinations/", "Cheapest Student Visa Proof of Funds Compared",
        "The lowest official proof-of-funds figures compared honestly: France €10,530 a year, Germany €11,904, Ireland €12,000, UK 9-month caps, Canada CAD 23,448, Australia A$29,710 — with the caveats that matter.",
        body)

    body = ('<section class="hero"><p class="kicker">Sponsors</p>'
      "<h1>Whose account counts? Parents, sponsors and loans, by country</h1>"
      '<p class="lede">The money rarely sits in the student’s own account. Every system accepts that — and every system has a different list of whose account it will believe.</p></section>'
      + h2("United Kingdom — the strictest list")
      + p("The money must be in the account of <strong>you, your parent, or your legal guardian</strong> — with a birth certificate (or adoption/legal document) proving the relationship and your parent's written consent to the money being used for your studies. Siblings, uncles, aunts and family friends do <strong>not</strong> count, however real their support is. This single rule quietly refuses more well-funded UK applications than any amount problem.")
      + h2("Canada — wider, but documented")
      + p("A sponsor's funds can count, but the sponsorship must be evidenced: a letter stating the sponsor's employment, their relationship to you, the number of people <em>they</em> support, and the amount they will provide — backed by their own financial documents. An education loan from a bank and a GIC are both standard instruments in the Canadian system.")
      + h2("Germany — the account is the proof")
      + p("The blocked account stands in the <em>student's</em> name, whoever funded it. The alternatives are a scholarship, or a formal obligation declaration (Verpflichtungserklärung) from someone resident in Germany who proves their own income to the local foreigners' authority. A parent's foreign bank statement, on its own, is not the German system's native language.")
      + h2("Australia — genuine access is the test")
      + p("Funds may be held by you, your spouse or your parents, with declarations connecting them to you, and education loans from recognised financial institutions form part of many files. The question officers ask is not 'whose name?' but 'can this student genuinely get this money, and where did it come from?'")
      + h2("France and Ireland — sponsors with paper")
      + p("Both accept a guarantor or sponsor, and both want the paper: the sponsor's signed commitment, identity, income evidence and statements. Ireland reads six months of them; France's consulates commonly read three. In both systems, a sponsor whose own finances are undocumented is worth little more than no sponsor.")
      + h2("Italy — family, but only to the fourth degree")
      + p("Italy's MAECI rules accept your own funds or money provided by <strong>family members up to the fourth degree of kinship</strong> — parents, grandparents, siblings, uncles, aunts, first cousins. The sources must be lawful and traceable, and consulates weigh the family's overall finances. One route is explicitly closed: a bank guarantee or insurance policy (<em>fideiussione</em>) does <strong>not</strong> count as proof of funds for study stays.")
      + h2("Spain, the Netherlands, Sweden and New Zealand")
      + p("<strong>Spain</strong> accepts a notarised sponsorship letter from parents or legal guardians, with their employment evidence and bank statements. <strong>The Netherlands</strong> lets a person in the Netherlands finance your study — the IND publishes the income that financier must show, which depends on their own household. <strong>Sweden</strong> accepts your own bank assets, a scholarship, a student grant or loan from your home country, a sponsor, or employment income. <strong>New Zealand</strong> accepts your own funds, an acceptable sponsor, or a guarantor's financial undertaking — and can direct some applicants into its Funds Transfer Scheme, where a year of living money is held in a New Zealand account and released monthly.")
      + note("Everywhere: money borrowed informally and parked for the photo is the pattern visa officers are trained to see. If the money is genuinely a loan, use a bank's education loan — it comes with the one thing an informal loan never has: a letter."))
    reg("/whose-account-counts/", "Whose Bank Account Counts for a Student Visa? Parents, Sponsors & Loans by Country",
        "Whose money counts as proof of funds: the UK's strict you-or-parents rule, Canada's documented sponsor letter, Germany's blocked account, Australia's genuine-access test, France and Ireland's guarantor paper.",
        body)

    body = ('<section class="hero"><p class="kicker">Change log</p>'
      "<h1>2026: the year every figure moved</h1>"
      '<p class="lede">Proof-of-funds figures are set by governments on their own calendars. Four of the six destinations FundsProof tracks changed their number in 2026 — which is why screenshots and agent quotes age so badly.</p></section>'
      + table(["Date", "Change"], [
        ["1 August 2026", "<strong>France:</strong> €615 → €877.50 a month (Decree 2026-526; now 47% of the SMIC, so it moves automatically)."],
        ["1 September 2026", "<strong>Canada:</strong> single-student living figure CAD 22,895 → CAD 23,448; the whole family table rose with it."],
        ["2 October 2026", "<strong>Australia:</strong> family inclusion in student applications restricted to defined exemptions; subsequent entrants closed. (The money figures themselves are unchanged since May 2024.)"],
        ["30 November 2026", "<strong>United Kingdom:</strong> London £1,529 → £1,570 a month; outside London £1,171 → £1,203 (HC 584). Dependant rates unchanged."],
        ["Through 2026", "<strong>Germany:</strong> no change — €992 a month / €11,904 a year held for a third year. A government bill points to a rise (around €1,075) from summer 2027; it is not law yet, and FundsProof does not plan on bills."],
        ["Academic years 2026/27–2027/28", "<strong>Italy (added to FundsProof 5 Dec 2026):</strong> the MAECI rules set the university-enrolment figure at €10,179.85 a year, up from €6,947.33 — verified on the Foreign Ministry's own pages, which is why Italy joins the calculator now."],
        ["December 2026 (correction)", "<strong>Canada statement window corrected:</strong> FundsProof previously described four months of statements for Canada; checked against IRCC in December 2026, the window is <strong>six months</strong> — the calculator, seasoning planner and Canada page now use six months."],
        ["2026 study amounts", "<strong>Netherlands, Sweden, Spain, New Zealand (added 5 Dec 2026):</strong> IND higher-education norm €1,130.77 a month for 2026; Sweden's maintenance requirement SEK 10,656 a month for 2026 applications; Spain still at 100% of an unchanged IPREM (€600 a month); New Zealand steady at NZ$20,000 a year."],
      ])
      + p("The lesson the log teaches: the figure that governs your application is the one in force on the day you file. A plan built in spring on last year's number is a plan to be refused in autumn — re-run the calculator in the month you actually apply."))
    reg("/2026-change-log/", "2026 Proof-of-Funds Change Log — Figures That Moved",
        "Every 2026 proof-of-funds change in one dated log: France €615→€877.50 (1 Aug), Canada CAD 23,448 (1 Sep), Australia's family restriction (2 Oct), UK £1,570/£1,203 (30 Nov), Germany unchanged.",
        body)

    body = ('<section class="hero"><p class="kicker">About</p><h1>About FundsProof</h1></section>'
      + p("Tables of proof-of-funds figures are easy to find. What students actually ask is different: <em>how much must be in my father's account, in rupees, for my course, with my wife — and by what date?</em> FundsProof exists to answer that question: a calculator for the personal case, and a planner that counts the seasoning rules backwards from your application date.")
      + p("Every figure is taken from an official or primary source — IRCC's published table, the UK's Statement of Changes, the French decree, Australia's legislative instrument amounts, the BAföG-linked German rate, Irish Immigration guidance, the IND's study amounts, the Swedish Migration Agency's maintenance requirement, Spain's IPREM rule, Immigration New Zealand's fund requirements and the Italian Foreign Ministry's (MAECI) enrolment figure — and every page carries its checked date. Where a figure cannot be verified to that standard, it is left out rather than printed hopefully: Italy stayed out until 5 December 2026, when the €10,179.85 figure was confirmed on MAECI's own pages; the USA and Japan stay out because neither government publishes a national figure at all.")
      + p("Exchange rates in the calculator are <strong>planning rates that you can edit</strong>, prefilled with December 2026 approximations (the NZD and SEK rows were derived on 5 December 2026 from the ExchangeRate-API open endpoint's published cross rates). They are labelled as what they are; check the live rate before you move money.")
      + note("Planning figures, not immigration advice. FundsProof is an independent tool, not a government website and not a consultancy. Your visa office's published figure on the day you apply is the final word."))
    reg("/about/", "About FundsProof — Sources, Method and What This Calculator Deliberately Leaves Out",
        "About FundsProof: the proof-of-funds calculator built on official figures only, with editable planning exchange rates, and a deliberate policy of leaving unverified figures out.",
        body)

    body = ('<section class="hero"><p class="kicker">Privacy</p><h1>Privacy</h1></section>'
      + p("The calculator and the seasoning planner run entirely in your browser. Your course length, family details, tuition figure and dates are never sent to a server, stored, or shared. There is no account and no form anywhere on this site.")
      + p("Like most websites, the host may keep standard server logs (pages visited, approximate region, browser type) for security and maintenance. This site shows ads served by Adsterra; ad partners may use cookies to show and measure ads.")
      + p("Google Analytics (measurement ID G-2K72PP1KNB) loads on every page and reports anonymous, aggregated visits so we can see which pages help students.")
      + p("If you save a plan, it is stored only in your own browser's localStorage, on your own device. It is not sent to us; clearing your browser data deletes it.")
      + p("The first plan download in a browser session may open a sponsored tab (a Smartlink) alongside the download. The download itself is never blocked or delayed by it."))
    reg("/privacy/", "Privacy — FundsProof", "FundsProof privacy: the calculator runs in your browser; nothing you enter is sent or stored.", body)

    body = ('<section class="hero"><p class="kicker">Netherlands</p>'
      "<h1>Netherlands study funds: the IND norm is €1,130.77 a month in 2026</h1>"
      '<p class="lede">The Netherlands does not ask for a blocked account or a round number. The IND publishes a monthly "study norm" — and for 2026 the higher-education norm is €1,130.77.</p></section>'
      + h2("The amounts (IND study amounts, 1 January – 31 December 2026)")
      + table(["Study type", "Per month", "For 12 months"], [
        ["Higher professional education (hbo) or university", "€1,130.77", "€13,569.24"],
        ["Secondary education or senior secondary vocational education (mbo)", "€928.58", "€11,142.96"],
      ])
      + p("The norm is the IND's own figure for what a student needs to live on, excluding tuition. Your institution usually collects the proof as part of the residence-permit application it files for you, and it will tell you which evidence route it uses.")
      + h2("The three ways students prove it")
      + ul([
        "<strong>Your own money</strong> — a bank balance covering the norm for the period, in an account the funds can actually be drawn from.",
        "<strong>A financier in the Netherlands</strong> — a person there who finances your study and stay must show an income of their own that the IND sets by household type (for a single financier of an hbo/university student, €2,766.67 a month gross SV salary without holiday allowance, in the second half of 2026). The IND's required-amounts page is the authority — the financier figures move twice a year.",
        "<strong>A scholarship</strong> — an award letter covering the norm amount for the period.",
      ])
      + h2("Family members")
      + p("The study norm covers the student. A partner or children need their own residence route and their own means — the IND does not publish a simple per-person add-on to the study norm, which is why the calculator shows dependants for the Netherlands as a note rather than a number. Inventing one would be easy; it would also be wrong.")
      + note("The IND re-sets the study amounts every year. The figure that governs you is the one in force for your application year — re-check ind.nl in the month you apply."))
    reg("/netherlands-study-funds/", "Netherlands Student Funds 2026 — IND Norm €1,130.77 a Month",
        "The Netherlands proof of funds for students: IND study amounts 2026 — €1,130.77 a month for hbo and university, €928.58 for mbo, the financier route and its income figures, and why there is no dependant add-on.",
        body)

    body = ('<section class="hero"><p class="kicker">Spain</p>'
      "<h1>Spain: €600 a month — the IPREM rule, and the cheapest door in Europe</h1>"
      '<p class="lede">Spain measures a student\'s money against a national yardstick called the IPREM. Show 100% of it for every month of your stay and the money test is passed — and at €600 a month it is the lowest official figure FundsProof tracks.</p></section>'
      + h2("The amounts")
      + table(["Who", "Per month", "Basis"], [
        ["You", "€600", "100% of the IPREM"],
        ["First accompanying family member", "+ €450", "75% of the IPREM"],
        ["Each further family member", "+ €300", "50% of the IPREM"],
      ])
      + p("The IPREM (Public Multiple Effects Income Indicator) has stood at €600 a month since 2023 — Spain has not passed a budget that raises it — so the student figure for 2026 is <strong>€600 a month, €7,200 for a twelve-month stay</strong>. If you can prove accommodation for the entire stay has been paid in advance, that amount comes off the requirement.")
      + h2("How students prove it")
      + ul([
        "<strong>Your own bank statements</strong> — consulates publish their own lists; several ask for the last six months of statements, others three. There is no single national seasoning period, so follow the checklist of the consulate where you file.",
        "<strong>A notarised sponsorship letter</strong> from parents or legal guardians taking responsibility for your costs, with their passports, an employer letter stating role, start date and pay, and their bank statements.",
        "<strong>A scholarship</strong> covering the period, or a university letter confirming it covers accommodation and meals.",
      ])
      + warn("<strong>Cheap door, honest warning:</strong> €7,200 is the smallest proof figure in this site's table — but it is a floor set by an indicator that has been frozen since 2023, not a budget for living in Madrid or Barcelona. The visa test and the real cost of the year are different numbers; pass the first, plan for the second."))
    reg("/spain-iprem/", "Spain Student Visa Funds — €600 a Month (100% of IPREM)",
        "Spain's student proof of funds explained: 100% of the IPREM = €600 a month in 2026, €450 for the first family member and €300 for each further one, prepaid-accommodation deduction, sponsorship letters and statement periods.",
        body)

    body = ('<section class="hero"><p class="kicker">Italy</p>'
      "<h1>Italy: €10,179.85 a year — now verified, now in the calculator</h1>"
      '<p class="lede">Italy\'s student figure was quoted everywhere and sourced nowhere FundsProof could check — so it stayed out of the calculator. On 5 December 2026 it was confirmed on the Italian Foreign Ministry\'s own pages. It is in.</p></section>'
      + h2("The figure")
      + p("For a visa to enrol in an Italian university, the Ministry of Foreign Affairs (MAECI) states the minimum financial resources as <strong>€10,179.85 a year</strong> for the academic years <strong>2026/27 and 2027/28</strong>. If your course runs over several years, you prove the amount for the first year. The figure is a sharp rise from the €6,947.33 of the year before — one more 2026 reminder that last year's screenshots are not a plan.")
      + h2("The conditions that come with it")
      + ul([
        "<strong>Lawful and traceable sources.</strong> Cash does not count, and a balance assembled for the day does not impress: consulates weigh the family's overall finances — account activity, income and assets.",
        "<strong>Whose money:</strong> your own, or family members <strong>up to the fourth degree of kinship</strong> (parents, grandparents, siblings, uncles and aunts, first cousins). Italian universities, local governments or recognised bodies can also stand behind you with a formal award.",
        "<strong>A scholarship only counts once awarded.</strong> Being eligible for a regional right-to-study (DSU) scholarship, without the award letter, is not proof.",
        "<strong>No bank guarantees.</strong> A bank guarantee or insurance policy (<em>fideiussione bancaria</em>) is explicitly <em>not</em> accepted as proof of means for study stays.",
        "<strong>Other study visas differ.</strong> The €10,179.85 figure is for university enrolment (after pre-enrolment on the Universitaly portal). Other study-visa types use Table A of the Interior Ministry's 1 March 2000 directive — a fixed amount plus a daily amount — so their totals vary with the length of stay.",
      ])
      + note("Source: the Italian Ministry of Foreign Affairs' 'Study in Italy' guidance (esteri.it), checked 5 December 2026, with the same €10,179.85 figure on Italian embassy checklists for enrolment visas."))
    reg("/italy-10179-85/", "Italy Student Visa Funds 2026/27 — €10,179.85 a Year",
        "Italy's student proof of funds, verified on the Foreign Ministry's own pages: €10,179.85 a year for university enrolment in 2026/27 and 2027/28, lawful traceable sources, family to the fourth degree, and why bank guarantees do not count.",
        body)

    body = ('<section class="hero"><p class="kicker">New Zealand</p>'
      "<h1>New Zealand student funds: NZ$20,000 a year, plus travel</h1>"
      '<p class="lede">Immigration New Zealand publishes its student fund requirements in plain language: a set amount per year to live on, tuition on top, and proof you can also leave.</p></section>'
      + h2("The amounts (Immigration New Zealand)")
      + table(["Your study", "Living costs to show"], [
        ["Tertiary, English-language or other non-compulsory study, 1 year or more", "NZ$20,000 per year"],
        ["The same, for a course shorter than 1 year", "NZ$1,667 per month"],
        ["School study, years 1–13, 1 year or more", "NZ$17,000 per year"],
        ["School study, years 1–13, shorter than 1 year", "NZ$1,417 per month"],
      ])
      + p("Prepaid accommodation (for example a school homestay paid in advance) can be deducted from the living figure. On top of living costs you need your <strong>tuition fees</strong> — paid in full for a year or the programme, whichever is shorter, or shown as available funds under an approval in principle — and <strong>outward travel</strong>: a paid ticket out of New Zealand, or enough extra money to buy one.")
      + h2("Where the money can come from")
      + ul([
        "<strong>Your own funds</strong>, from a source INZ can confirm, genuinely available to you in New Zealand.",
        "<strong>An acceptable sponsor</strong> — an individual or a New Zealand-registered organisation with a clear link to your study — who takes responsibility for your living costs.",
        "<strong>A guarantor's financial undertaking</strong> — a third party, in or outside New Zealand, formally undertaking to fund you.",
        "<strong>The Funds Transfer Scheme (FTS)</strong> — some applicants are told after approval in principle to transfer their funds into an FTS account with ANZ or BNZ in New Zealand (minimum NZ$20,000 a year for tertiary study, tuition excluded); the money is then released to your everyday account monthly. Using the FTS does not itself guarantee the visa.",
      ])
      + note("Studying for more than a year? You only need the first year's money in hand — but INZ says a credible plan for funding the later years (for example, evidence of family income) strengthens the application."))
    reg("/new-zealand-student-funds/", "New Zealand Student Visa Funds — NZ$20,000 a Year (INZ)",
        "Immigration New Zealand's student fund requirements: NZ$20,000 a year for tertiary study, NZ$1,667 a month for shorter courses, NZ$17,000 for school students, tuition and outward travel on top, sponsors, guarantors and the Funds Transfer Scheme.",
        body)

    body = ('<section class="hero"><p class="kicker">Sweden</p>'
      "<h1>Sweden's maintenance requirement: SEK 10,656 a month — for the whole permit</h1>"
      '<p class="lede">Sweden\'s rule is simple to state and easy to under-budget: the Migration Agency wants SEK 10,656 for every month of the permit you apply for — not just the first year.</p></section>'
      + h2("The amounts (applications in 2026)")
      + table(["Who", "Per month"], [
        ["You", "SEK 10,656"],
        ["Spouse or cohabiting partner", "+ SEK 4,440"],
        ["Each child", "+ SEK 2,664"],
      ])
      + p("The 2025 figure was SEK 10,584 a month; the amount is re-set each year, and the one that applies is the one for your application year. A ten-month permit for a single student therefore needs <strong>SEK 106,560</strong> of maintenance — and a two-year master's applied for in one permit needs roughly double that, which is where Swedish budgets quietly break. The FundsProof calculator does Sweden's maths without the twelve-month cap it applies elsewhere, for exactly this reason.")
      + h2("Reductions and accepted sources")
      + ul([
        "<strong>Free food</strong> provided by your institution or an exchange organisation reduces the requirement by <strong>SEK 2,960 a month</strong> (2026).",
        "<strong>Free housing</strong> on the same basis reduces it by <strong>SEK 4,736 a month</strong> (2026). The calculator uses the standard amounts — apply the reductions yourself if your admission includes them.",
        "<strong>Accepted sources:</strong> your own bank assets, a scholarship, student grants or loans from your home country, a sponsor, or income from employment.",
        "<strong>Tuition comes first:</strong> for fee-paying students the first tuition instalment must be paid before the permit can be granted — the maintenance money is on top of it, not instead of it.",
      ])
      + note("Source: the Swedish Migration Agency's page on residence permits for higher-education studies, checked 5 December 2026."))
    reg("/sweden-maintenance-requirement/", "Sweden Student Permit Funds 2026 — SEK 10,656 a Month",
        "Sweden's maintenance requirement for study permits: SEK 10,656 a month for 2026 applications, plus SEK 4,440 for a partner and SEK 2,664 per child, shown for the whole permit period — free food and housing reductions explained.",
        body)

    html404 = head("Page not found — FundsProof", "This page does not exist on FundsProof.", "/404.html", noindex=True) + header("") + \
      '<section class="hero"><h1>That page does not add up</h1><p class="lede">The page you asked for does not exist. Start again from the <a href="/">calculator</a>.</p></section>' + footer()
    with open(os.path.join(ROOT, "404.html"), "w") as f: f.write(html404)

    with open(os.path.join(ROOT, "favicon.svg"), "w") as f:
        f.write(FAVICON_SVG)

    with open(os.path.join(ROOT, "robots.txt"), "w") as f:
        f.write(f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n")
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u, _, _ in PAGES:
        sm.append(f"<url><loc>{BASE}{u}</loc><lastmod>2026-12-08</lastmod></url>")
    sm.append("</urlset>")
    with open(os.path.join(ROOT, "sitemap.xml"), "w") as f: f.write("\n".join(sm) + "\n")
    with open(os.path.join(ROOT, INDEXNOW_KEY + ".txt"), "w") as f: f.write(INDEXNOW_KEY + "\n")
    # Related-pages blocks (round 2 internal linking): every non-home page
    # links onward to five sibling pages, inserted before the sisters block.
    for _i, (_pth, _ttl, _d) in enumerate(PAGES):
        if _pth == "/":
            continue
        _out = os.path.join(ROOT, _pth.strip("/"), "index.html")
        with open(_out) as _f:
            _html = _f.read()
        if "Related pages" in _html:
            continue
        _others = [PAGES[(_i + _k) % len(PAGES)] for _k in range(1, len(PAGES))]
        _picks = [_o for _o in _others if _o[0] != "/"][:5]
        _links = "".join(
            f'<li><a href="{_o[0]}">{_o[1].split(" \u2014 ")[0].split(" | ")[0].replace("&", "&amp;")}</a></li>'
            for _o in _picks)
        _block = f'<section><h2>Related pages</h2><ul class="notes">{_links}</ul></section>\n'
        _html = _html.replace('<section class="sisters">', _block + '<section class="sisters">', 1)
        with open(_out, "w") as _f:
            _f.write(_html)

    print(f"FundsProof built: {len(PAGES)} pages + 404")

if __name__ == "__main__":
    build()
