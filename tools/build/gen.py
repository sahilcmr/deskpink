"""Generates the Desk Pink website pages (plain HTML) into /home/claude/deskpink-site.
Scratch tool only: the repo itself has no build step."""
import json, sys
import os, sys
HERE = os.path.dirname(os.path.realpath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.dirname(os.path.realpath(__file__)))
from icons import icon
from dots import ksa, logo_dots, PINK

OUT = ROOT
GR = "#38363D"
SITE = "https://www.deskpink.com/"
WA = "966556151249"
PHONE = "+966 55 615 1249"
EMAIL = "sales@deskpink.com"
NAME = "Anastasia Minakova"

def ic(n, s=22, c=GR, accent=PINK): return icon(n, s, c, 1.4, accent=accent)
ARROW = icon("arrow", 18, "currentColor", 1.6, cls="arr")
CHAT = icon("chat", 18, "currentColor", 1.5)
TICK = '<svg class="tick" viewBox="0 0 64 64"><circle cx="32" cy="32" r="30"/><path d="M20 33l8 8 16-17"/></svg>'
CHECK = '<svg width="14" height="14" viewBox="0 0 14 14" fill="none" stroke="#fff" stroke-width="2"><path d="M2.5 7.5l3 3 6-7"/></svg>'
MENU = '<svg width="20" height="20" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M3 6h14M3 14h14"/></svg>'

REG = {"sa": ("Saudi Arabia", ""), "uae": ("UAE", "uae/"), "global": ("Global", "global/")}

GOOGLE_VERIFY = "z7qiL0P7BH8MsWRKwTYWcCtQg2Z6_srW4k8jAXAoiDw"   # paste the Search Console HTML-tag code here
BING_VERIFY = "D6A958EB53F0B1054D33C30C3AB48A54"     # paste the Bing Webmaster Tools msvalidate.01 code here

def head(region, base, title, desc, path, extra_ld=None, pairs=None, og="assets/img/og-deskpink.jpg", ogtype="website", extra_meta="", robots="index,follow,max-image-preview:large,max-snippet:-1,max-video-preview:-1"):
    url = SITE + path
    if pairs is not None:
        pass
    elif path == "solutions/":
        pairs = [("en", "solutions/"), ("ar", "ar/solutions/"), ("x-default", "solutions/")]
    else:
        pairs = [("en-SA", ""), ("ar-SA", "ar/"), ("en-AE", "uae/"), ("ar-AE", "ar/uae/"), ("en", "global/"), ("ar", "ar/global/"), ("x-default", "")]
    alt = "".join(f'<link rel="alternate" hreflang="{h}" href="{SITE}{p}">' for h, p in pairs)
    ld = f'<script type="application/ld+json">{json.dumps(extra_ld, ensure_ascii=False)}</script>' if extra_ld else ""
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{url}">
{alt}
<meta name="theme-color" content="#F6F2EC">
<meta property="og:type" content="{ogtype}">
<meta property="og:site_name" content="Desk Pink">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}{og}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="en_SA">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{SITE}{og}">
{('<meta name="google-site-verification" content="' + GOOGLE_VERIFY + '">') if GOOGLE_VERIFY else ""}
{('<meta name="msvalidate.01" content="' + BING_VERIFY + '">') if BING_VERIFY else ""}
<link rel="alternate" type="text/plain" title="LLM summary" href="{SITE}llms.txt">{extra_meta}
<link rel="icon" href="{base}favicon.svg" type="image/svg+xml">
<link rel="preload" href="{base}assets/fonts/funnel-display-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{base}assets/fonts/funnel-sans-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{base}assets/css/site.css">
{ld}
</head>
<body data-region="{region}">
<div class="progress" aria-hidden="true"></div>'''

CHEV = '<svg class="chev" width="12" height="12" viewBox="0 0 12 12" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M2.5 4.5L6 8l3.5-3.5"/></svg>'
CHECKMARK = '<svg class="ok" width="16" height="16" viewBox="0 0 16 16" fill="none" stroke="#E8236F" stroke-width="2"><path d="M3 8.5l3 3 7-7"/></svg>'
REGION_INFO = {"sa": ("Saudi Arabia", "Balady-ready office in Riyadh", "flag-sa.svg"),
               "uae": ("United Arab Emirates", "Enquiries open", "flag-ae.svg"),
               "global": ("Global", "All regions", None)}

def H(base, path=""):
    """Clean link: no index.html in addresses."""
    return (base + path) or "./"

def flag(base, k, cls="flag"):
    f = REGION_INFO[k][2]
    if f: return f'<img class="{cls}" src="{base}assets/img/{f}" alt="" width="24" height="24">'
    return f'<span class="{cls} globe">{icon("globe", 15, GR, 1.4)}</span>'

def header(region, base, links, page=""):
    items = "".join(
        f'<a role="menuitem" href="{H(base, REG[k][1])}" class="{"on" if k == region else ""}"{" aria-current=page" if k == region else ""}>'
        f'{flag(base, k)}<span><b>{REGION_INFO[k][0]}</b><small>{REGION_INFO[k][1]}</small></span>{CHECKMARK if k == region else ""}</a>'
        for k in ("sa", "uae", "global"))
    nav = "".join(f'<li><a href="{h}">{t}</a></li>' for t, h in links)
    return f'''
<header class="site-head">
  <div class="nav">
    <div class="wrap">
      <div class="brand">
        <a class="logo" href="{H(base)}" aria-label="Desk Pink home"><img src="{base}assets/img/dp-line-ink.svg" alt="Desk Pink" width="120" height="25"></a>
        <div class="region" data-region>
          <button class="region-btn" type="button" aria-haspopup="true" aria-expanded="false" aria-label="Region: {REGION_INFO[region][0]}. Change region">{flag(base, region)}<span class="rname">{REG[region][0]}</span>{CHEV}</button>
          <div class="region-menu" role="menu"><p class="rm-h">Choose your region</p>{items}</div>
        </div>
      </div>
      <ul>{nav}</ul>
      <div class="nav-cta">
        <a class="lang-btn" href="{H(base, "ar/" + page)}" hreflang="ar" lang="ar" data-lang-toggle>العربية</a>
        <a class="btn sm" href="#start" data-go="#start">Start now {ARROW}</a>
        <button class="icon-btn menu-btn" aria-label="Menu" aria-expanded="false">{MENU}</button>
      </div>
    </div>
  </div>
</header>
<main>'''

CC = [("+966", "Saudi Arabia"), ("+971", "UAE"), ("+973", "Bahrain"), ("+965", "Kuwait"), ("+968", "Oman"), ("+974", "Qatar"), ("+962", "Jordan"), ("+20", "Egypt"),
      ("+44", "UK"), ("+1", "US and Canada"), ("+91", "India"), ("+92", "Pakistan"), ("+", "Other")]

def cc_options(cc="+966"):
    return "".join(f'<option value="{c}"{" selected" if c == cc else ""}>{c} {n}</option>' for c, n in CC)

def phone_field(fid, cc="+966", label="Mobile number (WhatsApp)"):
    """Required number with its country code. site.js checks it and adds it to every enquiry."""
    return (f'<div class="field" data-phone-field><label for="{fid}-phone">{label}</label>'
            f'<div class="phone"><select data-cc aria-label="Country code" autocomplete="tel-country-code">{cc_options(cc)}</select>'
            f'<input id="{fid}-phone" type="tel" data-phone autocomplete="tel-national" inputmode="tel" placeholder="5X XXX XXXX" required></div>'
            f'<div class="err">Add your mobile number with the country code.</div></div>')

def lead_form(fid, layout, id_label, id_ph, chips=None, title="Share your company details.", sub="We’ll respond within 24 hours.", cc="+966"):
    return f'''
<form class="lead-form {layout}" id="{fid}" data-form novalidate>
  <div class="fh"><div><h3>{title}</h3><p>{sub}</p></div><div class="badge24" aria-hidden="true"><b>24h</b><span>reply</span></div></div>
  <div class="field"><label for="{fid}-cr">{id_label}</label><input id="{fid}-cr" name="cr" autocomplete="off" placeholder="{id_ph}" required><div class="err">Add your {id_label if id_label[1:2].isupper() else id_label[0].lower() + id_label[1:]}.</div></div>
  <div class="field combo" data-combo>
    <label for="{fid}-act">Your activity</label>
    <div class="combo-box"><input id="{fid}-act" name="activity" role="combobox" aria-expanded="false" aria-controls="{fid}-list" aria-autocomplete="list" autocomplete="off" placeholder="Search or choose an activity" required>{CHEV}</div>
    <div class="combo-list" id="{fid}-list" role="listbox" aria-label="Business activities"></div>
    <div class="err">Choose or type your company’s activity.</div>
  </div>
  {phone_field(fid, cc)}
  <div class="picked" aria-live="polite"><span data-picked></span><button type="button" data-unpick aria-label="Remove">&times;</button></div>
  <button class="btn pink submit" type="submit">Start now {ARROW}</button>
  <p class="fine">{CHAT}<span>Opens WhatsApp with your details ready. Nothing to pay yet.</span></p>
  <div class="mail-opt">
    <button type="button" class="link-btn" data-mail-toggle>Prefer email? Get the details by email</button>
    <div class="mail-row" hidden>
      <div class="field"><label for="{fid}-email">Work email</label><input id="{fid}-email" type="email" data-email autocomplete="email" placeholder="you@company.com"><div class="err">Add a valid email.</div></div>
      <button type="button" class="btn ghost sm" data-mail-send>Email me the details</button>
      <p class="mail-msg" aria-live="polite"></p>
    </div>
  </div>
  <div class="done" aria-live="polite">
    {TICK}
    <div class="dtext"><h3>Your details are ready on WhatsApp.</h3>
    <p>Press send there. We’ll respond within 24 hours.</p></div>
    <div class="row"><a class="btn ghost sm" data-wa target="_blank" rel="noopener">Open WhatsApp again</a><a class="btn ghost sm" data-mail>Email instead</a></div>
    <button type="button" class="edit">Edit details</button>
  </div>
</form>'''

def contacts(region):
    return f'''<div class="contacts">
  <a href="#" data-wa-direct target="_blank" rel="noopener">{ic("chat", 20, "#fff")}<span>WhatsApp</span><b>{PHONE}</b></a>
  <a href="mailto:{EMAIL}">{ic("mail", 20, "#fff")}<span>Email</span><b>{EMAIL}</b></a>
  <div>{ic("pin", 20, "#fff")}<span>Office</span><b>Riyadh, Saudi Arabia</b></div>
</div>'''

WA_FLOAT = '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="1.7"><path d="M12 3.5a8.5 8.5 0 0 0-7.3 12.8L3.5 20.5l4.3-1.1A8.5 8.5 0 1 0 12 3.5z"/><path d="M9 9.2c.3 2.6 2.2 4.8 5 5.6"/></svg>'

FOOT_GUIDES = [("Ejar requirement", "ejar-requirement/"), ("The 90-day rule", "guides/90-day-activity-licence-rule/"), ("National address", "guides/national-address/"), ("CR annual confirmation", "guides/cr-annual-confirmation/"),
               ("Balady licence", "guides/balady-licence/"), ("Ready office vs lease", "guides/virtual-office-vs-office-lease/"), ("From abroad", "abroad/"), ("Glossary", "glossary/"), ("Answers", "answers/")]

MBAR_EMAIL = f'<div class="mbar"><a class="btn pink" href="#start" data-go="#start">Email me my dates {ARROW}</a></div>'
MBAR_BOTH = f'<div class="mbar both"><a class="btn pink" href="#start" data-open-mail>Email us</a><a class="btn wa" href="#" data-wa-direct target="_blank" rel="noopener">{WA_FLOAT}WhatsApp</a></div>'
MBAR_WA = f'<div class="mbar wa-first"><a class="btn wa" href="#" data-wa-direct target="_blank" rel="noopener">{WA_FLOAT}WhatsApp us</a><a class="btn ghost" href="#start" data-go="#start">Start now</a></div>'

LEGAL_NAME, CR_NO = "Unwan Corp Company", "7055719954"
STREET, POSTCODE = "DotGo Space, near Kingdom Tower, Olaya Street", "12214"
LEGAL_LINE = f"Desk Pink is operated by {LEGAL_NAME} · Saudi CR {CR_NO} · {STREET}, Riyadh {POSTCODE}, Saudi Arabia"
WA_FLOAT_LINK = f'<a class="wa-float" href="#" data-wa-direct target="_blank" rel="noopener" aria-label="Chat with Desk Pink on WhatsApp"><span class="wa-ic">{WA_FLOAT}</span><span class="wa-t">WhatsApp us</span></a>'

def footer(region, base, wa_first=False, email_first=False, both=False):
    mbar = MBAR_BOTH if both else MBAR_EMAIL if email_first else MBAR_WA if wa_first else f'<div class="mbar"><a class="btn pink" href="#start" data-go="#start">Start now {ARROW}</a><a class="wa-mini" href="#" data-wa-direct target="_blank" rel="noopener" aria-label="WhatsApp">{WA_FLOAT}</a></div>'
    def reg_li(k):
        n, p = REG[k]
        soon = "" if k == "sa" else '<span class="soon">enquiries</span>'
        return f'<li><a href="{H(base, p)}" class="{"on" if k == region else ""}">{REGION_INFO[k][0] if k != "uae" else "UAE"}</a>{soon}</li>'
    sa_links = "".join(f'<li><a href="{(base or "") + h if h.startswith("solutions") else H(base) + h if base else h}">{t}</a></li>' for t, h in [("Balady-ready office", "#virtual-office"), ("Commercial Register Law", "#cr-law"), ("Prices", "#prices"), ("Setup process", "#setup"), ("Business solutions", "solutions/"), ("Questions", "#faq")])
    guide_links = "".join(f'<li><a href="{H(base, h)}">{t}</a></li>' for t, h in FOOT_GUIDES)
    return f'''
</main>
<footer class="site-foot">
  <div class="wrap">
    <div class="foot-grid">
      <div class="foot-brand">
        <img src="{base}assets/img/dp-line-ink.svg" alt="Desk Pink" width="115" height="24">
        <img class="ar" src="{base}assets/img/dp-arabic-ink.svg" alt="ديسك‌بينك">
        <p>Balady-ready offices with Ejar contracts, starting in Riyadh.</p>
      </div>
      <div><h4>Desk Pink Saudi Arabia</h4><ul>{sa_links}</ul></div>
      <div><h4>Guides</h4><ul>{guide_links}</ul></div>
      <div><h4>Regions</h4><ul>{reg_li("sa")}{reg_li("uae")}{reg_li("global")}</ul></div>
      <div><h4>Contact</h4><ul><li><a href="#" data-wa-direct target="_blank" rel="noopener">WhatsApp {PHONE}</a></li><li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li>Riyadh, Saudi Arabia</li><li><a href="{H(base, "about/")}">About Desk Pink</a></li></ul></div>
    </div>
    <div class="foot-bottom"><span>© 2026 Desk Pink · deskpink.com</span><span>Balady-ready office Riyadh · Ejar-registered office · CR business address</span></div>
    <p class="foot-legal">{LEGAL_LINE}</p>
  </div>
</footer>
{"" if email_first else WA_FLOAT_LINK}
{mbar}
<script src="{base}assets/js/config.js"></script>
<script src="{base}assets/js/activities.js"></script>
<script src="{base}assets/js/site.js" defer></script>
</body>
</html>'''

def live_card(id_lab="Tenant CR", prem="Office, Riyadh", id_empty="Your CR number"):
    return f'''<div class="live-card" data-depth="-14">
  <div class="top"><span class="lab">Ejar contract</span><span class="tag" data-live="status">Draft</span></div>
  <div class="kv"><span>{id_lab}</span><b data-live="cr" class="empty" data-empty="{id_empty}">{id_empty}</b></div>
  <div class="kv"><span>Activity</span><b data-live="activity" class="empty">Your activity</b></div>
  <div class="kv"><span>Premises</span><b data-live="pkg" class="empty" data-empty="{prem}">{prem}</b></div>
  <div class="kv"><span>Term</span><b>12 months</b></div>
  <div class="foot"><img src="assets/img/dp-mark-ink.svg" alt="">Fills in as you type</div>
</div>'''


def hero(eyebrow, h1a, h1b, lead, extra, form, img, alt, pos, chip, proof="", sub="", top=""):
    return f'''<section class="hero">
  <div class="wrap hero-top">
    <div class="hero-text rv">
      {top}<span class="eyebrow">{eyebrow}</span>
      <h1>{h1a}<br><span class="soft">{h1b}</span></h1>
      {('<p class="subt">' + sub + '</p>') if sub else ''}
      <p class="lead">{lead}</p>
      {extra}
    </div>
    {form}
  </div>
  <div class="hero-band rv">
    <img src="{img}" alt="{alt}" width="1600" height="900" fetchpriority="high" style="object-position:{pos}">
    <span class="media-chip"><i class="pulse"></i>{chip}</span>
  </div>
  {proof}
</section>'''

def proof(items):
    return '<div class="wrap"><div class="proof rv">' + "".join(f'<div>{ic(i, 24)}<span>{t}</span></div>' for i, t in items) + '</div></div>'

CHIPS = ["Consulting", "IT and software", "Marketing", "Trading", "E-commerce", "Other"]

# ======================================================================================
# Saudi Arabia
# ======================================================================================
FAQ = [
    ("What is a Balady-ready office?", "A real office in Riyadh that meets Balady’s minimum office requirements, with an Ejar lease contract in your company’s name."),
    ("Is it a virtual office?", "No. It is a real office that meets Balady’s minimum office requirements, not just an address on paper. That is what the Balady licence checks."),
    ("Can I use it for my CR and national address?", "Yes. We provide the premises documents your licensing provider uses for Balady and your national address."),
    ("What changed with the 2025 Commercial Register Law?", "One national CR, no expiry date, and CR data confirmed every 12 months. Late confirmation beyond 90 days suspends the CR."),
    ("What is not included?", "Government fees, Balady filing, accounting and GRO work are arranged separately."),
    ("What do you need from me?", "Your CR or MISA certificate, articles of association, IDs, an authorisation letter and a short activity description."),
    ("Can I cancel?", "Any time, in writing. You pay the fee to date plus a fixed cancellation fee."),
    ("Is Ejar the same as Ejari?", "No. Ejar is Saudi Arabia's rental contracts platform. Ejari is the separate tenancy registration system in Dubai. A Dubai Ejari certificate does not count in Saudi Arabia."),
    ("Do I need to be in Saudi Arabia to get it done?", "No. Documents travel by WhatsApp or email, the agreement is signed and paid online, and the Ejar contract is approved online. We confirm who approves it for your company before you pay."),
]
ABROAD_LIST = [("uk", "gb", "United Kingdom"), ("uae", "ae", "UAE"), ("usa", "us", "United States"), ("india", "in", "India"), ("pakistan", "pk", "Pakistan"), ("egypt", "eg", "Egypt")]
ABROAD_LINKS = "".join(f'<a href="abroad/{c}/"><img src="assets/img/flag-{f}.svg" alt="" width="28" height="28"><span>{n}</span>{ARROW}</a>' for c, f, n in ABROAD_LIST) + f'<a href="abroad/" class="all"><span>All countries</span>{ARROW}</a>'
ORG = {"@type": "ProfessionalService", "@id": SITE + "#org", "name": "Desk Pink", "alternateName": ["Desk Pink Saudi Arabia", "DeskPink", "ديسك بينك"], "url": SITE,
       "email": EMAIL, "telephone": "+" + WA, "image": SITE + "assets/img/og-deskpink.jpg", "logo": SITE + "assets/img/dp-mark-ink.svg",
       "priceRange": "SAR 40,500 to SAR 72,900 a year",
       "legalName": "Unwan Corp Company", "identifier": {"@type": "PropertyValue", "propertyID": "Saudi Commercial Registration (Unified National Number)", "value": "7055719954"},
       "address": {"@type": "PostalAddress", "streetAddress": "DotGo Space, near Kingdom Tower, Olaya Street", "postalCode": "12214", "addressLocality": "Riyadh", "addressRegion": "Riyadh Province", "addressCountry": "SA"},
       "areaServed": [{"@type": "Country", "name": "Saudi Arabia"}, {"@type": "Place", "name": "Worldwide"}],
       "knowsAbout": ["Ejar commercial lease registration", "Balady-ready office", "Balady office requirements", "Commercial Registration (CR) in Saudi Arabia", "CR annual confirmation",
                      "Saudi national address for companies", "Balady municipal licence", "MISA investment licence", "Registered business address in Riyadh"],
       "contactPoint": [{"@type": "ContactPoint", "contactType": "sales", "telephone": "+" + WA, "email": EMAIL, "availableLanguage": ["English", "Arabic"],
                         "areaServed": "Worldwide", "contactOption": "WhatsApp"}],
       "description": "Balady-ready office in Riyadh: a real office that meets Balady’s minimum requirements, with an Ejar contract in your company’s name."}
SERVICE = {"@type": "Service", "@id": SITE + "#balady-ready-office", "name": "Balady-Ready Office in Riyadh", "serviceType": "Office with an Ejar commercial lease that meets Balady’s minimum office requirements",
           "provider": {"@id": SITE + "#org"}, "areaServed": {"@type": "Country", "name": "Saudi Arabia"},
           "offers": [
               {"@type": "Offer", "name": "Balady-Ready Office", "price": "40500", "priceCurrency": "SAR", "description": "Office in Riyadh that meets Balady’s minimum requirements, with an Ejar contract, per year, excluding VAT.",
                "priceSpecification": {"@type": "UnitPriceSpecification", "price": "40500", "priceCurrency": "SAR", "unitText": "year", "valueAddedTaxIncluded": False}},
               {"@type": "Offer", "name": "Dedicated Office", "price": "72900", "priceCurrency": "SAR", "description": "Dedicated office for daily use plus everything in the Balady-Ready Office, per year, excluding VAT.",
                "priceSpecification": {"@type": "UnitPriceSpecification", "price": "72900", "priceCurrency": "SAR", "unitText": "year", "valueAddedTaxIncluded": False}}]}
WEBSITE = {"@type": "WebSite", "@id": SITE + "#website", "url": SITE, "name": "Desk Pink", "inLanguage": ["en", "ar"], "publisher": {"@id": SITE + "#org"}}
ld_sa = {"@context": "https://schema.org", "@graph": [ORG, WEBSITE, SERVICE,
    {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}]}

ksa_ic, _ = ksa(46, pitch=3.6, r=1.15, color=GR, op=.75, hcolor=PINK, halo=False)
facts = [(ksa_ic, 1, "CR", "One national registration now covers every region."),
         (ic("calendar", 28), 12, "months", "CR data is confirmed every year. It no longer expires."),
         (ic("clock", 28), 90, "days", "Late confirmation beyond 90 days suspends the CR."),
         (ic("stamp", 28), 90, "days", "To license the activities on a new CR.")]
facts_html = "".join(f'<div class="fact rv" style="--d:{i * .08}s"><div class="icirc">{v}</div><div class="num"><span class="big" data-count="{n}">0</span><span>{u}</span></div><p>{t}</p></div>' for i, (v, n, u, t) in enumerate(facts))

inc = [("pin", "An office in Riyadh that meets Balady’s minimum requirements"), ("contract", "Ejar contract in your company’s name"),
       ("document", "Documents for your Balady licence and national address"), ("renew", "Renewal tracked every year")]
rows = "".join(f'<div>{ic(i, 24)}<span>{t}</span></div>' for i, t in inc)
sep = "".join(f'<span class="tag white">{t}</span>' for t in ["Government fees", "Balady filing", "Accounting", "GRO work"])

def plan(name, desc, y, q, ym, qm, dark):
    return f'''<article class="plan{" dark" if dark else ""} rv" style="--d:{.1 if dark else 0}s" data-name="{name}" data-yearly="{y}" data-quarterly="{q}" data-ym="{ym}" data-qm="{qm}">
  <h3>{name}</h3><p class="desc">{desc}</p>
  <div class="amt"><div class="cur">SAR</div><div class="big" data-amt data-v="{y}">{y:,}</div><div class="per" data-per>a year, paid on signing</div><div class="per2" data-per2>SAR {ym:,} a month</div></div>
  <button class="btn {"light" if dark else ""}{"" if dark else "ghost"}" data-pick>Choose this plan {ARROW}</button>
</article>'''
notes = [("calendar", "Pay yearly or quarterly. The first payment is due on signing."), ("shield", "Later quarters are secured by Nafith e-promissory notes."),
         ("receipt", "Prices exclude 15% VAT. Government fees are separate."), ("exit", "Early exit: fee to date plus SAR 7,500 or SAR 13,500, plus VAT."),
         ("chat", "Flexible payment plans on request.")]
notes_html = "".join(f'<div>{ic(i, 22)}<span>{t}</span></div>' for i, t in notes)

steps = [("Choose", "Pick a package and a payment plan.", "Client", ""), ("Send documents", "The five documents listed below.", "Client", ""),
         ("Sign and pay", "Sign the agreement and pay the first instalment.", "Client", ""), ("Ejar contract", "We submit it, you approve it, it’s registered.", "Desk Pink", "dp"),
         ("Licence", "Your licensing provider files Balady and the national address.", "Licensing provider", "")]
steps_html = "".join(f'<div class="step {c} rv" style="--d:{i * .07}s"><div class="n">0{i + 1}</div><h3>{t}</h3><p>{d}</p><span class="tag {"pink" if c else "white"}">{o}</span></div>' for i, (t, d, o, c) in enumerate(steps))
docs = ["CR or MISA registration certificate", "Articles or Memorandum of Association", "IDs of the signatory and of shareholders owning 25% or more",
        "Authorisation letter or power of attorney", "A short description of your company’s activity"]
checks = "".join(f'<label class="check"><input type="checkbox" value="{d}"><span class="bx">{CHECK}</span><span>{d}</span></label>' for d in docs)

terms = [("Term", "Twelve months from the day your Ejar contract is registered."), ("Renewal", "Renews each year. Either side can opt out with 60 days’ written notice."),
         ("Fee changes", "Any change is confirmed at least 90 days before renewal."), ("Cancelling", "Any time, in writing. Fee to date plus the fixed cancellation fee."),
         ("Late payment", "Reminder at 7 days. Support may pause at 14 and the agreement may end at 30."), ("Using the office", "Your registered activity only. No deliveries, signage or other companies.")]
terms_html = "".join(f'<div class="rv" style="--d:{(i % 3) * .06}s"><h3>{k}</h3><p>{v}</p></div>' for i, (k, v) in enumerate(terms))
faq_html = "".join(f'<details{" open" if i == 0 else ""}><summary>{q}<i class="pm" aria-hidden="true"></i></summary><div class="ans"><p>{a}</p></div></details>' for i, (q, a) in enumerate(FAQ))
dots_bg = logo_dots(360, 360, size=300, pitch=12, r=2.0, color="#5A5761", faint="#5A5761", faint_op=.0, faint_on=False)

sa = head("sa", "", "Balady-Ready Office in Riyadh with Ejar Contract | Desk Pink",
          "A real office in Riyadh that meets Balady’s minimum requirements, with an Ejar contract in your company’s name. From SAR 3,375 a month. We respond within 24 hours.",
          "", ld_sa)
sa += header("sa", "", [("Office", "#virtual-office"), ("Ejar guide", "ejar-requirement/"), ("Prices", "#prices"), ("Business solutions", "solutions/"), ("Questions", "#faq")], "")
QIWA_STRIP = f'<a class="notice-strip" href="guides/qiwa-economic-activity-license/"><span class="ns-tag">Qiwa</span><span>Got the “Economic Activity License” notice? See what to do</span>{ARROW}</a>'
sa_hero = hero("Ejar-compliant · Balady-compliant", "Balady-ready office", "in Riyadh.",
    "A real office that meets Balady’s minimum requirements, with an Ejar contract in your company’s name.",
    '<p class="price-line">From <b>SAR 3,375</b> a month, paid yearly</p>',
    lead_form("start", "stack hero-form", "CR or MISA number", "e.g. 7012345678"),
    "assets/img/meeting-riyadh-wide.webp", "Two colleagues meeting in a Desk Pink lounge in Riyadh", "50% 32%", "Riyadh, Saudi Arabia",
    proof([("contract", "Ejar contract in your company’s name"), ("pin", "Meets Balady’s minimum office requirements"), ("clock", "We respond within 24 hours"), ("shield", "Saudi-registered company · CR 7055719954")]), top=QIWA_STRIP)
sa += f'''
{sa_hero}

<section class="section" id="cr-law">
  <div class="wrap">
    <div class="sec-head rv"><div><div class="kicker"><b>01</b>New Commercial Register Law</div><h2>One CR.<br><span class="soft">Confirmed every year.</span></h2></div>
      <p>The law took effect on 3 April 2025. It changes how companies keep a CR active.</p></div>
    <div class="facts">{facts_html}</div>
    <div class="calc rv">
      <div>
        <h3>When is your CR confirmation due?</h3>
        <p class="sub">Add your CR registration date to see your dates.</p>
        <div class="calc-in"><div class="field"><label for="cr-date">CR registration date</label><input type="date" id="cr-date"></div></div>
        <div class="res">
          <div><span>Next confirmation due</span><b data-r="next">Add a date</b></div>
          <div><span>Suspension risk after</span><b data-r="suspend">Add a date</b></div>
          <div><span>Time left</span><b data-r="left">Add a date</b></div>
          <div><span>Registered on</span><b data-r="reg">Add a date</b></div>
        </div>
        <p class="warn" id="cr-warn" role="status"></p>
        <p class="src">An estimate based on Articles 11 and 15 of the Commercial Register Law. Check your exact date with the Ministry of Commerce.</p>
        <div class="remind" data-remind hidden>
          <p>Email me a reminder 30 days before my confirmation is due.</p>
          {phone_field("remind")}
          <div class="remind-row"><input type="email" data-remind-email autocomplete="email" placeholder="you@company.com" aria-label="Your email"><button type="button" class="btn ghost sm" data-remind-send>Remind me</button></div>
          <p class="remind-msg" aria-live="polite"></p>
        </div>
      </div>
      <div class="dial" id="cr-dial"><svg viewBox="0 0 340 340" aria-hidden="true"></svg><div class="mid"><span class="big" id="cr-days">12</span><span id="cr-cap">months between confirmations</span></div></div>
    </div>
  </div>
</section>

<section class="section ejar-strip-sec" style="padding-top:0;padding-bottom:clamp(50px,6vw,90px)">
  <div class="wrap">
    <a class="ejar-strip rv" href="guides/90-day-activity-licence-rule/">
      <div><span class="eyebrow">Ministry of Commerce, 2 November 2026</span>
        <h3>License every CR activity within 90 days, or it is removed. Balady needs an Ejar contract.</h3>
        <p>What the 90-day rule means and the fastest way to meet it.</p></div>
      <span class="btn pink">Read the 90-day rule {ARROW}</span>
    </a>
    <nav class="guide-chips rv" aria-label="Guides">{"".join(f'<a href="{h}">{t}</a>' for t, h in [FOOT_GUIDES[0]] + FOOT_GUIDES[2:6] + [FOOT_GUIDES[7], FOOT_GUIDES[8]])}</nav>
  </div>
</section>

<section class="section white-bg" id="virtual-office">
  <div class="wrap vo">
    <div class="rv">
      <div class="kicker"><b>02</b>Balady-ready office</div>
      <h2>A real office,<br><span class="soft">not a virtual one.</span></h2>
      <p class="lead" style="margin-top:18px">We reserve the office, register the Ejar contract and pay the rent.</p>
      <div class="rows">{rows}</div>
      <div class="sep"><div class="t"><b>Arranged separately</b><span>Outside the Desk Pink fee</span></div><div class="g">{sep}</div></div>
    </div>
    <div class="illus rv" aria-hidden="true">
      <div class="card" data-depth="10" style="right:6%;top:6%;width:220px;text-align:center"><div class="lab" style="text-align:left">Renewal</div><div class="big" style="font-size:64px;margin-top:22px">12</div><div class="lab" style="margin-top:6px">months, then renewed</div><p style="font-size:15px;color:var(--graphite);margin-top:14px">We track the date for you.</p></div>
      <div class="card" data-depth="18" style="left:6%;top:21%;width:270px"><div class="icirc" style="width:48px;height:48px">{ic("document", 22)}</div><h4 style="margin-top:16px">Premises documents</h4><div class="lab" style="margin-top:4px">For Balady and your national address</div><div class="bars" style="margin-top:14px"><i style="width:90%"></i><i style="width:72%"></i><i style="width:84%"></i><i style="width:60%"></i></div></div>
      <div class="card" data-depth="28" style="left:20%;top:52%;width:360px"><div style="display:flex;justify-content:space-between;align-items:center"><span class="lab">Lease contract</span><span class="tag pink">Registered</span></div><h4 style="margin:10px 0 6px;font-size:24px">Ejar contract</h4><div class="kv"><span>Tenant</span><b>Your company</b></div><div class="kv"><span>Premises</span><b>Office, Riyadh</b></div><div class="kv"><span>Term</span><b>12 months</b></div><div class="kv"><span>Contract no.</span><b>••• ••• •••</b></div></div>
    </div>
  </div>
</section>

<section class="section" id="prices">
  <div class="wrap">
    <div class="sec-head rv"><div><div class="kicker"><b>03</b>Prices</div><h2>Office prices,<br><span class="soft">by the year.</span></h2></div>
      <div class="toggle" aria-label="Payment plan"><span class="pill" aria-hidden="true"></span><button class="on" data-plan="yearly" aria-pressed="true">Pay yearly</button><button data-plan="quarterly" aria-pressed="false">Pay quarterly</button></div></div>
    <div class="plans">
      {plan("Balady-Ready Office", "An office in Riyadh that meets Balady’s minimum requirements, with an Ejar contract in your company’s name.", 40500, 10650, 3375, 3550, False)}
      {plan("Dedicated Office", "A dedicated office for daily use, plus everything in the Balady-Ready Office.", 72900, 19200, 6075, 6400, True)}
      <div class="notes rv" style="--d:.2s">{notes_html}</div>
    </div>
  </div>
</section>

<section class="section tinted" id="setup">
  <div class="wrap">
    <div class="sec-head rv"><div><div class="kicker"><b>04</b>Setup process</div><h2>From enquiry to Ejar,<br><span class="soft">in five steps.</span></h2></div>
      <p>You do three steps. We register the Ejar contract. Your provider files the licence.</p></div>
    <div class="steps"><div class="rail" aria-hidden="true"><i></i></div>{steps_html}</div>
    <div class="docs-card rv">
      <div>
        <div class="icirc" style="background:var(--sky);box-shadow:none">{ic("send", 24)}</div>
        <h3 style="margin-top:18px;font-size:clamp(26px,2.4vw,32px)">Five documents</h3>
        <p class="sub">Send them with your package choice. Tick what you have ready.</p>
        <div class="meter"><div class="bar"><i></i></div><div class="cap"><span>Ready</span><b data-ready>0 of 5</b></div></div>
        <a class="btn sm" href="#start" data-go="#start" style="margin-top:24px">Start with what I have {ARROW}</a>
      </div>
      <div class="checks">{checks}</div>
    </div>
  </div>
</section>

<section class="section white-bg" id="terms">
  <div class="wrap">
    <div class="sec-head rv"><div><div class="kicker"><b>05</b>Contract terms</div><h2>Contract terms,<br><span class="soft">in short.</span></h2></div>
      <p>Twelve months at a time, with clear notice periods.</p></div>
    <div class="terms">{terms_html}</div>
    <div class="sixty rv"><span style="display:flex;align-items:baseline;flex:none"><span class="big" data-count="60">0</span><span class="u">days</span></span><p>before your year ends is the last day to tell us in writing that you’re not renewing.</p></div>
  </div>
</section>

<section class="section" style="padding-bottom:0">
  <div class="wrap">
    <div class="band rv">
      <img src="assets/img/office-lounge-riyadh.webp" alt="Office lounge in Riyadh with a view of the Kingdom Centre" loading="lazy" width="1600" height="900">
      <div class="over"><span class="tag">Dedicated Office</span><h3>Need a desk too?</h3><p>A dedicated office for daily use, plus everything in the Balady-Ready Office.</p><a class="btn sm" href="#prices" data-go="#prices">See prices {ARROW}</a></div>
    </div>
  </div>
</section>

<section class="section" id="solutions-teaser" style="padding-bottom:0">
  <div class="wrap">
    <div class="biz rv">
      <div>
        <div class="kicker"><b>06</b>Business solutions</div>
        <h2>Branding, SEO and marketing,<br><span class="soft">from the same team.</span></h2>
        <p class="lead" style="margin-top:16px">Brand, Arabic and English SEO, digital marketing, brand video and CRM software for your Saudi company, through one contact.</p>
        <a class="btn" href="solutions/" style="margin-top:26px">See branding, SEO and marketing {ARROW}</a>
      </div>
      <div class="biz-tiles">
        <div>{ic("pen", 24)}<b>Brand</b><span>Identity, guidelines, profiles and print</span></div>
        <div>{ic("plan", 24)}<b>SEO and digital marketing</b><span>Arabic and English search, ads and social media</span></div>
        <div>{ic("layers", 24)}<b>Software and automation</b><span>CRM, WhatsApp and sales automation</span></div>
        <div>{ic("building", 24)}<b>Brand video and launches</b><span>Brand films, events and branded spaces</span></div>
      </div>
    </div>
  </div>
</section>

<section class="section" id="abroad" style="padding-bottom:0">
  <div class="wrap">
    <div class="abroad-band rv">
      <div><span class="eyebrow">For founders abroad</span>
        <h2 style="margin-top:18px">Running your Saudi company<br><span class="soft">from abroad?</span></h2>
        <p class="lead" style="margin-top:16px">Get your Balady-ready office without flying in. Guides for founders in:</p></div>
      <div class="flag-links">{ABROAD_LINKS}</div>
    </div>
  </div>
</section>

<section class="section" id="faq">
  <div class="wrap faq">
    <div class="rv"><div class="kicker"><b>07</b>Questions</div><h2>Questions,<br><span class="soft">answered.</span></h2>
      <p class="lead" style="margin-top:18px">Still unsure? Message us on WhatsApp.</p>
      <a class="link" href="#" data-wa-direct target="_blank" rel="noopener" style="margin-top:20px">{CHAT} Ask a question</a></div>
    <div class="qa rv" style="--d:.08s">{faq_html}</div>
  </div>
</section>

<section class="section" id="contact" style="padding-top:0">
  <div class="wrap">
    <div class="final rv">
      <div class="dots-bg" aria-hidden="true">{dots_bg}</div>
      <div style="position:relative">
        <div class="kicker"><b>08</b>Get started</div>
        <h2>Get your Balady-ready<br><span class="soft">office in Riyadh.</span></h2>
        <p class="lead">Send your details now. We’ll respond within 24 hours.</p>
        {contacts("sa")}
      </div>
      {lead_form("start-2", "stack", "CR or MISA number", "e.g. 7012345678")}
    </div>
  </div>
</section>
'''
sa += footer("sa", "")
open(f"{OUT}/index.html", "w").write(sa)

# ======================================================================================
# UAE (enquiries, lighter)
# ======================================================================================
def needs(items):
    return "".join(f'<button type="button" class="need rv" style="--d:{i * .07}s;text-align:left" data-need="{t}" aria-pressed="false"><div class="icirc">{ic(icn, 26)}</div><h3>{t}</h3><p>{d}</p></button>' for i, (icn, t, d) in enumerate(items))

def ksa_band(base):
    return f'''<section class="section" style="padding-top:0">
  <div class="wrap">
    <div class="ksa-band rv">
      <img src="{base}assets/img/kafd-riyadh-sand.webp" alt="KAFD architecture in Riyadh" loading="lazy">
      <div><span class="eyebrow">Desk Pink Saudi Arabia</span><h2 style="margin-top:18px">Setting up in<br><span class="soft">Saudi Arabia?</span></h2>
        <p>Balady-ready office in Riyadh, from SAR 3,375 a month.</p>
        <a class="btn" href="{H(base)}">Visit Desk Pink Saudi Arabia {ARROW}</a></div>
    </div>
  </div>
</section>'''

def final(fid, id_label, id_ph, base, title_a, title_b, num="02", cc="+966"):
    return f'''<section class="section" id="contact" style="padding-top:0">
  <div class="wrap">
    <div class="final rv">
      <div class="dots-bg" aria-hidden="true">{dots_bg}</div>
      <div style="position:relative"><div class="kicker"><b>{num}</b>Get started</div><h2>{title_a}<br><span class="soft">{title_b}</span></h2>
        <p class="lead">Send your details now. We’ll respond within 24 hours.</p>{contacts("x")}</div>
      {lead_form(fid, "stack", id_label, id_ph, cc=cc)}
    </div>
  </div>
</section>'''

uae_live = live_card("Licence no.", "UAE", "Your licence number").replace('src="assets/', 'src="../assets/')
uae = head("uae", "../", "Business Address in the UAE | Desk Pink UAE",
           "Tell Desk Pink what your company needs in the UAE: a registered business address, a desk or setup support. We respond within 24 hours.", "uae/")
uae += header("uae", "../", [("What you need", "#needs"), ("Saudi Arabia", "../"), ("Contact", "#contact")], "uae/")
uae_hero = hero("Desk Pink UAE", "Business address", "in the UAE.",
    "Tell us what your company needs in the UAE. We’ll respond within 24 hours.", "",
    lead_form("start", "stack hero-form", "Trade licence number", "e.g. 1234567", cc="+971"),
    "../assets/img/meeting-riyadh-wide.webp", "Two colleagues meeting in a Desk Pink lounge", "50% 32%", "United Arab Emirates")
uae += f'''
{uae_hero}
<section class="section" id="needs" style="padding-top:clamp(40px,5vw,70px)">
  <div class="wrap">
    <div class="sec-head rv"><div><div class="kicker"><b>01</b>What you need</div><h2>Tell us what<br><span class="soft">you’re looking for.</span></h2></div><p>Tap what fits. It goes into your message with the form above.</p></div>
    <div class="needs">{needs([("pin", "Registered business address", "An address for your trade licence."), ("desk", "A desk or office", "Space to work from, when you need it."), ("briefcase", "Setup support", "Help with the steps to get licensed.")])}</div>
  </div>
</section>
{ksa_band("../")}
{final("start-2", "Trade licence number", "e.g. 1234567", "../", "Start with", "Desk Pink UAE.", cc="+971")}
'''
uae += footer("uae", "../")
open(f"{OUT}/uae/index.html", "w").write(uae)

# ======================================================================================
# Global
# ======================================================================================
glob_live = live_card("Registration", "Riyadh first", "Your number").replace('src="assets/', 'src="../assets/')
gl = head("global", "../", "Business Addresses for Growing Companies, Starting in Riyadh | Desk Pink Global",
          "Desk Pink starts in Riyadh with a Balady-ready office, with the UAE next. Tell us where your company is heading. We respond within 24 hours.", "global/")
gl += header("global", "../", [("Regions", "#regions"), ("Saudi Arabia", "../"), ("Contact", "#contact")], "global/")
gl_hero = hero("Desk Pink Global", "Start in Riyadh.", "Grow from there.",
    "Business addresses for growing companies. Tell us where you’re heading next.", "",
    lead_form("start", "stack hero-form", "Company registration number", "e.g. 7012345678"),
    "../assets/img/kafd-riyadh-sand.webp", "KAFD architecture in Riyadh", "50% 45%", "Starting in Riyadh")
gl += f'''
{gl_hero}
<section class="section" id="regions" style="padding-top:clamp(40px,5vw,70px)">
  <div class="wrap">
    <div class="sec-head rv"><div><div class="kicker"><b>01</b>Regions</div><h2>Where do you need<br><span class="soft">an address?</span></h2></div><p>Saudi Arabia is live. The UAE takes enquiries. Anywhere else, just ask.</p></div>
    <div class="region-cards">
      <a class="rcard main rv" href="../"><span class="tag pink">Live</span><h3>Saudi Arabia</h3><p>Balady-ready office in Riyadh, from SAR 3,375 a month.</p><span class="go">Visit {ARROW}</span></a>
      <a class="rcard rv" style="--d:.08s" href="../uae/"><span class="tag">Enquiries open</span><h3>UAE</h3><p>Tell us what your company needs in the UAE.</p><span class="go">Visit {ARROW}</span></a>
      <button type="button" class="rcard rv" style="--d:.16s;text-align:left" data-need="Another country" data-only="1"><span class="tag white">Ask us</span><h3>Somewhere else</h3><p>Tell us the country in your message.</p><span class="go">Start now {ARROW}</span></button>
    </div>
  </div>
</section>
{final("start-2", "Company registration number", "e.g. 7012345678", "../", "Start with", "Desk Pink.")}
'''
gl += footer("global", "../")
open(f"{OUT}/global/index.html", "w").write(gl)
print("pages written")

# ======================================================================================
# Business solutions (Saudi Arabia): branding, SEO, digital marketing, software, brand video
# ======================================================================================
# (key, name, Arabic label shown on the English page, one line, chips added to the brief)
SVC = [
    ("brand", "Brand", "الهوية التجارية", "An identity that works in Arabic and English, and everything that carries it.",
     ["Brand identity", "Arabic name and logo", "Brand guidelines", "Company profiles and decks", "Brochures and print"]),
    ("seo", "SEO in Arabic and English", "تحسين محركات البحث", "Be the company people in Saudi Arabia find first on Google, in whichever language they search.",
     ["Arabic SEO", "English SEO", "Google Business Profile and Maps", "Technical SEO", "SEO content every month"]),
    ("digital", "Digital marketing", "التسويق الرقمي", "Paid ads, social media and seasonal campaigns that turn attention into enquiries.",
     ["Google Ads", "Snapchat and TikTok ads", "Instagram, X and LinkedIn ads", "Social media", "Creator and influencer collaborations", "Ramadan, Founding Day and National Day campaigns"]),
    ("software", "Software, CRM and automation", "البرمجيات والأتمتة", "CRM, automation, dashboards and AI tools, built around how your team sells.",
     ["CRM set-up", "Custom CRM", "WhatsApp automation", "Sales and lead automation", "Dashboards and reports", "AI tools and assistants"]),
    ("web", "Websites and online stores", "المواقع والمتاجر", "Bilingual websites that read right to left and left to right, built to bring enquiries.",
     ["Websites", "Online stores", "Landing pages"]),
    ("video", "Brand video", "فيديو العلامة التجارية", "Brand films, launch videos and short videos for social media, made for Saudi audiences.",
     ["Brand films", "Launch videos", "Short videos for social media", "Explainer and corporate videos", "Photography"]),
    ("launch", "Launches and spaces", "الإطلاق والمساحات", "Events, activations and branded spaces, from idea to rollout.",
     ["Events and activations", "Showroom and space branding", "Interactive experiences", "Audio-visual systems"]),
]
SVC_IC = {"brand": "pen", "seo": "search", "digital": "megaphone", "software": "flow", "web": "browser", "video": "play", "launch": "spark"}
sic = lambda n, z=26: icon(n, z, "currentColor", 1.4, accent=PINK)
SEE = {"brand": ("#brand-sample", "See a sample identity"), "software": ("#software", "See how it works")}
chip = lambda c, label=None, key="": f'<button type="button" class="svc-chip" data-need="{c}"{f" data-key={chr(34)}{key}{chr(34)}" if key else ""} aria-pressed="false">{label or c}</button>'
serv_html = "".join(
    f'<details class="sx-row" name="svc"{" open" if i == 0 else ""} id="svc-{k}">'
    f'<summary><span class="sx-ic" aria-hidden="true">{sic(SVC_IC[k], 28)}</span><span class="sx-name">{t}</span><span class="sx-ar" lang="ar" dir="rtl" translate="no">{ar}</span><i class="sx-plus" aria-hidden="true"></i></summary>'
    f'<div class="sx-body"><div><p>{d}</p>{f"<a class={chr(34)}sx-see{chr(34)} href={chr(34)}{SEE[k][0]}{chr(34)}>{SEE[k][1]} {ARROW}</a>" if k in SEE else ""}</div>'
    f'<div class="svc-chips">{"".join(chip(c, key=k) for c in chips)}</div></div></details>'
    for i, (k, t, ar, d, chips) in enumerate(SVC))
serv_html += f'<div class="sx-more"><span>Need something else for your business?</span>{chip("Other business solutions")}</div>'

# One quick follow-up per service in the brief, shown only when that service is picked (multi = several answers allowed)
FOLLOW = [
    ("brand", "Brand", "Is this a new brand or a refresh?", ["New brand", "Refresh our brand", "Arabic version of our brand"], False),
    ("seo", "SEO", "Do you have a website now?", ["Yes, Arabic and English", "Yes, English only", "Not yet"], False),
    ("digital", "Marketing", "Where are your customers?", ["Google", "Instagram", "Snapchat", "TikTok", "LinkedIn", "X"], True),
    ("software", "Software", "How do you track leads today?", ["Spreadsheets", "A CRM", "WhatsApp only", "Nothing yet"], False),
    ("web", "Website", "Which languages?", ["Arabic and English", "English only", "Arabic only"], False),
    ("video", "Video", "Where will the video be used?", ["Website", "Social media", "Ads", "Events and screens"], True),
    ("launch", "Launch", "What are you launching?", ["An event", "A showroom or office", "A product", "Not sure yet"], False),
]
follow_html = "".join(
    f'<div class="bfu" data-for="{k}" hidden><p class="bq2"><b data-fu-l>{lab}</b> {q}</p>'
    f'<div class="bfu-o" data-fu data-multi="{1 if multi else 0}" role="group" aria-label="{q}">'
    + "".join(f'<button type="button" class="bopt" data-v="{o}" aria-pressed="false">{o}</button>' for o in opts) + '</div></div>'
    for k, lab, q, opts, multi in FOLLOW)

how = [("Brief", "Tell us about your company, your customers and your goals."),
       ("Scope and quote", "You get a clear scope and quote before any work starts."),
       ("Make and launch", "Our specialists design, produce and launch it with you."),
       ("Measure and grow", "Monthly reports show searches, visits and enquiries, and what we’ll improve next.")]
HOW_IC = ["chat", "document", "spark", "chart"]
how_html = "".join(f'<li><span class="nrow"><span class="n">{i + 1}</span><span class="sx-ic" aria-hidden="true">{sic(HOW_IC[i])}</span></span><h3>{t}</h3><p>{d}</p></li>' for i, (t, d) in enumerate(how))

CITIES = [("Riyadh", "الرياض"), ("Jeddah", "جدة"), ("Dammam", "الدمام"), ("Makkah", "مكة"), ("Madinah", "المدينة"),
          ("Khobar", "الخبر"), ("Taif", "الطائف"), ("Abha", "أبها"), ("Tabuk", "تبوك"), ("AlUla", "العلا")]
dir_en = "".join(f"<span>{e}</span>" for e, _ in CITIES * 2)
dir_ar = "".join(f"<span>{a}</span>" for _, a in CITIES * 2)

SOL_FAQ = [
    ("Can you work with us if our Saudi company is run from the UAE, UK or Europe?",
     "Yes. Briefs, reviews and approvals happen online and on calls, so you don’t need to be in Riyadh. Shoots, events and outdoor campaigns are handled on the ground in Saudi Arabia."),
    ("Do you create content in Arabic?",
     "Yes. Websites, SEO content, ads and campaigns are made in Arabic and English. The Arabic is planned for Saudi audiences from the start, not translated at the end."),
    ("How long does SEO take in Saudi Arabia?",
     "Search rankings usually build over three to six months. A Google Business Profile and paid search can bring enquiries sooner, so most plans start with both."),
    ("Can you build a CRM for our company?",
     "Yes. We set up an existing CRM or build one around how you sell, connect your website and WhatsApp to it, and automate follow-ups, reminders and reports."),
    ("Which platforms do you run campaigns on?",
     "Google, Snapchat, TikTok, Instagram, X, YouTube and LinkedIn, plus outdoor screens, events and creator collaborations where they fit your audience."),
    ("How is pricing worked out?",
     "Every project is scoped first, and you get a clear quote before any work starts. SEO, social media, campaigns and software support can run as monthly plans."),
    ("Can I add a Riyadh office too?",
     "Yes. Desk Pink also provides Ejar-registered, Balady-ready offices in Riyadh, so your address and your brand can be handled by the same contact."),
]
sol_faq_html = "".join(f'<details name="faq"{" open" if i == 0 else ""}><summary>{q}<i class="pm" aria-hidden="true"></i></summary><div class="ans"><p>{a}</p></div></details>' for i, (q, a) in enumerate(SOL_FAQ))

SEARCH_IC = '<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5"/><path d="m15.5 15.5 5 5"/></svg>'
skel = lambda s: f'<li class="sx-r" style="--s:{s}"><i class="fav"></i><span class="ln"><b></b><s></s><s class="w2"></s></span></li>'

# --- Sample identity (a made-up coffee roaster), shown English-first or Arabic-first ---
MARK = ('<svg class="bc-mark" viewBox="0 0 64 64" aria-hidden="true"><circle cx="32" cy="32" r="29" fill="none" stroke="currentColor" stroke-width="2.6"/>'
        '<path d="M9 38c8-6 14-6 22 0s14 6 24-1" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round"/>'
        '<path d="M13 47c7-4 12-4 19 0s12 4 19-1" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round"/>'
        '<circle cx="40" cy="22" r="5.5" fill="currentColor"/></svg>')
pair = lambda en, ar, cls="", tag="span": f'<{tag} class="pair {cls}"><span class="l-en">{en}</span><span class="l-ar" lang="ar" dir="rtl">{ar}</span></{tag}>'
SWATCHES = [("#2A1D1A", "Roast", "تحميص"), ("#EAD9C0", "Dune", "كثبان"), ("#D99A1E", "Saffron", "زعفران"), ("#3F5B45", "Palm", "نخيل")]
brand_sample = f'''
  <div class="sx-bento" data-bento data-lead="en" translate="no">
    <div class="bc bc-logo">{MARK}
      <div class="bc-lock"><span class="w-en">Rimal</span><span class="w-ar" lang="ar">رمال</span></div>
      {pair("Specialty coffee roasters, Riyadh", "محمصة قهوة مختصة، الرياض", "bc-tag", "p")}
    </div>
    <div class="bc bc-pal">{"".join(f'<div class="sw" style="--c:{h}">{pair(e, a, "", "b")}<small>{h}</small></div>' for h, e, a in SWATCHES)}</div>
    <div class="bc bc-type"><div class="ty"><span class="ty-en">Aa</span><span class="ty-ar" lang="ar">أب</span></div>
      {pair("Funnel Display with Noto Kufi Arabic", "نوتو كوفي العربي مع فانل ديسبلاي", "", "small")}</div>
    <div class="bc bc-board"><div class="bb">{pair("Mornings,<br>slow roasted.", "صباحك<br>محمّص على مهل.", "bb-h", "p")}{MARK}</div>
      {pair("Billboard, Olaya Street", "لوحة إعلانية، شارع العليا", "", "small")}</div>
    <div class="bc bc-bag"><div class="bag"><i class="fold"></i>{MARK}{pair("<b>Ethiopia</b>Light roast", "<b>إثيوبيا</b>تحميص فاتح", "bag-t", "p")}</div></div>
    <div class="bc bc-card"><div class="card c-front">{MARK}<span>Rimal</span><span lang="ar">رمال</span></div>
      <div class="card c-back">{pair("<b>Head roaster</b>Olaya, Riyadh", "<b>رئيس المحمصة</b>العليا، الرياض", "", "p")}<span class="mini">{MARK}</span></div></div>
    <div class="bc bc-app"><div class="app">{MARK}</div>{pair("App icon", "أيقونة التطبيق", "", "small")}</div>
  </div>'''

# --- Software: a pipeline where one enquiry is handled automatically ---
CRM_LOG = [("10:02", "New enquiry from your website"), ("10:02", "Deal created and assigned to sales"), ("10:02", "Owner emailed with the details"),
           ("10:03", "WhatsApp welcome message sent"), ("10:03", "Follow-up reminder set for tomorrow"), ("Day 2", "Quote sent"), ("Day 4", "Deal won")]
CAPS = [("CRM, set up or built for you", "Leads, deals and follow-ups in one place, in Arabic and English."),
        ("WhatsApp and email automation", "Every enquiry answered, routed and logged without copy and paste."),
        ("Sales automation", "Reminders, quotes and next steps that happen on time."),
        ("Dashboards and reports", "Sales, marketing and team numbers on one screen."),
        ("AI tools", "Assistants that draft replies, sort leads and summarise calls."),
        ("Connected to your tools", "Website, forms, WhatsApp, email and accounting, working together.")]
crm_cols = [("New", 2), ("Contacted", 1), ("Quote sent", 2), ("Won", 1)]
crm_html = f'''
  <div class="sx-app" data-crm>
    <div class="sx-app-top"><span class="dots" aria-hidden="true"><i></i><i></i><i></i></span><b>Sales pipeline</b>
      <button type="button" class="sx-run" data-crm-run>Watch an enquiry come in</button></div>
    <div class="sx-app-body">
      <div class="sx-board" aria-hidden="true">
        {"".join(f'<div class="col"><p>{t}</p><i class="slot"></i>{"<span class=sk></span>" * n}</div>' for t, n in crm_cols)}
        <div class="deal" data-deal style="--col:0"><b>Website enquiry</b><span>Brand and website</span><em data-deal-tag>New</em></div>
      </div>
      <ol class="sx-log" data-log aria-live="polite">
        <li class="hint" data-log-hint>Press the button to see one enquiry handled from start to finish.</li>
        {"".join(f'<li data-l hidden><i aria-hidden="true">{sic(n, 18)}</i><span>{x}</span><time>{t}</time></li>' for (t, x), n in zip(CRM_LOG, ["globe", "users", "mail", "chat", "bell", "document", "check"]))}
      </ol>
    </div>
  </div>
  <div class="sx-caps">{"".join(f'<div><span class="sx-ic" aria-hidden="true">{sic(n)}</span><h3>{t}</h3><p>{d}</p></div>' for (t, d), n in zip(CAPS, ["users", "chat", "bell", "chart", "ai", "link"]))}</div>'''


def brief_form():
    tile = lambda need, label, ico, key="": chip(need, f'{sic(ico, 24)}<span>{label}</span>', key).replace('class="svc-chip"', 'class="svc-chip tile"')
    chips = "".join(tile(t, t, SVC_IC[k], k) for k, t, _, _, _ in SVC) + tile("Other business solutions", "Something else", "plus")
    seg = lambda name, opts, on=None: f'<div class="seg" data-seg="{name}" role="radiogroup">' + "".join(f'<button type="button" role="radio" aria-checked="{"true" if o == on else "false"}" class="{"on" if o == on else ""}" data-v="{o}">{o}</button>' for o in opts) + '</div>'
    code_opts = cc_options()
    return f'''
<form class="brief hero-form" id="start" data-brief novalidate>
  <div class="bh"><div><h3>Your project brief</h3><p>Three quick steps. We reply within 24 hours.</p></div>
    <div class="bprog" aria-live="polite"><span data-stepn>1 of 3</span><span class="bar"><i></i></span></div></div>
  <div class="bstep on" data-step="1">
    <p class="bq">What do you need? Choose all that apply.</p>
    <div class="bchips">{chips}</div>
    <div class="bfus" data-fus>{follow_html}</div>
    <p class="bhint" data-bhint>Pick a service and we’ll ask one quick question about it.</p>
    <p class="berr" data-err="1">Choose at least one service.</p>
  </div>
  <div class="bstep" data-step="2">
    <div class="two"><div class="field"><label for="b-company">Company name</label><input id="b-company" name="company" autocomplete="organization" placeholder="Your company"></div>
    <div class="field"><label for="b-budget">Budget <span class="opt-l">optional</span></label>
      <select id="b-budget" name="budget"><option>Not sure yet</option><option>Under SAR 25,000</option><option>SAR 25,000 to 75,000</option><option>SAR 75,000 to 200,000</option><option>Over SAR 200,000</option></select></div></div>
    <div class="field"><label>When do you want to start?</label>{seg("timeline", ["As soon as possible", "Within 3 months", "Just exploring"])}</div>
    <div class="field"><label for="b-url">Your website <span class="opt-l">optional</span></label><input id="b-url" name="url" type="url" inputmode="url" autocomplete="url" placeholder="yourcompany.com"></div>
    <div class="field"><label for="b-notes">Anything we should know? <span class="opt-l">optional</span></label><textarea id="b-notes" name="notes" rows="1" placeholder="Goals, launch date, links"></textarea></div>
    <p class="berr" data-err="2">Add your company name and when you want to start.</p>
  </div>
  <div class="bstep" data-step="3">
    <div class="two"><div class="field"><label for="b-name">Your name</label><input id="b-name" name="name" autocomplete="name" placeholder="Full name"></div>
    <div class="field"><label for="b-email">Email</label><input id="b-email" name="email" type="email" autocomplete="email" inputmode="email" placeholder="you@company.com"></div></div>
    <div class="field" data-phone-field><label for="b-phone">Mobile number (WhatsApp)</label><div class="phone"><select name="cc" data-cc aria-label="Country code" autocomplete="tel-country-code">{code_opts}</select><input id="b-phone" name="phone" data-phone type="tel" autocomplete="tel-national" inputmode="tel" placeholder="5X XXX XXXX" required></div></div>
    <div class="field"><label>Best way to reach you</label>{seg("contact", ["WhatsApp", "Email", "Phone call"], "WhatsApp")}</div>
    <p class="berr" data-err="3">Add your name, a valid email and your mobile number with the country code.</p>
  </div>
  <div class="bnav">
    <button type="button" class="btn ghost" data-prev hidden>Back</button>
    <button type="button" class="btn pink" data-next>Next {ARROW}</button>
    <button type="submit" class="btn pink" data-send hidden>Send my brief {ARROW}</button>
  </div>
  <p class="fine">{CHAT}<span data-fine>No commitment. You’ll see a scope and quote first.</span></p>
  <div class="done" aria-live="polite">
    {TICK}
    <div class="dtext"><h3 data-done-h>Brief received. Thank you.</h3>
    <p data-done-p>We’ll reply within 24 hours.</p></div>
    <div class="row"><a class="btn ghost sm" data-wa target="_blank" rel="noopener">Open WhatsApp</a><a class="btn ghost sm" data-mail>Email instead</a></div>
    <button type="button" class="edit">Edit brief</button>
  </div>
</form>'''


SOL_TITLE = "Branding, SEO and Digital Marketing in Saudi Arabia | Desk Pink"
SOL_DESC = "Branding, Arabic and English SEO, digital marketing, brand video, and CRM and automation software for companies in Saudi Arabia. One contact from brief to launch."
SOL_LD = {"@context": "https://schema.org", "@graph": [
    {"@type": "Service", "@id": SITE + "solutions/#service", "name": "Branding, SEO, digital marketing and software in Saudi Arabia",
     "serviceType": "Branding, SEO, digital marketing and software", "description": SOL_DESC, "url": SITE + "solutions/",
     "provider": {"@id": SITE + "#org"}, "areaServed": {"@type": "Country", "name": "Saudi Arabia"}, "availableLanguage": ["ar", "en"],
     "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Desk Pink business solutions", "itemListElement": [
         {"@type": "OfferCatalog", "name": t, "description": d,
          "itemListElement": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": c}} for c in chips]}
         for _, t, _, d, chips in SVC]}},
    {"@type": "FAQPage", "@id": SITE + "solutions/#faq", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in SOL_FAQ]},
    {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Desk Pink", "item": SITE},
                                                    {"@type": "ListItem", "position": 2, "name": "Business solutions", "item": SITE + "solutions/"}]},
]}

sol = head("sa", "../", SOL_TITLE, SOL_DESC, "solutions/", extra_ld=SOL_LD)
sol = sol.replace('<body data-region="sa">', '<body data-region="sa" data-topic="solutions">')
sol += header("sa", "../", [("Office", "../"), ("Services", "#services"), ("Software", "#software"), ("Questions", "#faq")], "solutions/")
sol += f'''
<section class="sx-hero" id="top">
  <div class="sx-word" aria-hidden="true" lang="ar" dir="rtl" translate="no">حضور</div>
  <div class="wrap sx-hero-in">
    <div class="sx-copy">
      <h1><span class="sx-l">Registered in Saudi Arabia?</span> <span class="sx-l soft">Now be found there.</span></h1>
      <p class="sx-lead">Branding, Arabic and English SEO, digital marketing, brand video, and CRM and automation software, made for Saudi audiences. One contact, from brief to launch.</p>
      <div class="sx-cta"><a class="btn pink" href="#start" data-go="#start">Start your project brief {ARROW}</a><a class="btn sx-ghost" href="#" data-wa-direct target="_blank" rel="noopener">{CHAT} Message us on WhatsApp</a></div>
    </div>
    <figure class="sx-search" data-sx-search>
      <div class="sx-win" aria-hidden="true" translate="no" dir="rtl">
        <div class="sx-bar">{SEARCH_IC}<span class="sx-q"><span data-q>شركة تسويق في الرياض</span><i class="sx-caret"></i></span></div>
        <ol class="sx-res">{skel(1)}{skel(2)}{skel(3)}
          <li class="sx-r you top" style="--s:0"><i class="fav"></i><span class="ln"><em data-you-t>شركتك</em><small>yourcompany.sa</small><span data-you-d>تسويق وعلامة تجارية في الرياض</span></span><span class="sx-top" data-you-top>النتيجة الأولى</span></li>
        </ol>
      </div>
      <figcaption><span>Your company, first when Saudi Arabia searches in Arabic or English.</span><button type="button" class="sx-pause" data-sx-pause hidden>Pause</button></figcaption>
    </figure>
  </div>
</section>

<section class="section sx-services" id="services">
  <div class="wrap">
    <div class="sx-h2row"><h2>Branding, SEO and marketing<br><span class="soft">for Saudi Arabia.</span></h2>
      <p>Open a service to see what’s included. Tap anything you need and it’s added to your brief.</p></div>
    <div class="sx-list">{serv_html}</div>
  </div>
</section>

<section class="section white-bg sx-brandcase" id="brand-sample">
  <div class="wrap">
    <div class="sx-h2row"><h2>One identity,<br><span class="soft">two languages.</span></h2>
      <div><p>A brand in Saudi Arabia has to work as well in Arabic as it does in English. Switch the lead language and watch a sample identity hold together.</p>
        <div class="sx-leadsw" role="radiogroup" aria-label="Lead language"><button type="button" role="radio" aria-checked="true" data-lead-btn="en">English first</button><button type="button" role="radio" aria-checked="false" data-lead-btn="ar" lang="ar" translate="no">العربية أولاً</button></div></div></div>
    {brand_sample}
    <p class="sx-note">Rimal is a sample brand, made up for this page.</p>
  </div>
</section>

<section class="sx-reach" id="arabic">
  <div class="wrap sx-reach-head">
    <h2>Speak to Saudi Arabia in Arabic.<br><span class="soft">Not translated at the end.</span></h2>
    <p>Much of the Kingdom searches, scrolls and shops in Arabic. We plan for Arab audiences from the first idea, then run campaigns from Riyadh and Jeddah to the Eastern Province and beyond.</p>
  </div>
  <div class="sx-dirs" aria-hidden="true">
    <div class="sx-dir ltr" translate="no" lang="en" dir="ltr">{dir_en}</div>
    <div class="sx-dir rtl" translate="no" lang="ar" dir="rtl">{dir_ar}</div>
  </div>
  <div class="wrap sx-pillars">
    <div><span class="sx-ic on-dark" aria-hidden="true">{sic("pen")}</span><h3>Arabic first</h3><p>Ideas, scripts and captions start in Arabic, with English alongside when you need it.</p></div>
    <div><span class="sx-ic on-dark" aria-hidden="true">{sic("megaphone")}</span><h3>Where people spend time</h3><p>Snapchat, TikTok, Instagram, X, YouTube and Google, plus outdoor screens, events and creators.</p></div>
    <div><span class="sx-ic on-dark" aria-hidden="true">{sic("calendar")}</span><h3>Moments that matter</h3><p>Ramadan, Founding Day, National Day and the seasons when your customers are listening.</p></div>
  </div>
</section>

<section class="section sx-soft" id="software">
  <div class="wrap">
    <div class="sx-h2row"><h2>Software that runs<br><span class="soft">your sales.</span></h2>
      <p>CRM, WhatsApp and sales automation, dashboards and AI tools, built around how your team works. We run Desk Pink this way: every website enquiry becomes a deal in a CRM we built, and the owner is emailed straight away.</p></div>
    {crm_html}
  </div>
</section>

<section class="section white-bg sx-how" id="how">
  <div class="wrap">
    <div class="sx-h2row"><h2>From brief to launch,<br><span class="soft">then growth.</span></h2>
      <p>Every project is bespoke. One contact coordinates every specialist for you.</p></div>
    <ol class="sx-steps">{how_html}</ol>
  </div>
</section>

<section class="section sx-brief" id="brief">
  <div class="wrap sx-brief-in">
    <div class="sx-brief-copy">
      <h2>Build your brief<br><span class="soft">in under a minute.</span></h2>
      <p class="lead">Pick what you need and answer a quick question or two. It goes straight to our team, and we reply within 24 hours.</p>
      <div class="sx-sum" data-sum aria-live="polite">
        <p class="sx-sum-h">Your brief so far</p>
        <p class="sx-sum-empty" data-sum-empty>Pick a service and your brief starts here.</p>
        <dl>
          <div data-s="services" hidden><dt>Services</dt><dd></dd></div>
          <div data-s="details" hidden><dt>Details</dt><dd></dd></div>
          <div data-s="company" hidden><dt>Company</dt><dd></dd></div>
          <div data-s="timeline" hidden><dt>Start</dt><dd></dd></div>
          <div data-s="budget" hidden><dt>Budget</dt><dd></dd></div>
        </dl>
      </div>
      <p class="sx-sum-fine">No commitment until you approve the quote. Work with us from Saudi Arabia, the UAE, the UK or Europe.</p>
    </div>
    {brief_form()}
  </div>
</section>

<section class="section white-bg" id="faq">
  <div class="wrap faq">
    <div><h2>Questions,<br><span class="soft">answered.</span></h2>
      <p class="lead" style="margin-top:16px">Anything else? Message us and we’ll reply within 24 hours.</p></div>
    <div class="qa">{sol_faq_html}</div>
  </div>
</section>

<section class="section" id="contact">
  <div class="wrap">
    <div class="final">
      <div class="dots-bg" aria-hidden="true">{dots_bg}</div>
      <div style="position:relative"><h2>Let’s make your brand<br><span class="soft">known in Saudi Arabia.</span></h2>
        <p class="lead">Send a three-step brief, or message us now. We’ll respond within 24 hours.</p>{contacts("sa")}</div>
      <div class="final-cta">
        <a class="btn pink submit" href="#start" data-go="#start">Start your project brief {ARROW}</a>
        <a class="btn light" href="#" data-wa-direct target="_blank" rel="noopener">{CHAT} Message us on WhatsApp</a>
        <p class="small" style="color:rgba(255,255,255,.65);margin-top:6px">No commitment. You’ll see a scope and quote first.</p>
      </div>
    </div>
  </div>
</section>
<a class="sx-tray" href="#start" data-go="#start" data-sx-tray hidden><b data-tray-n>0</b><span data-tray-t>added to your brief</span><span class="go">Continue your brief {ARROW}</span></a>
'''
sol += footer("sa", "../")
import os
os.makedirs(f"{OUT}/solutions", exist_ok=True)
open(f"{OUT}/solutions/index.html", "w").write(sol)
print("solutions page written")
