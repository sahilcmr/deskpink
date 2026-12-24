# -*- coding: utf-8 -*-
"""Builds the guide, glossary, privacy and founders-abroad pages (English).
Arabic versions of the bilingual pages are made afterwards by tools/arabize.py,
using the English/Arabic pairs this script writes to tools/i18n_ar_pages.json."""
import json, os, sys
import os, sys
HERE = os.path.dirname(os.path.realpath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gen
from gen import head, header, footer, lead_form, final, H, ARROW, SITE, ORG, PHONE, EMAIL, WA, WA_FLOAT
from urllib.parse import quote
from content_guides import GUIDES, S, UPDATED, PUBLISHED, MODIFIED, L
from content_extra import GLOSSARY, GUIDES_INDEX, ABROAD, COUNTRIES
from content_answers import ANSWERS, BY_SLUG as ANS, CLUSTERS, CLUSTER, HUB, GUIDE_ANSWERS

OUT = gen.OUT
PAIRS = {}
AR_PATHS = []          # pages that get an Arabic twin
REGISTRY = []          # every page built here, for the sitemap and llms files

def P(x):
    """English text of a (en, ar) pair, remembering the pair for the Arabic build."""
    if isinstance(x, tuple):
        PAIRS[x[0]] = x[1]
        return x[0]
    return x

UI = {
    "Short answer": "الإجابة المختصرة", "Key facts": "حقائق أساسية", "On this page": "في هذه الصفحة", "Sources": "المصادر",
    "Related guides": "أدلة ذات صلة", "Home": "الرئيسية", "Read the guide": "اقرأ الدليل", "All guides": "كل الأدلة",
    "From abroad": "من خارج السعودية", "90-day rule": "قاعدة الـ90 يوماً", "Ejar guide": "دليل إيجار",
    "Check your 90-day deadline": "احسب مهلة الـ90 يوماً", "Date the activity was registered": "تاريخ قيد النشاط",
    "Licence needed by": "الترخيص مطلوب قبل", "Days left": "الأيام المتبقية",
    "Get your Ejar address": "احصل على عنوانك الموثق", "before day 90.": "قبل اليوم التسعين.",
    "Balady-Ready Office": "المكتب الجاهز لبلدي", "a month, paid yearly": "شهرياً، تُدفع سنوياً", "See prices": "عرض الأسعار",
    "Desk Pink": "ديسك بينك", "Questions": "الأسئلة", "Guides": "الأدلة", "Glossary": "المصطلحات",
    "Privacy": "الخصوصية", "About": "من نحن", "About Desk Pink": "عن ديسك بينك", "The 90-day rule": "قاعدة الـ90 يوماً", "Ejar requirement": "متطلب عقد إيجار",
    "National address": "العنوان الوطني", "CR annual confirmation": "التأكيد السنوي للسجل", "Balady licence": "رخصة بلدي",
    "Ready office vs lease": "مكتب جاهز أم استئجار", "MISA licence address": "عنوان ترخيص ميسا",
    "United Kingdom": "المملكة المتحدة", "United Arab Emirates": "الإمارات العربية المتحدة", "United States": "الولايات المتحدة",
    "India": "الهند", "Pakistan": "باكستان", "Egypt": "مصر", "All countries": "كل الدول", "For founders abroad": "لرواد الأعمال خارج السعودية",
    "Running your Saudi company": "تدير شركتك السعودية", "from abroad?": "من الخارج؟",
    "Get your Balady-ready office without flying in. Guides for founders in:": "احصل على مكتبك الجاهز لبلدي دون سفر. أدلة لرواد الأعمال في:",
    "Ministry of Commerce, 2 November 2026": "وزارة التجارة، 2 نوفمبر 2026",
    "License every CR activity within 90 days, or it is removed. Balady needs an Ejar contract.": "رخّص كل نشاط في السجل خلال 90 يوماً وإلا شُطب، وبلدي تتطلب عقد إيجار.",
    "What the 90-day rule means and the fastest way to meet it.": "ماذا تعني قاعدة الـ90 يوماً وأسرع طريقة لاستيفائها.",
    "Read the 90-day rule": "اقرأ قاعدة الـ90 يوماً",
    "Check your office against Balady's minimums": "طابق مكتبك مع الحد الأدنى لاشتراطات بلدي", "Office type": "نوع المكتب",
    "Choose the type of office": "اختر نوع المكتب", "Office on a commercial street": "مكتب على شارع تجاري",
    "Office partitioned in an office or commercial building": "مكتب مجزأ في مبنى مكتبي أو تجاري", "Closed office in a business incubator": "مكتب مغلق داخل حاضنة أعمال",
    "Office as an add-on activity or kiosk": "مكتب كنشاط إضافي أو كشك", "Office in its own standalone building": "مكتب في مبنى مستقل",
    "Shared desk or address only": "مكتب مشترك أو عنوان فقط", "Area in m²": "المساحة بالمتر المربع", "Shorter side in m": "الضلع الأقصر بالمتر",
    "e.g. 20": "مثال: 20", "e.g. 4": "مثال: 4", "Choose a type and enter the area": "اختر نوع المكتب وأدخل المساحة",
    "Answers": "إجابات", "In more detail": "بالتفصيل", "Related questions": "أسئلة ذات صلة", "Quick answers": "إجابات سريعة",
    "All answers": "كل الإجابات", "Get a Balady-ready office with Desk Pink": "احصل على مكتب جاهز لبلدي مع ديسك بينك",
    "Balady-Ready Office in Riyadh: SAR 40,500 a year (SAR 3,375 a month) or SAR 10,650 a quarter, plus 15% VAT. You get a real office that meets Balady's minimum requirements, an Ejar contract in your company's name and the premises documents for Balady and the national address. We reply within 24 hours on WhatsApp.":
        "المكتب الجاهز لبلدي في الرياض: 40,500 ر.س سنوياً (3,375 ر.س شهرياً) أو 10,650 ر.س ربع سنوياً، مع ضريبة القيمة المضافة 15%. تحصل على مكتب حقيقي يستوفي الحد الأدنى لاشتراطات بلدي، وعقد إيجار باسم شركتك، ومستندات المقر لبلدي والعنوان الوطني، ونرد خلال 24 ساعة عبر واتساب.",
    "Questions people ask": "أسئلة يطرحها الناس", "See all answers": "اطّلع على كل الإجابات",
}
PAIRS.update(UI)
SRC_AR = {
    "office_rules": "وزارة البلديات والإسكان: اشتراطات المكاتب، 1446هـ / 2024م (ملف PDF)",
    "monshaat_ep": "منشآت: تراخيص حاضنات ومسرعات الأعمال ومساحات العمل المشتركة",
    "fees_reg": "وزارة البلديات والإسكان: لائحة رسوم الخدمات البلدية (ملف PDF)",
    "ejar": "إيجار، منصة عقود الإيجار السعودية", "ejar_faq": "إيجار: الأسئلة الشائعة (قرار مجلس الوزراء 405)",
    "rega": "الهيئة العامة للعقار", "balady": "بلدي، منصة الخدمات البلدية", "sbc": "المركز السعودي للأعمال",
    "mc_law": "وزارة التجارة: نفاذ نظام السجل التجاري اعتباراً من 3 أبريل 2025", "mc_unsuspend": "وزارة التجارة: رفع تعليق السجل التجاري لشركة",
    "aleqt_ejar": "الاقتصادية، 23 فبراير 2020: إلزام القطاع التجاري بتوثيق العقود عبر إيجار",
    "aleqt_balady": "الاقتصادية، 11 سبتمبر 2020: رخص بلدي تتطلب رقم عقد إيجار اعتباراً من 4 أكتوبر",
    "spl": "البريد السعودي (سبل): العنوان الوطني", "misa": "وزارة الاستثمار", "hcch": "مؤتمر لاهاي: نفاذ اتفاقية أبوستيل في السعودية من 7 ديسمبر 2022",
    "workin": "workin.space: أسعار المكاتب في الرياض", "sama_gcc": "دليل قواعد ساما: الشركات الخليجية ذات السجل التجاري دون ترخيص استثماري",
    "aqar": "عقار: إعلانات المكاتب التجارية في شمال الرياض",
    "gazette_90": "سعودي جازيت، 2 نوفمبر 2026: وزارة التجارة تحذر من شطب النشاط بعد 90 يوماً",
    "okaz_90": "عكاظ: تحذير وزارة التجارة من عدم ترخيص الأنشطة خلال 90 يوماً",
    "okaz_reg": "عكاظ: اعتماد اللائحة التنفيذية لنظام السجل التجاري",
    "clyde_regs": "كلايد آند كو، سبتمبر 2025: اللائحتان التنفيذيتان لنظامي السجل التجاري والأسماء التجارية",
    "tamimi_cr": "التميمي ومشاركوه، 11 ديسمبر 2024: نفاذ نظامي السجل التجاري والأسماء التجارية الجديدين في 2025", "mc_confirm": "وزارة التجارة: تأكيد بيانات السجل خلال 90 يوماً لتفادي التعليق",
}
for k, (lab, url) in S.items():
    if k in SRC_AR: PAIRS[lab] = SRC_AR[k]

def base_of(path): return "../" * path.count("/")

def nav(base):
    return [("Ejar guide", H(base, "ejar-requirement/")), ("90-day rule", H(base, "guides/90-day-activity-licence-rule/")),
            ("Prices", H(base) + "#prices"), ("Answers", H(base, "answers/")), ("All guides", H(base, "guides/")), ("From abroad", H(base, "abroad/"))]

def crumbs_html(base, crumbs):
    out = []
    for i, (name, href) in enumerate(crumbs):
        if href is None: out.append(f'<span aria-current="page">{name}</span>')
        else: out.append(f'<a href="{H(base, href)}">{name}</a>')
    return '<span aria-hidden="true">/</span>'.join(out)

def crumbs_ld(crumbs, path):
    items = []
    for i, (name, href) in enumerate(crumbs):
        items.append({"@type": "ListItem", "position": i + 1, "name": name, "item": SITE + (href if href is not None else path)})
    return {"@type": "BreadcrumbList", "@id": SITE + path + "#breadcrumb", "itemListElement": items}

def faq_ld(faq, path):
    return {"@type": "FAQPage", "@id": SITE + path + "#faq", "mainEntity": [{"@type": "Question", "name": P(q), "acceptedAnswer": {"@type": "Answer", "text": P(a)}} for q, a in faq]}

def article_ld(pg, path, about=None):
    d = {"@type": "Article", "@id": SITE + path + "#article", "headline": P(pg["title"]), "description": P(pg["desc"]),
         "datePublished": PUBLISHED, "dateModified": MODIFIED, "author": {"@id": SITE + "#org"}, "publisher": {"@id": SITE + "#org"},
         "mainEntityOfPage": SITE + path, "inLanguage": "en", "image": SITE + f"assets/og/{pg['og']}.jpg", "isAccessibleForFree": True}
    return d

def body_items(items):
    h = []
    for kind, val in items:
        if kind == "p": h.append(f"<p>{P(val)}</p>")
        elif kind == "note": h.append(f'<p class="note">{P(val)}</p>')
        elif kind in ("ul", "ol"): h.append(f"<{kind}>" + "".join(f"<li>{P(x)}</li>" for x in val) + f"</{kind}>")
        elif kind == "table":
            th = "".join(f'<th scope="col">{P(c)}</th>' for c in val["head"])
            rows = "".join("<tr>" + "".join(f"<td>{P(c)}</td>" for c in r) + "</tr>" for r in val["rows"])
            h.append(f'<div class="tbl"><table><thead><tr>{th}</tr></thead><tbody>{rows}</tbody></table></div>')
        elif kind == "html": h.append(val)
    return "".join(h)

def facts_html(facts, label="Key facts"):
    rows = "".join(f'<tr><th scope="row">{P(k)}</th><td>{P(v)}</td></tr>' for k, v in facts)
    return f'<div class="kf-box"><p class="kf-k">{label}</p><table class="kf"><tbody>{rows}</tbody></table></div>'

def toc_html(sections, faq=True, sources=True):
    li = "".join(f'<li><a href="#{s["id"]}">{P(s["h2"])}</a></li>' for s in sections)
    if faq: li += '<li><a href="#faq">Questions</a></li>'
    if sources: li += '<li><a href="#sources">Sources</a></li>'
    return f'<nav class="toc" aria-label="On this page"><b>On this page</b><ul>{li}</ul></nav>'

def faq_html(faq):
    return "".join(f'<details{" open" if i == 0 else ""}><summary>{P(q)}<i class="pm" aria-hidden="true"></i></summary><div class="ans"><p>{P(a)}</p></div></details>'
                   for i, (q, a) in enumerate(faq))

def sources_html(keys):
    return '<section class="sec sources" id="sources"><h2>Sources</h2><ol>' + "".join(
        f'<li><a href="{S[k][1]}" target="_blank" rel="noopener">{S[k][0]}</a></li>' for k in keys) + "</ol></section>"

NINETY_TOOL = '''<div class="ninety" data-ninety><h3>Check your 90-day deadline</h3>
<label for="n-date">Date the activity was registered</label><input type="date" id="n-date">
<div class="ninety-out"><div><span>Licence needed by</span><b data-n-due>Add a date</b></div><div><span>Days left</span><b data-n-left>Add a date</b></div></div>
<p class="ninety-warn" data-n-warn hidden></p></div>'''

OFFICE_TOOL = '''<div class="ninety officecheck" data-officecheck><h3>Check your office against Balady's minimums</h3>
<label for="oc-type">Office type</label>
<select id="oc-type"><option value="">Choose the type of office</option><option value="external">Office on a commercial street</option><option value="partitioned">Office partitioned in an office or commercial building</option><option value="incubator">Closed office in a business incubator</option><option value="addon">Office as an add-on activity or kiosk</option><option value="standalone">Office in its own standalone building</option><option value="shared">Shared desk or address only</option></select>
<div class="oc-row"><div><label for="oc-area">Area in m²</label><input type="number" id="oc-area" min="0" step="0.5" inputmode="decimal" placeholder="e.g. 20"></div><div data-oc-side-wrap hidden><label for="oc-side">Shorter side in m</label><input type="number" id="oc-side" min="0" step="0.1" inputmode="decimal" placeholder="e.g. 4"></div></div>
<div class="oc-out" data-oc-out aria-live="polite"><b data-oc-verdict>Choose a type and enter the area</b><p data-oc-note></p></div></div>'''

def aside(base):
    return f'''<aside class="doc-side">{lead_form("start", "stack", "CR or MISA number", "e.g. 7012345678")}
<div class="side-price"><div><b>SAR 3,375</b>a month, paid yearly</div><a href="{H(base)}#prices">See prices</a></div></aside>'''

def hero_html(base, crumbs, eyebrow, h1a, h1b, short, extra_top="", cta=""):
    return f'''
<section class="doc-hero"><div class="wrap">
<nav class="crumbs" aria-label="Breadcrumb">{crumbs_html(base, crumbs)}</nav>
{extra_top}<span class="eyebrow">{eyebrow}</span>
<h1>{h1a}<br><span class="soft">{h1b}</span></h1>
<div class="answer"><span class="answer-k">Short answer</span><p>{short}</p></div>{cta}
<p class="meta"><span>{P(UPDATED)}</span><span aria-hidden="true">·</span><span>Desk Pink</span></p>
</div></section>'''

def card(base, href, title, blurb, flag=None):
    fl = f'<img src="{base}assets/img/flag-{flag}.svg" alt="" width="32" height="32">' if flag else ""
    return f'''<a class="rel-card{" has-flag" if flag else ""}" href="{H(base, href)}"><div><h3>{fl}{title}</h3><p>{blurb}</p></div><span class="go">Read the guide {ARROW}</span></a>'''

BY_PATH = {g["path"]: g for g in GUIDES}
BY_PATH[GLOSSARY["path"]] = GLOSSARY
QIWA_PATH = "guides/qiwa-economic-activity-license/"
BY_PATH[QIWA_PATH] = {"crumb": L("Qiwa licence notice", "إشعار قوى عن الرخصة البلدية"),
                      "desc": L("Got the Qiwa “Economic Activity License” notice? What it means, how the exception countdown works and how to get the Balady licence from abroad.",
                                "وصلك إشعار قوى «رخصة النشاط الاقتصادي»؟ ماذا يعني، وكيف تعمل مهلة الاستثناء، وكيف تحصل على رخصة بلدي وأنت خارج السعودية.")}

def related_html(base, paths, title="Related guides"):
    cards = []
    for p in paths:
        if p == "abroad/":
            cards.append(card(base, p, "From abroad", ABROAD["desc"]))
            continue
        g = BY_PATH[p]
        cards.append(card(base, p, P(g["crumb"]), P(g["desc"])))
    return f'<section class="related"><div class="wrap"><span class="eyebrow">{title}</span><div class="rel-grid">{"".join(cards)}</div></div></section>'

def write(path, html):
    os.makedirs(f"{OUT}/{path}", exist_ok=True)
    open(f"{OUT}/{path}index.html", "w").write(html)

def md_url(path):
    """Markdown copy of a page, for AI readers: /answers/what-is-ejar/ -> /answers/what-is-ejar.md"""
    return SITE + path.rstrip("/") + ".md"

def qlist_html(base, slugs, blurb=False):
    items = []
    for s in slugs:
        a = ANS[s]
        small = f"<small>{first_sentence(a)}</small>" if blurb else ""
        items.append(f'<li><a href="{H(base, "answers/" + s + "/")}"><span>{P(a["q"])}{small}</span>{ARROW}</a></li>')
    return f'<ul class="qlist">{"".join(items)}</ul>'

def first_sentence(a):
    """Opening of an answer for lists: the first sentence, or the first two when the first is just 'Yes.' or 'No.'."""
    def cut(t):
        parts = t.split(". ")
        out = parts[0] + "."
        if len(out) < 40 and len(parts) > 1: out += " " + parts[1] + "."
        return out.replace("..", ".")
    en, ar = a["a"]
    return P((cut(en), cut(ar)))

def page_shell(path, title, desc, og, graph, has_ar, content, base, final_title=("Get your Ejar address", "before day 90."), md=True, wa_first=False, dates=(PUBLISHED, MODIFIED)):
    pairs = [("en", path), ("ar", "ar/" + path), ("x-default", path)] if has_ar else []
    ld = {"@context": "https://schema.org", "@graph": graph}
    meta = f'\n<meta property="article:published_time" content="{dates[0]}">\n<meta property="article:modified_time" content="{dates[1]}">'
    if md: meta += f'\n<link rel="alternate" type="text/markdown" href="{md_url(path)}">'
    html = head("sa", base, title, desc, path, ld, pairs=pairs, og=f"assets/og/{og}.jpg", ogtype="article", extra_meta=meta)
    html += header("sa", base, nav(base), path if has_ar else "")
    html += content
    html += final("start-2", "CR or MISA number", "e.g. 7012345678", base, final_title[0], final_title[1], num="")
    html += footer("sa", base, wa_first=wa_first)
    write(path, html)
    if has_ar: AR_PATHS.append(path)
    return html

# ------------------------------------------------------------------------------------------
def build_guide(g):
    path, base = g["path"], base_of(g["path"])
    crumbs = [("Home", "")] + ([("Guides", "guides/")] if path.startswith("guides/") else []) + [(P(g["crumb"]), None)]
    secs = "".join(f'<section class="sec" id="{s["id"]}"><h2>{P(s["h2"])}</h2>{body_items(s["body"])}</section>' for s in g["sections"])
    tool = OFFICE_TOOL if g.get("tool") == "office" else NINETY_TOOL if g.get("tool") else ""
    quick = ""
    if g["slug"] in GUIDE_ANSWERS:
        quick = (f'<section class="sec" id="quick"><h2>Quick answers</h2>{qlist_html(base, GUIDE_ANSWERS[g["slug"]])}'
                 f'<div class="cta-row"><a class="btn ghost" href="{H(base, "answers/")}">See all answers</a></div></section>')
    content = hero_html(base, crumbs, P(g["eyebrow"]), P(g["h1a"]), P(g["h1b"]), P(g["short"])) + f'''
<section class="doc"><div class="wrap doc-grid">
<article class="prose">{facts_html(g["facts"])}{tool}{toc_html(g["sections"])}{secs}
<section class="sec" id="faq"><h2>Questions</h2><div class="qa">{faq_html(g["faq"])}</div></section>
{quick}{sources_html(g["sources"])}</article>
{aside(base)}
</div></section>
{related_html(base, g["related"])}'''
    graph = [article_ld(g, path), ORG, crumbs_ld(crumbs, path), faq_ld(g["faq"], path)]
    howto = next((s for s in g["sections"] if s["id"] in ("how", "do")), None)
    if howto:
        steps = next(v for k, v in howto["body"] if k == "ol")
        graph.append({"@type": "HowTo", "@id": SITE + path + "#howto", "name": P(howto["h2"]),
                      "step": [{"@type": "HowToStep", "position": i + 1, "text": P(t)} for i, t in enumerate(steps)]})
    page_shell(path, P(g["title"]), P(g["desc"]), g["og"], graph, True, content, base)
    REGISTRY.append({"path": path, "title": P(g["title"]), "desc": P(g["desc"]), "ar": True, "kind": "guide", "data": g, "prio": "0.9" if g["slug"] in ("ejar-requirement", "90-day-activity-licence-rule") else "0.8"})

def build_glossary():
    g = GLOSSARY; path, base = g["path"], base_of(g["path"])
    crumbs = [("Home", ""), ("Guides", "guides/"), (P(g["crumb"]), None)]
    terms = "".join(f'<div id="{k}"><dt>{P(t)}</dt><dd>{P(d)}</dd></div>' for k, t, d in g["terms"])
    content = hero_html(base, crumbs, P(g["eyebrow"]), P(g["h1a"]), P(g["h1b"]), P(g["short"])) + f'''
<section class="doc"><div class="wrap doc-grid">
<article class="prose"><dl class="terms">{terms}</dl>{sources_html(g["sources"])}</article>
{aside(base)}
</div></section>
{related_html(base, ["ejar-requirement/", "guides/90-day-activity-licence-rule/", "guides/national-address/"])}'''
    url = SITE + path
    graph = [{"@type": "DefinedTermSet", "@id": url + "#terms", "name": P(g["title"]), "description": P(g["desc"]), "inLanguage": "en",
              "hasDefinedTerm": [{"@type": "DefinedTerm", "@id": url + "#" + k, "name": P(t), "description": P(d), "inDefinedTermSet": url + "#terms"} for k, t, d in g["terms"]]},
             ORG, crumbs_ld(crumbs, path)]
    page_shell(path, P(g["title"]), P(g["desc"]), g["og"], graph, True, content, base)
    REGISTRY.append({"path": path, "title": P(g["title"]), "desc": P(g["desc"]), "ar": True, "kind": "glossary", "data": g, "prio": "0.6"})

def build_guides_index():
    g = GUIDES_INDEX; path, base = g["path"], base_of(g["path"])
    crumbs = [("Home", ""), (P(g["crumb"]), None)]
    cards = "".join(card(base, x["path"], P(x["crumb"]), P(x["desc"])) for x in GUIDES) + card(base, GLOSSARY["path"], P(GLOSSARY["crumb"]), P(GLOSSARY["desc"])) + card(base, "abroad/", "From abroad", ABROAD["desc"])
    content = hero_html(base, crumbs, P(g["eyebrow"]), P(g["h1a"]), P(g["h1b"]), P(g["short"])) + f'''
<section class="related" style="padding-top:clamp(20px,3vw,40px)"><div class="wrap"><div class="rel-grid">{cards}</div></div></section>'''
    url = SITE + path
    graph = [{"@type": "CollectionPage", "@id": url + "#page", "name": P(g["title"]), "description": P(g["desc"]), "url": url, "inLanguage": "en",
              "mainEntity": {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": SITE + x["path"], "name": P(x["crumb"])} for i, x in enumerate(GUIDES)]}},
             ORG, crumbs_ld(crumbs, path)]
    page_shell(path, P(g["title"]), P(g["desc"]), g["og"], graph, True, content, base)
    REGISTRY.append({"path": path, "title": P(g["title"]), "desc": P(g["desc"]), "ar": True, "kind": "index", "prio": "0.7"})

# ------------------------------------------------------------------------------------------
# Answers: one page per question, plus the hub
OFFER_H = "Get a Balady-ready office with Desk Pink"
OFFER_P = ("Balady-Ready Office in Riyadh: SAR 40,500 a year (SAR 3,375 a month) or SAR 10,650 a quarter, plus 15% VAT. "
           "You get a real office that meets Balady's minimum requirements, an Ejar contract in your company's name and the premises documents for Balady and the national address. We reply within 24 hours on WhatsApp.")

def trim(t, n=158):
    if len(t) <= n: return t
    cut = t[:n].rsplit(" ", 1)[0].rstrip(",;:،")
    return cut + "…"

MONTHS = (("January", "يناير"), ("February", "فبراير"), ("March", "مارس"), ("April", "أبريل"), ("May", "مايو"), ("June", "يونيو"),
          ("July", "يوليو"), ("August", "أغسطس"), ("September", "سبتمبر"), ("October", "أكتوبر"), ("November", "نوفمبر"), ("December", "ديسمبر"))

def answer_updated(a):
    """The "Updated ..." line for an answer: its own date if it has one, else the site-wide date."""
    if not a.get("date"): return UPDATED
    y, m, d = (int(x) for x in a["date"].split("-"))
    return (f"Updated {d} {MONTHS[m - 1][0]} {y}", f"آخر تحديث: {d} {MONTHS[m - 1][1]} {y}")

def build_answer(a):
    path = f"answers/{a['slug']}/"; base = base_of(path)
    q = P(a["q"]); ans = P(a["a"])
    lab, _ = CLUSTER[a["c"]]
    crumbs = [("Home", ""), ("Answers", "answers/"), (q, None)]
    t = a.get("t", a["q"])  # a shorter title for search results, where the question is long
    pub = mod = a.get("date") or None  # answers added after the first batch carry their own date
    pub, mod = (pub or PUBLISHED), (mod or MODIFIED)
    upd = answer_updated(a)
    title = P((t[0] + " | Desk Pink", t[1] + " | ديسك بينك"))
    desc = P((trim(a["a"][0]), trim(a["a"][1])))
    body = ""
    if a.get("body"):
        body = f'<section class="sec" id="detail"><h2>In more detail</h2>{body_items(a["body"])}</section>'
    btns = ""
    if a.get("cta"):
        btns += f'<a class="btn" href="{H(base, a["cta"][1])}">{P(a["cta"][0])} {ARROW}</a>'
    btns += f'<a class="btn{" ghost" if a.get("cta") else ""}" href="{H(base)}#prices">See prices</a>'
    content = f'''
<section class="doc-hero"><div class="wrap">
<nav class="crumbs" aria-label="Breadcrumb">{crumbs_html(base, crumbs)}</nav>
<span class="eyebrow">{P(lab)}</span>
<h1 class="q">{q}</h1>
<div class="answer"><span class="answer-k">Short answer</span><p>{ans}</p></div>
<p class="meta"><span>{P(upd)}</span><span aria-hidden="true">·</span><span>Desk Pink</span></p>
</div></section>
<section class="doc"><div class="wrap doc-grid">
<article class="prose">{facts_html(a["facts"])}{body}
<section class="sec offer" id="next"><h2>{OFFER_H}</h2><p>{OFFER_P}</p><div class="cta-row">{btns}</div></section>
<section class="sec" id="related"><h2>Related questions</h2>{qlist_html(base, a["rel"])}
<div class="cta-row"><a class="btn ghost" href="{H(base, "answers/")}">All answers</a></div></section>
{sources_html(a["src"])}</article>
{aside(base)}
</div></section>'''
    url = SITE + path
    graph = [
        {"@type": "WebPage", "@id": url + "#page", "url": url, "name": title, "description": desc, "inLanguage": "en",
         "datePublished": pub, "dateModified": mod, "isPartOf": {"@id": SITE + "#website"}, "breadcrumb": {"@id": url + "#breadcrumb"},
         "about": {"@id": SITE + "#balady-ready-office"}, "publisher": {"@id": SITE + "#org"},
         "speakable": {"@type": "SpeakableSpecification", "cssSelector": [".doc-hero h1", ".answer p"]}},
        {"@type": "Article", "@id": url + "#article", "headline": q, "description": desc, "datePublished": pub, "dateModified": mod,
         "author": {"@id": SITE + "#org"}, "publisher": {"@id": SITE + "#org"}, "mainEntityOfPage": url, "inLanguage": "en",
         "image": SITE + f"assets/og/answers-{a['c']}.jpg", "isAccessibleForFree": True, "articleSection": P(lab),
         "citation": [S[k][1] for k in a["src"]]},
        {"@type": "FAQPage", "@id": url + "#faq", "mainEntity": [{"@type": "Question", "name": q, "dateCreated": pub,
            "acceptedAnswer": {"@type": "Answer", "text": ans, "dateCreated": pub, "url": url, "author": {"@id": SITE + "#org"}}}]},
        ORG, crumbs_ld(crumbs, path)]
    page_shell(path, title, desc, f"answers-{a['c']}", graph, True, content, base, dates=(pub, mod))
    REGISTRY.append({"path": path, "title": title, "desc": desc, "ar": True, "kind": "answer", "data": a, "prio": "0.7"})

def build_answers_hub():
    g = HUB; path, base = g["path"], base_of(g["path"])
    crumbs = [("Home", ""), (P(g["crumb"]), None)]
    secs = ""
    for k, lab, intro in CLUSTERS:
        slugs = [a["slug"] for a in ANSWERS if a["c"] == k]
        secs += f'<section class="sec qhub-sec" id="{k}"><h2>{P(lab)}</h2><p>{P(intro)}</p>{qlist_html(base, slugs, blurb=True)}</section>'
    toc = "".join(f'<li><a href="#{k}">{P(lab)}</a></li>' for k, lab, _ in CLUSTERS)
    content = hero_html(base, crumbs, P(g["eyebrow"]), P(g["h1a"]), P(g["h1b"]), P(g["short"])) + f'''
<section class="doc"><div class="wrap doc-grid">
<article class="prose"><nav class="toc" aria-label="On this page"><b>On this page</b><ul>{toc}</ul></nav>{secs}</article>
{aside(base)}
</div></section>
{related_html(base, ["ejar-requirement/", "guides/90-day-activity-licence-rule/", "abroad/"])}'''
    url = SITE + path
    graph = [{"@type": "CollectionPage", "@id": url + "#page", "name": P(g["title"]), "description": P(g["desc"]), "url": url, "inLanguage": "en",
              "dateModified": MODIFIED, "isPartOf": {"@id": SITE + "#website"},
              "mainEntity": {"@type": "ItemList", "numberOfItems": len(ANSWERS), "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": SITE + "answers/" + a["slug"] + "/", "name": P(a["q"])} for i, a in enumerate(ANSWERS)]}},
             {"@type": "FAQPage", "@id": url + "#faq", "mainEntity": [{"@type": "Question", "name": P(a["q"]), "acceptedAnswer": {"@type": "Answer", "text": P(a["a"]), "url": SITE + "answers/" + a["slug"] + "/"}} for a in ANSWERS]},
             ORG, crumbs_ld(crumbs, path)]
    page_shell(path, P(g["title"]), P(g["desc"]), g["og"], graph, True, content, base)
    REGISTRY.append({"path": path, "title": P(g["title"]), "desc": P(g["desc"]), "ar": True, "kind": "answers", "prio": "0.9"})

# ------------------------------------------------------------------------------------------
PRIVACY = {
    "title": L("Privacy | Desk Pink", "الخصوصية | ديسك بينك"),
    "desc": L("How Desk Pink handles the details you send us and the analytics we use on deskpink.com.", "كيف تتعامل ديسك بينك مع البيانات التي ترسلها والتحليلات المستخدمة في deskpink.com."),
    "h1a": L("Privacy,", "الخصوصية،"), "h1b": L("in plain words.", "بكلمات واضحة."),
    "short": L("We only use the details you choose to send us to reply to you, and we measure visits to improve the site. You can decline analytics at any time.",
               "نستخدم البيانات التي تختار إرسالها فقط للرد عليك، ونقيس الزيارات لتحسين الموقع، ويمكنك رفض التحليلات في أي وقت."),
    "sections": [
        {"id": "send", "h2": L("What you send us", "ما ترسله إلينا"), "body": [
            ("p", L("The forms on this site prepare a WhatsApp message or an email with your details. Nothing is sent until you press send in WhatsApp or your email app. We use those details only to reply and to prepare your contract.",
                    "تجهّز النماذج في هذا الموقع رسالة واتساب أو بريداً إلكترونياً ببياناتك، ولا يُرسل شيء حتى تضغط إرسال في واتساب أو تطبيق البريد. ونستخدم هذه البيانات فقط للرد عليك وتجهيز عقدك.")),
            ("p", L("If you ask us to reply by email, the details you type (your email, CR or MISA number, activity and any date you enter) are sent straight to sales@deskpink.com, and we email you a copy. We keep them only as long as we need to reply and to prepare your contract. To have them deleted, email sales@deskpink.com.",
                    "إذا طلبت الرد بالبريد الإلكتروني، تُرسل البيانات التي تكتبها (بريدك ورقم السجل التجاري أو ميسا والنشاط وأي تاريخ تدخله) مباشرة إلى sales@deskpink.com، ونرسل لك نسخة منها. ونحتفظ بها فقط للمدة اللازمة للرد عليك وتجهيز عقدك، ولحذفها راسلنا على sales@deskpink.com.")),
        ]},
        {"id": "analytics", "h2": L("Analytics", "التحليلات"), "body": [
            ("p", L("We use Google Analytics, Microsoft Clarity and Vercel Web Analytics to count visits, see which pages help, and find what is hard to use. Clarity can record anonymised clicks and scrolling. These tools may set cookies.",
                    "نستخدم Google Analytics وMicrosoft Clarity وVercel Web Analytics لعدّ الزيارات ومعرفة الصفحات المفيدة واكتشاف ما يصعب استخدامه، وقد يسجّل Clarity النقرات والتمرير دون هوية. وقد تضع هذه الأدوات ملفات تعريف ارتباط.")),
            ("p", L("We run Google Ads. When you arrive from an ad, we keep the ad's click reference with your enquiry so we know which ads help people, and Google Ads may set cookies to measure this.",
                    "نعلن عبر إعلانات Google، وعندما تصل من إعلان نحتفظ بمرجع النقرة مع استفسارك لنعرف الإعلانات المفيدة، وقد تضع إعلانات Google ملفات تعريف ارتباط لقياس ذلك.")),
            ("p", L("When you tap a WhatsApp button, we note the page, where your visit came from, your approximate city and your type of device, and send that to our sales inbox so we can answer you properly. We don't have your phone number until you message us.",
                    "عند الضغط على زر واتساب، نسجّل الصفحة ومصدر زيارتك ومدينتك التقريبية ونوع جهازك، ونرسلها إلى بريد المبيعات لدينا حتى نردّ عليك بشكل أفضل. لا يصلنا رقم جوالك إلا بعد أن تراسلنا.")),
            ("p", L("Visitors in Europe are asked first. Anyone can clear cookies in their browser to reset the choice.",
                    "نسأل الزوار في أوروبا أولاً، ويمكن لأي شخص مسح ملفات تعريف الارتباط من متصفحه لإعادة الاختيار.")),
        ]},
        {"id": "contact", "h2": L("Contact", "التواصل"), "body": [
            ("p", L("Desk Pink is operated by Unwan Corp Company, Saudi CR 7055719954, DotGo Space, near Kingdom Tower, Olaya Street, Riyadh 12214, Saudi Arabia.",
                    "تُدار ديسك بينك من قبل Unwan Corp Company، السجل التجاري السعودي 7055719954، DotGo Space، بالقرب من برج المملكة، شارع العليا، الرياض 12214، المملكة العربية السعودية.")),
            ("p", L("Questions about your data: sales@deskpink.com", "للاستفسار عن بياناتك: sales@deskpink.com")),
        ]},
    ],
}

def build_privacy():
    path, base = "privacy/", "../"
    g = PRIVACY
    crumbs = [("Home", ""), ("Privacy", None)]
    secs = "".join(f'<section class="sec" id="{s["id"]}"><h2>{P(s["h2"])}</h2>{body_items(s["body"])}</section>' for s in g["sections"])
    content = hero_html(base, crumbs, "Privacy", P(g["h1a"]), P(g["h1b"]), P(g["short"])) + f'''
<section class="doc"><div class="wrap doc-grid"><article class="prose">{secs}</article>{aside(base)}</div></section>'''
    graph = [{"@type": "WebPage", "@id": SITE + path + "#page", "name": P(g["title"]), "url": SITE + path}, ORG]
    page_shell(path, P(g["title"]), P(g["desc"]), "ejar", graph, True, content, base, md=False)
    REGISTRY.append({"path": path, "title": P(g["title"]), "desc": P(g["desc"]), "ar": True, "kind": "privacy", "prio": "0.2"})

# ------------------------------------------------------------------------------------------
# About: who Desk Pink is, what it offers and how the guides are written
ABOUT = {
    "title": L("About Desk Pink | Balady-ready offices with Ejar contracts", "عن ديسك بينك | مكاتب جاهزة لبلدي بعقود إيجار"),
    "desc": L("Desk Pink gives companies a real office in Riyadh that meets Balady's minimum requirements, with an Ejar contract in the company's name. What we do, prices and how we write our guides.",
              "تمنح ديسك بينك الشركات مكتباً حقيقياً في الرياض يستوفي الحد الأدنى لاشتراطات بلدي، مع عقد إيجار باسم الشركة. ما نقدمه والأسعار وكيف نكتب أدلتنا."),
    "h1a": L("About Desk Pink,", "عن ديسك بينك،"), "h1b": L("in plain words.", "بكلمات واضحة."),
    "short": L("Desk Pink gives companies a real office in Riyadh that meets Balady's minimum requirements, with an Ejar contract in the company's name and the premises documents for Balady and the national address. We reply within 24 hours, in English or Arabic.",
               "تمنح ديسك بينك الشركات مكتباً حقيقياً في الرياض يستوفي الحد الأدنى لاشتراطات بلدي، مع عقد إيجار باسم الشركة ومستندات المقر لبلدي والعنوان الوطني، ونرد خلال 24 ساعة بالعربية أو الإنجليزية."),
    "facts": [(L("What we offer", "ما نقدمه"), L("Balady-Ready Office and Dedicated Office", "المكتب الجاهز لبلدي والمكتب المخصّص")),
              (L("Where", "أين"), L("Riyadh, Saudi Arabia", "الرياض، المملكة العربية السعودية")),
              (L("Lease", "العقد"), L("Ejar-registered, in your company's name", "موثق على إيجار، باسم شركتك")),
              (L("Languages", "اللغات"), L("English and Arabic", "العربية والإنجليزية")),
              (L("Reply time", "مدة الرد"), L("Within 24 hours", "خلال 24 ساعة")),
              (L("Company", "الشركة"), L("Unwan Corp Company, Saudi CR 7055719954", "Unwan Corp Company، السجل التجاري السعودي 7055719954")),
              (L("Registered address", "العنوان المسجل"), L("DotGo Space, near Kingdom Tower, Olaya Street, Riyadh 12214", "DotGo Space، بالقرب من برج المملكة، شارع العليا، الرياض 12214"))],
    "sections": [
        {"id": "what", "h2": L("What we do", "ما نقدمه"), "body": [
            ("p", L("Every CR activity that needs a licence must be licensed within 90 days. For office activities that licence is usually Balady, and Balady needs a commercial lease registered on Ejar for an office that meets its minimum requirements. We provide that office and that lease.",
                    "يجب ترخيص كل نشاط في السجل التجاري يتطلب ترخيصاً خلال 90 يوماً، والترخيص للأنشطة المكتبية يكون عادةً من بلدي، وبلدي تتطلب عقد إيجار تجارياً موثقاً على إيجار لمكتب يستوفي الحد الأدنى لاشتراطاتها. ونحن نوفر هذا المكتب وهذا العقد.")),
            ("p", L("We are not a virtual office that sells an address alone. The office is real, and the Ejar contract names it.",
                    "لسنا مكتباً افتراضياً يبيع عنواناً فقط، فالمكتب حقيقي وعقد الإيجار يحدده.")),
        ]},
        {"id": "who", "h2": L("Who it is for", "لمن هذه الخدمة"), "body": [
            ("ul", [L("Companies with a Saudi CR that need a Balady licence for an office activity.", "الشركات ذات السجل التجاري السعودي التي تحتاج رخصة بلدي لنشاط مكتبي."),
                    L("Foreign-owned companies with a MISA licence that need a registered address.", "الشركات الأجنبية الحاصلة على ترخيص ميسا وتحتاج عنواناً موثقاً."),
                    L("Founders who run their Saudi company from abroad.", "رواد الأعمال الذين يديرون شركتهم السعودية من الخارج.")]),
        ]},
        {"id": "how", "h2": L("How it works", "كيف تعمل الخدمة"), "body": [
            ("ol", [L("Message us on WhatsApp or send the form. We reply within 24 hours, in English or Arabic.", "راسلنا عبر واتساب أو أرسل النموذج، ونرد خلال 24 ساعة بالعربية أو الإنجليزية."),
                    L("Choose the Balady-Ready Office or the Dedicated Office, paid yearly or quarterly.", "اختر المكتب الجاهز لبلدي أو المكتب المخصّص، بدفع سنوي أو ربع سنوي."),
                    L("Send your company documents by email or WhatsApp.", "أرسل مستندات شركتك بالبريد الإلكتروني أو واتساب."),
                    L("Sign the agreement and pay the first instalment online.", "وقّع الاتفاقية وادفع الدفعة الأولى إلكترونياً."),
                    L("We submit the Ejar contract. Once your company approves it, it is registered, and your licensing provider uses our premises documents for Balady and your national address.", "نقدّم عقد الإيجار، وبعد موافقة شركتك عليه يُوثَّق، ويستخدم مزوّد الترخيص لديك مستندات المقر لبلدي والعنوان الوطني.")]),
        ]},
        {"id": "prices", "h2": L("Prices", "الأسعار"), "body": [
            ("ul", [L("Balady-Ready Office: SAR 40,500 a year (SAR 3,375 a month), or SAR 10,650 a quarter.", "المكتب الجاهز لبلدي: 40,500 ر.س سنوياً (3,375 ر.س شهرياً)، أو 10,650 ر.س ربع سنوياً."),
                    L("Dedicated Office: SAR 72,900 a year, or SAR 19,200 a quarter.", "المكتب المخصّص: 72,900 ر.س سنوياً، أو 19,200 ر.س ربع سنوياً."),
                    L("All prices exclude 15% VAT.", "جميع الأسعار لا تشمل ضريبة القيمة المضافة 15%.")]),
            ("p", L("Government fees, the Balady filing itself, accounting and GRO work are outside the fee and arranged separately, usually through your licensing provider.",
                    "الرسوم الحكومية وتقديم طلب بلدي نفسه والمحاسبة وأعمال التعقيب خارج الرسوم، وتُرتَّب بشكل منفصل عادةً عبر مزوّد الترخيص لديك.")),
        ]},
        {"id": "guides", "h2": L("How we write our guides", "كيف نكتب أدلتنا"), "body": [
            ("p", L("Our guides and answers explain Saudi rules on the CR, Ejar, Balady and the national address. Each one links to its sources, such as the Ministry of Commerce, the Ministry of Municipalities and Housing, Ejar, Balady and Saudi newspapers, and shows the date it was last checked.",
                    "تشرح أدلتنا وإجاباتنا الأنظمة السعودية الخاصة بالسجل التجاري وإيجار وبلدي والعنوان الوطني، وكل منها يربط بمصادره، مثل وزارة التجارة ووزارة البلديات والإسكان وإيجار وبلدي والصحف السعودية، ويُظهر تاريخ آخر مراجعة.")),
            ("p", L("They are general information, not legal advice. Rules change, so check the official source for your case. If you spot something out of date, email sales@deskpink.com and we will correct it.",
                    "وهي معلومات عامة وليست استشارة قانونية. والأنظمة تتغير، فتحقق من المصدر الرسمي لحالتك. وإذا لاحظت معلومة قديمة فراسلنا على sales@deskpink.com وسنصححها.")),
        ]},
        {"id": "contact", "h2": L("Contact", "التواصل"), "body": [
            ("ul", [L("WhatsApp: +966 55 615 1249", "واتساب: +966 55 615 1249"),
                    L("Email: sales@deskpink.com", "البريد الإلكتروني: sales@deskpink.com"),
                    L("Riyadh, Saudi Arabia", "الرياض، المملكة العربية السعودية")]),
        ]},
    ],
}

def build_about():
    path, base = "about/", "../"
    g = ABOUT
    crumbs = [("Home", ""), ("About", None)]
    secs = "".join(f'<section class="sec" id="{s["id"]}"><h2>{P(s["h2"])}</h2>{body_items(s["body"])}</section>' for s in g["sections"])
    content = (hero_html(base, crumbs, "About", P(g["h1a"]), P(g["h1b"]), P(g["short"]))
               + '\n<section class="doc"><div class="wrap doc-grid"><article class="prose">'
               + facts_html(g["facts"]) + toc_html(g["sections"], faq=False, sources=False) + secs
               + '</article>' + aside(base) + '</div></section>')
    graph = [{"@type": "AboutPage", "@id": SITE + path + "#page", "name": P(g["title"]), "description": P(g["desc"]), "url": SITE + path,
              "inLanguage": "en", "about": {"@id": SITE + "#org"}, "mainEntity": {"@id": SITE + "#org"}, "dateModified": MODIFIED},
             ORG, crumbs_ld(crumbs, path)]
    page_shell(path, P(g["title"]), P(g["desc"]), "guides", graph, True, content, base, md=False)
    REGISTRY.append({"path": path, "title": P(g["title"]), "desc": P(g["desc"]), "ar": True, "kind": "about", "prio": "0.6"})

# ------------------------------------------------------------------------------------------
# Founders abroad (English only)
STEPS_ABROAD = [
    "Message us on WhatsApp or send the form. We reply within 24 hours, in English or Arabic.",
    "Choose the Balady-Ready Office or the Dedicated Office, paid yearly or quarterly.",
    "Send the five documents by email or WhatsApp: CR or MISA certificate, articles of association, IDs, an authorisation letter and a short activity description.",
    "Sign the agreement and pay the first instalment online.",
    "We submit the Ejar contract and confirm who approves it for your company. Once approved, it is registered.",
    "Your licensing provider uses our premises documents for Balady and your national address.",
]
WHY_ABROAD = [
    "The Ministry of Commerce reminded businesses on 2 November 2026 that every licensable activity on a CR must be licensed within 90 days of being registered, or it is removed.",
    "For office-type activities that licence is usually the Balady municipal licence, and Balady needs a commercial lease registered on Ejar. The same contract backs your company's national address.",
]
COUNTRY_FLAGS = {"uk": "gb", "uae": "ae", "usa": "us", "india": "in", "pakistan": "pk", "egypt": "eg"}
COUNTRY_TITLE = {"uk": "United Kingdom", "uae": "United Arab Emirates", "usa": "United States", "india": "India", "pakistan": "Pakistan", "egypt": "Egypt"}

# ------------------------------------------------------------------------------------------
# Google Ads landing pages (English only, not indexed): /uk/ and /ae/.
# Same opening as the homepage; the card asks the one question that matters: is the company covered yet?
LANDINGS = {
    "uk": {"path": "uk/", "hl": "en-GB", "og": "assets/og/abroad-uk.jpg", "first": "email", "where": "the UK",
           "title": "Is your Saudi CR safe from the fine? Ejar office for Balady | Desk Pink"},
    "ae": {"path": "ae/", "hl": "en-AE", "og": "assets/og/abroad-uae.jpg", "first": "whatsapp", "where": "the UAE",
           "title": "Is your Saudi CR safe from the fine? Ejar office for Balady | Desk Pink"},
}

def build_landing(code):
    L_ = LANDINGS[code]; path, base = L_["path"], "../"
    from gen import icon, hero as home_hero, proof as home_proof, phone_field
    MAILI, CHATI = icon("mail", 18, "currentColor", 1.6), icon("chat", 18, "currentColor", 1.6)
    desc = ("Every activity on a Saudi CR that needs a licence must be licensed within 90 days, and Balady needs an Ejar-registered office. "
            "Check in 10 seconds, then get an Ejar office in your company's name, fully online.")
    seg = lambda q: (f'<div class="seg" role="group" data-q="{q}">'
                     '<button type="button" data-a="yes">Yes</button><button type="button" data-a="no">Not yet</button><button type="button" data-a="unsure">Not sure</button></div>')
    mail_btn = f'<button type="button" class="btn{" pink" if L_["first"] == "email" else ""}" data-chk-mail>{MAILI}Email us</button>'
    wa_btn = f'<a class="btn wa" href="#" data-chk-wa target="_blank" rel="noopener">{WA_FLOAT}WhatsApp us</a>'
    ctas = mail_btn + wa_btn if L_["first"] == "email" else wa_btn + mail_btn
    card = f"""
<form class="lead-form stack hero-form chk-card uk-form" id="start" data-uk-form data-chk data-market="{code}" novalidate>
  <div class="fh"><div><h3>Have you done both?</h3><p>Two taps. Then reach us your way.</p></div><div class="badge24" aria-hidden="true"><b>24h</b><span>reply</span></div></div>
  <div class="chk-q"><p><b>1</b><span>Office lease registered on Ejar in your company’s name</span></p>{seg("ejar")}</div>
  <div class="chk-q"><p><b>2</b><span>Balady licence for each activity on your CR</span></p>{seg("balady")}</div>
  <div class="chk-q chk-date"><label for="{code}-date"><b>3</b><span>Date the activity was added to your CR <i>(optional)</i></span></label><input id="{code}-date" type="date" data-f="activityDate" data-uk-date></div>
  <div class="chk-res" data-chk-res hidden aria-live="polite"></div>
  {phone_field(code, {"uk": "+44", "ae": "+971"}.get(code, "+966"))}
  <div class="chk-cta">{ctas}</div>
  <div class="chk-mail" data-chk-mailrow hidden>
    <div class="field"><label for="{code}-email">Work email</label><input id="{code}-email" type="email" data-f="email" autocomplete="email" placeholder="you@company.com"><div class="err">Add a valid email.</div></div>
    <div class="two"><div class="field"><label for="{code}-name">Name (optional)</label><input id="{code}-name" data-f="name" autocomplete="name"></div>
    <div class="field"><label for="{code}-company">Company (optional)</label><input id="{code}-company" data-f="company" autocomplete="organization"></div></div>
    <div class="hp" aria-hidden="true"><label>Website <input data-f="website" tabindex="-1" autocomplete="off"></label></div>
    <button class="btn pink submit" type="submit">Email me the next steps {ARROW}</button>
  </div>
  <p class="fine">{CHATI}<span>We reply within 24 hours on WhatsApp or from sales@deskpink.com. Nothing to pay yet.</span></p>
  <p class="uk-msg" data-uk-msg aria-live="polite"></p>
</form>"""
    top = home_hero("Ejar-compliant · Balady-compliant", "Is your Saudi CR", "safe from the\u00a0fine?",
        "Every activity on your CR that needs a licence must be licensed within 90 days, or it is struck off. Balady only licenses an office "
        "with a lease registered on Ejar. We give you one in your company’s name, fully online.",
        '<p class="price-line">From <b>SAR 3,375</b> a month, paid yearly · monthly payments available</p>'
        f'<a class="qiwa-link" href="{H(base, QIWA_PATH)}">Got Qiwa’s “Economic Activity License” notice? What it means {ARROW}</a>', card,
        f"{base}assets/img/meeting-riyadh-wide.webp", "Two colleagues meeting in a Desk Pink lounge in Riyadh", "50% 32%", "Riyadh, Saudi Arabia",
        home_proof([("contract", "Ejar contract in your company’s name"), ("pin", "Meets Balady’s minimum office requirements"),
                    ("clock", "We respond within 24 hours"), ("shield", "Saudi-registered company · CR 7055719954")]))
    top = top.replace('<section class="hero">', '<section class="hero land-hero">', 1)
    miss = """
<section class="section uk-sec alt"><div class="wrap">
  <div class="sec-head"><div><div class="kicker"><b>01</b>If it isn’t done</div><h2>What happens<br><span class="soft">if you miss it.</span></h2></div>
  <p>Office-type activities usually need a Balady licence, and Balady needs a commercial lease registered on Ejar.</p></div>
  <div class="uk-cards">
    <div class="uk-card"><h3>Activity struck off</h3><p>An activity that needs a licence and is not licensed within 90 days of registration is removed from your CR.</p></div>
    <div class="uk-card"><h3>CR suspended</h3><p>Miss the annual CR confirmation by 90 days and the CR is suspended, together with every licence issued under it.</p></div>
    <div class="uk-card"><h3>Fines up to SAR 50,000</h3><p>Breaches of the Commercial Register Law can be fined up to SAR 50,000, doubled for a repeat within three years.</p></div>
  </div>
</div></section>"""
    calc = """
<section class="section uk-sec"><div class="wrap">
  <div class="sec-head"><div><div class="kicker"><b>02</b>Your dates</div><h2>When do your<br><span class="soft">90 days run out?</span></h2></div>
  <p>There is no single national deadline. Your clock starts on the day your activity was added to your CR.</p></div>
  <div class="uk-calc" data-uk-calc>
    <div class="field"><label for="land-date-2">Date the activity was added to your CR</label><input id="land-date-2" type="date" data-uk-date></div>
    <div class="uk-out">
      <div><span>Activity licence deadline</span><b data-u="due">Add a date</b></div>
      <div><span>Days left</span><b data-u="left">Add a date</b></div>
      <div><span>Annual CR confirmation due (estimate)</span><b data-u="conf">Add a date</b></div>
      <div><span>Suspension risk after</span><b data-u="susp">Add a date</b></div>
    </div>
    <p class="uk-late" data-u="late" hidden>Past the 90 days. Talk to us today: the activity may already be struck off.</p>
    <p class="src">Estimates from the Commercial Register Law and its Implementing Regulations. Check your exact dates with the Ministry of Commerce.</p>
    <a class="btn" href="#start" data-go="#start">Send me these dates</a>
  </div>
</div></section>"""
    why = f"""
<section class="section uk-sec alt"><div class="wrap uk-two">
  <div><div class="kicker"><b>03</b>Why companies get stuck</div>
  <h2>Balady needs Ejar.<br><span class="soft">Ejar needs an office.</span></h2></div>
  <div><p class="lead">Balady will not issue a licence without a commercial lease registered on Ejar, and signing one normally means a trip to Riyadh. We hold a real office that meets Balady's minimum requirements and register the Ejar contract in your company's name, all online and in English.</p>
  <div class="uk-price"><div><b>SAR 3,375</b> a month, paid yearly (SAR 40,500 a year, or SAR 10,650 a quarter). Monthly payments available.</div><p>A full year costs less than the maximum SAR 50,000 fine. Prices exclude 15% VAT. Government fees are separate.</p><a href="{H(base)}#prices">See both plans</a></div>
  <div data-offer-slot></div></div>
</div></section>"""
    steps = """
<section class="section uk-sec"><div class="wrap">
  <div class="sec-head"><div><div class="kicker"><b>04</b>How it works</div><h2>Three steps,<br><span class="soft">no flights.</span></h2></div><p>You send us your CR details. We do the Ejar side.</p></div>
  <ol class="uk-steps"><li><b>Send your CR details</b><span>On WhatsApp or by email: your CR or MISA number and activity. We reply within 24 hours.</span></li>
  <li><b>Sign and pay online</b><span>Yearly or quarterly. The first payment is due on signing.</span></li>
  <li><b>We register your Ejar contract</b><span>Your company approves it online. Your licensing provider then files Balady.</span></li></ol>
</div></section>"""
    faq = [(("Do I need to travel to Saudi Arabia?", ""), ("No. Documents travel by WhatsApp or email, the agreement is signed and paid online, and the Ejar contract is approved online.", "")),
           (("Is this a virtual office?", ""), ("No. It is a real office in Riyadh that meets Balady's minimum requirements, with an Ejar contract in your company's name, not an address alone.", "")),
           (("What do you need from me?", ""), ("Your CR or MISA certificate, articles of association, IDs of the signatory and of shareholders owning 25% or more, an authorisation letter and a short activity description.", "")),
           (("Can I cancel?", ""), ("Yes, any time in writing: the fee to date plus a fixed cancellation fee. The contract runs twelve months and renews unless either side opts out with 60 days' notice.", ""))]
    if code == "ae":
        faq.insert(1, (("Is Ejar the same as Ejari in Dubai?", ""), ("No. Ejar is Saudi Arabia's rental contracts platform. Ejari is the separate tenancy system in Dubai, and a Dubai Ejari certificate does not count in Saudi Arabia.", "")))
    faqsec = f"""
<section class="section uk-sec alt"><div class="wrap">
  <div class="sec-head"><div><div class="kicker"><b>05</b>Questions</div><h2>Questions,<br><span class="soft">answered.</span></h2></div><p>Anything else? <a href="#" data-wa-direct target="_blank" rel="noopener">WhatsApp {PHONE}</a> or <a href="mailto:{EMAIL}">{EMAIL}</a>.</p></div>
  <div class="qa">{faq_html(faq)}</div>
  <p class="src uk-src">Sources: <a href="https://saudigazette.com.sa/article/665925/saudi-arabia/commerce-ministry-warns-businesses-of-license-cancellation-after-90-days" target="_blank" rel="noopener">Saudi Gazette, 2 November 2026</a> · <a href="https://mc.gov.sa/en/mediacenter/News/Pages/06-07-25-03.aspx" target="_blank" rel="noopener">Ministry of Commerce, annual confirmation</a> · <a href="https://www.spa.gov.sa/en/N2292296" target="_blank" rel="noopener">SPA, law in force 3 April 2025</a></p>
</div></section>"""
    html = head("sa", base, L_["title"], desc, path, None, pairs=[(L_["hl"], path), ("x-default", path)], og=L_["og"], robots="noindex,follow")
    html += header("sa", base, nav(base), "")
    html += top + miss + calc + why + steps + faqsec
    html += footer("sa", base, both=True)
    write(path, html)

def build_uk():
    for k in LANDINGS: build_landing(k)

def wa_cta(where):
    """Big WhatsApp button for the founders-abroad pages, with a ready-written message."""
    msg = f"Hello Desk Pink, my Saudi company (CR) is run from {where}. I'd like a Riyadh office with an Ejar contract for Balady."
    return (f'<div class="wa-cta" data-wa-page-msg="{msg}"><a class="btn wa" href="https://wa.me/{WA}?text={quote(msg)}" data-wa-direct target="_blank" rel="noopener">{WA_FLOAT}Chat with us on WhatsApp</a>'
            f'<p><b>{PHONE}</b><span>We reply within 24 hours, in English or Arabic. Nothing to pay yet.</span></p></div>')

def abroad_nav_cards(base, skip=None):
    return "".join(f'''<a class="rel-card has-flag" href="{H(base, "abroad/" + c["code"] + "/")}"><div><h3><img src="{base}assets/img/flag-{c["flag"]}.svg" alt="" width="32" height="32">{COUNTRY_TITLE[c["code"]]}</h3><p>{c["time"][0]}</p></div><span class="go">Read the guide {ARROW}</span></a>'''
                   for c in COUNTRIES if c["code"] != skip)

def build_country(c):
    path = f"abroad/{c['code']}/"; base = base_of(path)
    crumbs = [("Home", ""), ("From abroad", "abroad/"), (COUNTRY_TITLE[c["code"]], None)]
    short = (f"You can get your Saudi company's Ejar-registered business address in Riyadh without leaving {c['name']}. Documents go by WhatsApp or email, "
             f"the agreement is signed and paid online, and the Ejar contract is approved online. {c['price']}")
    facts = [("Time difference", c["time"][0]), ("Working week", c["time"][1]), ("Price", c["price"]),
             ("Ownership route", c["route"]), ("Reply time", "Within 24 hours, in English or Arabic"), ("WhatsApp", PHONE)]
    sections = [
        {"id": "why", "h2": "Why your Saudi company needs an Ejar address now", "body": [("p", WHY_ABROAD[0]), ("p", WHY_ABROAD[1]),
            ("html", f'<div class="cta-row"><a class="btn" href="{H(base, "guides/90-day-activity-licence-rule/")}">The 90-day rule {ARROW}</a><a class="btn ghost" href="{H(base, "ejar-requirement/")}">The Ejar requirement</a></div>')]},
        {"id": "how", "h2": f"How it works from {c['name']}", "body": [("ol", STEPS_ABROAD)]},
        {"id": "documents", "h2": f"Documents from {c['name']}", "body": [("p", c["docs"]), ("p", c["route"])]},
        {"id": "hours", "h2": "Time zones and working days", "body": [("p", c["time"][0]), ("p", c["time"][1])]},
    ]
    if c.get("extra"):
        sections.append({"id": "ejari", "h2": c["extra"][0], "body": [("p", c["extra"][1])]})
    faq = c["faq"] + [("What does it cost?", "The Balady-Ready Office is SAR 40,500 a year or SAR 10,650 a quarter, plus 15% VAT. The Dedicated Office, with a desk for daily use, is SAR 72,900 a year.")]
    srcs = ["gazette_90", "ejar", "balady", "misa", "hcch"] + (["sama_gcc"] if c["code"] == "uae" else [])
    flags = f'<div class="cflags"><img src="{base}assets/img/flag-{c["flag"]}.svg" alt="" width="44" height="44">{ARROW}<img src="{base}assets/img/flag-sa.svg" alt="" width="44" height="44"></div>'
    secs = "".join(f'<section class="sec" id="{s["id"]}"><h2>{s["h2"]}</h2>{body_items(s["body"])}</section>' for s in sections)
    content = hero_html(base, crumbs, f"For founders in {c['name']}", "Running your Saudi company", f"from {c['name']}?", short, flags, wa_cta(c["name"])) + f'''
<section class="doc"><div class="wrap doc-grid">
<article class="prose">{facts_html(facts, "At a glance")}{toc_html(sections)}{secs}
<section class="sec" id="faq"><h2>Questions</h2><div class="qa">{faq_html(faq)}</div></section>
{sources_html(srcs)}</article>
{aside(base)}
</div></section>
<section class="related"><div class="wrap"><span class="eyebrow">Other countries</span><div class="rel-grid">{abroad_nav_cards(base, c["code"])}</div></div></section>'''
    pg = {"title": c["title"], "desc": c["desc"], "og": f"abroad-{c['code']}"}
    graph = [article_ld(pg, path), ORG, crumbs_ld(crumbs, path), faq_ld(faq, path),
             {"@type": "HowTo", "@id": SITE + path + "#howto", "name": f"How to get a Saudi Ejar address from {c['name']}", "step": [{"@type": "HowToStep", "position": i + 1, "text": t} for i, t in enumerate(STEPS_ABROAD)]}]
    page_shell(path, c["title"], c["desc"], pg["og"], graph, False, content, base, ("Start your Saudi address", f"from {c['name']}."), wa_first=True)
    REGISTRY.append({"path": path, "title": c["title"], "desc": c["desc"], "ar": False, "kind": "country", "data": c, "short": short, "facts": facts, "sections": sections, "faq": faq, "prio": "0.7"})

def build_abroad():
    g = ABROAD; path, base = g["path"], base_of(g["path"])
    crumbs = [("Home", ""), ("From abroad", None)]
    price_tbl = {"head": ["Plan", "Saudi riyals", "US dollars", "UAE dirhams"], "rows": [
        ["Balady-Ready Office, yearly", "SAR 40,500", "USD 10,800", "AED 39,663"],
        ["Balady-Ready Office, quarterly", "SAR 10,650", "USD 2,840", "AED 10,430"],
        ["Dedicated Office, yearly", "SAR 72,900", "USD 19,440", "AED 71,393"],
        ["Dedicated Office, quarterly", "SAR 19,200", "USD 5,120", "AED 18,803"]]}
    sections = [
        {"id": "countries", "h2": "Pick your country", "body": [("html", f'<div class="rel-grid">{abroad_nav_cards(base)}</div>')]},
        {"id": "why", "h2": "Why your Saudi company needs an Ejar address now", "body": [("p", WHY_ABROAD[0]), ("p", WHY_ABROAD[1])]},
        {"id": "how", "h2": "How it works, wherever you are", "body": [("ol", STEPS_ABROAD)]},
        {"id": "prices", "h2": "Prices in your currency", "body": [("table", price_tbl), ("note", "Prices exclude 15% VAT. We invoice in Saudi riyals. Dollar and dirham amounts follow the fixed pegs of 3.75 riyals and 3.6725 dirhams to the US dollar.")]},
    ]
    faq = [("Do I need to travel to Saudi Arabia?", "No. Documents go by WhatsApp or email, the agreement is signed and paid online, and the Ejar contract is approved online."),
           ("Which documents need an apostille?", "Saudi Arabia joined the Apostille Convention from 7 December 2022. Documents from other member countries, such as the UK, the US, India and Pakistan, can be apostilled. Documents from non-members, such as the UAE and Egypt, go through consular legalisation."),
           ("Is Ejar the same as Ejari in Dubai?", "No. Ejar is Saudi Arabia's rental contracts platform. Ejari is the separate system in Dubai and does not count in Saudi Arabia.")]
    secs = "".join(f'<section class="sec" id="{s["id"]}"><h2>{s["h2"]}</h2>{body_items(s["body"])}</section>' for s in sections)
    content = hero_html(base, crumbs, g["eyebrow"], g["h1a"], g["h1b"], g["short"], cta=wa_cta("abroad")) + f'''
<section class="doc"><div class="wrap doc-grid">
<article class="prose">{toc_html(sections)}{secs}
<section class="sec" id="faq"><h2>Questions</h2><div class="qa">{faq_html(faq)}</div></section>
{sources_html(["gazette_90", "ejar", "balady", "hcch", "misa"])}</article>
{aside(base)}
</div></section>'''
    pg = {"title": g["title"], "desc": g["desc"], "og": "abroad"}
    graph = [article_ld(pg, path), ORG, crumbs_ld(crumbs, path), faq_ld(faq, path)]
    page_shell(path, g["title"], g["desc"], "abroad", graph, False, content, base, ("Get your Saudi address", "from anywhere."), wa_first=True)
    REGISTRY.append({"path": path, "title": g["title"], "desc": g["desc"], "ar": False, "kind": "abroad", "short": g["short"], "sections": sections, "faq": faq, "prio": "0.8"})


# ------------------------------------------------------------------------------------------
# Qiwa "Economic Activity License" notice (English only, for owners running Saudi companies from abroad)
QIWA_DATE = ("24 December 2026", "2026-12-24")

QIWA_NOTICE = """<figure class="qiwa-note">
<div class="qn-head"><span class="qn-ic" aria-hidden="true">!</span><div><b>Economic Activity License</b><span>Qiwa · To-do</span></div></div>
<blockquote><p>Dear Business Owner,<br>Your business activity requires a license from the Ministry of Municipal and Rural Affairs and Housing to operate.<br>To avoid impacting your services, please obtain the required licenses as soon as possible. Note that the remaining period of the exception is 60 days.</p></blockquote>
<figcaption>The notice as it appears in Qiwa’s notification centre, in English. The number of days is different for each company and counts down.</figcaption></figure>"""

QIWA_TOOL = """<div class="ninety" data-qiwa-count><h3>When does your exception end?</h3>
<div class="oc-row"><div><label for="q-days">Days left in your notice</label><input type="number" id="q-days" min="0" max="365" value="60" inputmode="numeric"></div>
<div><label for="q-seen">Date you saw that number</label><input type="date" id="q-seen"></div></div>
<div class="ninety-out"><div><span>Exception ends around</span><b data-q-end>Add the days</b></div><div><span>Days left from today</span><b data-q-left>Add the days</b></div></div>
<p class="ninety-warn" data-q-warn hidden></p></div>"""

def build_qiwa():
    path, base = QIWA_PATH, base_of(QIWA_PATH)
    title = "Qiwa “Economic Activity License” Notice: What to Do | Desk Pink"
    desc = ("Got the Qiwa notice that your business activity needs a licence from the Ministry of Municipalities and Housing? "
            "What it means, how the exception countdown works, and how to get the Balady licence while running the company from abroad.")
    crumbs = [("Home", ""), ("Guides", "guides/"), ("Qiwa licence notice", None)]
    short = ("Qiwa is telling you that an activity on your CR needs a municipal licence from the Ministry of Municipalities and Housing, issued on Balady, "
             "and how many days of the exception are left. For an office-type activity, Balady needs a lease registered on Ejar in your company’s name. "
             "If you run the company from the UAE, the UK or Europe and have no premises in Saudi Arabia, we give you a Balady-ready office in Riyadh "
             "with the Ejar contract, set up fully online, with monthly payments.")
    msg = "Hello Desk Pink, I got the Qiwa “Economic Activity License” notice for my Saudi company. I need an Ejar office for the Balady licence."
    mail_ic = gen.icon("mail", 18, "currentColor", 1.6)
    cta = (f'<div class="wa-cta qiwa-cta" data-wa-page-msg="{msg}">'
           f'<a class="btn wa" href="https://wa.me/{WA}?text={quote(msg)}" data-wa-direct target="_blank" rel="noopener">{WA_FLOAT}WhatsApp us</a>'
           f'<a class="btn" href="#start" data-email-cta>{mail_ic}Email us</a>'
           f'<p><b>Reply within 24 hours</b><span>Monthly payments available. Nothing to pay to ask.</span></p></div>')
    facts = [("Where it appears", "Qiwa, in the notification centre, titled “Economic Activity License”"),
             ("What it asks for", "A municipal licence for your activity, issued by the Ministry of Municipalities and Housing on Balady"),
             ("Your deadline", "The “remaining period of the exception” in your own notice. It counts down and differs by company"),
             ("What Balady needs for an office", "A valid CR and a lease for the office registered on Ejar, or a title deed"),
             ("Operating without a licence", "Fines of up to SAR 50,000 and possible closure, according to the ministry")]
    steps = ["Send us your CR number and activity on WhatsApp or by email. We reply within 24 hours.",
             "Choose monthly, quarterly or yearly payments, then sign and pay online.",
             "We register the Ejar contract in your company’s name. Your company approves it online.",
             "Your licensing provider files the Balady licence with the Ejar contract and the premises documents we give you."]
    sections = [
        {"id": "notice", "h2": "The notice, word for word", "body": [("html", QIWA_NOTICE),
            ("p", "The ministry has since been renamed the Ministry of Municipalities and Housing. It runs Balady, the platform where municipal licences are issued and renewed.")]},
        {"id": "means", "h2": "What it means", "body": [("ul", [
            "At least one activity on your CR needs a municipal licence before you can practise it. Qiwa is the labour platform, so it is where many owners see the warning first.",
            "The “exception” is the time Qiwa gives you to get that licence. The number in your notice is how many days of it are left.",
            "The notice warns that your services may be affected if you don’t get the licence. Saudi government-services offices report that Qiwa services such as new visas and transferring workers can be stopped for companies that don’t comply.",
            "Separately, the Ministry of Municipalities and Housing says practising an activity without a municipal licence is a violation, with fines of up to SAR 50,000 and possible closure."]),
            ("html", QIWA_TOOL)]},
        {"id": "abroad", "h2": "Why companies run from abroad get stuck", "body": [
            ("p", "Balady licenses an activity at a specific place. For an office, it needs your CR and a commercial lease for that office registered on Ejar, in your company’s name."),
            ("p", "If you run the company from the UAE, the UK or Europe and have no premises in Saudi Arabia, there is nothing for Balady to license. Signing a lease normally means a trip to Riyadh, a landlord who will register the contract on Ejar, and an office that meets Balady’s minimum requirements. A virtual office or an address-only service will not get you the licence.")]},
        {"id": "fix", "h2": "Three ways to clear the notice", "body": [("ol", [
            "<b>Remove activities you don’t carry out.</b> If the activity that needs the licence isn’t part of your business, you can amend your CR through the Saudi Business Center. Some owners report the Qiwa notice disappeared after they removed activities that didn’t fit. Check with the Saudi Business Center before you rely on this.",
            "<b>License the premises you already have.</b> If you already rent premises in Saudi Arabia, make sure the lease is registered on Ejar in your company’s name, then issue the licence on Balady.",
            "<b>Get a Balady-ready office if you have no premises.</b> We give you a real office in Riyadh that meets Balady’s minimum office requirements, with an Ejar contract in your company’s name, set up fully online. Your licensing provider then files the Balady licence."])]},
        {"id": "how", "h2": "How we set it up from abroad", "body": [("ol", steps),
            ("p", "No one needs to fly to Riyadh. Documents travel by WhatsApp or email.")]},
        {"id": "price", "h2": "Price and payment", "body": [
            ("p", "Balady-Ready Office in Riyadh from <b>SAR 3,375 a month</b>, paid yearly (SAR 40,500 a year), or SAR 10,650 a quarter. <b>Monthly payments are available</b>: ask us for the monthly plan."),
            ("note", "Prices exclude 15% VAT. Government fees, the Balady filing itself and any other licences your activity needs are separate."),
            ("html", '<div data-offer-slot></div>')]},
    ]
    faq = [("I run my Saudi company from the UAE. Does the notice still apply?",
            "Yes. The notice is about the activities on your Saudi CR, not where the owners live. If Qiwa shows it for your establishment, the licence is needed wherever you run the company from."),
           ("Can I use a virtual office or an address-only service?",
            "Usually not. Balady licenses a specific office that meets its minimum requirements, and the lease must be registered on Ejar. An address alone won’t get the licence. Our offices meet Balady’s minimum office requirements."),
           ("Does the Ejar contract give me the Balady licence?",
            "No. The Ejar contract is what Balady asks for. Your licensing provider files the licence on Balady, and the government fees are separate."),
           ("What happens when the exception period ends?",
            "The notice only says your services may be affected. Don’t wait for the last days: registering an Ejar contract and issuing a Balady licence both take time."),
           ("Is this the same as the 90-day rule?",
            "They are related but separate. Under the Ministry of Commerce’s 90-day rule, an activity that needs a licence is removed from your CR if it isn’t licensed within 90 days of being registered. The Qiwa notice is a warning on the labour platform, with its own countdown. The fix for an office-type activity is the same: an Ejar-registered office and a Balady licence."),
           ("Do I need to travel to Saudi Arabia?",
            "No. Documents travel by WhatsApp or email, the agreement is signed and paid online, and the Ejar contract is approved online.")]
    secs = "".join(f'<section class="sec" id="{x["id"]}"><h2>{x["h2"]}</h2>{body_items(x["body"])}</section>' for x in sections)
    hero = hero_html(base, crumbs, "Qiwa · Economic Activity License", "Got the Qiwa licence notice?", "Here’s how to clear it in time.", short, cta=cta)
    hero = hero.replace(P(UPDATED), f"Updated {QIWA_DATE[0]}")
    srcs = sources_html(["qiwa", "momah_licences", "x_qiwa_notice", "x_qiwa_reply", "balady", "ejar", "sbc", "gazette_90"])
    rel = related_html(base, ["guides/90-day-activity-licence-rule/", "guides/balady-licence/", "ejar-requirement/", "abroad/"])
    content = (hero + '\n<section class="doc"><div class="wrap doc-grid">\n<article class="prose">' + facts_html(facts) + toc_html(sections) + secs
               + '\n<section class="sec" id="faq"><h2>Questions</h2><div class="qa">' + faq_html(faq) + '</div></section>\n'
               + srcs + '</article>\n' + aside(base) + '\n</div></section>\n' + rel)
    pg = {"title": title, "desc": desc, "og": "ninety"}
    art = article_ld(pg, path); art["datePublished"] = art["dateModified"] = QIWA_DATE[1]
    howto = {"@type": "HowTo", "@id": SITE + path + "#howto", "name": "How we set it up from abroad",
             "step": [{"@type": "HowToStep", "position": i + 1, "text": t} for i, t in enumerate(steps)]}
    graph = [art, ORG, crumbs_ld(crumbs, path), faq_ld(faq, path), howto]
    page_shell(path, title, desc, "ninety", graph, False, content, base, ("Clear the Qiwa notice", "before the exception ends."), md=False, dates=(QIWA_DATE[1], QIWA_DATE[1]))
    REGISTRY.append({"path": path, "title": title, "desc": desc, "ar": False, "kind": "qiwa", "prio": "0.9"})

if __name__ == "__main__":
    for g in GUIDES: build_guide(g)
    build_glossary(); build_guides_index(); build_privacy(); build_about(); build_abroad(); build_uk(); build_qiwa()
    for c in COUNTRIES: build_country(c)
    build_answers_hub()
    for a in ANSWERS: build_answer(a)
    for k, lab, intro in CLUSTERS: P(lab); P(intro)
    P(HUB["title"]); P(HUB["desc"])
    # FAQ/section strings shared with the home page and nav
    for t, h in gen.FOOT_GUIDES: P((t, UI.get(t, t)))
    json.dump(PAIRS, open(os.path.join(ROOT, "tools", "i18n_ar_pages.json"), "w"), ensure_ascii=False, indent=0, sort_keys=True)
    json.dump({"ar_paths": AR_PATHS, "pages": [{k: v for k, v in r.items() if k in ("path", "title", "desc", "ar", "kind", "prio")} for r in REGISTRY]},
              open(os.path.join(HERE, "registry.json"), "w"), ensure_ascii=False, indent=1)
    import pickle; pickle.dump(REGISTRY, open(os.path.join(HERE, "registry.pkl"), "wb"))
    print(len(REGISTRY), "pages,", len(AR_PATHS), "with Arabic,", len(PAIRS), "pairs")
