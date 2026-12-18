#!/usr/bin/env python3
"""FundsProof — student-visa proof-of-funds calculator + seasoning planner.
Run: python3 build.py. Colour: hard deep amber #F57F17 on pure white.
Figures checked 5 Dec 2026: Germany (BAfoG-linked €992/mo), IRCC table from
1 Sep 2026, UK Statement of Changes HC 584 (rates from 30 Nov 2026), France
Decree 2026-526 (€877.50 from 1 Aug 2026), Australia LIN 19/198 amounts
(10 May 2024), Irish Immigration guidance (€10,000/yr over 8 months, €833/mo capped €6,665 at 8 months or less, 6-month statements; rechecked 11 Dec 2026),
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
<meta property="og:image:alt" content="FundsProof — student visa proof-of-funds calculator">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="theme-color" content="{ACCENT}">
<link rel="icon" type="image/svg+xml" href="/favicon.svg">
<link rel="icon" type="image/x-icon" href="/favicon.ico">
<link rel="icon" type="image/png" sizes="48x48" href="/favicon-48.png">
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png">
<link rel="icon" type="image/png" sizes="16x16" href="/favicon-16.png">
<link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Barlow:wght@400;600;700;800&family=Nunito:wght@700;800;900&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/css/style.css?v=rounded18b3">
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
    <p class="foot-links"><a href="/">Calculator</a> · <a href="/seasoning-planner/">Seasoning planner</a> · <a href="/canada-proof-of-funds/">Canada</a> · <a href="/australia-funds/">Australia</a> · <a href="/france-877-50/">France</a> · <a href="/italy-10179-85/">Italy</a> · <a href="/netherlands-study-funds/">Netherlands</a> · <a href="/new-zealand-student-funds/">New Zealand</a> · <a href="/sweden-maintenance-requirement/">Sweden</a> · <a href="/spain-iprem/">Spain</a> · <a href="/ireland-study-funds/">Ireland</a> · <a href="/usa-f1-proof-of-funds/">USA F-1</a> · <a href="/bank-statement-checklist/">Statement checklist</a> · <a href="/cheapest-destinations/">Cheapest doors</a> · <a href="/about/">About</a> · <a href="/privacy/">Privacy</a> · <a href="/#all-our-websites">All our websites</a> · <a href="https://araplhn.org/4/ca97e425e17595dd5180cf6df5787025" target="_blank" rel="sponsored noopener">Sponsored</a></p>
    <p class="foot-note">Planning figures, not immigration advice. Amounts checked on {CHECKED_LONG} against official sources named on each page. Exchange rates shown are editable planning rates, not live rates. The figure your visa office applies on the day you submit is the one that counts.</p>
  </div>
</footer>
<script src="/assets/js/ads.js?v=20261216b7" defer></script>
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
    ("How much proof of funds does Ireland require for a student visa?",
     "Immediate access to at least \u20ac10,000 for the academic year if your course runs over 8 months; \u20ac833 a month or \u20ac6,665 in total, whichever is less, for courses of 8 months or less (Irish Immigration, checked 11 December 2026). Tuition comes on top, and you must show six months of bank statements \u2014 yours and your sponsor's. Sites quoting \u20ac12,000 are overstating the official figure."),
    ("How many months of bank statements do I need for a student visa?",
     "It depends on the country: the UK requires the full amount held for 28 consecutive days with the statement dated within 31 days of applying; Ireland and Canada read six months of statements; France's consulates commonly read three; Germany instead requires the blocked-account confirmation. The FundsProof bank-statement checklist builds your exact list by destination."),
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
  "/ireland-study-funds/": 'Source: <a href="https://www.irishimmigration.ie/coming-to-study-in-ireland/what-are-my-study-options/a-fee-paying-private-primary-or-secondary-school/information-on-student-finances/" target="_blank" rel="noopener">Irish Immigration \u2014 Information on Student Finances</a> (rechecked 11 December 2026).',
  "/usa-f1-proof-of-funds/": 'Sources: <a href="https://studyinthestates.dhs.gov/students/prepare/financial-ability" target="_blank" rel="noopener">DHS Study in the States \u2014 financial ability</a> and the <a href="https://travel.state.gov/content/travel/en/us-visas/study/student-visa.html" target="_blank" rel="noopener">US Department of State student visa page</a> (checked 11 December 2026).',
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
    html = head(title, desc, path, extra) + header(path) + body + '<div class="ad-slot" data-slot="native"></div>\n' + AD_BOT + AD_TOP + (directory() if path == "/" else "") + footer()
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
        ["Ireland", "€10,000 for the academic year (over 8 months); €833/mo capped at €6,665 (8 months or less)", "<a href='https://www.irishimmigration.ie/coming-to-study-in-ireland/what-are-my-study-options/a-fee-paying-private-primary-or-secondary-school/information-on-student-finances/' target='_blank' rel='noopener'>Irish Immigration student finances, with 6-month statements</a>"],
        ["Netherlands", "€1,130.77 a month for higher education — €13,569.24 a year", "<a href='https://ind.nl/en/residence-permits/study/residence-permit-for-study' target='_blank' rel='noopener'>IND study amounts 2026 (mbo: €928.58 a month)</a>"],
        ["Spain", "€600 a month — 100% of the IPREM; family adds 75% / 50%", "<a href='https://www.exteriores.gob.es/en/ServiciosAlCiudadano/Paginas/index.aspx' target='_blank' rel='noopener'>Spanish consulate checklists (Ministry of Foreign Affairs)</a>"],
        ["Italy", "€10,179.85 a year for university enrolment", "<a href='https://www.esteri.it/en/servizi-consolari-e-visti/ingressosoggiornoinitalia/visto-di-studio/' target='_blank' rel='noopener'>MAECI rules for academic years 2026/27 and 2027/28</a>"],
        ["New Zealand", "NZ$20,000 a year (NZ$1,667 a month under a year)", "<a href='https://www.immigration.govt.nz/new-zealand-visas/visas/visa/full-fee-paying-student-visa' target='_blank' rel='noopener'>Immigration New Zealand student fund requirements</a>"],
        ["Sweden", "SEK 10,656 a month + SEK 4,440 partner + SEK 2,664 per child", "<a href='https://www.migrationsverket.se/English/Private-individuals/Studying-in-Sweden.html' target='_blank' rel='noopener'>Swedish Migration Agency maintenance requirement, 2026 applications</a>"],
      ])
      + note("<strong>The USA is not in the calculator, on purpose.</strong> The US sets no national figure: the amount that rules your F-1 application is the one printed on your Form I-20 by your school. Any site quoting a single 'USA proof of funds' number is inventing it \u2014 <a href=\"/usa-f1-proof-of-funds/\">work out your I-20 figure here</a>. <strong>Japan is out for the same reason:</strong> the Immigration Services Agency sets no fixed yen amount — your school sets its own benchmark when it sponsors your Certificate of Eligibility.")
      + '</section>'
      + '<section class="band band-white"><p class="eyebrow">Questions</p>'
      + faq_block()
      + '</section>'
      + '<section class="band band-tint bleed"><p class="eyebrow">Start with your question</p>'
      + h2("The four questions behind every refusal")
      + '<div class="cards">'
      + '<a class="card" href="/bank-statement-checklist/"><span class="card-title">What documents must I show?</span><span class="card-ex">Build your bank-statement checklist by destination \u2014 sponsor, large deposits, loans and all.</span><span class="card-go">Open \u2192</span></a>'
      + '<a class="card" href="/whose-account-counts/"><span class="card-title">Whose account counts?</span><span class="card-ex">Parents, sponsors and loans \u2014 the accepted list differs by country, and the UK list is the strictest.</span><span class="card-go">Open \u2192</span></a>'
      + '<a class="card" href="/seasoning-planner/"><span class="card-title">By when must the money be in?</span><span class="card-ex">The UK 28 days, Ireland and Canada six months \u2014 counted backwards from your application date.</span><span class="card-go">Open \u2192</span></a>'
      + '<a class="card" href="/cheapest-destinations/"><span class="card-title">Which door is cheapest?</span><span class="card-ex">Every official living-cost figure compared honestly, caveats included.</span><span class="card-go">Open \u2192</span></a>'
      + '</div></section>'
      + closing_band)
    reg("/", "Proof of Funds Calculator for Student Visa 2026 | FundsProof",
        "Free proof-of-funds calculator for 11 student-visa destinations: your course, family and city in \u2014 your exact figure and money-in date out. No sign-up.",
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
        "When must your visa money be in the account? UK 28-day rule, Ireland and Canada six months of statements, Germany blocked-account timing \u2014 counted backwards.",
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
        "Germany blocked account 2026: \u20ac11,904 a year at \u20ac992 a month, Chancenkarte \u20ac13,092, blocking confirmation, provider fees and refusal mistakes.",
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
        "UK student visa 28-day rule: \u00a31,570/month London, \u00a31,203 outside, up to 9 months plus unpaid tuition, held 28 days in a row. Worked example included.",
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
        "Canada proof of funds 2026: CAD 23,448 for one student from 1 Sep 2026, full IRCC family table, tuition and travel on top, GIC and 6-month statements.",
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
        "Australia student visa funds: A$29,710 living + A$10,394 partner + A$4,449 per child + school and travel costs, plus the Oct 2026 family restriction.",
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
        "France student visa funds 2026: \u20ac877.50 a month from 1 Aug 2026 (47% of SMIC, Decree 2026-526) \u2014 up from \u20ac615. Renewals included.",
        body)

    body = ('<section class="hero"><p class="kicker">Compare</p>'
      "<h1>The cheapest doors: lowest proof-of-funds figures, honestly compared</h1>"
      '<p class="lede">"Cheapest" here means one thing only: the smallest living-cost figure a government will accept as proof. It is not the cheapest place to live, and it is never the only cost.</p></section>'
      + table(["Destination", "Living proof required", "In euros, roughly"], [
        ["Spain", "€600 × 12 = €7,200 a year (100% of IPREM)", "€7,200"],
        ["Ireland", "€10,000 for the academic year (course over 8 months)", "€10,000"],
        ["Italy", "€10,179.85 a year (university enrolment)", "€10,180"],
        ["France", "€877.50 × 12 = €10,530 a year", "€10,530"],
        ["New Zealand", "NZ$20,000 a year", "≈ €10,800"],
        ["Germany", "€992 × 12 = €11,904 a year (blocked account)", "€11,904"],
        ["Sweden", "SEK 10,656 × 12 = SEK 127,872 a year", "≈ €11,900"],
        ["United Kingdom (outside London)", "£1,203 × 9 = £10,827 maximum", "≈ €12,400"],
        ["Netherlands", "€1,130.77 × 12 = €13,569.24 a year", "€13,569"],
        ["Canada", "CAD 23,448 for the first year", "≈ €14,500"],
        ["Australia", "A$29,710 a year", "≈ €16,800"],
        ["United Kingdom (London)", "£1,570 × 9 = £14,130 maximum", "≈ €16,300"],
      ])
      + p("Euro conversions are planning approximations at December 2026 rates — the ranking, not the decimal, is the point. Three honest warnings belong on any such table. <strong>First</strong>, the UK figures cap at nine months while others run twelve, so the UK rows flatter themselves. <strong>Second</strong>, tuition is excluded everywhere and dwarfs these figures at most universities. <strong>Third</strong>, a low proof figure attached to a country where you cannot legally work enough hours, or cannot bring your family, or cannot stay afterwards, may be the most expensive door on the list. Proof of funds is the entry ticket, not the journey.")
      + note("Destinations whose figures FundsProof could not verify against an official or primary source are not in this table. A shorter honest table beats a longer invented one."))
    reg("/cheapest-destinations/", "Cheapest Student Visa Proof of Funds Compared",
        "Cheapest student visa proof of funds compared: Spain \u20ac7,200, Ireland \u20ac10,000, France \u20ac10,530, Germany \u20ac11,904 a year \u2014 caveats included.",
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
    reg("/whose-account-counts/", "Whose Bank Account Counts for a Student Visa? | FundsProof",
        "Whose account counts as proof of funds: UK you-or-parents rule, Canada sponsor letter, Germany blocked account, Australia genuine-access test.",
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
        ["11 December 2026 (correction)", "<strong>Ireland figure corrected:</strong> FundsProof previously showed \u20ac12,000 a year for Ireland; checked against Irish Immigration's student-finances page on 11 December 2026, the official figure is <strong>\u20ac10,000 for the academic year</strong> (course over 8 months), or \u20ac833 a month capped at \u20ac6,665 for 8 months or less. The calculator, comparison table and new Ireland page now use the official figure."],
        ["December 2026 (correction)", "<strong>Canada statement window corrected:</strong> FundsProof previously described four months of statements for Canada; checked against IRCC in December 2026, the window is <strong>six months</strong> — the calculator, seasoning planner and Canada page now use six months."],
        ["2026 study amounts", "<strong>Netherlands, Sweden, Spain, New Zealand (added 5 Dec 2026):</strong> IND higher-education norm €1,130.77 a month for 2026; Sweden's maintenance requirement SEK 10,656 a month for 2026 applications; Spain still at 100% of an unchanged IPREM (€600 a month); New Zealand steady at NZ$20,000 a year."],
      ])
      + p("The lesson the log teaches: the figure that governs your application is the one in force on the day you file. A plan built in spring on last year's number is a plan to be refused in autumn — re-run the calculator in the month you actually apply."))
    reg("/2026-change-log/", "2026 Proof-of-Funds Change Log — Figures That Moved",
        "2026 proof-of-funds changes, dated: France \u20ac877.50 (1 Aug), Canada CAD 23,448 (1 Sep), UK \u00a31,570/\u00a31,203 (30 Nov), Ireland corrected to \u20ac10,000.",
        body)

    body = ('<section class="hero"><p class="kicker">About</p><h1>About FundsProof</h1></section>'
      + p("Tables of proof-of-funds figures are easy to find. What students actually ask is different: <em>how much must be in my father's account, in rupees, for my course, with my wife — and by what date?</em> FundsProof exists to answer that question: a calculator for the personal case, and a planner that counts the seasoning rules backwards from your application date.")
      + p("Every figure is taken from an official or primary source — IRCC's published table, the UK's Statement of Changes, the French decree, Australia's legislative instrument amounts, the BAföG-linked German rate, Irish Immigration guidance, the IND's study amounts, the Swedish Migration Agency's maintenance requirement, Spain's IPREM rule, Immigration New Zealand's fund requirements and the Italian Foreign Ministry's (MAECI) enrolment figure — and every page carries its checked date. Where a figure cannot be verified to that standard, it is left out rather than printed hopefully: Italy stayed out until 5 December 2026, when the €10,179.85 figure was confirmed on MAECI's own pages; the USA and Japan stay out because neither government publishes a national figure at all.")
      + p("Exchange rates in the calculator are <strong>planning rates that you can edit</strong>, prefilled with December 2026 approximations (the NZD and SEK rows were derived on 5 December 2026 from the ExchangeRate-API open endpoint's published cross rates). They are labelled as what they are; check the live rate before you move money.")
      + note("Planning figures, not immigration advice. FundsProof is an independent tool, not a government website and not a consultancy. Your visa office's published figure on the day you apply is the final word."))
    reg("/about/", "About FundsProof \u2014 Sources and Method",
        "About FundsProof: a proof-of-funds calculator built on official figures only, with editable planning rates and unverified figures left out.",
        body)

    body = ('<section class="hero"><p class="kicker">Privacy</p><h1>Privacy</h1></section>'
      + p("The calculator and the seasoning planner run entirely in your browser. Your course length, family details, tuition figure and dates are never sent to a server, stored, or shared. There is no account and no form anywhere on this site.")
      + p("Like most websites, the host may keep standard server logs (pages visited, approximate region, browser type) for security and maintenance. This site shows ads served by Adsterra; ad partners may use cookies to show and measure ads.")
      + p("Google Analytics (measurement ID G-2K72PP1KNB) loads on every page and reports anonymous, aggregated visits so we can see which pages help students.")
      + p("If you save a plan, it is stored only in your own browser's localStorage, on your own device. It is not sent to us; clearing your browser data deletes it.")
      + p("The first plan download in a browser session may open a sponsored tab (a Smartlink) alongside the download. The download itself is never blocked or delayed by it."))
    reg("/privacy/", "Privacy — FundsProof", "FundsProof privacy: the calculator runs in your browser, your saved plan stays on your device, and nothing you enter is sent to us.", body)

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
        "Netherlands student funds 2026: IND norm \u20ac1,130.77/month for hbo and university, \u20ac928.58 for mbo, financier route and dependant rules.",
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
        "Spain student visa funds: 100% of IPREM = \u20ac600/month in 2026, +\u20ac450 first family member, +\u20ac300 each further one. Sponsorship and statements.",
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
        "Italy student visa funds 2026/27: \u20ac10,179.85 a year for university enrolment, traceable sources, family to the fourth degree, no bank guarantees.",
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
        "New Zealand student visa funds: NZ$20,000/year tertiary, NZ$1,667/month shorter courses, tuition and outward travel on top, Funds Transfer Scheme.",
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
        "Sweden student permit funds 2026: SEK 10,656/month for the whole permit, +SEK 4,440 partner, +SEK 2,664 per child. Food and housing reductions.",
        body)


    body = ('<section class="hero"><p class="kicker">Ireland</p>'
      "<h1>Ireland student visa proof of funds: \u20ac10,000 \u2014 not \u20ac12,000</h1>"
      '<p class="lede">Half the internet quotes \u20ac12,000 for Ireland. Irish Immigration\u2019s own student-finances page says \u20ac10,000. This page follows the official figure \u2014 checked 11 December 2026 \u2014 and the statement rules that come with it.</p></section>'
      + h2("The amounts (Irish Immigration, checked 11 December 2026)")
      + table(["Your course", "Living funds to show"], [
        ["Course resulting in residence of more than 8 months", "<strong>\u20ac10,000</strong> \u2014 immediate access, the estimated cost of living for one academic year"],
        ["Course of 8 months or less", "<strong>\u20ac833 per month or \u20ac6,665 in total</strong>, whichever is the lesser"],
        ["Each subsequent year of study", "Ready access to at least <strong>\u20ac10,000</strong> again, in addition to that year\u2019s course fees"],
      ])
      + p("Tuition is separate: the \u20ac10,000 is living money only, and course fees must be covered on top of it. For degree programmes, Irish Immigration also requires proof that fees have been paid to the college \u2014 where fees are below \u20ac6,000, the full amount must be paid in advance \u2014 and access to \u20ac3,000 at first registration, in addition to course fees. Run your course length through the <a href=\"/#calculator\">calculator</a>: it now uses the official \u20ac10,000 / \u20ac833 figures.")
      + h2("The six-month statement rule")
      + ul([
        "An up-to-date bank statement showing money paid in and out over the <strong>last six months</strong> \u2014 required <strong>whether or not</strong> you are covering the costs yourself.",
        "Statements must be on <strong>headed bank paper</strong>. Internet printouts are accepted only if every page is notarised by the bank and accompanied by a bank letter confirming authenticity. Handwritten entries are not accepted.",
        "Your <strong>name, address, account number and account type</strong> must be visible on the statement.",
        "Any <strong>large or irregular lodgement</strong> \u2014 a loan, a property sale, savings certificates \u2014 must be fully explained with documents.",
        "A deposit or savings account statement needs a <strong>bank letter confirming you can take money out</strong> of that account. <strong>Credit cards are not accepted</strong> as evidence of finances.",
      ])
      + h2("If a sponsor is paying")
      + p("List each sponsor and their relationship to you, with evidence of the link (birth or marriage certificates). For each sponsor: clear details of the support they will give and proof they can maintain themselves and their other family members \u2014 for example an employer letter plus three recent payslips, or business registration evidence \u2014 plus their own <strong>six months of bank statements</strong> under the same headed-paper rules.")
      + h2("The education bond alternative (degree students only)")
      + p("Degree-programme students (NFQ level 7\u201310 courses on the Interim List of Eligible Programmes) may instead lodge an <strong>education bond of at least \u20ac10,000</strong> with an approved student fee-payment service, held continuously from the visa application through registration in Ireland and released on arrival (or if the visa is refused). It replaces bank statements as proof of living funds, though a visa officer may still ask for additional evidence.")
      + warn("<strong>Family members:</strong> in general, family members are not permitted to join a non-EEA student on student permission in Ireland \u2014 they must apply for a visa in their own right. Do not budget a spouse into the \u20ac10,000 figure.")
      + '<div class="ad-slot" data-slot="page-mid"></div>\n'
      + note("FundsProof previously showed \u20ac12,000 for Ireland; that was wrong against the official source and was corrected on 11 December 2026 \u2014 see the <a href=\"/2026-change-log/\">change log</a>. Build your document list with the <a href=\"/bank-statement-checklist/\">bank-statement checklist</a>."))
    reg("/ireland-study-funds/", "Ireland Student Visa Proof of Funds 2026 \u2014 \u20ac10,000",
        "Ireland student visa proof of funds: \u20ac10,000 over 8 months, \u20ac833/month capped \u20ac6,665 for shorter courses, 6-month statements and sponsors.",
        body)

    US_HTML = """
<section class="tool" aria-label="USA F-1 I-20 funds calculator">
<p class="eyebrow">Calculator</p>
<h2>Work out your I-20 figure</h2>
<div class="tool-grid">
  <div class="field"><label for="us-total">First-year total printed on your Form I-20 (USD)</label>
    <input type="number" id="us-total" min="0" placeholder="e.g. 48000"></div>
  <div class="field"><label for="us-funding">Documented school funding / scholarship (USD, optional)</label>
    <input type="number" id="us-funding" min="0" value="0"></div>
  <div class="field"><label for="us-have">Funds you can already show (USD, optional)</label>
    <input type="number" id="us-have" min="0" placeholder="Leave empty if none yet"></div>
</div>
<div class="result" id="us-result" aria-live="polite"></div>
<p class="small">Your figures stay in this browser \u2014 nothing is sent anywhere. Guidance only, not immigration advice.</p>
</section>
<script src="/assets/js/tool.js"></script>
"""
    body = ('<section class="hero"><p class="kicker">United States</p>'
      "<h1>USA F-1 proof of funds: there is no fixed amount \u2014 your I-20 is the amount</h1>"
      '<p class="lede">Every other destination on this site publishes a national figure. The United States does not. The number that rules your F-1 application is the first-year total your school prints on your Form I-20 \u2014 so the honest calculator starts from your I-20, not from a made-up national number.</p></section>'
      + US_HTML
      + h2("How the I-20 figure is built")
      + p("Before a school can issue your Form I-20, it must verify that you have documented funds for the first academic year: tuition and fees, living costs, books, insurance and any dependants, as estimated by that school for that programme. A community college and a private university in an expensive city therefore produce completely different \u201crequired balances\u201d \u2014 which is why any website quoting one \u201cUSA bank balance\u201d figure is inventing it. Documented school funding (a scholarship or assistantship award letter) reduces the amount you must show from your own or a sponsor\u2019s funds; the calculator above does that subtraction with your own numbers.")
      + h2("What officers look for")
      + ul([
        "<strong>Ready funds for year one</strong> \u2014 money genuinely available now, in your name or a sponsor\u2019s, matching the I-20 total after school funding.",
        "<strong>A believable source for later years</strong> \u2014 the same sponsor\u2019s ongoing income, a multi-year scholarship, or an approved education loan. A plan to earn it later, or to apply for a loan later, is not proof.",
        "<strong>A sponsor who makes sense</strong> \u2014 who they are, their relationship to you, their income and their own obligations. A close relative with documented income carries more weight than a distant name with a large balance.",
        "<strong>A money story, not a snapshot</strong> \u2014 there is no federal rule fixing how many months of statements to bring, but a balance that appeared days before the interview invites the obvious question. Statements showing the money built up or held over time, with large deposits explained, are the standard preparation.",
      ])
      + h2("Documents students typically prepare")
      + ul([
        "Signed Form I-20 and the SEVIS fee receipt.",
        "Bank statements and/or a bank balance letter for the account(s) holding the study funds, in your or your sponsor\u2019s name.",
        "Sponsor letter with identity document and proof of relationship, where a sponsor is paying.",
        "Source-of-income evidence: employer letter, payslips, tax documents or business records.",
        "Education loan sanction letter and scholarship/assistantship award letters, where they form part of the funding.",
      ])
      + '<div class="ad-slot" data-slot="page-mid"></div>\n'
      + warn("<strong>Never alter a bank statement.</strong> FundsProof helps you organise genuine documents and understand the requirement; it will never help create or edit financial evidence. An altered statement can end this application and future ones.")
      + note("Comparing destinations? The <a href=\"/cheapest-destinations/\">cheapest-doors table</a> covers the countries that do publish a figure, and the <a href=\"/bank-statement-checklist/\">statement checklist</a> builds your document list."))
    reg("/usa-f1-proof-of-funds/", "USA F-1 Visa Proof of Funds \u2014 Your I-20 Amount",
        "How much bank balance for a USA F-1 student visa? No fixed amount \u2014 your Form I-20 first-year total is the figure. Work out your gap with your own numbers.",
        body, "app")

    CK_HTML = """
<section class="tool" aria-label="Bank statement checklist builder">
<p class="eyebrow">Checklist builder</p>
<h2>Build your checklist</h2>
<div class="tool-grid">
  <div class="field"><label for="ck-dest">Destination</label>
    <select id="ck-dest">
      <option value="uk">United Kingdom</option><option value="ireland">Ireland</option>
      <option value="canada">Canada</option><option value="germany">Germany</option>
      <option value="france">France</option><option value="australia">Australia</option>
      <option value="usa">United States (F-1)</option><option value="netherlands">Netherlands</option>
      <option value="spain">Spain</option><option value="italy">Italy</option>
      <option value="newzealand">New Zealand</option><option value="sweden">Sweden</option>
    </select></div>
  <div class="field"><label for="ck-amount">Your required total (optional, e.g. \u00a319,827)</label>
    <input type="text" id="ck-amount" placeholder="From the calculator"></div>
  <div class="field"><label><input type="checkbox" id="ck-sponsor"> A sponsor / parent is paying</label></div>
  <div class="field"><label><input type="checkbox" id="ck-deposit"> A large deposit landed in the account recently</label></div>
  <div class="field"><label><input type="checkbox" id="ck-loan"> Part of the money is an education loan</label></div>
  <div class="field"><label><input type="checkbox" id="ck-scholarship"> Part of the money is a scholarship</label></div>
</div>
<div class="result" id="ck-result" aria-live="polite"></div>
<div class="plan-bar"><button type="button" class="btn" id="ck-download">Download my checklist (.txt)</button></div>
<p class="small">Your checklist is built in this browser from your own choices \u2014 nothing is sent anywhere, and the download matches exactly what you see above.</p>
</section>
<script src="/assets/js/tool.js"></script>
"""
    body = ('<section class="hero"><p class="kicker">Documents</p>'
      "<h1>Bank statement checklist for a student visa, by destination</h1>"
      '<p class="lede">Visa officers read a bank statement as a story: whose money, how long it has been there, and where it came from. Tick your situation and this builder writes the exact document list for your destination \u2014 then download it and work through it.</p></section>'
      + CK_HTML
      + h2("The three questions every statement must answer")
      + ul([
        "<strong>Enough?</strong> The balance covers your required total \u2014 living costs plus unpaid tuition and travel where your destination adds them. <a href=\"/#calculator\">Work out your figure first</a>.",
        "<strong>Long enough?</strong> The UK wants 28 consecutive days; Ireland and Canada read six months; France commonly three; Germany wants the blocked-account confirmation instead. The <a href=\"/seasoning-planner/\">seasoning planner</a> counts your dates backwards.",
        "<strong>Whose, and from where?</strong> A parent\u2019s account needs relationship proof and consent where the rules require it \u2014 see <a href=\"/whose-account-counts/\">whose account counts</a> \u2014 and every large deposit needs its paper trail gathered the week the money moves.",
      ])
      + '<div class="ad-slot" data-slot="page-mid"></div>\n'
      + warn("<strong>Organise genuine documents only.</strong> Never edit, retype or \u201cfix\u201d a bank statement, and never pay anyone who offers to. Submit only documents your bank itself issued \u2014 an altered statement can end this application and future ones.")
      + note("This checklist is guidance built from the destination rules on this site (figures checked 5\u201311 December 2026 against official sources). Your visa office\u2019s own document list on the day you apply is the final word."))
    reg("/bank-statement-checklist/", "Bank Statement Checklist for Student Visa | FundsProof",
        "Build your student-visa bank-statement checklist by destination: statement window, sponsor documents, large-deposit paper trail, loan and scholarship letters.",
        body, "app")

    html404 = head("Page not found — FundsProof", "This page does not exist on FundsProof.", "/404.html", noindex=True) + header("") + \
      '<section class="hero"><h1>That page does not add up</h1><p class="lede">The page you asked for does not exist. Start again from the <a href="/">calculator</a>.</p></section>' + footer()
    with open(os.path.join(ROOT, "404.html"), "w") as f: f.write(html404)

    with open(os.path.join(ROOT, "favicon.svg"), "w") as f:
        f.write(FAVICON_SVG)

    with open(os.path.join(ROOT, "robots.txt"), "w") as f:
        f.write(f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n")
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u, _, _ in PAGES:
        sm.append(f"<url><loc>{BASE}{u}</loc><lastmod>2026-12-11</lastmod></url>")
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
