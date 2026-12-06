# -*- coding: utf-8 -*-
"""Writes sitemap.xml, robots.txt, llms.txt, llms-full.txt and the IndexNow key file."""
import json, os, pickle, re, sys
import os, sys
HERE = os.path.dirname(os.path.realpath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content_guides import GUIDES, S, MODIFIED
from content_extra import GLOSSARY, ABROAD, COUNTRIES

OUT = ROOT
SITE = "https://www.deskpink.com/"
REG = pickle.load(open(os.path.join(HERE, "registry.pkl"), "rb"))
INDEXNOW_KEY = "6f3c9b1e2d8a4f7095c1e4b7a2d9f0c3"

E = lambda x: x[0] if isinstance(x, tuple) else x

# ---------------- sitemap ----------------
core = [("", "1.0", True), ("solutions/", "0.7", True), ("uae/", "0.6", True), ("global/", "0.6", True)]
pages = core + [(r["path"], r["prio"], r["ar"]) for r in REG]
def alts(p, has_ar):
    if p in ("", "uae/", "global/"):
        return [("en-SA", ""), ("ar-SA", "ar/"), ("en-AE", "uae/"), ("ar-AE", "ar/uae/"), ("en", "global/"), ("ar", "ar/global/"), ("x-default", "")]
    if has_ar: return [("en", p), ("ar", "ar/" + p), ("x-default", p)]
    return []
rows = []
for p, prio, has_ar in pages:
    locs = [p] + (["ar/" + p] if has_ar else [])
    for loc in locs:
        al = "".join(f'<xhtml:link rel="alternate" hreflang="{h}" href="{SITE}{q}"/>' for h, q in alts(p, has_ar))
        pr = prio if not loc.startswith("ar/") else f"{max(float(prio) - 0.1, 0.1):.1f}"
        rows.append(f'  <url><loc>{SITE}{loc}</loc><lastmod>{MODIFIED}</lastmod><priority>{pr}</priority>{al}</url>')
open(f"{OUT}/sitemap.xml", "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + "\n".join(rows) + "\n</urlset>\n")
ALL_URLS = [SITE + loc for p, prio, has_ar in pages for loc in ([p] + (["ar/" + p] if has_ar else []))]
json.dump(ALL_URLS, open(os.path.join(HERE, "all_urls.json"), "w"), indent=0)

# ---------------- robots ----------------
bots = ["GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-SearchBot", "Claude-User", "PerplexityBot", "Perplexity-User",
        "Google-Extended", "Applebot", "Applebot-Extended", "Bingbot", "Googlebot", "CCBot", "meta-externalagent", "DuckAssistBot", "MistralAI-User", "YandexBot"]
robots = "# Desk Pink: everyone, including AI search and assistants, is welcome to read this site.\nUser-agent: *\nAllow: /\n\n"
robots += "".join(f"User-agent: {b}\nAllow: /\n\n" for b in bots)
robots += f"Sitemap: {SITE}sitemap.xml\n"
open(f"{OUT}/robots.txt", "w").write(robots)

# ---------------- IndexNow key ----------------
open(f"{OUT}/{INDEXNOW_KEY}.txt", "w").write(INDEXNOW_KEY)

# ---------------- llms.txt ----------------
g90 = next(g for g in GUIDES if g["slug"] == "90-day-activity-licence-rule")
llms = f"""# Desk Pink

> Desk Pink provides Ejar virtual offices in Riyadh, Saudi Arabia: a registered business address with a commercial lease registered on Ejar in the client company's name. Companies use it for the Balady municipal licence, the national address, CR and MISA steps. Ejar Virtual Office: SAR 40,500 a year (SAR 3,375 a month, about USD 900) or SAR 10,650 a quarter, excluding 15% VAT. Ejar Dedicated Office: SAR 72,900 a year. Replies within 24 hours on WhatsApp +971 50 296 4567 or riyadh@deskpink.com. Websites in English and Arabic.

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
llms += f"\n## Service and prices\n- [Ejar virtual office in Riyadh]({SITE}): plans, prices, setup steps, documents, contract terms, CR confirmation calculator.\n- [Business solutions]({SITE}solutions/): branding, film, digital and launches for companies in Saudi Arabia.\n"
llms += f"\n## For founders abroad\n- [From abroad]({SITE}abroad/): {ABROAD['desc']}\n"
for c in COUNTRIES:
    llms += f"- [{c['short_name']}]({SITE}abroad/{c['code']}/): {c['desc']}\n"
llms += f"\n## Arabic\n- [الصفحة الرئيسية]({SITE}ar/)\n- [قاعدة الـ90 يوماً]({SITE}ar/guides/90-day-activity-licence-rule/)\n- [متطلب عقد إيجار]({SITE}ar/ejar-requirement/)\n"
llms += f"\n## Optional\n- [Full text of the guides]({SITE}llms-full.txt)\n- [Sitemap]({SITE}sitemap.xml)\n"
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
open(f"{OUT}/llms-full.txt", "w").write(full)
print("sitemap urls:", len(ALL_URLS), "| llms.txt", len(llms), "chars | llms-full", len(full), "chars")
