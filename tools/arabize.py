"""Builds the Arabic (right-to-left) pages under /ar/ from the English pages.
Usage: pip install beautifulsoup4, then python3 tools/arabize.py
Edit the Arabic wording in tools/i18n_ar.py (key = the exact English text), run it again, and commit.
It prints any visible English text that has no Arabic translation yet."""
import json, os, posixpath, re, sys
from bs4 import BeautifulSoup, Comment, Doctype, NavigableString
sys.path.insert(0, os.path.dirname(os.path.realpath(__file__)))
from i18n_ar import AR

OUT = os.path.dirname(os.path.dirname(os.path.realpath(__file__)))
SITE = "https://www.deskpink.com/"
PAGES = {"index.html": "", "uae/index.html": "uae/", "global/index.html": "global/", "solutions/index.html": "solutions/"}
ATTRS = ("alt", "aria-label", "placeholder", "title", "data-need", "data-v", "data-name", "data-empty")
PHONE = "+966 57 067 2946"
missing = {}

def norm(t): return re.sub(r"\s+", " ", t).strip()

def tr(text, where):
    k = norm(text)
    if not k: return None
    if k in AR: return AR[k]
    if re.search(r"[A-Za-z]{3}", k) and k != "html" and not re.fullmatch(r"[\w.+@-]+\.(com|co)|[\w.+-]+@[\w.-]+", k):
        missing.setdefault(k, set()).add(where)
    return None

def is_page_url(u):
    p = u.split("#")[0]
    return p in ("", ".", "./") or p.endswith("/") or p.endswith("index.html")

def fix_url(u, en_dir, ar_dir):
    if not u or re.match(r"(?i)^([a-z][a-z0-9+.-]*:|#|/)", u): return u
    path, _, frag = u.partition("#")
    frag = ("#" + frag) if frag else ""
    page = is_page_url(path)
    target = posixpath.normpath(posixpath.join(en_dir, path)) if path else en_dir
    target = "" if target in (".", "") else target
    if page:
        if target.endswith("index.html"): target = target[: -len("index.html")]
        target = target.rstrip("/")
        target = "ar" + ("/" + target if target else "")
        rel = posixpath.relpath(target, ar_dir.rstrip("/") or ".")
        rel = (rel if rel != "." else "./").rstrip("/") + ("/" if rel != "." else "")
        return rel + frag
    rel = posixpath.relpath(target, ar_dir.rstrip("/") or ".")
    return rel + frag

def tr_json(o, where):
    if isinstance(o, str):
        if o in AR: return AR[o]
        extra = {"Riyadh": "الرياض", "Saudi Arabia": "المملكة العربية السعودية", "SA": o}
        if o in extra: return extra[o]
        if re.search(r"[A-Za-z]{4}", o) and not o.startswith("http") and "@" not in o:
            missing.setdefault(o, set()).add(where + " (json-ld)")
        return o
    if isinstance(o, list): return [tr_json(x, where) for x in o]
    if isinstance(o, dict):
        return {k: (v if k in ("@type", "@id", "url", "image", "logo", "email", "telephone", "priceCurrency", "price") else tr_json(v, where)) for k, v in o.items()}
    return o

def build(src, page):
    html = open(f"{OUT}/{src}").read()
    s = BeautifulSoup(html, "html.parser")
    en_dir = posixpath.dirname(src)              # "" or "uae"
    ar_dir = posixpath.join("ar", en_dir)        # "ar" or "ar/uae"
    where = src

    s.html["lang"] = "ar"; s.html["dir"] = "rtl"

    # text nodes
    for t in list(s.find_all(string=True)):
        if isinstance(t, (Comment, Doctype)) or t.parent.name in ("script", "style"): continue
        raw = str(t); k = norm(raw)
        if not k: continue
        a = tr(raw, where)
        if a is None: continue
        lead = raw[: len(raw) - len(raw.lstrip())]; trail = raw[len(raw.rstrip()):]
        t.replace_with(lead + a + trail)

    # attributes
    for el in s.find_all(True):
        for a in ATTRS:
            if el.has_attr(a) and isinstance(el[a], str):
                v = tr(el[a], where + f" @{a}")
                if v is not None: el[a] = v
        if el.name == "meta" and el.has_attr("content") and (el.get("name") in ("description", "twitter:title", "twitter:description") or str(el.get("property", "")) in ("og:title", "og:description")):
            v = tr(el["content"], where + " @meta")
            if v is not None: el["content"] = v
        for a in ("href", "src"):
            if el.has_attr(a): el[a] = fix_url(el[a], en_dir, ar_dir)

    # head extras
    url = SITE + "ar/" + page
    can = s.find("link", rel="canonical"); can["href"] = url
    ogu = s.find("meta", property="og:url"); ogu["content"] = url
    s.find("meta", property="og:site_name")["content"] = "ديسك بينك"
    loc = s.new_tag("meta", property="og:locale"); loc["content"] = "ar_SA"; ogu.insert_after(loc)
    # Arabic fonts: preload
    last_pre = s.find_all("link", rel="preload")[-1]
    for f in ("ibm-plex-sans-arabic-400.woff2", "noto-kufi-arabic-wght.woff2"):
        l = s.new_tag("link", rel="preload", href=fix_url("assets/fonts/" + f, "", ar_dir), crossorigin="")
        l["as"] = "font"; l["type"] = "font/woff2"; last_pre.insert_after(l); last_pre = l

    # language toggle: now points to English
    for a in s.select("[data-lang-toggle]"):
        a["href"] = (posixpath.relpath(page.rstrip("/") or ".", ar_dir.rstrip("/") or ".")) if page else posixpath.relpath(".", ar_dir)
        a["href"] = a["href"].rstrip("/") + "/" if a["href"] != "." else "./"
        a["hreflang"] = "en"; a["lang"] = "en"; a.string = "English"

    # JSON-LD
    for sc in s.find_all("script", type="application/ld+json"):
        d = json.loads(sc.string)
        d = tr_json(d, where)
        for node in d.get("@graph", []): node["inLanguage"] = "ar"
        sc.string = json.dumps(d, ensure_ascii=False)

    # keep phone numbers left-to-right inside Arabic text
    for t in list(s.find_all(string=lambda x: x and PHONE in x)):
        if t.parent.name in ("script", "style"): continue
        parts = str(t).split(PHONE)
        new = []
        for i, p in enumerate(parts):
            new.append(NavigableString(p))
            if i < len(parts) - 1:
                b = s.new_tag("bdi", dir="ltr"); b.string = PHONE; new.append(b)
        t.replace_with(*new)

    # Arabic activity names load after the English list
    for sc in s.find_all("script", src=True):
        if sc["src"].endswith("assets/js/activities.js"):
            n = s.new_tag("script", src=sc["src"].replace("activities.js", "activities.ar.js")); sc.insert_after(n); break

    # body marker
    s.body["class"] = (s.body.get("class") or []) + ["ar"]
    path = f"{OUT}/{ar_dir}/index.html"
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "w").write(str(s))
    return path

for src, page in PAGES.items():
    print("wrote", build(src, page))

# sitemap: every page in English and Arabic, with alternates
def alts(p):
    if p == "solutions/":
        return [("en-SA", "solutions/"), ("ar-SA", "ar/solutions/")]
    return [("en-SA", ""), ("ar-SA", "ar/"), ("en-AE", "uae/"), ("ar-AE", "ar/uae/"), ("en", "global/"), ("ar", "ar/global/")]
prio = {"": "1.0", "solutions/": "0.7", "uae/": "0.6", "global/": "0.6"}
rows = []
for p in ("", "solutions/", "uae/", "global/"):
    for loc in (p, "ar/" + p):
        al = "".join(f'<xhtml:link rel="alternate" hreflang="{h}" href="{SITE}{q}"/>' for h, q in alts(p))
        rows.append(f'  <url><loc>{SITE}{loc}</loc><changefreq>monthly</changefreq><priority>{prio[p] if not loc.startswith("ar/") else str(round(float(prio[p]) - 0.1, 1))}</priority>\n    {al}</url>')
open(f"{OUT}/sitemap.xml", "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + "\n".join(rows) + "\n</urlset>\n")

if missing:
    print("\nUNTRANSLATED:")
    for k, v in missing.items(): print(" -", k, "  <", ",".join(sorted(v)))
else:
    print("all strings translated")
