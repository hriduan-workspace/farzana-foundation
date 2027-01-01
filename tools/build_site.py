#!/usr/bin/env python3
"""Build the Farzana Foundation local static website.

Locked design: Dignity and Proof.
Local build only. No push. No deployment.
Content rule: verified plan facts only. Unknown fields read Not stated.
Comma rule: public copy never places a comma before a conjunction.
"""

from __future__ import annotations

import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

SITE_NAME = "Farzana Foundation"
CONSORTIUM_URL = "https://hriduan-workspace.github.io/omor-consortium/"


def load_site_config() -> dict:
    """One central address switch for the whole site.

    Edit site.config.json only. Canonical tags, Open Graph URLs, sitemap,
    robots, structured data and share links all read from here. Internal
    links stay clean and relative, so a domain switch needs no page edits.
    """
    config_path = Path(__file__).resolve().parent.parent / "site.config.json"
    config = json.loads(config_path.read_text(encoding="utf-8"))
    base_url = str(config["base_url"]).rstrip("/")
    base_path = str(config.get("base_path", "")).rstrip("/")
    if base_path and not base_path.startswith("/"):
        base_path = "/" + base_path
    return {"base_url": base_url, "base_path": base_path}


_CONFIG = load_site_config()
BASE_URL = _CONFIG["base_url"]
BASE_PATH = _CONFIG["base_path"]
STATUS_LINE = (
    "Planning design only. Nothing is incorporated, registered or funded yet. "
    "Farzana Foundation name locked by Hriduan on 2 January 2027."
)

ROUTES = [
    ("/", "Home"),
    ("/about/", "About"),
    ("/programmes/", "Programmes"),
    ("/events/", "Events"),
    ("/donate/", "Donate"),
    ("/volunteer/", "Volunteer"),
    ("/transparency/", "Transparency"),
    ("/contact/", "Contact"),
]

NAV = ROUTES[1:]

ICONS = {
    "shield": '<path d="M12 3l7 3v5c0 4.6-3 8.4-7 10-4-1.6-7-5.4-7-10V6l7-3z"/><path d="M9 12l2 2 4-4"/>',
    "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.7 2.6 4 5.7 4 9s-1.3 6.4-4 9c-2.7-2.6-4-5.7-4-9s1.3-6.4 4-9z"/>',
    "book": '<path d="M4 5.5A2.5 2.5 0 0 1 6.5 3H20v15H6.5A2.5 2.5 0 0 0 4 20.5v-15z"/><path d="M4 18V5.5M20 18H6.5"/>',
    "drop": '<path d="M12 3c3.2 4.1 6 7.6 6 11a6 6 0 1 1-12 0c0-3.4 2.8-6.9 6-11z"/>',
    "medical": '<rect x="4" y="6" width="16" height="14" rx="2"/><path d="M9 6V4h6v2M12 10v6M9 13h6"/>',
    "food": '<path d="M12 21V9"/><path d="M12 9C12 5.7 9.6 3.4 6 3c.3 3.7 2.4 6 6 6zM12 9c0-3.3 2.4-5.6 6-6-.3 3.7-2.4 6-6 6zM12 15c0-3-2.1-5-5.2-5.4C7.1 12.9 9 15 12 15zM12 15c0-3 2.1-5 5.2-5.4C16.9 12.9 15 15 12 15z"/>',
    "home": '<path d="M4 11l8-7 8 7"/><path d="M6 9.5V20h12V9.5M10 20v-5h4v5"/>',
    "relief": '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="3.5"/><path d="M5.6 5.6l3 3M15.4 15.4l3 3M18.4 5.6l-3 3M8.6 15.4l-3 3"/>',
    "heart": '<path d="M12 20.5C6 16.5 3 13.3 3 9.6A4.8 4.8 0 0 1 12 6a4.8 4.8 0 0 1 9 3.6c0 3.7-3 6.9-9 10.9z"/>',
    "calendar": '<rect x="4" y="5" width="16" height="15" rx="2"/><path d="M4 10h16M8 3v4M16 3v4"/>',
    "users": '<circle cx="9" cy="8" r="3.5"/><path d="M3 20c.6-3.4 3-5 6-5s5.4 1.6 6 5M16 5.2a3.5 3.5 0 0 1 0 6.1M18.5 15.4c1.6.7 2.6 2.2 3 4.6"/>',
    "scale": '<path d="M12 4v16M6 20h12M12 6H5m7 0h7"/><path d="M5 6l-2.5 6a3.6 3.6 0 0 0 5 0L5 6zM19 6l-2.5 6a3.6 3.6 0 0 0 5 0L19 6z"/>',
    "doc": '<path d="M7 3h7l4 4v14H7z"/><path d="M14 3v4h4M10 12h5M10 16h5"/>',
    "hand": '<path d="M7 11.5V6a1.8 1.8 0 0 1 3.6 0V5a1.8 1.8 0 0 1 3.6 0v1a1.8 1.8 0 0 1 3.6 0v6c0 5-3 9-7.3 9S4 17.5 3 13.6c-.3-1.2.9-2.1 2-1.5L7 13V11.5z"/>',
    "check": '<circle cx="12" cy="12" r="9"/><path d="M8.5 12.5l2.5 2.5 4.5-5"/>',
    "bank": '<path d="M4 9l8-5 8 5M5 9v10M9.5 9v10M14.5 9v10M19 9v10M3 20h18M3 9h18"/>',
}


def icon(name: str) -> str:
    return (
        '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" '
        'stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" '
        f'aria-hidden="true" focusable="false">{ICONS[name]}</svg>'
    )


def esc(text: str) -> str:
    return html.escape(text, quote=True)


PROGRAMMES = [
    {
        "icon": "relief",
        "title": "Emergency Relief",
        "category": "national",
        "tag": "Planned · National",
        "body": "Planned rapid support for flood, winter hardship and displacement. "
        "Delivery proof will publish with every operation.",
    },
    {
        "icon": "book",
        "title": "Education Support",
        "category": "national community",
        "tag": "Planned · National",
        "body": "Planned school kits, scholarships and learning support. "
        "Selection rules will publish before intake opens.",
    },
    {
        "icon": "medical",
        "title": "Medical Camps",
        "category": "national community",
        "tag": "Planned · National",
        "body": "Planned camp days with qualified clinicians, medicine control "
        "and referral routes. Clinical scope stays with licensed professionals.",
    },
    {
        "icon": "drop",
        "title": "Clean Water",
        "category": "national international",
        "tag": "Planned · National and international",
        "body": "Planned safe water points with maintenance ownership recorded. "
        "Water quality checks will publish with each site report.",
    },
    {
        "icon": "food",
        "title": "Food Security",
        "category": "national",
        "tag": "Planned · National",
        "body": "Planned food support for vulnerable families. "
        "Procurement quotes and distribution records will publish after delivery.",
    },
    {
        "icon": "home",
        "title": "Orphan and Widow Support",
        "category": "national community",
        "tag": "Planned · National",
        "body": "Planned stipends, housing aid and long-term care routes. "
        "Beneficiary privacy stays protected in every public report.",
    },
]

EVENTS = [
    ("Medical Camp Day", "health community", "Planned health outreach with qualified clinicians.", "Health"),
    ("School Support Event", "education community", "Planned school kits and learning support day.", "Education"),
    ("Volunteer Day", "community", "Planned training, safeguarding briefing and team formation.", "Community"),
    ("Community Tournament", "community fundraising", "Planned community event with published budget and receipts.", "Community"),
    ("Charity Dinner", "fundraising community", "Planned fundraising dinner after lawful fundraising permission is confirmed.", "Fundraising"),
    ("Annual Transparency Event", "transparency community", "Planned public review of audited accounts and delivery proof.", "Transparency"),
]

PLEDGE_SHORT = (
    "Ten percent of audited yearly consolidated net profit after tax and lawful "
    "reserves goes to charity works through a board-approved transfer from "
    "Omor Consortium with published reporting."
)
PLEDGE_FULL = (
    PLEDGE_SHORT
    + " Loss years carry no forced transfer. No borrowing funds a donation. "
    "Restricted donor money stays separate from the pledge."
)
INDEPENDENCE = (
    "The Foundation is independent from Omor Consortium ownership. "
    "Separate accounts, separate audit and separate safeguarding apply. "
    "The Foundation connects directly to Omor Consortium only. "
    "No subsidiary connects directly. Company support routes through the Consortium first."
)


def header(current: str) -> str:
    links = []
    for route, label in NAV:
        current_attr = ' aria-current="page"' if route == current else ""
        links.append(f'<li><a href="{route}"{current_attr}>{label}</a></li>')
    return f"""<a class="skip-link" href="#main">Skip to main content</a>
<header class="site-header">
  <div class="wrap header-inner">
    <a class="brand" href="/" aria-label="Farzana Foundation home">
      <span class="brand-mark" aria-hidden="true">F</span>
      <span><span class="brand-name">FARZANA</span><span class="brand-sub">FOUNDATION</span></span>
    </a>
    <nav class="main-nav" data-main-nav aria-label="Main navigation">
      <ul>{''.join(links)}</ul>
    </nav>
    <div class="header-actions">
      <button class="theme-toggle" type="button" data-theme-toggle aria-pressed="false" aria-label="Switch to dark theme">
        <span aria-hidden="true">◐</span><span class="toggle-label">Dark</span>
      </button>
      <button class="nav-toggle" type="button" data-nav-toggle aria-expanded="false" aria-label="Open navigation menu">Menu</button>
      <span class="header-heart" aria-hidden="true">♡</span>
      <a class="btn btn-gold btn-header" href="/donate/">Donate</a>
    </div>
  </div>
</header>"""


def footer() -> str:
    explore = "".join(
        f'<li><a href="{route}">{label}</a></li>' for route, label in ROUTES[1:]
    )
    return f"""<footer class="site-footer">
  <div class="wrap">
    <div class="footer-grid">
      <div>
        <h2>FARZANA FOUNDATION</h2>
        <p>Independent charity foundation in planning. Dignity first. Proof always.</p>
        <p>{esc(INDEPENDENCE)}</p>
      </div>
      <nav aria-label="Footer navigation">
        <h2>Explore</h2>
        <ul class="footer-links">{explore}</ul>
      </nav>
      <div>
        <h2>Network</h2>
        <p><strong>Omor Consortium</strong> is the parent investment company for the businesses. It is the only direct connection to the Foundation. It may promote Foundation events and operations. Promotion never implies Consortium ownership of charity funds.</p>
        <p><a href="{CONSORTIUM_URL}">Visit Omor Consortium</a>. This site links outward only to Omor Consortium and to pages inside this Foundation site. Nothing else.</p>
      </div>
    </div>
    <div class="footer-bar">
      <a class="brand brand-small" href="/" aria-label="Farzana Foundation home">
        <span class="brand-mark" aria-hidden="true">F</span>
        <span><span class="brand-name">FARZANA</span><span class="brand-sub">FOUNDATION</span></span>
      </a>
      <p>Independent charity foundation — Dignity first. Proof always.</p>
      <nav aria-label="Footer summary"><a href="/transparency/">Transparency</a><a href="/about/">Governance</a><a href="/contact/">Contact</a><span class="footer-lang">◎ EN</span></nav>
    </div>
    <div class="footer-legal">
      <p>{esc(STATUS_LINE)}</p>
      <p>Rebuild checkpoint 0.3.0: 1 January 2027. Custom domain skipped for now by Hriduan direction.</p>
    </div>
  </div>
</footer>"""


def breadcrumbs(current: str, label: str) -> str:
    if current == "/":
        return ""
    return f"""<nav class="breadcrumbs wrap" aria-label="Breadcrumb">
  <ol>
    <li><a href="/">Home</a></li>
    <li><span aria-current="page">{esc(label)}</span></li>
  </ol>
</nav>"""


EXTRA = {
 "/": ("How help will travel", "assets/programme-food-security.jpg", "Food relief parcels stacked ready for planned distribution", [
   ("One door in", "Support from any business reaches the Foundation through Omor Consortium first. Written agreements record fair value or donation in kind."),
   ("Proof before promotion", "Every future appeal publishes its target, its evidence standard and its reporting date before money moves."),
   ("Dignity in delivery", "Planned distribution protects privacy, choice and safety for every household served.")]),
 "/about/": ("Governance in depth", "assets/programme-care-support.jpg", "Calm community support room with care parcels and a ledger desk", [
   ("Separate by design", "Separate registration, banking, accounting, audit and safeguarding keep charity funds apart from every business account."),
   ("Founder accountability", "Hriduan Omor Siam leads the Foundation directly. Trustees and officers publish by name after appointment."),
   ("Conflict control", "Any shared service from a Consortium business needs a written agreement at fair value with published reporting.")]),
 "/programmes/": ("Programme standards", "assets/programme-food-security.jpg", "Food security parcels prepared in a clean relief warehouse", [
   ("Needs first", "Each programme starts from verified local need. No programme launches on assumption alone."),
   ("Measured outcomes", "Every programme defines its outcome measure before launch. Results publish against that measure."),
   ("Safeguarding always", "Child protection, privacy and complaint routes apply inside every programme from day one.")]),
 "/events/": ("Event standards", "assets/events-community-hall.jpg", "Community hall prepared for a planned Foundation event", [
   ("Honest invitations", "Every event page will state date, place, cost and registration terms before registration opens."),
   ("Accessible by plan", "Venue access, seating and language needs get checked before any event is announced."),
   ("Reported after", "Attendance, funds raised and costs publish after each event with evidence attached.")]),
 "/donate/": ("Giving with proof", "assets/programme-care-support.jpg", "Care parcels and folded blankets in a dignified support room", [
   ("No personal accounts", "Never send money to a personal account in the Foundation name. Official routes publish here only."),
   ("Restricted gifts stay restricted", "A gift for one programme stays with that programme. Reporting shows the full path."),
   ("Receipts and records", "Every future donation receives a receipt. Annual reporting reconciles gifts to outcomes.")]),
 "/volunteer/": ("Volunteering with care", "assets/volunteer-supply-station.jpg", "Volunteer supply station with folded vests and sealed aid kits", [
   ("Trained before deployed", "Every volunteer completes role training and safeguarding briefing before field work begins."),
   ("Clear roles", "Each role states time, place, supervisor and safety rules before sign-up opens."),
   ("Respect both ways", "Volunteers receive expenses guidance, rest breaks and a named contact for concerns.")]),
 "/transparency/": ("Reporting in depth", "assets/volunteer-supply-station.jpg", "Organised supply station showing counted and recorded aid kits", [
   ("Published accounts", "Annual accounts publish in full after external audit. Summaries never replace the record."),
   ("Pledge reporting", "The ten percent pledge transfer publishes with its audit basis every year it applies."),
   ("Open corrections", "Errors get corrected in public with dates shown. Silent edits never happen here.")]),
 "/contact/": ("Contact with clarity", "assets/events-community-hall.jpg", "Welcoming community hall prepared for Foundation visitors", [
   ("Verified routes only", "Contact routes publish here after verification. No other address speaks for the Foundation."),
   ("Safeguarding first", "A dedicated safeguarding complaint route publishes before any programme begins."),
   ("Consortium connection", "Business enquiries belong with Omor Consortium. Charity enquiries belong here after routes open.")]),
}

def extra_section(route: str) -> str:
    if route not in EXTRA:
        return ""
    title, image, alt, cards = EXTRA[route]
    prefix = "./" if route == "/" else "../"
    card_html = "".join(
        f'<article class="card"><h3>{esc(h)}</h3><p>{esc(t)}</p></article>' for h, t in cards
    )
    return f"""<section class="section wrap extra-depth">
  <p class="eyebrow">In depth</p>
  <h2>{esc(title)}</h2>
  <img class="extra-image" src="/{image}" alt="{esc(alt)}" width="1600" height="1200" loading="lazy">
  <div class="card-grid">{card_html}</div>
  <p class="extra-door">Connected only through <a href="{CONSORTIUM_URL}">Omor Consortium</a>. The Foundation stays independent with separate accounts, separate audit and published transparency.</p>
</section>"""


def page(route: str, label: str, title: str, description: str, body: str) -> str:
    crumbs = [{"@type": "ListItem", "position": 1, "name": "Home", "item": BASE_URL + "/"}]
    if route != "/":
        crumbs.append(
            {"@type": "ListItem", "position": 2, "name": label, "item": BASE_URL + route}
        )
    structured = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "WebSite",
                "name": SITE_NAME,
                "url": BASE_URL + "/",
                "description": "Independent charity foundation in planning. Working name only.",
            },
            {
                "@type": "WebPage",
                "name": title,
                "url": BASE_URL + route,
                "description": description,
                "isPartOf": {"@type": "WebSite", "name": SITE_NAME, "url": BASE_URL + "/"},
            },
            {"@type": "BreadcrumbList", "itemListElement": crumbs},
        ],
    }
    document = f"""<!doctype html>
<html lang="en" data-theme="light">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(description)}">
<link rel="canonical" href="{BASE_URL}{route}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{SITE_NAME}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(description)}">
<meta property="og:url" content="{BASE_URL}{route}">
<meta property="og:image" content="{BASE_URL}/assets/og-image.svg">
<meta property="og:image:alt" content="Farzana Foundation. Dignity first. Proof always.">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(description)}">
<meta name="twitter:image" content="{BASE_URL}/assets/og-image.svg">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/assets/tokens.css">
<link rel="stylesheet" href="/assets/site.css">
<script>
(function () {{
  var saved = null;
  try {{ saved = localStorage.getItem("farzana-foundation-theme"); }} catch (error) {{ saved = null; }}
  var dark = saved === "dark" || (!saved && window.matchMedia("(prefers-color-scheme: dark)").matches);
  document.documentElement.setAttribute("data-theme", dark ? "dark" : "light");
}})();
</script>
<script type="application/ld+json">{json.dumps(structured)}</script>
</head>
<body>
{header(route)}
{breadcrumbs(route, label)}
<main id="main">
{body}
{extra_section(route)}
</main>
{footer()}
<noscript><style>.main-nav{{display:block !important}}.nav-toggle,.theme-toggle,.search-box{{display:none !important}}</style></noscript>
<script src="/assets/site.js" defer></script>
</body>
</html>
"""
    prefix = "./" if route == "/" else "../"
    if route == "/404/":
        prefix = BASE_PATH + "/"
    document = document.replace('href="/', f'href="{prefix}')
    document = document.replace('src="/', f'src="{prefix}')
    # restore absolute canonical and social URLs hit by the replace above
    document = document.replace(f'href="{prefix}https://', 'href="https://')
    document = document.replace(f'content="{prefix}https://', 'content="https://')
    return document


def programme_cards(link: bool = True) -> str:
    cards = []
    for item in PROGRAMMES:
        link_html = (
            '<a class="card-link" href="/programmes/">Learn more →</a>'
            if link
            else '<a class="card-link" href="/transparency/">See proof standard →</a>'
        )
        cards.append(
            f"""<article class="card" data-category="{item['category']}">
  <span class="card-icon">{icon(item['icon'])}</span>
  <h3>{esc(item['title'])}</h3>
  <p>{esc(item['body'])}</p>
  <p class="card-status"><span class="tag">{esc(item['tag'])}</span> Planned. Not yet operating.</p>
  {link_html}
</article>"""
        )
    return "\n".join(cards)


def pledge_band() -> str:
    return f"""<section class="section wrap" aria-labelledby="pledge-title">
  <div class="pledge">
    <div>
      <span class="big" aria-hidden="true">10%</span>
      <h2 id="pledge-title">of Omor Consortium net profit funds charity works</h2>
      <p>{esc(PLEDGE_FULL)}</p>
      <p>Independent charity directly under founder Hriduan Omor Siam. Only connected to Omor Consortium directly.</p>
    </div>
    <div class="pledge-cell">{icon('scale')}<strong>Audited yearly</strong><span>Independent annual audit is planned before public fundraising.</span></div>
    <div class="pledge-cell">{icon('bank')}<strong>Separate Foundation accounts</strong><span>Dedicated bank account and reporting stay apart from business money.</span></div>
    <div class="pledge-cell">{icon('heart')}<strong>Charitable purpose only</strong><span>Foundation money never funds business losses or personal expenses.</span></div>
  </div>
</section>"""


def cta_band() -> str:
    return """<section class="section wrap" aria-labelledby="cta-title">
  <div class="cta-band">
    <p class="eyebrow" style="justify-content:center">Readiness before requests</p>
    <h2 id="cta-title">Proof comes before promotion, always.</h2>
    <p>Giving, volunteering and event registration open only when registration, safeguarding and published controls are ready to honour every promise.</p>
    <div class="hero-actions">
      <a class="btn btn-gold" href="/donate/">Donation readiness</a>
      <a class="btn" href="/volunteer/">Volunteer readiness</a>
      <a class="btn" href="/transparency/">Transparency standard</a>
    </div>
  </div>
</section>"""


def home_body() -> str:
    event_items = "\n".join(
        f"""<li><span class="event-when">Date<br>Not stated</span>
<span class="event-what"><strong>{esc(name)}</strong><span>{esc(desc)} Place: Not stated.</span></span>
<span class="tag">{esc(tag)}</span></li>"""
        for name, _cat, desc, tag in EVENTS[:4]
    )
    return f"""<section class="hero wrap">
  <div class="hero-grid">
    <div>
      <p class="eyebrow">Independent charity foundation</p>
      <h1>Dignity first.<span class="proof">Proof always.</span></h1>
      <p class="lede">Relief, education, health, clean water and food support planned across Bangladesh, with trusted partners carrying the same standard into international work once every lawful check is complete.</p>
      <div class="hero-actions">
        <a class="btn btn-gold" href="/donate/">{icon('heart')} Donation readiness</a>
        <a class="btn" href="/events/">{icon('calendar')} Planned events</a>
        <a class="btn" href="/volunteer/">{icon('hand')} Volunteer readiness</a>
      </div>
      <p class="status-note"><strong>Honest status.</strong> {esc(STATUS_LINE)} No donation route is open yet. No programme result is claimed yet.</p>
      <ul class="trust-row">
        <li>{icon('shield')}<span><strong>Safeguarding planned</strong>Child and vulnerable-adult protection before intake.</span></li>
        <li>{icon('globe')}<span><strong>National and international</strong>Partner checks complete before money moves.</span></li>
        <li>{icon('doc')}<span><strong>Audited and transparent</strong>Published reports with delivery proof.</span></li>
      </ul>
    </div>
    <div class="hero-visual" aria-label="Planned programme areas">
      <div class="visual-note">{icon('globe')}<p><strong>National and international operations</strong>Partner due diligence, sanctions checks and delivery proof come before any transfer.</p></div>
      <div class="tile-grid">
        <figure class="tile tile-photo"><img src="/assets/tile-relief-warehouse.jpg" alt="Relief warehouse shelves stacked with aid sacks and boxes" width="1600" height="1200" loading="eager"><figcaption>Relief stores, planned</figcaption></figure>
        <figure class="tile tile-photo"><img src="/assets/tile-clean-water-pump.jpg" alt="Green hand pump pouring clean water into a steel basin" width="1600" height="1200" loading="eager"><figcaption>Clean water, planned</figcaption></figure>
        <figure class="tile tile-photo"><img src="/assets/tile-education-building.jpg" alt="Brick community education building in warm evening light" width="1600" height="1200" loading="lazy"><figcaption>Education, planned</figcaption></figure>
        <figure class="tile tile-photo"><img src="/assets/tile-medical-kit.jpg" alt="Medical aid kit with supplies arranged on a dark table" width="1600" height="1200" loading="lazy"><figcaption>Medical camps, planned</figcaption></figure>
      </div>
    </div>
  </div>
</section>

{pledge_band()}

<section class="section wrap" aria-labelledby="programmes-title">
  <div class="section-head">
    <div><p class="eyebrow">Our programmes</p><h2 id="programmes-title">Where we serve, with care</h2></div>
    <p>Six programme areas, one standard. Each label stays honest until real delivery begins and the proof is published for everyone to see. <a href="/programmes/">View all programmes →</a></p>
  </div>
  <div class="card-grid card-grid-6">
{programme_cards()}
  </div>
</section>

<hr class="hairline wrap">

<section class="section wrap">
  <div class="split">
    <div class="panel">
      <p class="eyebrow">Planned events</p>
      <h2>Gatherings with a purpose</h2>
      <p>No date is promised before it is confirmed. Every gathering will publish its budget, receipts and remaining funds. <a href="/events/">All planned events →</a></p>
      <ul class="event-list">
{event_items}
      </ul>
    </div>
    <div class="panel panel-emerald">
      <p class="eyebrow">Transparency</p>
      <h2>Every taka, accounted for</h2>
      <p>No appeal is live yet and no total is claimed. The public record begins at zero, in the open, exactly as it should.</p>
      <div class="metric-row" role="table" aria-label="Current public record">
        <div><span>Live appeals</span><strong>None yet</strong><small>No public appeal is open</small></div>
        <div><span>Donations accepted</span><strong>None yet</strong><small>Routes stay closed until ready</small></div>
        <div><span>Annual report</span><strong>Not stated</strong><small>First report follows first year</small></div>
        <div><span>External audit</span><strong>Planned</strong><small>Independent annual audit</small></div>
      </div>
      <div class="proof-bar" aria-label="Fundraising progress: no appeal live yet"><span style="width:0%"></span></div>
      <p class="proof-note">No appeal live yet. Progress publishes only against a real approved target.</p>
      <ul class="proof-row">
        <li>{icon('doc')}<strong>Delivery proof</strong><span>Field reports and photos</span></li>
        <li>{icon('book')}<strong>Annual report</strong><span>Audited statements</span></li>
        <li>{icon('shield')}<strong>Safeguarding</strong><span>Protection and dignity</span></li>
        <li>{icon('bank')}<strong>Governance</strong><span>Board and oversight</span></li>
      </ul>
      <p class="panel-foot">Independent governance. Founder: Hriduan Omor Siam. Farzana Foundation is solely connected to Omor Consortium. <a href="/transparency/">Read the transparency standard →</a></p>
    </div>
  </div>
</section>

<section class="section wrap" aria-labelledby="route-title">
  <div class="section-head">
    <div><p class="eyebrow">One direct connection</p><h2 id="route-title">One door, clearly marked</h2></div>
    <p>{esc(INDEPENDENCE)}</p>
  </div>
  <ol class="steps">
    <li><h3>Company support</h3><p>A company offers money, goods, logistics or time to Omor Consortium first.</p></li>
    <li><h3>Consortium review</h3><p>Conflict checks, fair value and written terms are recorded before any grant.</p></li>
    <li><h3>Board-approved grant</h3><p>The Consortium grants support to the Foundation separate account in writing.</p></li>
    <li><h3>Published proof</h3><p>Amount, date, programme and remaining balance publish in annual reporting.</p></li>
  </ol>
</section>

{cta_band()}"""


def page_hero(eyebrow: str, title: str, lede: str) -> str:
    return f"""<section class="hero page-hero wrap">
  <p class="eyebrow">{esc(eyebrow)}</p>
  <h1>{esc(title)}</h1>
  <p class="lede">{esc(lede)}</p>
  <p class="status-note"><strong>Honest status.</strong> {esc(STATUS_LINE)}</p>
</section>"""


def about_body() -> str:
    return f"""{page_hero("About the Foundation", "Independent by design. Accountable by proof.", "The Foundation runs directly under Hriduan Omor Siam as an independent charity in planning for national and international operations and events.")}
<section class="section wrap">
  <div class="split">
    <div class="panel">
      <h2>Independence</h2>
      <p>{esc(INDEPENDENCE)}</p>
      <p>Charity assets, donations and grants stay separate from business money forever. The Consortium may donate through board-approved grants. It cannot take Foundation money back.</p>
      <p>Omor Consortium website and channels will showcase the Foundation and promote its events and operations with donate, event, volunteer and transparency links. Promotion never implies ownership of charity funds.</p>
    </div>
    <div class="panel panel-emerald">
      <h2>The 10 percent pledge</h2>
      <p>{esc(PLEDGE_FULL)}</p>
      <p>Each transfer record will publish amount, date, programmes funded and remaining balance in both annual reports.</p>
    </div>
  </div>
</section>
<section class="section wrap" aria-labelledby="governance-title">
  <div class="section-head">
    <div><p class="eyebrow">Governance</p><h2 id="governance-title">Planned roles with named accountability</h2></div>
    <p>People publish only after appointment is real. Empty roles read Not stated.</p>
  </div>
  <div class="table-wrap">
    <table>
      <caption>Planned governance roles</caption>
      <thead><tr><th scope="col">Role</th><th scope="col">Responsibility</th><th scope="col">Named person</th></tr></thead>
      <tbody>
        <tr><th scope="row">Founder and Chairman</th><td>Final authority inside charity law, trustee duties, safeguarding and published accounts.</td><td><strong>Hriduan Omor Siam</strong></td></tr>
        <tr><th scope="row">Trustees or directors</th><td>Independent majority for charity decisions where law requires it. Finance, legal, medical, education and safeguarding expertise.</td><td><strong>Not stated</strong></td></tr>
        <tr><th scope="row">Chief Executive</th><td>Professional charity operator reporting to the board.</td><td><strong>Not stated</strong></td></tr>
        <tr><th scope="row">Finance lead</th><td>Separate bank accounts, dual signatories, monthly reconciliation, annual external audit, published annual report.</td><td><strong>Not stated</strong></td></tr>
        <tr><th scope="row">Safeguarding lead</th><td>Child and vulnerable-adult protection, complaint route, incident register.</td><td><strong>Not stated</strong></td></tr>
        <tr><th scope="row">Compliance lead</th><td>Charity registration, foreign donation rules, partner due diligence, anti-fraud checks, data protection.</td><td><strong>Not stated</strong></td></tr>
      </tbody>
    </table>
  </div>
</section>
<section class="section wrap">
  <div class="split">
    <div class="panel">
      <h2>Money rules</h2>
      <ul class="check-list">
        <li>Separate legal entity, separate bank accounts, separate accounting, separate audit.</li>
        <li>Donations never fund business losses, company salaries, personal expenses or Consortium investment.</li>
        <li>Restricted donations serve only the stated purpose.</li>
        <li>Banked receipts, numbered vouchers and delivery proof with consent.</li>
        <li>Three quotes for large purchases with conflict declarations.</li>
        <li>Related-party transactions disclosed and priced fairly.</li>
      </ul>
    </div>
    <div class="panel">
      <h2>Safeguarding</h2>
      <p>Safeguarding policy publishes before volunteer intake, events with children or beneficiary photography.</p>
      <ul class="check-list">
        <li>Written consent before beneficiary stories or photos publish.</li>
        <li>Beneficiary privacy protected in every public report.</li>
        <li>Complaint route and incident register under a named safeguarding lead.</li>
        <li>Partner safeguarding checks before international work begins.</li>
      </ul>
    </div>
  </div>
</section>
<section class="section wrap" aria-labelledby="legal-title">
  <div class="panel">
    <p class="eyebrow">Legal path</p>
    <h2 id="legal-title">Confirmation comes before launch</h2>
    <p>Bangladesh charity, trust, society or company limited by guarantee route stays under review. NGO Affairs Bureau rules for foreign donations, tax treatment, donation receipt rules, fundraising permission, data protection, safeguarding and international partner rules all need confirmation.</p>
    <p>A Bangladeshi charity lawyer and chartered accountant must confirm the route before registration, fundraising or foreign transfer. Registration number: <strong>Not stated</strong>. Tax status: <strong>Not stated</strong>.</p>
  </div>
</section>
{cta_band()}"""


def programmes_body() -> str:
    return f"""{page_hero("Programmes", "Planned service with published proof.", "National programmes serve Bangladesh first. International work stays partner-led with lawful registration, banking, sanctions checks, partner audit and delivery proof complete before money moves.")}
<section class="section wrap" aria-labelledby="programme-list-title">
  <div class="section-head">
    <div><p class="eyebrow">Programme plan</p><h2 id="programme-list-title">Six core programme areas</h2></div>
    <p>Filter by reach. Every programme status reads Planned until operations begin with published proof.</p>
  </div>
  <div data-filter-group="programme-grid" hidden>
    <div class="filter-row" role="group" aria-label="Filter programmes">
      <button class="filter-btn" type="button" data-filter="all" aria-pressed="true">All</button>
      <button class="filter-btn" type="button" data-filter="national" aria-pressed="false">National</button>
      <button class="filter-btn" type="button" data-filter="international" aria-pressed="false">International</button>
      <button class="filter-btn" type="button" data-filter="community" aria-pressed="false">Community</button>
    </div>
    <p data-filter-status aria-live="polite">6 items shown.</p>
  </div>
  <div class="card-grid card-grid-6" id="programme-grid">
{programme_cards(link=False)}
  </div>
</section>
<section class="section wrap">
  <div class="split">
    <div class="panel">
      <h2>Further planned national support</h2>
      <ul class="check-list">
        <li>Disability support with dignity and consent.</li>
        <li>Skills training tied to real livelihood routes.</li>
        <li>Community events with published budgets.</li>
        <li>Volunteer mobilisation under safeguarding control.</li>
        <li>Winter support and flood response readiness.</li>
      </ul>
    </div>
    <div class="panel panel-emerald">
      <h2>International standard</h2>
      <p>Partner-led relief, education, health, clean water and emergency appeals proceed only where every check is complete.</p>
      <ul class="check-list">
        <li>Lawful registration in the operating country.</li>
        <li>Banking route with sanctions screening.</li>
        <li>Partner audit and safeguarding review.</li>
        <li>Delivery proof before final reporting.</li>
      </ul>
    </div>
  </div>
</section>
<section class="section wrap" aria-labelledby="appeal-proof-title">
  <div class="section-head">
    <div><p class="eyebrow">Appeal proof standard</p><h2 id="appeal-proof-title">Every future appeal shows the full record</h2></div>
    <p>No appeal is live yet. Fields below publish with real values only after an appeal opens lawfully.</p>
  </div>
  <div class="table-wrap">
    <table>
      <caption>Required fields for every appeal</caption>
      <thead><tr><th scope="col">Field</th><th scope="col">Current value</th></tr></thead>
      <tbody>
        <tr><th scope="row">Target</th><td><strong>Not stated</strong></td></tr>
        <tr><th scope="row">Raised</th><td><strong>Not stated</strong></td></tr>
        <tr><th scope="row">Spent</th><td><strong>Not stated</strong></td></tr>
        <tr><th scope="row">Remaining</th><td><strong>Not stated</strong></td></tr>
        <tr><th scope="row">Partner</th><td><strong>Not stated</strong></td></tr>
        <tr><th scope="row">District or country</th><td><strong>Not stated</strong></td></tr>
        <tr><th scope="row">Start date and end date</th><td><strong>Not stated</strong></td></tr>
        <tr><th scope="row">Report link</th><td><strong>Not stated</strong></td></tr>
      </tbody>
    </table>
  </div>
</section>
{cta_band()}"""


def events_body() -> str:
    cards = []
    for name, category, desc, tag in EVENTS:
        cards.append(
            f"""<article class="card" data-category="{category}">
  <span class="tag">Planned · {esc(tag)}</span>
  <span class="card-icon">{icon('calendar')}</span>
  <h3>{esc(name)}</h3>
  <p>{esc(desc)}</p>
  <p><strong>Date:</strong> Not stated.<br><strong>Place:</strong> Not stated.<br><strong>Registration:</strong> Not open yet.</p>
</article>"""
        )
    return f"""{page_hero("Events", "Gather with purpose. Publish the proof.", "Every event will publish budget, receipts, delivery proof and remaining funds. No event is scheduled yet.")}
<section class="section wrap" aria-labelledby="event-list-title">
  <div class="section-head">
    <div><p class="eyebrow">Planned event types</p><h2 id="event-list-title">Events in preparation</h2></div>
    <p>Dates, places and registration routes publish only after confirmation with safeguarding review complete.</p>
  </div>
  <div data-filter-group="event-grid" hidden>
    <div class="filter-row" role="group" aria-label="Filter events">
      <button class="filter-btn" type="button" data-filter="all" aria-pressed="true">All</button>
      <button class="filter-btn" type="button" data-filter="community" aria-pressed="false">Community</button>
      <button class="filter-btn" type="button" data-filter="health" aria-pressed="false">Health</button>
      <button class="filter-btn" type="button" data-filter="education" aria-pressed="false">Education</button>
      <button class="filter-btn" type="button" data-filter="fundraising" aria-pressed="false">Fundraising</button>
      <button class="filter-btn" type="button" data-filter="transparency" aria-pressed="false">Transparency</button>
    </div>
    <p data-filter-status aria-live="polite">6 items shown.</p>
  </div>
  <div class="card-grid" id="event-grid">
{''.join(cards)}
  </div>
</section>
<section class="section wrap">
  <div class="split">
    <div class="panel">
      <h2>Event proof standard</h2>
      <ul class="check-list">
        <li>Budget publishes before the event where fundraising is involved.</li>
        <li>Receipts and supplier quotes stay on file for audit.</li>
        <li>Delivery proof publishes with consent and privacy protection.</li>
        <li>Remaining funds publish with the next planned use.</li>
      </ul>
    </div>
    <div class="panel panel-emerald">
      <h2>Safety first</h2>
      <p>Risk assessment, safeguarding lead cover, medical referral route and crowd control plan complete before any public event opens.</p>
      <p>Children attend only with guardian consent arrangements stated in the event notice.</p>
    </div>
  </div>
</section>
{cta_band()}"""


def donate_body() -> str:
    return f"""{page_hero("Donate", "Donation routes open only when lawful and ready.", "No donation is accepted yet. This page explains the readiness gates so future donors can verify the route before giving.")}
<section class="section wrap">
  <div class="panel panel-emerald">
    <p class="eyebrow">Current status</p>
    <h2>Not accepting donations yet</h2>
    <p>Registration, separate bank account, receipt rules and fundraising permission stay unconfirmed. Payment route: <strong>Not stated</strong>. Bank details: <strong>Not stated</strong>.</p>
    <p><strong>Protect yourself.</strong> Do not send money to any personal account in the Foundation name. A genuine route will publish here with registration proof after Hriduan approves launch.</p>
  </div>
</section>
<section class="section wrap" aria-labelledby="donate-gates-title">
  <div class="section-head">
    <div><p class="eyebrow">Readiness gates</p><h2 id="donate-gates-title">Four gates before the first donation</h2></div>
    <p>Every gate must pass. A single open gate keeps donation routes closed.</p>
  </div>
  <ol class="steps">
    <li><h3>Lawful registration</h3><p>Charity route confirmed by a Bangladeshi charity lawyer with registration complete.</p></li>
    <li><h3>Separate accounts</h3><p>Foundation bank account with dual signatories, monthly reconciliation and audit appointment.</p></li>
    <li><h3>Receipt and tax rules</h3><p>Donation receipt format, tax treatment and foreign donation rules confirmed in writing.</p></li>
    <li><h3>Safeguarding and reporting</h3><p>Safeguarding policy, complaint route and transparency reporting live before intake.</p></li>
  </ol>
</section>
<section class="section wrap">
  <div class="split">
    <div class="panel">
      <h2>Restricted giving</h2>
      <p>Restricted donations will serve only the stated purpose. Zakat, sadaqah and general charity funds will track separately where donors specify them.</p>
      <p>Scholar guidance and legal guidance come before accepting restricted religious funds. Admin cost definition will publish yearly with honest wording.</p>
    </div>
    <div class="panel">
      <h2>Consortium pledge</h2>
      <p>{esc(PLEDGE_FULL)}</p>
      <p><a href="/transparency/">See the transfer record standard →</a></p>
    </div>
  </div>
</section>
{cta_band()}"""


def volunteer_body() -> str:
    roles = [
        ("users", "Event Support", "Registration desk, crowd guidance and accessibility help under a named event lead."),
        ("relief", "Relief Logistics", "Packing, inventory counts and distribution support with voucher control."),
        ("book", "Education Support", "School kit preparation and learning session help under safeguarding supervision."),
        ("medical", "Medical Camp Support", "Qualified clinicians only for clinical work. Trained helpers support queue and records."),
        ("doc", "Documentation", "Consent-based photos, delivery notes and report preparation with privacy checks."),
        ("shield", "Safeguarding Support", "Trained safeguarding volunteers under the safeguarding lead. Vetting applies."),
    ]
    cards = "".join(
        f"""<article class="card">
  <span class="tag">Planned role</span>
  <span class="card-icon">{icon(name)}</span>
  <h3>{esc(title)}</h3>
  <p>{esc(body)}</p>
  <p><strong>Intake:</strong> Not open yet.</p>
</article>"""
        for name, title, body in roles
    )
    return f"""{page_hero("Volunteer", "Serve with training, vetting and care.", "Volunteer intake opens only after safeguarding policy, role training and supervision routes are ready.")}
<section class="section wrap" aria-labelledby="roles-title">
  <div class="section-head">
    <div><p class="eyebrow">Planned roles</p><h2 id="roles-title">Where volunteers will serve</h2></div>
    <p>Role details, time commitment and location publish with each intake notice. Current intake date: Not stated.</p>
  </div>
  <div class="card-grid">{cards}</div>
</section>
<section class="section wrap">
  <div class="split">
    <div class="panel">
      <h2>Before intake opens</h2>
      <ul class="check-list">
        <li>Safeguarding policy published with complaint route.</li>
        <li>Identity and reference checks matched to role risk.</li>
        <li>Training complete before beneficiary contact.</li>
        <li>Named supervisor for every shift and event.</li>
        <li>Expense rules stated before travel is requested.</li>
      </ul>
    </div>
    <div class="panel panel-emerald">
      <h2>Company volunteering</h2>
      <p>Employee volunteering from any company routes through Omor Consortium first. Written agreement, fair value recording and conflict checks apply.</p>
      <p>{esc(INDEPENDENCE)}</p>
    </div>
  </div>
</section>
{cta_band()}"""


def transparency_body() -> str:
    return f"""{page_hero("Transparency", "Every taka, accounted for.", "Published transparency is a founding rule. Reports publish with audit, delivery proof and remaining balances.")}
<section class="section wrap" aria-labelledby="record-title">
  <div class="section-head">
    <div><p class="eyebrow">Public record</p><h2 id="record-title">Current record with honest labels</h2></div>
    <p>No figure publishes without source, date and audit status.</p>
  </div>
  <div class="table-wrap">
    <table>
      <caption>Transparency record at local checkpoint</caption>
      <thead><tr><th scope="col">Record</th><th scope="col">Status</th><th scope="col">Evidence route</th></tr></thead>
      <tbody>
        <tr><th scope="row">Registration proof</th><td><strong>Not stated</strong></td><td>Publishes after lawful registration.</td></tr>
        <tr><th scope="row">Separate bank account</th><td><strong>Planned</strong></td><td>Dual signatories with monthly reconciliation.</td></tr>
        <tr><th scope="row">Annual report</th><td><strong>None yet</strong></td><td>Publishes yearly after operations begin.</td></tr>
        <tr><th scope="row">External audit</th><td><strong>Planned</strong></td><td>Audited statements publish with the annual report.</td></tr>
        <tr><th scope="row">Donation income</th><td><strong>None yet</strong></td><td>Donation routes stay closed until readiness gates pass.</td></tr>
        <tr><th scope="row">Programme spending</th><td><strong>None yet</strong></td><td>Delivery proof publishes with every operation.</td></tr>
        <tr><th scope="row">Admin cost cap</th><td><strong>Not stated</strong></td><td>Cap and definition publish yearly.</td></tr>
        <tr><th scope="row">Safeguarding report</th><td><strong>Planned</strong></td><td>Complaint and incident summary with privacy protection.</td></tr>
      </tbody>
    </table>
  </div>
</section>
<section class="section wrap">
  <div class="split">
    <div class="panel panel-emerald">
      <h2>10 percent transfer record</h2>
      <p>{esc(PLEDGE_FULL)}</p>
      <p>Transfer amount: <strong>None yet</strong>. Transfer date: <strong>Not stated</strong>. Programmes funded: <strong>Not stated</strong>. Remaining balance: <strong>Not stated</strong>.</p>
    </div>
    <div class="panel">
      <h2>Proof rules</h2>
      <ul class="check-list">
        <li>Banked receipts with numbered vouchers.</li>
        <li>Delivery photos only with consent.</li>
        <li>Beneficiary privacy protected in public reports.</li>
        <li>Three quotes for large purchases.</li>
        <li>Conflict declarations with related-party disclosure.</li>
        <li>Restricted funds tracked apart from general funds.</li>
      </ul>
    </div>
  </div>
</section>
<section class="section wrap" aria-labelledby="governance-proof-title">
  <div class="panel">
    <p class="eyebrow">Governance proof</p>
    <h2 id="governance-proof-title">Independence stays visible</h2>
    <p>{esc(INDEPENDENCE)}</p>
    <p>Consortium promotion links back to Foundation appeal records with target, raised, spent, remaining, partner, district or country and report link.</p>
  </div>
</section>
{cta_band()}"""


def contact_body() -> str:
    return f"""{page_hero("Contact", "Contact routes publish after verification.", "No public contact channel is confirmed yet. Honest labels protect donors, volunteers and beneficiary communities from false routes.")}
<section class="section wrap" aria-labelledby="channels-title">
  <div class="section-head">
    <div><p class="eyebrow">Channels</p><h2 id="channels-title">Current contact record</h2></div>
    <p>Channels activate only after ownership verification and safeguarding review.</p>
  </div>
  <div class="table-wrap">
    <table>
      <caption>Foundation contact channels</caption>
      <thead><tr><th scope="col">Channel</th><th scope="col">Current value</th><th scope="col">Activation rule</th></tr></thead>
      <tbody>
        <tr><th scope="row">Email</th><td><strong>Not stated</strong></td><td>Domain mailbox with named owner.</td></tr>
        <tr><th scope="row">Phone</th><td><strong>Not stated</strong></td><td>Foundation number with safeguarding cover.</td></tr>
        <tr><th scope="row">Office address</th><td><strong>Not stated</strong></td><td>Registered address after lawful registration.</td></tr>
        <tr><th scope="row">Safeguarding complaint route</th><td><strong>Not stated</strong></td><td>Named safeguarding lead with incident register.</td></tr>
        <tr><th scope="row">Partner enquiry route</th><td><strong>Not stated</strong></td><td>Due diligence checklist published first.</td></tr>
      </tbody>
    </table>
  </div>
</section>
<section class="section wrap">
  <div class="split">
    <div class="panel">
      <h2>Prepare a future enquiry</h2>
      <ul class="check-list">
        <li>State the topic in one clear sentence.</li>
        <li>Name the district or country where relevant.</li>
        <li>Keep beneficiary names out of first messages.</li>
        <li>Attach documents only after a verified route opens.</li>
      </ul>
    </div>
    <div class="panel panel-emerald">
      <h2>Urgent safety concern</h2>
      <p>Contact local emergency services first where someone faces immediate danger. Foundation safeguarding routes publish after the safeguarding lead is appointed.</p>
      <p>Never send money to a personal account in the Foundation name. <a href="/donate/">Check donation readiness →</a></p>
    </div>
  </div>
</section>
{cta_band()}"""


def not_found_body() -> str:
    entries = "".join(
        f'<li><a href="{route}"><strong>{label}</strong><span>{route}</span></a></li>'
        for route, label in ROUTES
    )
    return f"""<section class="hero page-hero wrap">
  <p class="eyebrow">Page not found</p>
  <h1>This path leads nowhere yet.</h1>
  <p class="lede">Search the site routes below or return home. Clean routes stay short, stable and readable.</p>
  <div class="hero-actions"><a class="btn btn-gold" href="/">Return home</a></div>
  <form class="search-box" role="search" onsubmit="return false">
    <label for="route-search">Search site routes</label>
    <input id="route-search" type="search" data-route-search placeholder="Try transparency, events or volunteer" autocomplete="off">
  </form>
  <ul class="route-list" data-route-list>{entries}</ul>
  <p data-route-empty hidden>No route matches that search. Try a shorter word.</p>
</section>"""


PAGES = [
    ("/", "Home", "Farzana Foundation — Dignity first. Proof always.",
     "Independent charity foundation in planning with separate accounts, safeguarding, published transparency and a 10 percent net profit pledge through Omor Consortium.",
     home_body),
    ("/about/", "About", "About — Farzana Foundation",
     "Independence, governance, safeguarding, money rules and the 10 percent pledge for the planned Farzana Foundation.",
     about_body),
    ("/programmes/", "Programmes", "Programmes — Farzana Foundation",
     "Planned relief, education, medical camps, clean water, food security and family support with published proof standards.",
     programmes_body),
    ("/events/", "Events", "Events — Farzana Foundation",
     "Planned charity events with published budget, receipts, delivery proof and remaining funds. No event is scheduled yet.",
     events_body),
    ("/donate/", "Donate", "Donate — Farzana Foundation",
     "Donation readiness gates for the planned Farzana Foundation. No donation route is open yet.",
     donate_body),
    ("/volunteer/", "Volunteer", "Volunteer — Farzana Foundation",
     "Planned volunteer roles with safeguarding, vetting, training and supervision before intake opens.",
     volunteer_body),
    ("/transparency/", "Transparency", "Transparency — Farzana Foundation",
     "Published transparency standard with separate accounts, audit, delivery proof and the 10 percent transfer record.",
     transparency_body),
    ("/contact/", "Contact", "Contact — Farzana Foundation",
     "Foundation contact channels publish after verification. Current values read Not stated.",
     contact_body),
]


def write_page(route: str, content: str) -> None:
    if route == "/":
        target = ROOT / "index.html"
    else:
        target = ROOT / route.strip("/") / "index.html"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(content, encoding="utf-8")


def make_og_image() -> None:
    """Create the social card image as SVG text. Abstract design only."""
    svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 630" role="img" aria-label="Farzana Foundation. Dignity first. Proof always.">
  <rect width="1200" height="630" fill="#073f31"/>
  <g fill="none" stroke="#c9a35c" stroke-width="2" opacity="0.8">
    <circle cx="1120" cy="40" r="470"/><circle cx="1120" cy="40" r="390"/>
    <circle cx="1120" cy="40" r="310"/><circle cx="1120" cy="40" r="230"/>
  </g>
  <rect x="48" y="48" width="1104" height="534" fill="none" stroke="#c9a35c" stroke-width="2"/>
  <text x="90" y="128" font-family="Helvetica, Arial, sans-serif" font-size="30" letter-spacing="8" fill="#d9b36c">FARZANA FOUNDATION</text>
  <text x="88" y="282" font-family="Georgia, serif" font-size="92" fill="#f6f0e2">Dignity first.</text>
  <text x="88" y="392" font-family="Georgia, serif" font-size="92" fill="#d9b36c">Proof always.</text>
  <line x1="90" y1="452" x2="560" y2="452" stroke="#c9a35c" stroke-width="2"/>
  <text x="90" y="514" font-family="Helvetica, Arial, sans-serif" font-size="32" fill="#d8cfb8">Independent charity foundation in planning</text>
</svg>
"""
    target = ROOT / "assets" / "og-image.svg"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(svg, encoding="utf-8")


def sitemap_xml() -> str:
    items = "\n".join(
        f"  <url><loc>{BASE_URL}{route}</loc></url>" for route, _label in ROUTES
    )
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        f"{items}\n</urlset>\n"
    )


def robots_txt() -> str:
    return "User-agent: *\nAllow: /\n" f"Sitemap: {BASE_URL}/sitemap.xml\n"


def main() -> None:
    for route, label, title, description, builder in PAGES:
        write_page(route, page(route, label, title, description, builder()))

    # GitHub Pages serves the custom not-found page from the root file.
    # The file name never appears in navigation, canonicals or sitemap.
    not_found = page(
        "/404/",
        "Page not found",
        "Page not found — Farzana Foundation",
        "Search Farzana Foundation site routes or return home.",
        not_found_body(),
    )
    (ROOT / "404.html").write_text(not_found, encoding="utf-8")

    (ROOT / "sitemap.xml").write_text(sitemap_xml(), encoding="utf-8")
    (ROOT / "robots.txt").write_text(robots_txt(), encoding="utf-8")
    (ROOT / ".nojekyll").write_text("", encoding="utf-8")
    make_og_image()
    print(f"Built {len(PAGES)} routes plus custom 404 in {ROOT}")


if __name__ == "__main__":
    main()
