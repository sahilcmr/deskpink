# -*- coding: utf-8 -*-
"""Share images (1200x630) for every guide and country page, in English and Arabic."""
import os, pickle, sys
import os, sys
HERE = os.path.dirname(os.path.realpath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from playwright.sync_api import sync_playwright
from guides import UI  # noqa: F401  (only for translations of shared labels)
import json

OUT = ROOT
F = "file://" + ROOT + "/assets/fonts/"
IMG = "file://" + ROOT + "/assets/img/"
REG = pickle.load(open(os.path.join(HERE, "registry.pkl"), "rb"))
AR = json.load(open(os.path.join(ROOT, "tools", "i18n_ar_pages.json")))
E = lambda x: x[0] if isinstance(x, tuple) else x
os.makedirs(f"{OUT}/assets/og", exist_ok=True)

CSS = f"""
@font-face{{font-family:FD;src:url({F}funnel-display-latin-wght-normal.woff2);font-weight:300 800}}
@font-face{{font-family:FS;src:url({F}funnel-sans-latin-wght-normal.woff2);font-weight:300 800}}
@font-face{{font-family:KU;src:url({F}noto-kufi-arabic-wght.woff2);font-weight:100 900}}
@font-face{{font-family:PX;src:url({F}ibm-plex-sans-arabic-500.woff2);font-weight:500}}
html,body{{margin:0;overflow:hidden;width:1200px;height:630px}}
body{{width:1200px;height:630px;background:linear-gradient(160deg,#FBF9F6 0%,#ECE4D9 100%);color:#2B2A30;position:relative;overflow:hidden;font-family:FS,PX}}
.logo{{position:absolute;top:60px;height:38px}}
.eb{{position:absolute;top:158px;display:flex;align-items:center;gap:16px;font:600 21px FS;letter-spacing:.09em;text-transform:uppercase;color:#38363D}}
.eb i{{display:inline-flex;gap:7px}} .eb i b{{width:11px;height:11px;border-radius:50%;background:#E8236F}} .eb i b+b{{background:#F29BBD}} .eb i b+b+b{{background:#F8D0E0}}
h1{{position:absolute;top:205px;margin:0;font-family:FD;font-weight:500;letter-spacing:-.035em;line-height:1.03;width:930px}}
h1 span{{color:#A3978A}}
.pill{{position:absolute;bottom:54px;background:#2B2A30;color:#fff;border-radius:999px;padding:15px 28px;font:500 24px FS}}
.url{{position:absolute;bottom:66px;font:500 23px FS;color:#7A736B}}
.flags{{position:absolute;top:52px;display:flex;align-items:center;gap:12px}}
.flags img{{width:62px;height:62px;border-radius:50%;box-shadow:0 0 0 4px #fff}}
.flags svg{{width:26px;height:26px}}
.ring{{position:absolute;width:520px;height:520px;border-radius:50%;border:2px solid rgba(232,35,111,.10);top:-170px}}
.ring.b{{width:760px;height:760px;top:-290px}}
body.en .logo,body.en .eb,body.en h1,body.en .url{{left:72px}} body.en .pill,body.en .flags{{right:72px}} body.en .ring{{right:-150px}} body.en .ring.b{{right:-270px}}
body.ar{{direction:rtl;font-family:PX}}
body.ar .logo,body.ar .eb,body.ar h1,body.ar .url{{right:72px}} body.ar .pill,body.ar .flags{{left:72px}} body.ar .ring{{left:-150px}} body.ar .ring.b{{left:-270px}}
body.ar .eb{{letter-spacing:0;text-transform:none;font:600 23px PX}}
body.ar h1{{font-family:KU;letter-spacing:0;line-height:1.3}}
body.ar .pill{{font:500 24px PX}}
"""
ARROW = '<svg viewBox="0 0 24 24" fill="none" stroke="#7A736B" stroke-width="2"><path d="M4 12h15M13 6l6 6-6 6"/></svg>'

def html(lang, eyebrow, a, b, pill, flag=None):
    logo = "dp-arabic-ink.svg" if lang == "ar" else "dp-line-ink.svg"
    flags = f'<div class="flags"><img src="{IMG}flag-{flag}.svg">{ARROW}<img src="{IMG}flag-sa.svg"></div>' if flag else ""
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head>
<body class="{lang}"><div class="ring"></div><div class="ring b"></div>
<img class="logo" src="{IMG}{logo}">{flags}
<div class="eb"><i><b></b><b></b><b></b></i><span>{eyebrow}</span></div>
<h1 id="t">{a}<br><span>{b}</span></h1>
<div class="url">deskpink.com</div><div class="pill">{pill}</div>
</body></html>"""

PILL = {"en": "Ejar virtual office · Riyadh", "ar": "مكتب افتراضي بعقد إيجار · الرياض"}
jobs = []
for r in REG:
    if r["kind"] in ("guide", "glossary"):
        g = r["data"]
        pill = {"en": "License each CR activity in 90 days", "ar": "رخّص كل نشاط في السجل خلال 90 يوماً"} if g["slug"] == "90-day-activity-licence-rule" else PILL
        jobs.append((g["og"], "en", E(g["eyebrow"]), E(g["h1a"]), E(g["h1b"]), pill["en"], None))
        jobs.append((g["og"] + "-ar", "ar", g["eyebrow"][1], g["h1a"][1], g["h1b"][1], pill["ar"], None))
    elif r["kind"] == "country":
        c = r["data"]
        jobs.append((f"abroad-{c['code']}", "en", f"For founders in {c['name']}", "Your Saudi Ejar address,", f"sorted from {c['name']}.", "From USD 900 a month", c["flag"]))
    elif r["kind"] == "abroad":
        jobs.append(("abroad", "en", "For founders abroad", "Your Saudi address,", "sorted from anywhere.", "From USD 900 a month", None))
    elif r["kind"] == "answers":
        from content_answers import CLUSTERS, HUB
        jobs.append(("answers", "en", "Answers", E(HUB["h1a"]), E(HUB["h1b"]), PILL["en"], None))
        jobs.append(("answers-ar", "ar", "إجابات", HUB["h1a"][1], HUB["h1b"][1], PILL["ar"], None))
        for k, lab, intro in CLUSTERS:
            jobs.append((f"answers-{k}", "en", "Answers", E(lab) + ",", "answered.", PILL["en"], None))
            jobs.append((f"answers-{k}-ar", "ar", "إجابات", lab[1] + "،", "بإجابات واضحة.", PILL["ar"], None))
    elif r["kind"] == "index":
        jobs.append(("guides", "en", "Guides", "Ejar, CR and Balady,", "made clear.", PILL["en"], None))
        jobs.append(("guides-ar", "ar", "الأدلة", "إيجار والسجل وبلدي،", "بوضوح.", PILL["ar"], None))

with sync_playwright() as pw:
    b = pw.chromium.launch(); pg = b.new_page(viewport={"width": 1200, "height": 630})
    for name, lang, eb, a, bb, pill, flag in jobs:
        open(os.path.join(HERE, "og_tmp.html"), "w").write(html(lang, eb, a, bb, pill, flag))
        pg.goto("file://" + os.path.join(HERE, "og_tmp.html"), wait_until="load")
        pg.evaluate("document.fonts.ready")
        pg.evaluate("""() => {const t=document.getElementById('t');let s=94;t.style.fontSize=s+'px';
            while((t.offsetHeight>300||t.scrollWidth>t.clientWidth+2)&&s>44){s-=2;t.style.fontSize=s+'px';}}""")
        pg.wait_for_timeout(60)
        pg.screenshot(path=f"{OUT}/assets/og/{name}.jpg", type="jpeg", quality=86)
    b.close()
print(len(jobs), "share images")
