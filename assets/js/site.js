/* Desk Pink website interactions. Plain JavaScript, no libraries. */
(() => {
  const C = window.DESK_PINK || {};
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const body = document.body;
  const REGION = body.dataset.region || "sa";
  const AR = document.documentElement.lang === "ar";
  const T = AR ? {
    region: { sa: "المملكة العربية السعودية", uae: "الإمارات", global: "عالمي" },
    helloSol: "السلام عليكم ديسك بينك، أود الحديث عن العلامة التجارية والتسويق.", hello: "السلام عليكم ديسك بينك، أود البدء.",
    lRegion: "المنطقة", lActivity: "النشاط", lPackage: "الباقة", lDocs: "المستندات الجاهزة", lLooking: "ما أبحث عنه", docsOf: (n, m) => `${n} من ${m}`,
    mailSubject: r => `ديسك بينك ${r}: استفسار جديد`, regNo: "رقم التسجيل",
    comboEmpty: "لا توجد نتيجة مطابقة. اكتب نشاطك بكلماتك أو اختر «أخرى».", comboOther: "أخرى: سأكتب نشاطي بنفسي",
    comboNote: "من التصنيف السعودي للأنشطة الاقتصادية (ISIC4). اختر الأقرب لنشاطك.", typeAct: "اكتب نشاطك",
    crEmpty: "رقم سجلك التجاري", actEmpty: "نشاطك", pkgEmpty: "مكتب، الرياض", ready: "جاهز للبدء", draft: "مسودة",
    pkgWord: "الباقة", paidY: "مدفوع سنوياً", paidQ: "مدفوع ربع سنوي", perY: "في السنة، تُدفع عند التوقيع", perQ: "في الربع، الأول عند التوقيع", perMonth: n => `${n} ر.س شهرياً`,
    ofN: (n, m) => `${n} من ${m}`, tapAdd: "اضغط للإضافة", added: "أُضيف إلى رسالتك",
    bHello: "السلام عليكم ديسك بينك، هذا ملخص مشروعي.", bServices: "الخدمات", bCompany: "الشركة", bStart: "موعد البدء", bBudget: "الميزانية", bNotes: "ملاحظات",
    bName: "الاسم", bEmail: "البريد الإلكتروني", bPhone: "الجوال", bReach: "أفضل طريقة للتواصل معي", bWa: "واتساب",
    bDoneH: "تم استلام ملخصك. شكراً لك.", bDoneP: c => `سنتواصل معك عبر ${c} خلال 24 ساعة.`, bChat: "تحدث معنا على واتساب الآن",
    future: "هذا التاريخ في المستقبل. أضف تاريخ تسجيل سجلك التجاري.", dueToday: "مستحق اليوم",
    days: n => n === 1 ? "يوم واحد" : n === 2 ? "يومان" : n <= 10 ? `${fmtN(n)} أيام` : `${fmtN(n)} يوماً`,
    dayWord: n => n === 1 ? "يوم" : n === 2 ? "يومان" : n <= 10 ? "أيام" : "يوماً", capSuffix: "حتى تأكيد سجلك التجاري",
    lastDue: (p, q) => `كان آخر موعد استحقاق لك ${p}. إن لم تؤكد سجلك بعد، فافعل ذلك قبل ${q}.`,
    lPage: "الصفحة", lSource: "المصدر", waQ: r => `السلام عليكم ديسك بينك (${r})، لدي سؤال.`, waQSol: "السلام عليكم ديسك بينك، لدي سؤال عن العلامة التجارية والتسويق.",
    addDate: "أضف تاريخاً", nPassed: "انتهت المهلة",
    nLate: "انقضت الـ90 يوماً. اسأل المسجل عن التمديد، أو أعد قيد النشاط ورخّصه.",
    nSoon: "بقي أقل من أسبوعين. أمّن عنوانك الموثق على إيجار الآن ليُقدَّم طلب بلدي في الوقت.",
    ocPick: "اختر نوع المكتب وأدخل المساحة", ocArea: "أدخل المساحة بالمتر المربع",
    ocPass: (a, m) => `${a} م² تستوفي الحد الأدنى البالغ ${m} م² لهذا النوع.`, ocFail: (a, m) => `${a} م² أقل من الحد الأدنى البالغ ${m} م² لهذا النوع.`,
    ocSide: "والضلع الأقصر يجب ألا يقل عن 4 م.", ocSideFail: s => `الضلع الأقصر ${s} م أقل من 4 م المطلوبة للمكاتب المجزأة.`,
    ocNotes: { external: "يكون في دور أرضي، أو أرضي مع ميزانين، في موقع تجاري أو متعدد الاستخدام.", partitioned: "يحتاج مدخلاً مستقلاً ولوحة إرشادية داخلية ومصدر تهوية، ورخصة مستقلة لكل مكتب.", incubator: "يجب أن تكون الحاضنة مرخّصة من منشآت، ويحتاج المكتب المغلق رخصة مستقلة.", addon: "الجدول يذكر 4 م²، لكن قواعد الأنشطة الإضافية في الوثيقة نفسها تشترط 6 م² لكل نشاط إضافي، فخطّط لـ6 م².", standalone: "لا يوجد حد أدنى ثابت؛ تطبق اشتراطات البناء المعتمدة في المنطقة.", shared: "المكتب المشترك أو العنوان وحده ليس من أنواع المكاتب في الاشتراطات. اسأل إن كانت المساحة حاضنة أعمال مرخّصة من منشآت توفر مكاتب مغلقة (7 م²)." },
    ocNoMin: "لا يوجد حد أدنى ثابت لهذا النوع.", ocNoType: "ليس نوع مكتب قابلاً للترخيص بذاته.",
    ocAlso: "مطلوب أيضاً: سجل تجاري ساري يتضمن النشاط، وعقد إيجار موثق (أو صك ملكية)، وموافقة الدفاع المدني.",
    pvText: "نستخدم ملفات تعريف الارتباط التحليلية لمعرفة الصفحات المفيدة للزوار.", pvYes: "موافق", pvNo: "رفض", pvLink: "الخصوصية"
  } : {
    region: { sa: "Saudi Arabia", uae: "UAE", global: "Global" },
    helloSol: "Hello Desk Pink, I'd like to talk about branding and marketing.", hello: "Hello Desk Pink, I'd like to start.",
    lRegion: "Region", lActivity: "Activity", lPackage: "Package", lDocs: "Documents ready", lLooking: "Looking for", docsOf: (n, m) => `${n} of ${m}`,
    mailSubject: r => `Desk Pink ${r}: new enquiry`, regNo: "Registration number",
    comboEmpty: "No match in the list. Keep your own words, or choose Other.", comboOther: "Other: I’ll type my activity",
    comboNote: "From the Saudi activity classification (ISIC4). Pick the closest match.", typeAct: "Type your activity",
    crEmpty: "Your CR number", actEmpty: "Your activity", pkgEmpty: "Office, Riyadh", ready: "Ready to start", draft: "Draft",
    pkgWord: "Package", paidY: "paid yearly", paidQ: "paid quarterly", perY: "a year, paid on signing", perQ: "a quarter, the first on signing", perMonth: n => `SAR ${n} a month`,
    ofN: (n, m) => `${n} of ${m}`, tapAdd: "Tap to add", added: "Added to your message",
    bHello: "Hello Desk Pink, here's my project brief.", bServices: "Services", bCompany: "Company", bStart: "Start", bBudget: "Budget", bNotes: "Notes",
    bName: "Name", bEmail: "Email", bPhone: "Phone", bReach: "Best way to reach me", bWa: "WhatsApp",
    bDoneH: "Brief received. Thank you.", bDoneP: c => `We’ll contact you by ${c.toLowerCase()} within 24 hours.`, bChat: "Chat on WhatsApp now",
    future: "That date is in the future. Add the date your CR was registered.", dueToday: "Due today",
    days: n => `${fmtN(n)} days`, dayWord: n => n === 1 ? "day" : "days", capSuffix: "until your CR confirmation",
    lastDue: (p, q) => `Your last due date was ${p}. If you haven't confirmed it yet, do it before ${q}.`,
    lPage: "Page", lSource: "Source", waQ: r => `Hello Desk Pink (${r}), I have a question.`, waQSol: "Hello Desk Pink, I have a question about branding and marketing.",
    addDate: "Add a date", nPassed: "Passed",
    nLate: "The 90 days have passed. Ask the registrar about an extension, or register the activity again and license it.",
    nSoon: "Less than two weeks left. Secure your Ejar address now so Balady can be filed in time.",
    ocPick: "Choose a type and enter the area", ocArea: "Enter the area in m²",
    ocPass: (a, m) => `${a} m² meets the ${m} m² minimum for this type.`, ocFail: (a, m) => `${a} m² is below the ${m} m² minimum for this type.`,
    ocSide: "The shorter side must also be at least 4 m.", ocSideFail: s => `The shorter side of ${s} m is under the 4 m needed for partitioned offices.`,
    ocNotes: { external: "It must be on a ground floor, or ground floor plus mezzanine, in a commercial or mixed-use location.", partitioned: "It needs its own entrance, an internal direction sign and a ventilation source, and each office needs its own licence.", incubator: "The incubator must be licensed by Monsha'at, and the closed office needs its own licence.", addon: "The area table says 4 m², but the same document's add-on rules set 6 m² for each additional activity, so plan for 6 m².", standalone: "No fixed minimum: the approved building regulations for the area apply.", shared: "A shared desk or an address on its own is not one of the office types in the requirements. Ask whether the space is a Monsha'at-licensed business incubator with closed offices (7 m²)." },
    ocNoMin: "No fixed minimum for this type.", ocNoType: "Not a licensable office type on its own.",
    ocAlso: "Also needed: a valid CR listing the activity, an Ejar contract (or title deed) and Civil Defence approval.",
    pvText: "We use analytics cookies to see which pages help people.", pvYes: "Accept", pvNo: "Decline", pvLink: "Privacy"
  };
  const REGION_NAME = T.region[REGION];
  const TOPIC = body.dataset.topic || "";
  const state = { cr: "", activity: "", code: "", pkg: "", plan: "yearly", docs: [], need: [] };
  const fmtN = n => Math.round(n).toLocaleString("en-US");

  /* 0. Analytics: Google Analytics 4, Microsoft Clarity, Vercel Web Analytics.
     IDs live in config.js. Visitors in Europe (by time zone) are asked first; everyone else can decline any time. */
  const tz = (Intl.DateTimeFormat().resolvedOptions().timeZone || "");
  const EU = /^Europe\//.test(tz) || /^Atlantic\/(Reykjavik|Canary|Madeira|Azores|Faroe)/.test(tz);
  const store = { get: k => { try { return localStorage.getItem(k); } catch (e) { return null; } }, set: (k, v) => { try { localStorage.setItem(k, v); } catch (e) {} } };
  let consent = store.get("dp-consent");
  const allowed = () => consent === "yes" || (!EU && consent !== "no");
  const addScript = (src, defer) => { const s = document.createElement("script"); s.async = !defer; s.defer = !!defer; s.src = src; document.head.appendChild(s); };
  window.dataLayer = window.dataLayer || [];
  const gtag = window.gtag = window.gtag || function () { window.dataLayer.push(arguments); };
  let clarityOn = false;
  const startClarity = () => {
    if (clarityOn || !C.clarity) return; clarityOn = true;
    (function (c, l, a, r, i, t, y) { c[a] = c[a] || function () { (c[a].q = c[a].q || []).push(arguments); }; t = l.createElement(r); t.async = 1; t.src = "https://www.clarity.ms/tag/" + i; y = l.getElementsByTagName(r)[0]; y.parentNode.insertBefore(t, y); })(window, document, "clarity", "script", C.clarity);
    window.clarity("consent");
    window.clarity("set", "language", AR ? "ar" : "en");
  };
  if (C.ga4) {
    const g = allowed() ? "granted" : "denied";
    gtag("consent", "default", { analytics_storage: g, ad_storage: g, ad_user_data: g, ad_personalization: g, wait_for_update: 500 });
    gtag("js", new Date());
    gtag("config", C.ga4, { page_language: AR ? "ar" : "en", site_region: REGION });
    addScript("https://www.googletagmanager.com/gtag/js?id=" + C.ga4);
  }
  if (C.vercelAnalytics) { window.va = window.va || function () { (window.vaq = window.vaq || []).push(arguments); }; addScript("/_vercel/insights/script.js", true); }
  if (allowed()) startClarity();
  const grant = yes => {
    consent = yes ? "yes" : "no"; store.set("dp-consent", consent);
    const g = yes ? "granted" : "denied";
    if (C.ga4) gtag("consent", "update", { analytics_storage: g, ad_storage: g, ad_user_data: g, ad_personalization: g });
    if (yes) startClarity();
  };
  if (EU && !consent && (C.ga4 || C.clarity)) {
    const logo = document.querySelector(".logo");
    const home = logo ? logo.getAttribute("href") : "./";
    const bar = document.createElement("div");
    bar.className = "privacy-bar"; bar.setAttribute("role", "dialog"); bar.setAttribute("aria-label", T.pvLink);
    bar.innerHTML = `<p>${T.pvText} <a href="${home === "./" ? "" : home}privacy/">${T.pvLink}</a></p><div class="row"><button class="btn sm" type="button" data-pv="1">${T.pvYes}</button><button class="btn ghost sm" type="button" data-pv="0">${T.pvNo}</button></div>`;
    bar.addEventListener("click", e => { const b = e.target.closest("[data-pv]"); if (!b) return; grant(b.dataset.pv === "1"); bar.remove(); });
    document.body.appendChild(bar);
  }
  const track = (name, params = {}) => {
    const p = Object.assign({ page_path: location.pathname, language: AR ? "ar" : "en", site_region: REGION }, params);
    if (C.ga4) gtag("event", name, p);
    if (clarityOn && window.clarity) window.clarity("event", name);
    if (window.va) window.va("event", { name: name });
  };
  window.dpTrack = track;
  /* Where the visitor came from (UTM tags), kept for this visit and added to the WhatsApp message */
  /* Visits from AI assistants (ChatGPT, Perplexity, Gemini, Copilot, Claude and others) are tagged too */
  const AI_REF = [["chatgpt", /(^|\.)(chatgpt\.com|chat\.openai\.com|openai\.com)$/], ["perplexity", /(^|\.)perplexity\.ai$/], ["gemini", /(^|\.)(gemini\.google\.com|bard\.google\.com)$/],
    ["copilot", /(^|\.)(copilot\.microsoft\.com|copilot\.cloud\.microsoft)$/], ["claude", /(^|\.)claude\.ai$/], ["deepseek", /(^|\.)deepseek\.com$/], ["grok", /(^|\.)grok\.com$/],
    ["meta_ai", /(^|\.)meta\.ai$/], ["you", /(^|\.)you\.com$/], ["mistral", /(^|\.)chat\.mistral\.ai$/], ["phind", /(^|\.)phind\.com$/], ["duckduckgo_ai", /(^|\.)duck\.ai$/]];
  try {
    const q = new URLSearchParams(location.search);
    let ref = ""; try { ref = document.referrer ? new URL(document.referrer).hostname : ""; } catch (e) {}
    const us = (q.get("utm_source") || "").toLowerCase();
    const ai = AI_REF.find(([n, re]) => (ref && re.test(ref)) || (us && re.test(us.replace(/^https?:\/\//, "").split("/")[0])));
    if (q.get("utm_source")) sessionStorage.setItem("dp-src", [q.get("utm_source"), q.get("utm_medium"), q.get("utm_campaign")].filter(Boolean).join(" / "));
    else if (ai) sessionStorage.setItem("dp-src", "AI: " + ai[0]);
    if (ai && !sessionStorage.getItem("dp-ai")) { sessionStorage.setItem("dp-ai", ai[0]); track("ai_referral", { ai_engine: ai[0], referrer_host: ref || us }); }
  } catch (e) {}
  const srcTag = () => { try { return sessionStorage.getItem("dp-src") || ""; } catch (e) { return ""; } };
  const trailer = () => { const L = ["", `${T.lPage}: ${location.host}${location.pathname}`]; const s = srcTag(); if (s) L.push(`${T.lSource}: ${s}`); return L; };
  document.addEventListener("click", e => {
    const a = e.target.closest("a"); if (!a) return;
    const h = a.getAttribute("href") || "";
    if (a.hasAttribute("data-wa-direct")) track("whatsapp_click", { link_location: a.closest(".wa-float") ? "float" : a.closest(".mbar") ? "mobile_bar" : a.closest("footer") ? "footer" : "page" });
    else if (h.startsWith("mailto:")) track("email_click");
    else if (a.hasAttribute("data-lang-toggle")) track("language_switch", { to_language: AR ? "en" : "ar" });
    else if (a.matches("[data-wa]")) track("whatsapp_click", { link_location: "after_form" });
  });
  const fmtD = d => d.toLocaleDateString(document.documentElement.lang === "ar" ? "ar-SA-u-ca-gregory-nu-latn" : "en-GB", { day: "numeric", month: "short", year: "numeric" });

  /* 1. Header: hide the region bar on scroll, thin reading progress line */
  const head = $(".site-head"), bar = $(".progress");
  const onScroll = () => {
    const y = scrollY;
    head && head.classList.toggle("scrolled", y > 40);
    if (y < 300) $$(".nav ul a.on").forEach(l => l.classList.remove("on"));
    if (bar) {
      const h = document.documentElement.scrollHeight - innerHeight;
      bar.style.transform = `scaleX(${h > 0 ? y / h : 0})`;
    }
    rail();
  };
  addEventListener("scroll", onScroll, { passive: true });

  /* 2. Region menu: the flag next to the logo opens Saudi Arabia, UAE and Global */
  $$("[data-region]").forEach(box => {
    const btn = $(".region-btn", box);
    const set = open => { box.classList.toggle("open", open); btn.setAttribute("aria-expanded", open); };
    btn.addEventListener("click", e => { e.stopPropagation(); set(!box.classList.contains("open")); if (box.classList.contains("open")) { const a = $(".region-menu a.on", box) || $(".region-menu a", box); a && a.focus({ preventScroll: true }); } });
    document.addEventListener("click", e => { if (!box.contains(e.target)) set(false); });
    box.addEventListener("keydown", e => {
      const items = $$(".region-menu a", box), i = items.indexOf(document.activeElement);
      if (e.key === "Escape") { set(false); btn.focus(); }
      if (e.key === "ArrowDown" && box.classList.contains("open")) { e.preventDefault(); items[(i + 1) % items.length].focus(); }
      if (e.key === "ArrowUp" && box.classList.contains("open")) { e.preventDefault(); items[(i - 1 + items.length) % items.length].focus(); }
    });
    $$(".region-menu a", box).forEach(a => a.addEventListener("click", () => { try { localStorage.setItem("dp-region", a.getAttribute("href")); } catch (err) {} }));
  });

  /* 4. Reveal on scroll, and count-up numbers */
  const countUp = el => {
    const to = +el.dataset.count, dur = 1200, t0 = performance.now();
    if (reduce) { el.textContent = fmtN(to); return; }
    const step = t => {
      const p = Math.min(1, (t - t0) / dur), e = 1 - Math.pow(1 - p, 4);
      el.textContent = fmtN(to * e);
      if (p < 1) requestAnimationFrame(step);
    };
    requestAnimationFrame(step);
  };
  const io = new IntersectionObserver(es => es.forEach(e => {
    if (!e.isIntersecting) return;
    e.target.classList.add("in");
    $$("[data-count]", e.target).forEach(countUp);
    if (e.target.matches("[data-count]")) countUp(e.target);
    io.unobserve(e.target);
  }), { rootMargin: "0px 0px -8% 0px", threshold: 0.12 });
  $$(".rv, .hero-media").forEach(el => io.observe(el));

  /* 5. Lead forms: two fields, chips, live Ejar card, WhatsApp hand-off */

  /* Activity dropdown: search the full list, pick one, or choose Other and type your own */
  const ACTS = window.DP_ACTIVITIES || [];
  const esc = t => String(t).replace(/[&<>"']/g, ch => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[ch]));
  function initCombo(form) {
    const box = $("[data-combo]", form); if (!box) return;
    const input = $("input", box), list = $(".combo-list", box);
    let active = -1, opts = [];
    const open = on => { box.classList.toggle("open", on); input.setAttribute("aria-expanded", on); if (!on) { active = -1; input.removeAttribute("aria-activedescendant"); } };
    const render = q => {
      const terms = q.toLowerCase().split(/\s+/).filter(Boolean);
      const W = window.DP_ACT_WORDS || {};
      const nz = x => AR ? x.replace(/[\u064B-\u0652\u0640]/g, "").replace(/[أإآ]/g, "ا").replace(/ة/g, "ه").replace(/ى/g, "ي") : x;
      const hit = (g, it) => { const hay = nz((it[1] + " " + it[0] + " " + g + " " + (W[it[0]] || "")).toLowerCase()); return terms.every(t => hay.includes(nz(t))); };
      let html = "", n = 0, seen = new Set();
      ACTS.forEach(g => {
        const items = g.items.filter(it => hit(g.group, it) && !(terms.length && g.popular));
        const rows = items.filter(it => !terms.length || !seen.has(it[0] + it[1]));
        if (!rows.length) return;
        html += `<div class="cg-h">${esc(g.group)}</div>`;
        rows.forEach(it => { seen.add(it[0] + it[1]); html += `<div class="opt" role="option" id="${input.id}-o${n++}" data-v="${esc(it[1])}" data-code="${it[0]}"><span>${esc(it[1])}</span><em>${it[0]}</em></div>`; });
      });
      if (!n) html += `<div class="combo-empty">${T.comboEmpty}</div>`;
      html += `<div class="opt other" role="option" id="${input.id}-o${n}" data-other="1"><span>${T.comboOther}</span></div>`;
      if (REGION === "sa") html += `<div class="combo-note">${T.comboNote}</div>`;
      list.innerHTML = html; opts = $$(".opt", list); active = -1;
    };
    const mark = i => {
      opts.forEach(o => o.classList.remove("active"));
      active = i; const o = opts[i]; if (!o) return;
      o.classList.add("active"); input.setAttribute("aria-activedescendant", o.id); o.scrollIntoView({ block: "nearest" });
    };
    const choose = o => {
      if (!o) return;
      box.classList.remove("bad");
      if (o.dataset.other) { sync("activity", "", input); input.value = ""; input.placeholder = T.typeAct; open(false); input.focus(); return; }
      input.value = o.dataset.v; input.dataset.typed = ""; sync("activity", o.dataset.v, input, o.dataset.code); open(false);
    };
    input.addEventListener("focus", () => { render(input.dataset.typed ? input.value : ""); open(true); });
    input.addEventListener("click", () => { if (!box.classList.contains("open")) { render(""); open(true); } });
    input.addEventListener("input", () => { input.dataset.typed = "1"; render(input.value); open(true); });
    input.addEventListener("keydown", e => {
      if (e.key === "ArrowDown") { e.preventDefault(); if (!box.classList.contains("open")) { render(""); open(true); } mark(Math.min(active + 1, opts.length - 1)); }
      else if (e.key === "ArrowUp") { e.preventDefault(); mark(Math.max(active - 1, 0)); }
      else if (e.key === "Enter" && box.classList.contains("open") && active >= 0) { e.preventDefault(); choose(opts[active]); }
      else if (e.key === "Escape") open(false);
    });
    list.addEventListener("mousedown", e => { const o = e.target.closest(".opt"); if (o) { e.preventDefault(); choose(o); } });
    document.addEventListener("click", e => { if (!box.contains(e.target)) open(false); });
  }

  const forms = $$("[data-form]");
  const idLabel = form => ($("[name=cr]", form).closest(".field").querySelector("label") || {}).textContent || T.regNo;
  const message = form => {
    const hello = TOPIC === "solutions" ? T.helloSol : T.hello;
    const act = state.code ? `${state.activity} (ISIC ${state.code})` : state.activity;
    const L = [hello, "", `${T.lRegion}: ${REGION_NAME}`, `${idLabel(form)}: ${state.cr}`, `${T.lActivity}: ${act}`];
    if (state.pkg) L.push(`${T.lPackage}: ${state.pkg}`);
    if (state.docs.length) L.push(`${T.lDocs}: ${T.docsOf(state.docs.length, 5)}`);
    if (state.need.length) L.push(`${T.lLooking}: ${state.need.join(AR ? "، " : ", ")}`);
    return L.concat(trailer()).join("\n");
  };
  const waUrl = text => `https://wa.me/${C.whatsapp}?text=${encodeURIComponent(text)}`;
  const mailUrl = text => `mailto:${C.email}?subject=${encodeURIComponent(T.mailSubject(REGION_NAME))}&body=${encodeURIComponent(text)}`;

  const sync = (name, value, from, code) => {
    if (name === "cr") state.cr = value; else { state.activity = value; state.code = code || ""; }
    forms.forEach(f => {
      const i = $(`[name=${name}]`, f);
      if (i && i !== from) i.value = value;
    });
    live(name);
  };

  const liveEls = { cr: $$('[data-live="cr"]'), activity: $$('[data-live="activity"]'), pkg: $$('[data-live="pkg"]'), status: $$('[data-live="status"]') };
  const live = changed => {
    const put = (els, v, empty) => els.forEach(el => {
      el.textContent = v || el.dataset.empty || empty;
      el.classList.toggle("empty", !v);
      if (v && changed) { el.classList.remove("flash"); void el.offsetWidth; el.classList.add("flash"); }
    });
    put(liveEls.cr, state.cr, T.crEmpty);
    put(liveEls.activity, state.activity, T.actEmpty);
    put(liveEls.pkg, state.pkg ? state.pkg.split(" · ")[0].replace("Ejar ", "") : "", T.pkgEmpty);
    const ready = state.cr.trim().length >= 4 && state.activity.trim().length >= 2;
    liveEls.status.forEach(t => { t.textContent = ready ? T.ready : T.draft; t.classList.toggle("pink", ready); });
  };

  const valid = form => {
    let ok = true;
    const cr = $("[name=cr]", form), act = $("[name=activity]", form);
    const crOk = /\d/.test(cr.value) && cr.value.trim().length >= 4;
    const actOk = act.value.trim().length >= 2;
    cr.closest(".field").classList.toggle("bad", !crOk);
    act.closest(".field").classList.toggle("bad", !actOk);
    if (!crOk) { cr.focus(); ok = false; } else if (!actOk) { act.focus(); ok = false; }
    return ok;
  };

  forms.forEach(form => {
    $$("input[name]", form).forEach(i => i.addEventListener("input", () => {
      i.closest(".field").classList.remove("bad");
      sync(i.name, i.value, i);
    }));
    initCombo(form);
    const unpick = $("[data-unpick]", form);
    unpick && unpick.addEventListener("click", () => { if (state.pkg) setPkg(""); else { state.need = []; $$("[data-need].on").forEach(b => { b.classList.remove("on"); b.setAttribute("aria-pressed", "false"); const h = $(".pick-hint", b); if (h) h.textContent = T.tapAdd; }); forms.forEach(f => $(".picked", f).classList.remove("show")); } });
    form.addEventListener("submit", e => {
      e.preventDefault();
      if (!valid(form)) return;
      const text = message(form);
      const wa = waUrl(text);
      window.open(wa, "_blank", "noopener");
      track("generate_lead", { form_id: form.id, method: "whatsapp", activity_code: state.code || "other", package_name: state.pkg || "" });
      if (C.formEndpoint) {
        fetch(C.formEndpoint, { method: "POST", headers: { "Content-Type": "application/json", Accept: "application/json" },
          body: JSON.stringify({ language: AR ? "ar" : "en", region: REGION_NAME, id_number: state.cr, activity: state.activity, package: state.pkg, documents_ready: state.docs.length, looking_for: state.need.join(", "), message: text }) }).catch(() => {});
      }
      $$("[data-wa]", form).forEach(a => a.href = wa);
      $$("[data-mail]", form).forEach(a => a.href = mailUrl(text));
      form.classList.add("sent");
    });
    const edit = $(".edit", form);
    edit && edit.addEventListener("click", () => { form.classList.remove("sent"); $("[name=cr]", form).focus(); });
  });

  /* 6. Package picks from the price cards carry into the form */
  const setPkg = v => {
    state.pkg = v;
    forms.forEach(f => {
      const p = $(".picked", f); if (!p) return;
      p.classList.toggle("show", !!v);
      $("[data-picked]", p).textContent = v ? `${T.pkgWord}: ${v}` : "";
    });
    live("pkg");
  };
  const goStart = () => {
    const f = $("#start"); if (!f) return;
    f.scrollIntoView({ behavior: reduce ? "auto" : "smooth", block: "center" });
    setTimeout(() => { const empty = $$("input[name]", f).find(i => !i.value); (empty || $("[type=submit]", f)).focus({ preventScroll: true }); }, reduce ? 0 : 650);
  };
  $$("[data-pick]").forEach(b => b.addEventListener("click", () => {
    const plan = b.closest("[data-name]");
    setPkg(`${plan.dataset.name} · ${state.plan === "yearly" ? T.paidY : T.paidQ}`);
    track("select_plan", { plan_name: plan.dataset.name, billing: state.plan });
    goStart();
  }));
  $$("[data-go]").forEach(b => b.addEventListener("click", e => {
    const t = $(b.dataset.go); if (!t) return;
    e.preventDefault();
    if (b.dataset.go === "#start") goStart(); else t.scrollIntoView({ behavior: reduce ? "auto" : "smooth" });
  }));

  /* 7. Yearly / quarterly toggle with a sliding pill and number tween */
  const tg = $(".toggle");
  if (tg) {
    const pill = $(".pill", tg);
    const place = b => { pill.style.left = b.offsetLeft + "px"; pill.style.width = b.offsetWidth + "px"; };
    const tween = (el, to) => {
      const from = +(el.dataset.v || to); el.dataset.v = to;
      if (reduce || from === to) { el.textContent = fmtN(to); return; }
      const t0 = performance.now(), dur = 700;
      const step = t => { const p = Math.min(1, (t - t0) / dur), e = 1 - Math.pow(1 - p, 3); el.textContent = fmtN(from + (to - from) * e); if (p < 1) requestAnimationFrame(step); };
      requestAnimationFrame(step);
    };
    const apply = plan => {
      state.plan = plan;
      $$("button", tg).forEach(b => { const on = b.dataset.plan === plan; b.classList.toggle("on", on); b.setAttribute("aria-pressed", on); if (on) place(b); });
      $$(".plan[data-name]").forEach(p => {
        const y = plan === "yearly";
        tween($("[data-amt]", p), +(y ? p.dataset.yearly : p.dataset.quarterly));
        $("[data-per]", p).textContent = y ? T.perY : T.perQ;
        $("[data-per2]", p).textContent = T.perMonth(fmtN(+(y ? p.dataset.ym : p.dataset.qm)));
      });
      if (state.pkg) setPkg(state.pkg.replace(new RegExp(`${T.paidY}|${T.paidQ}`), () => plan === "yearly" ? T.paidY : T.paidQ));
    };
    $$("button", tg).forEach(b => b.addEventListener("click", () => apply(b.dataset.plan)));
    requestAnimationFrame(() => place($("button.on", tg)));
    document.fonts && document.fonts.ready.then(() => place($("button.on", tg)));
    addEventListener("resize", () => place($("button.on", tg)));
  }

  /* 8. Document checklist */
  const checks = $$(".check input");
  if (checks.length) {
    const meter = $(".meter .bar i"), cap = $("[data-ready]");
    const upd = () => {
      state.docs = checks.filter(c => c.checked).map(c => c.value);
      const n = state.docs.length;
      meter.style.width = (n / checks.length * 100) + "%";
      cap.textContent = T.ofN(n, checks.length);
    };
    checks.forEach(c => c.addEventListener("change", upd)); upd();
  }

  /* 9. Needs (UAE and Global pages): pick what you are looking for */
  $$("[data-need]").forEach(b => b.addEventListener("click", () => {
    const v = b.dataset.need, i = state.need.indexOf(v);
    if (b.dataset.only) { state.need = [v]; goStart(); return; }
    i < 0 ? state.need.push(v) : state.need.splice(i, 1);
    $$("[data-need]").filter(x => x.dataset.need === v).forEach(x => { x.classList.toggle("on", i < 0); x.setAttribute("aria-pressed", i < 0); });
    const be = $('[data-err="1"]'); if (be && state.need.length) be.classList.remove("show");
    const h = $(".pick-hint", b); if (h) h.textContent = i < 0 ? T.added : T.tapAdd;
    forms.forEach(f => { const p = $(".picked", f); if (!p || state.pkg) return; p.classList.toggle("show", state.need.length > 0); $("[data-picked]", p).textContent = state.need.length ? `${T.lLooking}: ${state.need.join(AR ? "، " : ", ")}` : ""; });
  }));


  /* Project brief (Business solutions): services, project, contact. Sends to the form service if set, else WhatsApp */
  const brief = $("[data-brief]");
  if (brief) {
    const N = 3; let step = 1;
    const steps = $$(".bstep", brief), prev = $("[data-prev]", brief), next = $("[data-next]", brief), send = $("[data-send]", brief);
    const stepn = $("[data-stepn]", brief), barI = $(".bprog .bar i", brief);
    const val = n => (brief.elements[n] ? brief.elements[n].value.trim() : "");
    const seg = n => { const o = $(`[data-seg="${n}"] .on`, brief); return o ? o.dataset.v : ""; };
    $$("[data-seg]", brief).forEach(g => $$("button", g).forEach(b => b.addEventListener("click", () => {
      $$("button", g).forEach(x => { x.classList.toggle("on", x === b); x.setAttribute("aria-checked", x === b); });
    })));
    const okStep = n => n === 1 ? state.need.length > 0
      : n === 2 ? val("company").length >= 2 && !!seg("timeline")
      : val("name").length >= 2 && /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(val("email")) && val("phone").replace(/\D/g, "").length >= 7;
    const show = n => {
      step = n;
      steps.forEach(s => s.classList.toggle("on", +s.dataset.step === n));
      prev.hidden = n === 1; next.hidden = n === N; send.hidden = n !== N;
      stepn.textContent = T.ofN(n, N); barI.style.width = (n / N * 100) + "%";
      $$(".berr", brief).forEach(e => e.classList.remove("show"));
    };
    const go = n => {
      if (n > step && !okStep(step)) { $(`[data-err="${step}"]`, brief).classList.add("show"); return; }
      show(n);
      const f = $(".bstep.on input, .bstep.on .seg button", brief); f && f.focus({ preventScroll: true });
    };
    next.addEventListener("click", () => go(step + 1));
    prev.addEventListener("click", () => go(step - 1));
    brief.addEventListener("keydown", e => { if (e.key === "Enter" && e.target.tagName === "INPUT" && step < N) { e.preventDefault(); go(step + 1); } });
    brief.addEventListener("submit", async e => {
      e.preventDefault();
      if (!okStep(3)) { $('[data-err="3"]', brief).classList.add("show"); return; }
      const d = { services: state.need.join(", "), company: val("company"), timeline: seg("timeline"), budget: val("budget"), notes: val("notes"),
                  name: val("name"), email: val("email"), phone: `${val("cc")} ${val("phone")}`.trim(), contact: seg("contact") || T.bWa };
      const text = [T.bHello, "", `${T.bServices}: ${d.services}`, `${T.bCompany}: ${d.company}`, `${T.bStart}: ${d.timeline}`, `${T.bBudget}: ${d.budget}`]
        .concat(d.notes ? [`${T.bNotes}: ${d.notes}`] : [])
        .concat(["", `${T.bName}: ${d.name}`, `${T.bEmail}: ${d.email}`, `${T.bPhone}: ${d.phone}`, `${T.bReach}: ${d.contact}`]).concat(trailer()).join("\n");
      track("generate_lead", { form_id: "brief", method: C.formEndpoint ? "form" : "whatsapp", services: d.services, timeline: d.timeline, budget: d.budget });
      const wa = waUrl(text);
      $$("[data-wa]", brief).forEach(a => a.href = wa);
      $$("[data-mail]", brief).forEach(a => { a.href = mailUrl(text); a.hidden = false; });
      if (!C.formEndpoint) { window.open(wa, "_blank", "noopener"); brief.classList.add("sent"); return; }
      let saved = false;
      try {
        const r = await fetch(C.formEndpoint, { method: "POST", headers: { "Content-Type": "application/json", Accept: "application/json" },
          body: JSON.stringify({ form: "Business solutions brief", language: AR ? "ar" : "en", region: REGION_NAME, ...d, message: text }) });
        saved = r.ok;
      } catch (err) {}
      if (saved) {
        $("[data-done-h]", brief).textContent = T.bDoneH;
        $("[data-done-p]", brief).textContent = T.bDoneP(d.contact);
        $("[data-wa]", brief).textContent = T.bChat;
        $$("[data-mail]", brief).forEach(a => a.hidden = true);
      }
      brief.classList.add("sent");
    });
    $(".edit", brief).addEventListener("click", () => { brief.classList.remove("sent"); show(1); });
  }

  /* 10. CR confirmation calculator, with a year dial */
  const dial = $("#cr-dial");
  if (dial) {
    const svg = $("svg", dial), N = 73, C0 = 170, RO = 158, RI = 132;
    const ticks = [];
    for (let k = 0; k < N; k++) {
      const a = -Math.PI / 2 + 2 * Math.PI * (k + .5) / N;
      const l = document.createElementNS("http://www.w3.org/2000/svg", "line");
      l.setAttribute("x1", C0 + RI * Math.cos(a)); l.setAttribute("y1", C0 + RI * Math.sin(a));
      l.setAttribute("x2", C0 + RO * Math.cos(a)); l.setAttribute("y2", C0 + RO * Math.sin(a));
      l.setAttribute("stroke", "#DCD3C7"); l.setAttribute("stroke-width", "3");
      l.style.transitionDelay = (k * 9) + "ms";
      svg.appendChild(l); ticks.push(l);
    }
    const dot = document.createElementNS("http://www.w3.org/2000/svg", "circle");
    dot.setAttribute("cx", C0); dot.setAttribute("cy", C0 - RO - 10); dot.setAttribute("r", 6); dot.setAttribute("fill", "#E8236F");
    svg.appendChild(dot);
    const inp = $("#cr-date"), out = k => $(`[data-r="${k}"]`), warn = $("#cr-warn");
    const big = $("#cr-days"), capn = $("#cr-cap");
    const addY = (d, n) => { const r = new Date(d); r.setFullYear(d.getFullYear() + n); if (r.getDate() !== d.getDate()) r.setDate(0); return r; };
    const addD = (d, n) => { const r = new Date(d); r.setDate(r.getDate() + n); return r; };
    inp.max = new Date().toISOString().slice(0, 10);
    const run = () => {
      warn.classList.remove("show");
      if (!inp.value) return;
      const [y, m, d] = inp.value.split("-").map(Number);
      const reg = new Date(y, m - 1, d), today = new Date(); today.setHours(0, 0, 0, 0);
      if (reg > today) { warn.textContent = T.future; warn.classList.add("show"); return; }
      let k = 1; while (addY(reg, k) < today) k++;
      const next = addY(reg, k), prev = addY(reg, k - 1);
      const left = Math.round((next - today) / 864e5), share = (today - prev) / (next - prev);
      out("next").textContent = fmtD(next);
      out("suspend").textContent = fmtD(addD(next, 90));
      out("left").textContent = left === 0 ? T.dueToday : T.days(left);
      out("reg").textContent = fmtD(reg);
      big.textContent = fmtN(left); capn.textContent = `${T.dayWord(left)} ${T.capSuffix}`;
      ticks.forEach((t, i) => t.setAttribute("stroke", i < Math.round(share * N) ? "#38363D" : "#DCD3C7"));
      if (k > 1 && today <= addD(prev, 90)) {
        warn.textContent = T.lastDue(fmtD(prev), fmtD(addD(prev, 90)));
        warn.classList.add("show");
      }
    };
    inp.addEventListener("change", run); inp.addEventListener("input", run);
    inp.addEventListener("change", () => track("use_calculator", { tool: "cr_confirmation" }), { once: true });
  }

  /* 11. Setup rail fills as you scroll through the steps */
  const steps = $(".steps"), railFill = steps && $(".rail i", steps), stepEls = steps ? $$(".step", steps) : [];
  function rail() {
    if (!steps) return;
    const r = steps.getBoundingClientRect(), vh = innerHeight;
    const p = Math.max(0, Math.min(1, (vh * 0.72 - r.top) / (r.height * 0.9)));
    railFill.style.setProperty("--p", p.toFixed(3));
    stepEls.forEach((s, i) => s.classList.toggle("lit", p >= i / (stepEls.length - 1) - 0.02));
  }

  /* 13. Mobile menu and the floating Start now bar */
  const nav = $(".nav"), mb = $(".menu-btn");
  mb && mb.addEventListener("click", () => { const o = nav.classList.toggle("open"); mb.setAttribute("aria-expanded", o); });
  $$(".nav ul a").forEach(a => a.addEventListener("click", () => { nav.classList.remove("open"); mb && mb.setAttribute("aria-expanded", "false"); }));
  const mbar = $(".mbar");
  if (mbar) {
    const seen = new Set();
    const mo = new IntersectionObserver(es => {
      es.forEach(e => e.isIntersecting ? seen.add(e.target) : seen.delete(e.target));
      mbar.classList.toggle("show", seen.size === 0 && scrollY > 400);
      body.classList.toggle("mbar-on", mbar.classList.contains("show"));
    });
    $$("[data-form], .hero").forEach(el => mo.observe(el));
    addEventListener("scroll", () => { mbar.classList.toggle("show", seen.size === 0 && scrollY > 400); body.classList.toggle("mbar-on", mbar.classList.contains("show")); }, { passive: true });
  }
  const pageMsgEl = $("[data-wa-page-msg]"), pageMsg = pageMsgEl ? pageMsgEl.dataset.waPageMsg : "";
  $$("[data-wa-direct]").forEach(a => a.href = waUrl([a.dataset.waMsg || pageMsg || (TOPIC === "solutions" ? T.waQSol : T.waQ(REGION_NAME))].concat(trailer()).join("\n")));

  /* 15. 90-day activity licence calculator (guide page) */
  $$("[data-ninety]").forEach(box => {
    const inp = $("input", box), due = $("[data-n-due]", box), left = $("[data-n-left]", box), warn = $("[data-n-warn]", box);
    if (!inp) return;
    inp.max = new Date().toISOString().slice(0, 10);
    let used = false;
    inp.addEventListener("input", () => {
      if (!inp.value) { due.textContent = left.textContent = T.addDate; warn.hidden = true; left.classList.remove("late"); return; }
      const d = new Date(inp.value + "T00:00:00"); const dd = new Date(d); dd.setDate(dd.getDate() + 90);
      const today = new Date(); today.setHours(0, 0, 0, 0);
      const n = Math.round((dd - today) / 864e5);
      due.textContent = fmtD(dd);
      left.textContent = n > 0 ? T.days(n) : n === 0 ? T.dueToday : T.nPassed;
      left.classList.toggle("late", n < 0);
      warn.hidden = n > 14; warn.textContent = n < 0 ? T.nLate : T.nSoon;
      if (!used) { used = true; track("use_calculator", { tool: "90_day_rule" }); }
    });
  });


  /* 16. Balady office checker (office requirements guide) */
  $$("[data-officecheck]").forEach(box => {
    const MIN = { external: 18, partitioned: 18, incubator: 7, addon: 6, standalone: null, shared: null };
    const type = $("#oc-type", box), area = $("#oc-area", box), side = $("#oc-side", box), sideWrap = $("[data-oc-side-wrap]", box);
    const verdict = $("[data-oc-verdict]", box), note = $("[data-oc-note]", box), out = $("[data-oc-out]", box);
    let used = false;
    const fmtA = n => String(Math.round(n * 10) / 10);
    const run = () => {
      const t = type.value; sideWrap.hidden = t !== "partitioned";
      out.classList.remove("ok", "bad");
      if (!t) { verdict.textContent = T.ocPick; note.textContent = ""; return; }
      const m = MIN[t], a = parseFloat(area.value), s = parseFloat(side.value);
      let v, ok = null;
      if (t === "shared") { v = T.ocNoType; ok = false; }
      else if (m === null) { v = T.ocNoMin; }
      else if (!(a > 0)) { v = T.ocArea; }
      else { ok = a >= m; v = ok ? T.ocPass(fmtA(a), fmtA(m)) : T.ocFail(fmtA(a), fmtA(m));
        if (t === "partitioned") { if (s > 0 && s < 4) { ok = false; v += " " + T.ocSideFail(fmtA(s)); } else if (!(s > 0)) v += " " + T.ocSide; } }
      if (ok !== null) out.classList.add(ok ? "ok" : "bad");
      verdict.textContent = v; note.textContent = T.ocNotes[t] + " " + T.ocAlso;
      if (!used && (a > 0 || t === "shared" || m === null)) { used = true; track("use_calculator", { tool: "balady_office_check", office_type: t }); }
    };
    [type, area, side].forEach(el => el && el.addEventListener("input", run));
    run();
  });

  /* 14. Nav highlights the section in view */
  const links = $$(".nav ul a[href^='#']");
  if (links.length) {
    const so = new IntersectionObserver(es => es.forEach(e => {
      if (e.isIntersecting) links.forEach(a => a.classList.toggle("on", a.getAttribute("href") === "#" + e.target.id));
    }), { rootMargin: "-45% 0px -50% 0px" });
    links.forEach(a => { const s = $(a.getAttribute("href")); s && so.observe(s); });
  }

  live(); onScroll();
})();
