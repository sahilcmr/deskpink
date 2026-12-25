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
    mBad: "أضف بريداً إلكترونياً صحيحاً.", mSending: "جارٍ الإرسال…", mOk: "شكراً. أرسلنا التفاصيل إلى بريدك وسنرد خلال 24 ساعة.",
    mFail: "تعذّر الإرسال من هنا، لذلك يفتح تطبيق البريد وبياناتك جاهزة.", mReply: "الرد إلى",
    rOk: d => `تم. سنذكّرك قبل ${d}.`, rFail: "تعذّر حفظ التذكير هنا. راسلنا على sales@deskpink.com وسنضبطه لك.",
    lRef: "المرجع", oKicker: "عرضك الخاص", oLeave: "قبل أن تغادر", oTitle: "خصم إضافي 10% على سنتك الأولى",
    oCode: (c, u) => `رمزك ${c} · صالح حتى ${u}`, oPrice: "المكتب الجاهز لبلدي: 36,450 ر.س للسنة الأولى بدلاً من 40,500 ر.س.",
    oNote: "الرمز خاص بك، ويُضاف تلقائياً إلى رسالتك.", oWa: "احصل عليه عبر واتساب", oMail: "احصل عليه بالبريد", oClose: "إغلاق",
    oLine: (c, u) => `رمز العرض: ${c} (خصم 10% على السنة الأولى، صالح حتى ${u})`,
    oChip: c => `رمزك ${c} يمنحك خصماً إضافياً 10% على السنة الأولى، ويُضاف إلى رسالتك.`,
    oWaMsg: (c, u) => `السلام عليكم ديسك بينك، أود استخدام رمز العرض ${c} (خصم 10% على السنة الأولى، صالح حتى ${u}).`,
    H: { ejar: ["عقد إيجار باسم شركتك.", "مكتب حقيقي في الرياض يستوفي الحد الأدنى لاشتراطات بلدي، من 3,375 ر.س شهرياً."],
         balady: ["المكتب الذي تحتاجه رخصة بلدي.", "موثق على إيجار وجاهز لبلدي، ويُجهَّز بالكامل عن بُعد."],
         "90day": ["90 يوماً لترخيص نشاط سجلك.", "احصل على المكتب الموثق على إيجار الذي تطلبه بلدي، دون السفر."],
         address: ["عنوان مكتب لسجلك التجاري.", "مكتب حقيقي بعقد إيجار، وليس عنواناً فقط."],
         virtual: ["أكثر من مكتب افتراضي.", "مكتب حقيقي يستوفي الحد الأدنى لاشتراطات بلدي، بعقد إيجار باسمك."] },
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
    lPhone: "الجوال", pBad: "أضف رقم جوالك مع رمز الدولة.",
    bName: "الاسم", bEmail: "البريد الإلكتروني", bPhone: "الجوال", bReach: "أفضل طريقة للتواصل معي", bWa: "واتساب",
    bDoneH: "تم استلام ملخصك. شكراً لك.", bDoneP: c => `سنتواصل معك عبر ${c} خلال 24 ساعة.`, bChat: "تحدث معنا على واتساب الآن", bSite: "الموقع", bReadyH: "ملخصك جاهز على واتساب.", bReadyP: "لم نتمكن من إرساله من هنا. اضغط إرسال في واتساب أو أرسله بالبريد.", bAgain: "شاهدها مرة أخرى",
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
    mBad: "Add a valid email.", mSending: "Sending…", mOk: "Thanks. We’ve emailed you the details and we’ll reply within 24 hours.",
    mFail: "We couldn’t send it from here, so your email app is opening with the details ready.", mReply: "Reply to",
    rOk: d => `Done. We’ll remind you before ${d}.`, rFail: "We couldn’t save the reminder here. Email sales@deskpink.com and we’ll set it for you.",
    lRef: "Ref", oKicker: "Your private offer", oLeave: "Before you go", oTitle: "An extra 10% off your first year",
    oCode: (c, u) => `Your code ${c} · valid until ${u}`, oPrice: "Balady-Ready Office: SAR 36,450 for your first year instead of SAR 40,500.",
    oNote: "The code is yours alone and is added to your message automatically.", oWa: "Claim on WhatsApp", oMail: "Claim by email", oClose: "Close",
    oLine: (c, u) => `Offer code: ${c} (10% off the first year, valid until ${u})`,
    oChip: c => `Your code ${c} gives you an extra 10% off your first year. It’s added to your message.`,
    oWaMsg: (c, u) => `Hello Desk Pink, I’d like to use my offer code ${c} (10% off the first year, valid until ${u}).`,
    H: { ejar: ["Ejar contract in your company’s name.", "A real Riyadh office that meets Balady’s minimum requirements. From SAR 3,375 a month."],
         balady: ["The office your Balady licence needs.", "Ejar-registered, Balady-ready, set up fully online."],
         "90day": ["90 days to license your CR activity.", "Get the Ejar-registered office Balady asks for, without flying in."],
         address: ["An office address for your Saudi CR.", "A real office with an Ejar contract, not an address alone."],
         virtual: ["More than a virtual office.", "A real office that meets Balady’s minimum requirements, with Ejar in your name."] },
    ukDone: "Thanks. Check your inbox: we’ve emailed you a copy and we’ll reply within 24 hours.",
    ukDue: "Activity licence deadline", ukConf: "Annual CR confirmation due (estimate)", ukSusp: "Suspension risk after", ukLeft: "Days left",
    ukLate: "Past the 90 days", ukSub: c => `UK enquiry: ${c}`,
    addDays: "Add the days", qPast: "Ended", qSoon: "Less than three weeks left. Start now: the Ejar contract and the Balady licence both take time.", qPastWarn: "The exception period has ended. Talk to us today.",
    chkA: { yes: "Yes", no: "Not yet", unsure: "Not sure" }, chkNone: "not answered",
    chkHello: w => `Hello Desk Pink, I run a Saudi company from ${w}. I’m checking our Ejar and Balady status.`,
    chkEjar: "Office lease on Ejar in our company’s name", chkBalady: "Balady licence for each activity", chkDate: "Activity added to CR",
    chkRisk: "Not covered yet. Without an Ejar lease, Balady won’t license your activity, and it’s struck off after 90 days. We can set it up for you, fully online.",
    chkMid: "Your Ejar lease is in place, so file the Balady licence before your 90 days run out. Not sure the lease meets Balady’s office requirements? Send it to us and we’ll check.",
    chkOk: "You look covered. Keep your annual CR confirmation on time: a late one suspends the CR.",
    chkUnsure: "Not sure? Send us your CR number and we’ll tell you what’s missing.",
    chkDays: (d, n) => n > 0 ? `Your 90 days end on ${d}: ${n === 1 ? "1 day" : n + " days"} left.` : n === 0 ? "Your 90 days end today." : `Your 90 days ended on ${d}. Talk to us today.`, chkSub: (m, c) => `${m === "ae" ? "UAE" : "UK"} enquiry: ${c}`,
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
    lPhone: "Mobile", pBad: "Add your mobile number with the country code.",
    bName: "Name", bEmail: "Email", bPhone: "Mobile", bReach: "Best way to reach me", bWa: "WhatsApp",
    bDoneH: "Brief received. Thank you.", bDoneP: c => `We’ll contact you by ${c === "WhatsApp" ? c : c.toLowerCase()} within 24 hours.`, bChat: "Chat on WhatsApp now", bSite: "Website", bReadyH: "Your brief is ready on WhatsApp.", bReadyP: "We couldn’t send it from here. Press send in WhatsApp, or email it instead.", bAgain: "Watch again",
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
  const GTAG = C.ga4 || C.googleAds;
  if (GTAG) {
    const g = allowed() ? "granted" : "denied";
    gtag("consent", "default", { analytics_storage: g, ad_storage: g, ad_user_data: g, ad_personalization: g, wait_for_update: 500 });
    gtag("js", new Date());
    if (C.ga4) gtag("config", C.ga4, { page_language: AR ? "ar" : "en", site_region: REGION });
    if (C.googleAds) gtag("config", C.googleAds);
    addScript("https://www.googletagmanager.com/gtag/js?id=" + GTAG);
  }
  if (C.vercelAnalytics) { window.va = window.va || function () { (window.vaq = window.vaq || []).push(arguments); }; addScript("/_vercel/insights/script.js", true); }
  if (allowed()) startClarity();
  const grant = yes => {
    consent = yes ? "yes" : "no"; store.set("dp-consent", consent);
    const g = yes ? "granted" : "denied";
    if (GTAG) gtag("consent", "update", { analytics_storage: g, ad_storage: g, ad_user_data: g, ad_personalization: g });
    if (yes) startClarity();
  };
  if (EU && !consent && (GTAG || C.clarity)) {
    const logo = document.querySelector(".logo");
    const home = logo ? logo.getAttribute("href") : "./";
    const bar = document.createElement("div");
    bar.className = "privacy-bar"; bar.setAttribute("role", "dialog"); bar.setAttribute("aria-label", T.pvLink);
    bar.innerHTML = `<p>${T.pvText} <a href="${home === "./" ? "" : home}privacy/">${T.pvLink}</a></p><div class="row"><button class="btn sm" type="button" data-pv="1">${T.pvYes}</button><button class="btn ghost sm" type="button" data-pv="0">${T.pvNo}</button></div>`;
    bar.addEventListener("click", e => { const b = e.target.closest("[data-pv]"); if (!b) return; grant(b.dataset.pv === "1"); bar.remove(); });
    document.body.appendChild(bar);
  }
  /* Google Ads "Contact" conversion: once per page, when someone sends an enquiry or taps WhatsApp, email or phone */
  const LEAD_EVENTS = ["generate_lead", "whatsapp_click", "email_click", "phone_click", "offer_claim"];
  let adsLeadSent = false;
  const track = (name, params = {}) => {
    const p = Object.assign({ page_path: location.pathname, language: AR ? "ar" : "en", site_region: REGION }, params);
    if (C.ga4) gtag("event", name, p);
    if (clarityOn && window.clarity) window.clarity("event", name);
    if (window.va) window.va("event", { name: name });
    if (C.googleAdsLead && !adsLeadSent && LEAD_EVENTS.includes(name)) { adsLeadSent = true; gtag("event", "conversion", { send_to: C.googleAdsLead, value: 1.0, currency: "AED" }); }
  };
  window.dpTrack = track;

  /* Ads attribution: keep the click ID and UTM tags for 90 days, and give every visitor a reference code */
  const ls = { get: k => { try { return localStorage.getItem(k); } catch (e) { return null; } }, set: (k, v) => { try { localStorage.setItem(k, v); } catch (e) {} } };
  let ATTR = {};
  try {
    const q = new URLSearchParams(location.search), keys = ["gclid", "gbraid", "wbraid", "utm_source", "utm_medium", "utm_campaign", "utm_term", "utm_content"];
    const old = JSON.parse(ls.get("dp_attr") || "{}");
    const fresh = old.ts && Date.now() - old.ts < 90 * 864e5 ? old : {};
    const got = {}; keys.forEach(k => { if (q.get(k)) got[k] = q.get(k).slice(0, 200); });
    ATTR = (got.gclid || got.gbraid || got.wbraid || got.utm_source) ? Object.assign({ ts: Date.now(), landing: location.pathname }, got) : fresh;
    if (ATTR.ts) ls.set("dp_attr", JSON.stringify(ATTR));
  } catch (e) {}
  let REF = ls.get("dp_ref");
  if (!/^DP-\d{4}$/.test(REF || "")) { REF = "DP-" + String(Math.floor(1000 + Math.random() * 9000)); ls.set("dp_ref", REF); }
  let OFFER_EXP = +ls.get("dp_offer_exp");
  if (!OFFER_EXP) { const d = new Date(); d.setHours(23, 59, 0, 0); d.setDate(d.getDate() + 7); OFFER_EXP = d.getTime(); ls.set("dp_offer_exp", String(OFFER_EXP)); }
  const offerLive = () => Date.now() < OFFER_EXP;
  const offerOn = () => offerLive() && ls.get("dp_offer_on") === "1";
  const offerUntil = () => new Date(OFFER_EXP).toLocaleDateString(AR ? "ar-SA-u-ca-gregory-nu-latn" : "en-GB", { day: "numeric", month: "short", year: "numeric" });
  const LEAD = C.leadEndpoint || "/api/enquiry";
  const postLead = (url, data) => fetch(url, { method: "POST", headers: { "Content-Type": "application/json" }, keepalive: true,
      body: JSON.stringify(Object.assign({ page: location.pathname, language: AR ? "ar" : "en", region: REGION_NAME, ref: REF, offer: offerOn() ? REF : "", offerUntil: offerOn() ? offerUntil() : "", attr: ATTR }, data)) })
    .then(r => r.ok).catch(() => false);
  const sendLead = data => postLead(LEAD, data);
  /* Email copy of a lead (sales@ and, for briefs, the agency copy), through the site's own /api/enquiry */
  const mailLead = data => LEAD === "/api/enquiry" ? Promise.resolve(false) : postLead("/api/enquiry", data);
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
  /* First visit (kept 90 days) and the pages seen in this visit, so a WhatsApp tap can say where the person came from */
  let FIRST = {}, TRAIL = [];
  try {
    let rh = ""; try { rh = document.referrer ? new URL(document.referrer).hostname : ""; } catch (e) {}
    if (rh === location.hostname) rh = "";
    const f0 = JSON.parse(ls.get("dp_first") || "{}");
    FIRST = f0.ts && Date.now() - f0.ts < 90 * 864e5 ? f0 : { ts: Date.now(), from: rh || "direct", landing: location.pathname + location.search.slice(0, 120), src: srcTag() };
    ls.set("dp_first", JSON.stringify(FIRST));
    TRAIL = JSON.parse(sessionStorage.getItem("dp-trail") || "[]");
    if (!sessionStorage.getItem("dp-visit-from")) sessionStorage.setItem("dp-visit-from", rh || "direct");
    if (TRAIL[TRAIL.length - 1] !== location.pathname) TRAIL.push(location.pathname);
    TRAIL = TRAIL.slice(-12); sessionStorage.setItem("dp-trail", JSON.stringify(TRAIL));
  } catch (e) {}
  const VISIT_START = (() => { try { let t = +sessionStorage.getItem("dp-visit-ts"); if (!t) { t = Date.now(); sessionStorage.setItem("dp-visit-ts", String(t)); } return t; } catch (e) { return Date.now(); } })();
  /* A WhatsApp tap emails sales@ the details (no form needed), at most once a minute per page */
  const logTap = where => {
    try {
      const k = "dp-tap:" + location.pathname, last = +sessionStorage.getItem(k);
      if (last && Date.now() - last < 60000) return;
      sessionStorage.setItem(k, String(Date.now()));
      let tz = ""; try { tz = Intl.DateTimeFormat().resolvedOptions().timeZone || ""; } catch (e) {}
      fetch("/api/enquiry", { method: "POST", headers: { "Content-Type": "application/json" }, keepalive: true, body: JSON.stringify({
        channel: "wa_tap", where, page: location.pathname, ref: REF, offer: offerOn() ? REF : "", language: AR ? "ar" : "en", region: REGION_NAME,
        visitFrom: (sessionStorage.getItem("dp-visit-from") || ""), src: srcTag(), first: FIRST, trail: TRAIL, attr: ATTR, tz,
        secs: Math.round((Date.now() - VISIT_START) / 1000), screen: `${screen.width}x${screen.height}` }) }).catch(() => {});
    } catch (e) {}
  };
  const trailer = () => { const L = ["", `${T.lPage}: ${location.host}${location.pathname}`]; const s = srcTag(); if (s) L.push(`${T.lSource}: ${s}`); if (offerOn()) L.push(T.oLine(REF, offerUntil())); L.push(`${T.lRef}: ${REF}`); return L; };

  /* Mobile number with its country code: required on every form, shared between the forms on a page */
  const TZ_CC = { "Asia/Riyadh": "+966", "Asia/Dubai": "+971", "Asia/Bahrain": "+973", "Asia/Kuwait": "+965", "Asia/Muscat": "+968", "Asia/Qatar": "+974",
    "Asia/Amman": "+962", "Africa/Cairo": "+20", "Europe/London": "+44", "Asia/Kolkata": "+91", "Asia/Calcutta": "+91", "Asia/Karachi": "+92" };
  const phoneOf = scope => {
    const f = scope && $("[data-phone-field]", scope);
    if (!f) return { ok: true, value: "", field: null };
    const cc = ($("[data-cc]", f) || {}).value || "+", raw = ($("[data-phone]", f) || {}).value || "";
    let d = raw.trim().replace(/[^\d+]/g, "");
    if (d.startsWith("00")) d = "+" + d.slice(2);
    const full = d.startsWith("+") ? d : cc === "+" ? "" : cc + d.replace(/^0+/, "");
    const ok = /^\+[1-9]\d{7,14}$/.test(full) && !(full.startsWith("+966") && full.length !== 13) && !(full.startsWith("+971") && (full.length < 12 || full.length > 13));
    return { ok, value: ok ? full : "", field: f };
  };
  const checkPhone = (scope, focus = true) => {
    const p = phoneOf(scope);
    if (p.field) { p.field.classList.toggle("bad", !p.ok); if (!p.ok && focus) $("[data-phone]", p.field).focus(); }
    return p;
  };
  (() => {
    const fields = $$("[data-phone-field]");
    if (!fields.length) return;
    let tz = ""; try { tz = Intl.DateTimeFormat().resolvedOptions().timeZone || ""; } catch (e) {}
    const guess = TZ_CC[tz] || (tz.startsWith("America/") ? "+1" : "");
    fields.forEach(f => {
      const sel = $("[data-cc]", f), inp = $("[data-phone]", f);
      if (!sel || !inp) return;
      if (guess && [...sel.options].some(o => o.value === guess)) sel.value = guess;
      const ph = () => { inp.placeholder = sel.value === "+966" || sel.value === "+971" ? "5X XXX XXXX" : sel.value === "+" ? "+44 7700 900123" : (AR ? "رقم الجوال" : "Mobile number"); };
      ph();
      sel.addEventListener("change", () => { ph(); f.classList.remove("bad"); fields.forEach(o => { const s2 = $("[data-cc]", o); if (s2 && s2 !== sel) s2.value = sel.value; }); });
      inp.addEventListener("input", () => { f.classList.remove("bad"); fields.forEach(o => { const i2 = $("[data-phone]", o); if (i2 && i2 !== inp) i2.value = inp.value; }); });
    });
  })();
  document.addEventListener("click", e => {
    const a = e.target.closest("a"); if (!a) return;
    const h = a.getAttribute("href") || "";
    if (a.hasAttribute("data-wa-direct")) { const where = a.closest(".wa-float") ? "float" : a.closest(".mbar") ? "mobile_bar" : a.closest("footer") ? "footer" : "page"; track("whatsapp_click", { link_location: where }); logTap(where === "float" ? "floating WhatsApp button" : where === "mobile_bar" ? "WhatsApp in the mobile bar" : where === "footer" ? "WhatsApp link in the footer" : "WhatsApp button on the page"); }
    else if (h.startsWith("mailto:")) track("email_click");
    else if (h.startsWith("tel:")) track("phone_click");
    else if (a.hasAttribute("data-lang-toggle")) track("language_switch", { to_language: AR ? "en" : "ar" });
    else if (a.matches("[data-wa]")) track("whatsapp_click", { link_location: "after_form" });
    else if (/^https:\/\/wa\.me\//.test(h) && !a.closest("form")) { track("whatsapp_click", { link_location: "link" }); logTap("WhatsApp link in the text"); }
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
    const ph = phoneOf(form).value; if (ph) L.push(`${T.lPhone}: ${ph}`);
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
    const ph = checkPhone(form, false);
    if (!crOk) { cr.focus(); ok = false; } else if (!actOk) { act.focus(); ok = false; } else if (!ph.ok) { $("[data-phone]", ph.field).focus(); ok = false; }
    if (!ph.ok) ok = false;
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
      sendLead({ channel: "whatsapp", phone: phoneOf(form).value, cr: state.cr, activity: state.activity, package: state.pkg, documents_ready: state.docs.length, message: text });
      if (C.formEndpoint) {
        fetch(C.formEndpoint, { method: "POST", headers: { "Content-Type": "application/json", Accept: "application/json" },
          body: JSON.stringify({ language: AR ? "ar" : "en", region: REGION_NAME, phone: phoneOf(form).value, id_number: state.cr, activity: state.activity, package: state.pkg, documents_ready: state.docs.length, looking_for: state.need.join(", "), message: text }) }).catch(() => {});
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
  const needClick = b => () => {
    const v = b.dataset.need, i = state.need.indexOf(v);
    if (b.dataset.only) { state.need = [v]; goStart(); return; }
    i < 0 ? state.need.push(v) : state.need.splice(i, 1);
    $$("[data-need]").filter(x => x.dataset.need === v).forEach(x => { x.classList.toggle("on", i < 0); x.setAttribute("aria-pressed", i < 0); });
    const be = $('[data-err="1"]'); if (be && state.need.length) be.classList.remove("show");
    const h = $(".pick-hint", b); if (h) h.textContent = i < 0 ? T.added : T.tapAdd;
    forms.forEach(f => { const p = $(".picked", f); if (!p || state.pkg) return; p.classList.toggle("show", state.need.length > 0); $("[data-picked]", p).textContent = state.need.length ? `${T.lLooking}: ${state.need.join(AR ? "، " : ", ")}` : ""; });
    /* Business solutions: a service picked in the list also shows, picked, in the brief */
    const bc = $("[data-brief] .bchips");
    if (bc && i < 0 && !$$("[data-need]", bc).some(x => x.dataset.need === v)) {
      const n = b.cloneNode(true); n.className = "svc-chip on"; n.setAttribute("aria-pressed", "true");
      n.addEventListener("click", needClick(n)); bc.insertBefore(n, bc.lastElementChild);
    }
    document.dispatchEvent(new CustomEvent("dp:need"));
  };
  $$("[data-need]").forEach(b => b.addEventListener("click", needClick(b)));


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
      : val("name").length >= 2 && /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(val("email")) && checkPhone(brief, false).ok;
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
    /* Smarter brief: one quick question per picked service, and a live summary beside the form */
    const fus = $$(".bfu", brief), bhint = $("[data-bhint]", brief), sum = $("[data-sum]");
    const details = () => fus.filter(f => !f.hidden).map(f => {
      const v = $$(".bopt.on", f).map(x => x.dataset.v);
      return v.length ? `${$("[data-fu-l]", f).textContent}: ${v.join(AR ? "، " : ", ")}` : "";
    }).filter(Boolean);
    const paintSum = () => {
      if (!sum) return;
      const put = (k, v) => { const row = $(`[data-s="${k}"]`, sum); if (!row) return; row.hidden = !v; $("dd", row).textContent = v || ""; };
      put("services", state.need.join(AR ? "، " : ", "));
      put("details", details().join(AR ? "؛ " : "; "));
      put("company", val("company"));
      put("timeline", seg("timeline"));
      put("budget", brief.elements.budget && brief.elements.budget.selectedIndex > 0 ? val("budget") : "");
      $("[data-sum-empty]", sum).hidden = !!(state.need.length || val("company"));
    };
    const syncFu = () => {
      const keys = new Set($$("[data-need][data-key]").filter(c => state.need.includes(c.dataset.need)).map(c => c.dataset.key));
      fus.forEach(f => { f.hidden = !keys.has(f.dataset.for); });
      if (bhint) bhint.hidden = keys.size > 0;
      paintSum();
    };
    document.addEventListener("dp:need", syncFu);
    $$("[data-fu]", brief).forEach(g => $$("button", g).forEach(b => b.addEventListener("click", () => {
      const multi = g.dataset.multi === "1";
      $$("button", g).forEach(x => {
        const on = x === b ? (multi ? !x.classList.contains("on") : true) : (multi && x.classList.contains("on"));
        x.classList.toggle("on", on); x.setAttribute("aria-pressed", on);
      });
      paintSum();
    })));
    brief.addEventListener("input", paintSum);
    brief.addEventListener("change", paintSum);
    brief.addEventListener("click", () => setTimeout(paintSum, 0));
    brief.addEventListener("submit", async e => {
      e.preventDefault();
      if (!okStep(3)) { $('[data-err="3"]', brief).classList.add("show"); return; }
      const det = details();
      const d = { services: state.need.join(", "), details: det.join("; "), company: val("company"), site_url: val("url"), timeline: seg("timeline"), budget: val("budget"), notes: val("notes"),
                  name: val("name"), email: val("email"), phone: phoneOf(brief).value, contact: seg("contact") || T.bWa };
      const text = [T.bHello, "", `${T.bServices}: ${d.services}`].concat(det).concat([`${T.bCompany}: ${d.company}`])
        .concat(d.site_url ? [`${T.bSite}: ${d.site_url}`] : []).concat([`${T.bStart}: ${d.timeline}`, `${T.bBudget}: ${d.budget}`])
        .concat(d.notes ? [`${T.bNotes}: ${d.notes}`] : [])
        .concat(["", `${T.bName}: ${d.name}`, `${T.bEmail}: ${d.email}`, `${T.bPhone}: ${d.phone}`, `${T.bReach}: ${d.contact}`]).concat(trailer()).join("\n");
      const wa = waUrl(text);
      $$("[data-wa]", brief).forEach(a => a.href = wa);
      $$("[data-mail]", brief).forEach(a => { a.href = mailUrl(text); a.hidden = false; });
      send.disabled = true; send.setAttribute("aria-busy", "true");
      const lead = Object.assign({ channel: "brief", message: text }, d);
      const [crmOk, mailOk] = await Promise.all([sendLead(lead), mailLead(lead)]);
      send.disabled = false; send.removeAttribute("aria-busy");
      const ok = crmOk || mailOk;
      track("generate_lead", { form_id: "brief", method: ok ? "form" : "whatsapp_fallback", services: d.services, timeline: d.timeline, budget: d.budget });
      $("[data-done-h]", brief).textContent = ok ? T.bDoneH : T.bReadyH;
      $("[data-done-p]", brief).textContent = ok ? T.bDoneP(d.contact) : T.bReadyP;
      $("[data-wa]", brief).textContent = ok ? T.bChat : (AR ? "افتح واتساب" : "Open WhatsApp");
      $$("[data-mail]", brief).forEach(a => a.hidden = ok);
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


  /* 20. Email option on every form: same details, sent to sales@deskpink.com, with a copy to the visitor */
  const EMAIL_RE = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;
  const mailFallback = (text, email) => { location.href = mailUrl(text + (email ? `\n${T.mReply}: ${email}` : "")); };
  forms.forEach(form => {
    const tog = $("[data-mail-toggle]", form), row = $(".mail-row", form);
    if (!tog || !row) return;
    const inp = $("[data-email]", form), btn = $("[data-mail-send]", form), msg = $(".mail-msg", form);
    tog.addEventListener("click", () => { row.hidden = false; tog.hidden = true; inp.focus(); track("email_option_open", { form_id: form.id }); });
    inp.addEventListener("input", () => inp.closest(".field").classList.remove("bad"));
    inp.addEventListener("keydown", e => { if (e.key === "Enter") { e.preventDefault(); btn.click(); } });
    btn.addEventListener("click", async () => {
      if (!valid(form)) return;
      const email = inp.value.trim();
      if (!EMAIL_RE.test(email)) { inp.closest(".field").classList.add("bad"); inp.focus(); return; }
      btn.disabled = true; msg.textContent = T.mSending;
      const text = message(form);
      const ok = await sendLead({ channel: "email", email, phone: phoneOf(form).value, cr: state.cr, activity: state.activity, package: state.pkg, documents_ready: state.docs.length, message: text });
      track("generate_lead", { form_id: form.id, method: "email", activity_code: state.code || "other", package_name: state.pkg || "" });
      btn.disabled = false;
      if (ok) { msg.textContent = T.mOk; row.classList.add("ok"); }
      else { msg.textContent = T.mFail; mailFallback(text, email); }
    });
  });

  /* 21. Personal offer: an extra 10% off the first year, with the visitor's own code and a 7-day expiry */
  const claimWa = () => `https://wa.me/${C.whatsapp}?text=${encodeURIComponent(T.oWaMsg(REF, offerUntil()) + "\n" + trailer().join("\n"))}`;
  const emailFirst = !!$("[data-email-only]");
  const reveal = trigger => { if (!offerLive()) return false; if (ls.get("dp_offer_on") !== "1") { ls.set("dp_offer_on", "1"); track("offer_view", { trigger, offer_code: REF }); } chips(); return true; };
  const chips = () => {
    if (!offerOn()) return;
    $$("[data-form], [data-uk-form]").forEach(f => {
      if ($(".offer-chip", f)) return;
      const c = document.createElement("p"); c.className = "offer-chip"; c.textContent = T.oChip(REF);
      const anchor = $(".fine", f); anchor ? anchor.after(c) : f.appendChild(c);
    });
  };
  const offerCard = (where, leave) => {
    const box = document.createElement("div");
    box.className = "offer-card"; box.setAttribute("data-offer", where);
    box.innerHTML = `<span class="offer-k">${leave ? T.oLeave + " · " : ""}${T.oKicker}</span><h3>${T.oTitle}</h3>
      <p class="offer-code">${T.oCode(`<b>${REF}</b>`, offerUntil())}</p><p>${T.oPrice}</p><p class="offer-note">${T.oNote}</p>
      <div class="row">${emailFirst ? "" : `<a class="btn wa sm" href="${claimWa()}" target="_blank" rel="noopener" data-claim="whatsapp">${T.oWa}</a>`}<a class="btn ghost sm" href="#start" data-claim="email">${T.oMail}</a></div>`;
    box.addEventListener("click", e => {
      const a = e.target.closest("[data-claim]"); if (!a) return;
      track("offer_claim", { method: a.dataset.claim, offer_code: REF });
      if (a.dataset.claim === "email") {
        e.preventDefault(); closeModal();
        const start = $("#start"); if (start) { start.scrollIntoView({ behavior: reduce ? "auto" : "smooth", block: "center" }); const t = $("[data-mail-toggle]", start); if (t && !t.hidden) t.click(); else { const i = $('input[type="email"]', start); i && i.focus({ preventScroll: true }); } }
      }
    });
    return box;
  };
  $$("[data-offer-slot]").forEach(slot => { if (offerLive()) { slot.appendChild(offerCard("inline")); reveal("inline"); } });
  // Reveal once the visitor engages: details typed, a calculator used, or a plan picked
  document.addEventListener("input", e => { if (e.target.closest("[data-form], [data-uk-form], .calc, [data-ninety], [data-uk-calc]")) reveal("engaged"); });
  document.addEventListener("click", e => { if (e.target.closest("[data-plan], .plan .btn, [data-need]")) reveal("plan"); });
  // Before leaving: once every 3 days, only while the offer is live
  let modal = null, armed = false;
  const closeModal = () => { if (modal) { modal.remove(); modal = null; document.removeEventListener("keydown", escClose); } };
  const escClose = e => { if (e.key === "Escape") closeModal(); };
  const openModal = trigger => {
    if (modal || !armed || !offerLive()) return;
    const last = +ls.get("dp_offer_pop") || 0;
    if (Date.now() - last < 3 * 864e5) return;
    ls.set("dp_offer_pop", String(Date.now()));
    modal = document.createElement("div"); modal.className = "offer-modal"; modal.setAttribute("role", "dialog"); modal.setAttribute("aria-modal", "true"); modal.setAttribute("aria-label", T.oTitle);
    const card = offerCard("modal", true);
    const x = document.createElement("button"); x.type = "button"; x.className = "offer-x"; x.setAttribute("aria-label", T.oClose); x.innerHTML = "&times;"; x.addEventListener("click", closeModal);
    card.prepend(x); modal.appendChild(card);
    modal.addEventListener("click", e => { if (e.target === modal) closeModal(); });
    document.body.appendChild(modal); document.addEventListener("keydown", escClose);
    x.focus(); reveal(trigger);
  };
  setTimeout(() => { armed = true; }, 12000);
  document.addEventListener("mouseout", e => { if (!e.relatedTarget && e.clientY <= 0) openModal("exit_intent"); });
  let maxY = 0, lastY = scrollY;
  addEventListener("scroll", () => {
    const y = scrollY, h = document.documentElement.scrollHeight - innerHeight;
    maxY = Math.max(maxY, y);
    if (matchMedia("(max-width: 860px)").matches && h > 0 && maxY / h > .5 && lastY - y > 140) openModal("scroll_back");
    lastY = y;
  }, { passive: true });
  // Arriving from an ad: show the code straight away, so the ad's offer is visible on landing
  try { const q = new URLSearchParams(location.search); if (q.get("gclid") || q.get("gbraid") || q.get("wbraid") || /google|cpc|paid/i.test(q.get("utm_medium") || "")) reveal("ad"); } catch (e) {}
  chips();

  /* 22. CR calculator: email reminder 30 days before the confirmation is due */
  const remind = $("[data-remind]"), crDate = $("#cr-date");
  if (remind && crDate) {
    let due = null;
    const addY = (d, n) => { const r = new Date(d); r.setFullYear(d.getFullYear() + n); if (r.getDate() !== d.getDate()) r.setDate(0); return r; };
    const calc = () => {
      if (!crDate.value) { remind.hidden = true; return; }
      const [y, m, d] = crDate.value.split("-").map(Number), reg = new Date(y, m - 1, d), today = new Date(); today.setHours(0, 0, 0, 0);
      if (reg > today) { remind.hidden = true; return; }
      let k = 1; while (addY(reg, k) < today) k++;
      due = addY(reg, k); remind.hidden = false;
    };
    crDate.addEventListener("input", calc); crDate.addEventListener("change", calc);
    const ri = $("[data-remind-email]", remind), rb = $("[data-remind-send]", remind), rm = $(".remind-msg", remind);
    rb.addEventListener("click", async () => {
      const email = ri.value.trim();
      if (!checkPhone(remind).ok) { rm.textContent = T.pBad; return; }
      if (!EMAIL_RE.test(email)) { rm.textContent = T.mBad; ri.focus(); return; }
      rb.disabled = true; rm.textContent = T.mSending;
      const before = new Date(due); before.setDate(before.getDate() - 30);
      const ok = await sendLead({ channel: "reminder", email, phone: phoneOf(remind).value, crDate: crDate.value, due: due.toISOString().slice(0, 10), remindOn: before.toISOString().slice(0, 10) });
      rb.disabled = false; rm.textContent = ok ? T.rOk(fmtD(due)) : T.rFail;
      if (ok) track("reminder_signup", { tool: "cr_confirmation" });
    });
  }

  /* 23. Ad landing headlines: ?h=ejar|balady|90day|address|virtual swaps the homepage headline (fixed list only) */
  try {
    const hk = new URLSearchParams(location.search).get("h");
    const h1 = $(".hero .hero-text h1"), lead = $(".hero .hero-text .lead");
    if (hk && T.H && Object.prototype.hasOwnProperty.call(T.H, hk) && h1 && /^\/(ar\/)?$/.test(location.pathname)) {
      const [a, b] = T.H[hk];
      h1.textContent = a;
      if (lead) lead.textContent = b;
    }
  } catch (e) {}

  /* 24. Ad landing pages (/uk/, /ae/): the Ejar and Balady check, the deadline calculator, and equal WhatsApp and email routes */
  const ukForm = $("[data-uk-form]");
  if (ukForm) {
    const market = ukForm.dataset.market || "uk", WHERE = { uk: "the UK", ae: "the UAE" }[market] || "abroad";
    const dates = $$("[data-uk-date]"), out = k => $(`[data-u="${k}"]`);
    const addY = (d, n) => { const r = new Date(d); r.setFullYear(d.getFullYear() + n); if (r.getDate() !== d.getDate()) r.setDate(0); return r; };
    const addD = (d, n) => { const r = new Date(d); r.setDate(r.getDate() + n); return r; };
    const iso = d => `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}-${String(d.getDate()).padStart(2, "0")}`;
    let D = null, used = false;
    const ans = {}, res = $("[data-chk-res]", ukForm), waBtn = $("[data-chk-wa]", ukForm), mailBtn = $("[data-chk-mail]", ukForm), mailRow = $("[data-chk-mailrow]", ukForm);
    const compute = v => {
      if (!v) return null;
      const [y, m, d] = v.split("-").map(Number), reg = new Date(y, m - 1, d), today = new Date(); today.setHours(0, 0, 0, 0);
      const due = addD(reg, 90), conf = addY(reg, 1), susp = addD(conf, 90), left = Math.round((due - today) / 864e5);
      return { reg, due, conf, susp, left };
    };
    const leftTxt = () => D.left > 0 ? T.days(D.left) : D.left === 0 ? T.dueToday : T.ukLate;
    const leftLong = () => D.left > 0 ? `${T.days(D.left)} left` : D.left === 0 ? T.dueToday : T.ukLate;
    const lab = k => ans[k] ? T.chkA[ans[k]] : T.chkNone;
    const text = (extra = []) => {
      const L = [T.chkHello(WHERE), "", `${T.chkEjar}: ${lab("ejar")}`, `${T.chkBalady}: ${lab("balady")}`, `${T.chkDate}: ${D ? fmtD(D.reg) : T.chkNone}`];
      if (D) L.push(`${T.ukDue}: ${fmtD(D.due)} (${leftLong()})`);
      const ph = phoneOf(ukForm).value; if (ph) L.push(`${T.lPhone}: ${ph}`);
      return L.concat(extra, trailer()).join("\n");
    };
    const refresh = () => {
      if (waBtn) waBtn.href = waUrl(text());
      if (!res) return;
      const e = ans.ejar, b = ans.balady, parts = [];
      let kind = "";
      if ((e && e !== "yes") || (!e && b && b !== "yes")) { kind = "risk"; parts.push(T.chkRisk); }
      else if (e === "yes" && b && b !== "yes") { kind = "mid"; parts.push(T.chkMid); }
      else if (e === "yes" && b === "yes") { kind = "ok"; parts.push(T.chkOk); }
      if (kind && kind !== "ok" && (e === "unsure" || b === "unsure")) parts.push(T.chkUnsure);
      if (D) { parts.push(T.chkDays(fmtD(D.due), D.left)); if (!kind) kind = D.left < 30 ? "risk" : "mid"; }
      res.hidden = !parts.length; res.className = "chk-res " + kind; res.textContent = parts.join(" ");
    };
    const paint = v => {
      D = compute(v);
      dates.forEach(i => { if (i.value !== v) i.value = v; });
      if (out("due")) {
        if (!D) { ["due", "left", "conf", "susp"].forEach(k => out(k).textContent = T.addDate); out("late").hidden = true; }
        else {
          out("due").textContent = fmtD(D.due); out("conf").textContent = fmtD(D.conf); out("susp").textContent = fmtD(D.susp);
          out("left").textContent = leftTxt(); out("left").classList.toggle("late", D.left < 0); out("late").hidden = D.left >= 0;
        }
      }
      if (D && !used) { used = true; track("use_calculator", { tool: "landing_deadlines" }); }
      refresh();
    };
    dates.forEach(i => { i.max = iso(new Date()); i.addEventListener("input", () => paint(i.value)); });
    $$(".seg", ukForm).forEach(g => g.addEventListener("click", e => {
      const btn = e.target.closest("[data-a]"); if (!btn) return;
      ans[g.dataset.q] = btn.dataset.a;
      $$("[data-a]", g).forEach(x => x.setAttribute("aria-pressed", x === btn ? "true" : "false"));
      track("compliance_check", { question: g.dataset.q, answer: btn.dataset.a });
      reveal("check"); refresh();
    }));
    $$("[data-a]", ukForm).forEach(x => x.setAttribute("aria-pressed", "false"));
    const payload = () => ({ phone: phoneOf(ukForm).value, ejar: lab("ejar"), balady: lab("balady"), activityDate: D ? iso(D.reg) : "", due: D ? iso(D.due) : "", confirmationDue: D ? iso(D.conf) : "", suspensionAfter: D ? iso(D.susp) : "", market });
    waBtn && waBtn.addEventListener("click", e => {
      if (!checkPhone(ukForm).ok) { e.preventDefault(); return; }
      waBtn.href = waUrl(text());
      sendLead(Object.assign({ channel: "whatsapp", message: text() }, payload()));
      track("whatsapp_click", { link_location: "check_card" });
      track("generate_lead", { form_id: market, method: "whatsapp" });
    });
    const openMail = () => {
      if (!mailRow) return;
      mailRow.hidden = false; mailBtn && mailBtn.classList.add("on");
      const i = $('[data-f="email"]', ukForm); i && i.focus({ preventScroll: true });
      track("email_option_open", { form_id: market });
    };
    mailBtn && mailBtn.addEventListener("click", openMail);
    $$("[data-open-mail]").forEach(a => a.addEventListener("click", e => {
      e.preventDefault(); ukForm.scrollIntoView({ behavior: reduce ? "auto" : "smooth", block: "center" }); openMail();
    }));
    const f = k => $(`[data-f="${k}"]`, ukForm), msg = $("[data-uk-msg]", ukForm), btn = $(".submit", ukForm);
    ukForm.addEventListener("submit", async e => {
      e.preventDefault();
      if (mailRow && mailRow.hidden) { openMail(); return; }
      if (!checkPhone(ukForm).ok) return;
      const email = f("email").value.trim();
      if (!EMAIL_RE.test(email)) { f("email").closest(".field").classList.add("bad"); f("email").focus(); return; }
      if (f("website").value) return;
      const who = f("company").value.trim() || email;
      const body = [T.chkSub(market, who), "", `Email: ${email}`, `Name: ${f("name").value.trim() || "-"}`, `Company: ${f("company").value.trim() || "-"}`, "", text()].join("\n");
      btn.disabled = true; msg.textContent = T.mSending;
      const ok = await sendLead(Object.assign({ channel: market === "ae" ? "ae" : "uk", email, name: f("name").value.trim(), company: f("company").value.trim(), website: f("website").value, message: body }, payload()));
      track("generate_lead", { form_id: market, method: "email" });
      btn.disabled = false;
      if (ok) { ukForm.classList.add("done-uk"); msg.textContent = T.ukDone; }
      else { msg.textContent = T.mFail; mailFallback(body, email); }
    });
    f("email").addEventListener("input", () => f("email").closest(".field").classList.remove("bad"));
    refresh();
  }

  /* 25. Qiwa notice page: exception countdown, and "Email us" opens the form's email option */
  const qc = $("[data-qiwa-count]");
  if (qc) {
    const qd = $("#q-days", qc), qs = $("#q-seen", qc), qe = $("[data-q-end]", qc), ql = $("[data-q-left]", qc), qw = $("[data-q-warn]", qc);
    const qiso = d => `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}-${String(d.getDate()).padStart(2, "0")}`;
    const qtoday = new Date(); qtoday.setHours(0, 0, 0, 0);
    qs.value = qiso(qtoday); qs.max = qiso(qtoday);
    let qused = false;
    const qpaint = () => {
      const n = parseInt(qd.value, 10), v = qs.value;
      if (isNaN(n) || n < 0 || !v) { qe.textContent = ql.textContent = T.addDays || "Add the days"; qw.hidden = true; return; }
      const [y, m, d] = v.split("-").map(Number), end = new Date(y, m - 1, d + n), left = Math.round((end - qtoday) / 864e5);
      qe.textContent = fmtD(end);
      ql.textContent = left > 0 ? T.days(left) : left === 0 ? T.dueToday : (T.qPast || "Ended");
      ql.classList.toggle("late", left < 0);
      qw.hidden = left >= 21; qw.textContent = left < 0 ? T.qPastWarn : T.qSoon;
      if (!qused && (qd.value !== "60" || v !== qiso(qtoday))) { qused = true; track("use_calculator", { tool: "qiwa_exception" }); }
    };
    qd.addEventListener("input", qpaint); qs.addEventListener("input", qpaint); qpaint();
  }
  $$("[data-email-cta]").forEach(a => a.addEventListener("click", e => {
    const start = $("#start"); if (!start) return;
    e.preventDefault();
    start.scrollIntoView({ behavior: reduce ? "auto" : "smooth", block: "center" });
    const row = $(".mail-row", start), t = $("[data-mail-toggle]", start);
    if (row && row.hidden && t) t.click(); else { const i = $('input[type="email"]', start); i && i.focus({ preventScroll: true }); }
    track("email_option_open", { form_id: "start", link_location: "hero" });
  }));

  /* 26. Business solutions: the search demo in the hero. Your company climbs to the top in Arabic and English searches */
  const sx = $("[data-sx-search]");
  if (sx) {
    const win = $(".sx-win", sx), qEl = $("[data-q]", sx), you = $(".sx-r.you", sx), others = $$(".sx-r:not(.you)", sx);
    const yt = $("[data-you-t]", sx), yd = $("[data-you-d]", sx), ytop = $("[data-you-top]", sx), pause = $("[data-sx-pause]", sx);
    const Q = [
      { q: "شركة تسويق في الرياض", rtl: 1, t: "شركتك", d: "تسويق وعلامة تجارية في الرياض", top: "النتيجة الأولى" },
      { q: "branding agency Saudi Arabia", rtl: 0, t: "Your company", d: "Branding and marketing in Saudi Arabia", top: "Top result" },
      { q: "تصميم هوية تجارية جدة", rtl: 1, t: "شركتك", d: "تصميم الهوية التجارية في جدة", top: "النتيجة الأولى" },
      { q: "SEO company Riyadh", rtl: 0, t: "Your company", d: "Arabic and English SEO in Riyadh", top: "Top result" },
    ];
    if (!reduce) {
      let k = 0, paused = false, seen = true, timer = 0;
      const wait = ms => new Promise(r => { timer = setTimeout(r, ms); });
      const ready = async () => { while (paused || !seen || document.hidden) await wait(250); };
      const slots = top => { you.style.setProperty("--s", top ? 0 : 3); others.forEach((o, i) => o.style.setProperty("--s", top ? i + 1 : i)); you.classList.toggle("top", top); };
      const loop = async () => {
        for (;;) {
          const it = Q[k % Q.length]; k++;
          slots(false); qEl.textContent = "";
          await wait(700);
          win.dir = it.rtl ? "rtl" : "ltr"; yt.textContent = it.t; yd.textContent = it.d; ytop.textContent = it.top;
          for (const ch of it.q) { await ready(); qEl.textContent += ch; await wait(it.rtl ? 70 : 55); }
          await wait(450); await ready();
          slots(true);
          await wait(3200); await ready();
          for (let n = it.q.length; n > 0; n -= 3) { qEl.textContent = it.q.slice(0, n - 3); await wait(28); }
        }
      };
      pause.hidden = false;
      pause.addEventListener("click", () => { paused = !paused; pause.textContent = paused ? (AR ? "تشغيل" : "Play") : (AR ? "إيقاف مؤقت" : "Pause"); });
      if ("IntersectionObserver" in window) new IntersectionObserver(es => es.forEach(e => { seen = e.isIntersecting; })).observe(sx);
      loop();
    }
  }
  /* Business solutions: a small tray counts the services picked and jumps to the brief */
  const tray = $("[data-sx-tray]");
  if (tray) {
    let briefOn = false;
    const tn = $("[data-tray-n]", tray), tt = $("[data-tray-t]", tray);
    const paint = () => {
      const n = state.need.length;
      tn.textContent = n;
      tt.textContent = AR ? (n === 1 ? "خدمة أُضيفت إلى ملخصك" : "خدمات أُضيفت إلى ملخصك") : (n === 1 ? "service added to your brief" : "services added to your brief");
      tray.hidden = !n || briefOn;
    };
    document.addEventListener("dp:need", paint);
    const bf = $("[data-brief]");
    if (bf && "IntersectionObserver" in window) new IntersectionObserver(es => es.forEach(e => { briefOn = e.isIntersecting; paint(); }), { rootMargin: "0px 0px -20% 0px" }).observe(bf);
  }

  /* 27. Business solutions: the sample identity, English-first or Arabic-first */
  const bento = $("[data-bento]");
  if (bento) {
    const btns = $$("[data-lead-btn]");
    const setLead = (l, anim) => {
      const apply = () => { bento.dataset.lead = l; btns.forEach(b => b.setAttribute("aria-checked", String(b.dataset.leadBtn === l))); };
      if (anim && !reduce && document.startViewTransition) document.startViewTransition(apply); else apply();
    };
    btns.forEach(b => b.addEventListener("click", () => setLead(b.dataset.leadBtn, true)));
    if (AR) setLead("ar", false);
  }
  /* 28. Business solutions: one enquiry handled from start to finish in a sample CRM (plays once in view, again on request) */
  const crm = $("[data-crm]");
  if (crm) {
    const deal = $("[data-deal]", crm), tag = $("[data-deal-tag]", crm), run = $("[data-crm-run]", crm);
    const lines = $$("[data-l]", crm), hint = $("[data-log-hint]", crm), cols = $$(".col p", crm).map(p => p.textContent);
    const nap = ms => new Promise(r => setTimeout(r, ms));
    const at = c => { deal.style.setProperty("--col", c); tag.textContent = cols[c]; deal.classList.toggle("won", c === cols.length - 1); };
    let busy = false;
    const play = async () => {
      if (busy) return; busy = true; run.disabled = true;
      hint.hidden = true;
      if (reduce) { lines.forEach(l => { l.hidden = false; }); deal.classList.add("in"); at(cols.length - 1); }
      else {
        lines.forEach(l => { l.hidden = true; }); deal.classList.remove("in"); at(0);
        await nap(250); deal.classList.add("in");
        const moves = { 3: 1, 5: 2, 6: 3 };
        for (let i = 0; i < lines.length; i++) { await nap(i ? 600 : 350); lines[i].hidden = false; if (moves[i] != null) at(moves[i]); }
      }
      run.textContent = T.bAgain; run.disabled = false; busy = false;
    };
    crm.dataset.ready = "1";
    run.addEventListener("click", play);
    if ("IntersectionObserver" in window) {
      const io = new IntersectionObserver(es => { if (es.some(e => e.isIntersecting)) { io.disconnect(); play(); } }, { threshold: 0.55 });
      io.observe(crm);
    }
  }

  live(); onScroll();
})();
