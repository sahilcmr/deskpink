# -*- coding: utf-8 -*-
"""Writes sitemap.xml, robots.txt, llms.txt, llms-full.txt and the IndexNow key file."""
import json, os, pickle, re, sys
import os, sys
HERE = os.path.dirname(os.path.realpath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content_guides import GUIDES, S, MODIFIED
from content_extra import GLOSSARY, ABROAD, COUNTRIES, GUIDES_INDEX
from content_answers import ANSWERS, CLUSTERS, HUB

def first(a):
    t = a['a'][0]; parts = t.split('. '); out = parts[0] + '.'
    if len(out) < 40 and len(parts) > 1: out += ' ' + parts[1] + '.'
    return out.replace('..', '.')

OUT = ROOT
SITE = "https://www.deskpink.com/"
REG = pickle.load(open(os.path.join(HERE, "registry.pkl"), "rb"))
INDEXNOW_KEY = "6f3c9b1e2d8a4f7095c1e4b7a2d9f0c3"

E = lambda x: x[0] if isinstance(x, tuple) else x

# ---------------- sitemap ----------------
core = [("", "1.0", True), ("solutions/", "0.7", True), ("uae/", "0.6", True), ("global/", "0.6", True), ("brandguidelines/", "0.3", False)]
pages = core + [(r["path"], r["prio"], r["ar"]) for r in REG]
def alts(p, has_ar):
    if p in ("", "uae/", "global/"):
        return [("en-SA", ""), ("ar-SA", "ar/"), ("en-AE", "uae/"), ("ar-AE", "ar/uae/"), ("en", "global/"), ("ar", "ar/global/"), ("x-default", "")]
    if has_ar: return [("en", p), ("ar", "ar/" + p), ("x-default", p)]
    return []
# Pages added or changed on 12 December 2026 get that date as lastmod, so search engines recrawl them first.
FRESH_DATE = "2026-12-12"
FRESH = {"about/", "answers/", "guides/balady-office-requirements/", "guides/90-day-activity-licence-rule/", "guides/virtual-office-vs-office-lease/",
         "answers/can-i-get-a-balady-licence-with-a-coworking-desk/", "answers/is-a-small-serviced-office-enough-for-balady/",
         "answers/how-to-choose-an-ejar-office-provider-in-riyadh/", "answers/what-if-a-cr-activity-needs-no-licence/"}
# Pages added or changed on 20 December 2026 (three new answers, shorter titles, new quick answers on three guides).
FRESH_DATE_2 = "2026-12-20"
FRESH_2 = {"answers/", "answers/what-changed-in-the-new-commercial-register-law/", "answers/do-branches-need-their-own-cr/",
           "answers/what-happens-if-my-ejar-contract-expires/", "guides/cr-annual-confirmation/", "ejar-requirement/", "guides/balady-licence/"}
FRESH_2 |= {"answers/" + s + "/" for s in ['apostille-for-saudi-arabia', 'can-a-foreign-owned-company-get-an-ejar-contract', 'can-a-uae-company-use-ejari-in-saudi', 'can-a-virtual-office-be-used-for-cr-and-national-address', 'can-i-get-a-balady-licence-with-a-coworking-desk', 'deliveries-and-signage-at-a-virtual-office', 'do-gcc-companies-need-a-misa-licence', 'do-i-need-to-be-in-saudi-arabia', 'how-to-get-a-national-address-for-a-company', 'is-a-national-address-mandatory', 'price-in-us-dollars-and-dirhams', 'virtual-office-vs-serviced-office-vs-lease-cost', 'virtual-vs-dedicated-office', 'what-happens-after-90-days', 'what-if-my-company-owns-the-premises', 'what-is-a-misa-licence', 'what-is-the-90-day-rule', 'who-approves-the-ejar-contract']}
# Pages added or changed on 24 December 2026 (Qiwa "Economic Activity License" notice page and the pages linking to it).
FRESH_DATE_3 = "2026-12-24"
FRESH_3 = {"", "guides/qiwa-economic-activity-license/", "guides/balady-licence/", "guides/90-day-activity-licence-rule/"}
# Pages changed on 25 December 2026 (business solutions rebuilt: branding, SEO, digital marketing, awareness campaigns).
FRESH_DATE_4 = "2026-12-25"
FRESH_4 = {"solutions/"}
rows = []
for p, prio, has_ar in pages:
    locs = [p] + (["ar/" + p] if has_ar else [])
    for loc in locs:
        al = "".join(f'<xhtml:link rel="alternate" hreflang="{h}" href="{SITE}{q}"/>' for h, q in alts(p, has_ar))
        pr = prio if not loc.startswith("ar/") else f"{max(float(prio) - 0.1, 0.1):.1f}"
        rows.append(f'  <url><loc>{SITE}{loc}</loc><lastmod>{FRESH_DATE_4 if p in FRESH_4 else FRESH_DATE_3 if p in FRESH_3 else FRESH_DATE_2 if p in FRESH_2 else FRESH_DATE if p in FRESH else MODIFIED}</lastmod><priority>{pr}</priority>{al}</url>')
open(f"{OUT}/sitemap.xml", "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + "\n".join(rows) + "\n</urlset>\n")
ALL_URLS = [SITE + loc for p, prio, has_ar in pages for loc in ([p] + (["ar/" + p] if has_ar else []))]
json.dump(ALL_URLS, open(os.path.join(HERE, "all_urls.json"), "w"), indent=0)

# ---------------- robots ----------------
bots = ["GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-SearchBot", "Claude-User", "PerplexityBot", "Perplexity-User",
        "Google-Extended", "Applebot", "Applebot-Extended", "Bingbot", "Googlebot", "CCBot", "meta-externalagent", "meta-externalfetcher", "DuckAssistBot", "MistralAI-User", "YandexBot", "anthropic-ai", "Amazonbot", "cohere-ai", "YouBot", "Bytespider", "GoogleOther", "Google-CloudVertexBot", "OAI-AdsBot"]
robots = "# Desk Pink: everyone, including AI search and assistants, is welcome to read this site.\nUser-agent: *\nAllow: /\n\n"
robots += "".join(f"User-agent: {b}\nAllow: /\n\n" for b in bots)
robots += f"Sitemap: {SITE}sitemap.xml\n"
open(f"{OUT}/robots.txt", "w").write(robots)

# ---------------- IndexNow key ----------------
open(f"{OUT}/{INDEXNOW_KEY}.txt", "w").write(INDEXNOW_KEY)

# ---------------- llms.txt ----------------
g90 = next(g for g in GUIDES if g["slug"] == "90-day-activity-licence-rule")
llms = f"""# Desk Pink

> Desk Pink provides Balady-ready offices in Riyadh, Saudi Arabia: real offices that meet Balady's minimum office requirements, with a commercial lease registered on Ejar in the client company's name. It is a real office, not a virtual office. Companies use it for the Balady municipal licence, the national address, CR and MISA steps. Balady-Ready Office: SAR 40,500 a year (SAR 3,375 a month, about USD 900) or SAR 10,650 a quarter, excluding 15% VAT. Dedicated Office: SAR 72,900 a year. Replies within 24 hours on WhatsApp +966 55 615 1249 or sales@deskpink.com. Websites in English and Arabic.

Key facts (updated {MODIFIED}):
- The Ministry of Commerce reminded businesses on 2 November 2026 that every licensable activity on a Saudi CR must be licensed within 90 days of being registered, or the activity is removed from the CR (Article 4, Commercial Register Law implementing regulations, in force since 3 April 2025).
- For office-type activities the licence is usually the Balady municipal licence, which needs a commercial lease registered on Ejar. Since 4 October 2020 Balady licence procedures need an Ejar contract number.
- Commercial leases must be documented on Ejar (mandatory since 23 February 2020). Ejar (Saudi Arabia) is not Ejari (Dubai).
- Since 3 April 2025 a Saudi CR has no expiry date. It is confirmed every 12 months; more than 90 days late suspends the CR.
- Saudi Arabia has been a party to the Apostille Convention since 7 December 2022.
- Clients can arrange everything remotely: documents by WhatsApp or email, online signing and payment, online approval of the Ejar contract.

## Guides
"""
for g in GUIDES:
    llms += f"- [{E(g['crumb'])}]({SITE}{g['path']}): {E(g['desc'])}\n"
llms += f"- [{E(GLOSSARY['crumb'])}]({SITE}{GLOSSARY['path']}): {E(GLOSSARY['desc'])}\n"
for r in REG:
    if r["kind"] == "qiwa": llms += f"- [Qiwa \"Economic Activity License\" notice]({SITE}{r['path']}): {r['desc']}\n"
llms += f"\n## Service and prices\n- [Balady-ready office in Riyadh]({SITE}): plans, prices, setup steps, documents, contract terms, CR confirmation calculator.\n- [Business solutions]({SITE}solutions/): branding, Arabic and English SEO, digital marketing, brand video, websites, and CRM and automation software for companies in Saudi Arabia, plus launches and branded spaces.\n- [About Desk Pink]({SITE}about/): what Desk Pink does, who it is for, prices, what is not included and how the guides are sourced and corrected.\n"
llms += f"\n## For founders abroad\n- [From abroad]({SITE}abroad/): {ABROAD['desc']}\n"
for c in COUNTRIES:
    llms += f"- [{c['short_name']}]({SITE}abroad/{c['code']}/): {c['desc']}\n"
llms += f"\n## Answers (one question per page, English and Arabic)\n- [All answers]({SITE}answers/): {E(HUB['desc'])}\n"
for k, lab, intro in CLUSTERS:
    llms += f"\n### {E(lab)}\n"
    for a in ANSWERS:
        if a["c"] == k: llms += f"- [{E(a['q'])}]({SITE}answers/{a['slug']}/): {first(a)}\n"
llms += f"\n## Arabic\n- [الصفحة الرئيسية]({SITE}ar/)\n- [قاعدة الـ90 يوماً]({SITE}ar/guides/90-day-activity-licence-rule/)\n- [متطلب عقد إيجار]({SITE}ar/ejar-requirement/)\n- [إجابات]({SITE}ar/answers/)\n"
llms += f"\n## Optional\n- [Full text of the guides and answers]({SITE}llms-full.txt)\n- Every guide and answer also has a Markdown copy: add .md to the page address without the final slash, for example {SITE}answers/what-is-ejar.md\n- [Sitemap]({SITE}sitemap.xml)\n"
open(f"{OUT}/llms.txt", "w").write(llms)

# ---------------- llms-full.txt ----------------
def md_body(items):
    out = []
    for kind, val in items:
        if kind in ("p", "note"): out.append(E(val))
        elif kind == "ul": out.append("\n".join(f"- {E(x)}" for x in val))
        elif kind == "ol": out.append("\n".join(f"{i + 1}. {E(x)}" for i, x in enumerate(val)))
        elif kind == "table":
            hd = [E(c) for c in val["head"]]
            out.append("| " + " | ".join(hd) + " |\n|" + "---|" * len(hd) + "\n" + "\n".join("| " + " | ".join(E(c) for c in r) + " |" for r in val["rows"]))
    return "\n\n".join(out)

full = f"# Desk Pink guides: full text\n\nSource: {SITE}. Updated {MODIFIED}. Prices exclude 15% VAT.\n"
for g in GUIDES:
    full += f"\n\n---\n\n# {E(g['h1a'])} {E(g['h1b'])}\n\nURL: {SITE}{g['path']}\n\n**Short answer:** {E(g['short'])}\n\n## Key facts\n\n"
    full += "\n".join(f"- {E(k)}: {E(v)}" for k, v in g["facts"]) + "\n"
    for s in g["sections"]:
        full += f"\n## {E(s['h2'])}\n\n{md_body(s['body'])}\n"
    full += "\n## Questions\n\n" + "\n\n".join(f"**{E(q)}**\n{E(a)}" for q, a in g["faq"]) + "\n"
    full += "\n## Sources\n\n" + "\n".join(f"- {S[k][0]}: {S[k][1]}" for k in g["sources"]) + "\n"
full += f"\n\n---\n\n# Glossary\n\nURL: {SITE}{GLOSSARY['path']}\n\n" + "\n".join(f"- **{E(t)}**: {E(d)}" for k, t, d in GLOSSARY["terms"]) + "\n"
for r in REG:
    if r["kind"] != "country": continue
    c = r["data"]
    full += f"\n\n---\n\n# Saudi Ejar address for companies run from {c['name']}\n\nURL: {SITE}{r['path']}\n\n**Short answer:** {r['short']}\n\n"
    full += "\n".join(f"- {k}: {v}" for k, v in r["facts"]) + "\n"
    full += f"\n## Documents from {c['name']}\n\n{c['docs']}\n\n## Questions\n\n" + "\n\n".join(f"**{q}**\n{a}" for q, a in r["faq"]) + "\n"
full += "\n\n---\n\n# Answers\n"
for a in ANSWERS:
    full += f"\n\n## {E(a['q'])}\n\nURL: {SITE}answers/{a['slug']}/\n\n{E(a['a'])}\n\n" + "\n".join(f"- {E(k)}: {E(v)}" for k, v in a["facts"]) + "\n"
    if a.get("body"): full += "\n" + md_body(a["body"]) + "\n"
    full += "\nSources: " + "; ".join(f"{S[k][0]} ({S[k][1]})" for k in a["src"]) + "\n"
open(f"{OUT}/llms-full.txt", "w").write(full)

# ---------------- Markdown copies (English and Arabic) ----------------
LANG = {"en": 0, "ar": 1}
T = {"Short answer": ("Short answer", "الإجابة المختصرة"), "Key facts": ("Key facts", "حقائق أساسية"), "Questions": ("Questions", "الأسئلة"),
     "Sources": ("Sources", "المصادر"), "Updated": (f"Updated {MODIFIED}", f"آخر تحديث {MODIFIED}"), "Related": ("Related questions", "أسئلة ذات صلة"),
     "Price": ("Desk Pink price", "سعر ديسك بينك"),
     "Offer": ("Balady-Ready Office in Riyadh, a real office that meets Balady's minimum office requirements, with an Ejar contract in your company's name: SAR 40,500 a year (SAR 3,375 a month) or SAR 10,650 a quarter, plus 15% VAT. WhatsApp +966 55 615 1249, sales@deskpink.com.",
               "المكتب الجاهز لبلدي في الرياض، مكتب حقيقي يستوفي الحد الأدنى لاشتراطات مكاتب بلدي مع عقد إيجار باسم شركتك: 40,500 ر.س سنوياً (3,375 ر.س شهرياً) أو 10,650 ر.س ربع سنوياً، مع ضريبة القيمة المضافة 15%. واتساب ‎+966 55 615 1249، sales@deskpink.com.")}
def X(x, i): return x[i] if isinstance(x, tuple) else x
def mdb(items, i):
    out = []
    for kind, val in items:
        if kind in ("p", "note"): out.append(X(val, i))
        elif kind == "ul": out.append("\n".join(f"- {X(x, i)}" for x in val))
        elif kind == "ol": out.append("\n".join(f"{n + 1}. {X(x, i)}" for n, x in enumerate(val)))
        elif kind == "table":
            hd = [X(c, i) for c in val["head"]]
            out.append("| " + " | ".join(hd) + " |\n|" + "---|" * len(hd) + "\n" + "\n".join("| " + " | ".join(X(c, i) for c in r) + " |" for r in val["rows"]))
    return "\n\n".join(out)
def write_md(rel, text):
    p = os.path.join(OUT, rel.rstrip("/") + ".md"); os.makedirs(os.path.dirname(p), exist_ok=True); open(p, "w").write(text)
by_ans = {a["slug"]: a for a in ANSWERS}
md_count = 0
for lang, i in LANG.items():
    pre = "" if lang == "en" else "ar/"
    for g in GUIDES:
        t = f"# {X(g['h1a'], i)} {X(g['h1b'], i)}\n\n{SITE}{pre}{g['path']}\n{X(T['Updated'], i)}\n\n**{X(T['Short answer'], i)}:** {X(g['short'], i)}\n\n## {X(T['Key facts'], i)}\n\n"
        t += "\n".join(f"- {X(k, i)}: {X(v, i)}" for k, v in g["facts"]) + "\n"
        for sec in g["sections"]: t += f"\n## {X(sec['h2'], i)}\n\n{mdb(sec['body'], i)}\n"
        t += f"\n## {X(T['Questions'], i)}\n\n" + "\n\n".join(f"**{X(q, i)}**\n{X(a, i)}" for q, a in g["faq"]) + "\n"
        t += f"\n## {X(T['Sources'], i)}\n\n" + "\n".join(f"- [{S[k][0]}]({S[k][1]})" for k in g["sources"]) + "\n"
        write_md(pre + g["path"], t); md_count += 1
    for a in ANSWERS:
        upd = (f"Updated {a['date']}", f"آخر تحديث {a['date']}") if a.get("date") else T['Updated']
        t = f"# {X(a['q'], i)}\n\n{SITE}{pre}answers/{a['slug']}/\n{X(upd, i)}\n\n**{X(T['Short answer'], i)}:** {X(a['a'], i)}\n\n## {X(T['Key facts'], i)}\n\n"
        t += "\n".join(f"- {X(k, i)}: {X(v, i)}" for k, v in a["facts"]) + "\n"
        if a.get("body"): t += "\n" + mdb(a["body"], i) + "\n"
        t += f"\n## {X(T['Price'], i)}\n\n{X(T['Offer'], i)}\n"
        t += f"\n## {X(T['Related'], i)}\n\n" + "\n".join(f"- [{X(by_ans[r]['q'], i)}]({SITE}{pre}answers/{r}/)" for r in a["rel"]) + "\n"
        t += f"\n## {X(T['Sources'], i)}\n\n" + "\n".join(f"- [{S[k][0]}]({S[k][1]})" for k in a["src"]) + "\n"
        write_md(pre + "answers/" + a["slug"] + "/", t); md_count += 1
    t = f"# {X(HUB['h1a'], i)} {X(HUB['h1b'], i)}\n\n{SITE}{pre}answers/\n{X(T['Updated'], i)}\n\n{X(HUB['short'], i)}\n"
    for k, lab, intro in CLUSTERS:
        t += f"\n## {X(lab, i)}\n\n" + "\n\n".join(f"**[{X(a['q'], i)}]({SITE}{pre}answers/{a['slug']}/)**\n{X(a['a'], i)}" for a in ANSWERS if a["c"] == k) + "\n"
    write_md(pre + "answers/", t); md_count += 1
for lang, i in LANG.items():
    pre = "" if lang == "en" else "ar/"
    t = f"# {X(GLOSSARY['h1a'], i)} {X(GLOSSARY['h1b'], i)}\n\n{SITE}{pre}{GLOSSARY['path']}\n{X(T['Updated'], i)}\n\n" + "\n".join(f"- **{X(tm, i)}**: {X(d, i)}" for k, tm, d in GLOSSARY["terms"]) + "\n"
    write_md(pre + GLOSSARY["path"], t); md_count += 1
    t = f"# {X(GUIDES_INDEX['h1a'], i)} {X(GUIDES_INDEX['h1b'], i)}\n\n{SITE}{pre}guides/\n{X(T['Updated'], i)}\n\n{X(GUIDES_INDEX['short'], i)}\n\n" + "\n".join(f"- [{X(g['crumb'], i)}]({SITE}{pre}{g['path']}): {X(g['desc'], i)}" for g in GUIDES) + "\n"
    write_md(pre + "guides/", t); md_count += 1
for r in REG:
    if r["kind"] == "abroad":
        t = f"# {ABROAD['h1a']} {ABROAD['h1b']}\n\n{SITE}{r['path']}\nUpdated {MODIFIED}\n\n**Short answer:** {r['short']}\n"
        for sec in r["sections"]:
            if sec["id"] == "countries":
                t += "\n## Countries\n\n" + "\n".join(f"- [{c['name']}]({SITE}abroad/{c['code']}/)" for c in COUNTRIES) + "\n"; continue
            body = [(k, v) for k, v in sec["body"] if k != "html"]
            t += f"\n## {sec['h2']}\n\n{mdb(body, 0)}\n"
        t += "\n## Questions\n\n" + "\n\n".join(f"**{q}**\n{a}" for q, a in r["faq"]) + "\n"
        write_md(r["path"], t); md_count += 1
for r in REG:
    if r["kind"] != "country": continue
    c = r["data"]
    t = f"# Saudi Ejar address for companies run from {c['name']}\n\n{SITE}{r['path']}\nUpdated {MODIFIED}\n\n**Short answer:** {r['short']}\n\n## At a glance\n\n"
    t += "\n".join(f"- {k}: {v}" for k, v in r["facts"]) + "\n"
    for sec in r["sections"]:
        if sec["id"] == "countries": continue
        body = [(k, v) for k, v in sec["body"] if k != "html"]
        t += f"\n## {sec['h2']}\n\n{mdb(body, 0)}\n"
    t += "\n## Questions\n\n" + "\n\n".join(f"**{q}**\n{a}" for q, a in r["faq"]) + "\n"
    write_md(r["path"], t); md_count += 1

# Arabic pages point to the Arabic Markdown copy
for r in REG:
    if not r["ar"]: continue
    f = os.path.join(OUT, "ar", r["path"], "index.html")
    if not os.path.exists(f): continue
    h = open(f).read()
    h2 = h.replace(f'href="{SITE}{r["path"].rstrip("/")}.md"', f'href="{SITE}ar/{r["path"].rstrip("/")}.md"')
    if h2 != h: open(f, "w").write(h2)
print("markdown copies:", md_count)
print("sitemap urls:", len(ALL_URLS), "| llms.txt", len(llms), "chars | llms-full", len(full), "chars")
