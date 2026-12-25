/* Desk Pink enquiries: every email form on deskpink.com posts here.
   Sends the enquiry to sales@deskpink.com (reply-to = the visitor) and a short copy to the visitor.
   Needs two environment variables in Vercel: ZOHO_SMTP_USER (sales@deskpink.com) and ZOHO_SMTP_PASS (a Zoho app password).
   Until they are set it answers 503, and the page opens the visitor's email app with the same details instead. */
const nodemailer = require("nodemailer");

const TO = process.env.SALES_TO || "sales@deskpink.com";
const HOST = process.env.ZOHO_SMTP_HOST || "smtp.zoho.in";
const CHANNELS = ["whatsapp", "email", "uk", "ae", "reminder", "wa_tap", "brief"];
const BRIEF_CC = process.env.BRIEF_CC || "sahil@untitledbig.co";   // copy of every business solutions brief
const LANDING = ["uk", "ae"];
const EMAIL_RE = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;

const clip = (v, n = 300) => (typeof v === "string" ? v : v == null ? "" : String(v)).replace(/[\u0000-\u0008\u000B\u000C\u000E-\u001F]/g, "").trim().slice(0, n);
const oneLine = v => clip(v).replace(/[\r\n]+/g, " ");
const fmt = iso => { if (!/^\d{4}-\d{2}-\d{2}$/.test(iso || "")) return ""; const [y, m, d] = iso.split("-").map(Number);
  return new Date(Date.UTC(y, m - 1, d)).toLocaleDateString("en-GB", { day: "numeric", month: "short", year: "numeric", timeZone: "UTC" }); };

module.exports = async (req, res) => {
  res.setHeader("Cache-Control", "no-store");
  if (req.method === "OPTIONS") { res.setHeader("Allow", "POST"); return res.status(204).end(); }
  if (req.method !== "POST") return res.status(405).json({ ok: false, error: "method" });

  let b = req.body || {};
  if (typeof b === "string") { try { b = JSON.parse(b); } catch (e) { b = {}; } }
  if (clip(b.website)) return res.status(200).json({ ok: true });            // honeypot: quietly ignore bots

  const channel = CHANNELS.includes(b.channel) ? b.channel : "email";
  if (channel === "wa_tap") return waTap(req, res, b);
  const email = oneLine(b.email).toLowerCase();
  if (channel !== "whatsapp" && !EMAIL_RE.test(email)) return res.status(400).json({ ok: false, error: "email" });

  const user = process.env.ZOHO_SMTP_USER, pass = process.env.ZOHO_SMTP_PASS;
  if (!user || !pass) return res.status(503).json({ ok: false, error: "not_configured" });

  const f = {
    cr: oneLine(b.cr || b.id_number), activity: oneLine(b.activity), pkg: oneLine(b.package), docs: oneLine(b.documents_ready),
    name: oneLine(b.name), company: oneLine(b.company), page: oneLine(b.page), language: oneLine(b.language), region: oneLine(b.region),
    ref: oneLine(b.ref), offer: oneLine(b.offer), offerUntil: oneLine(b.offerUntil),
    activityDate: oneLine(b.activityDate), due: oneLine(b.due), confirmationDue: oneLine(b.confirmationDue), suspensionAfter: oneLine(b.suspensionAfter),
    crDate: oneLine(b.crDate), remindOn: oneLine(b.remindOn), message: clip(b.message, 4000),
    phone: oneLine(b.phone), services: clip(b.services, 800), details: clip(b.details, 800), site: oneLine(b.site_url), timeline: oneLine(b.timeline), budget: oneLine(b.budget), contact: oneLine(b.contact), notes: clip(b.notes, 2000),
    ejar: oneLine(b.ejar), balady: oneLine(b.balady), market: oneLine(b.market)
  };
  const a = b.attr && typeof b.attr === "object" ? b.attr : {};
  const attr = ["gclid", "gbraid", "wbraid", "utm_source", "utm_medium", "utm_campaign", "utm_term", "utm_content", "landing"].filter(k => a[k]).map(k => `${k}: ${oneLine(a[k])}`);

  const subject = {
    whatsapp: f.ejar ? `WhatsApp lead (copy, ${f.market === "ae" ? "UAE" : "UK"} page): Ejar ${f.ejar} · Balady ${f.balady}${f.due ? " · licence due " + fmt(f.due) : ""}` : `WhatsApp lead (copy): CR ${f.cr || "-"} · ${f.activity || "-"}`,
    email: `Email enquiry: CR ${f.cr || "-"} · ${f.activity || "-"}`,
    uk: `UK enquiry: ${f.company || f.name || email}${f.due ? " · licence due " + fmt(f.due) : ""}`,
    ae: `UAE enquiry: ${f.company || f.name || email}${f.due ? " · licence due " + fmt(f.due) : ""}`,
    brief: `Project brief: ${f.company || f.name || email} · ${oneLine(f.services).slice(0, 90)}`,
    reminder: `Reminder request: ${email} · CR confirmation due ${fmt(f.due) || f.due}`
  }[channel] + (f.ref ? ` [${f.ref}]` : "");

  const rows = [
    ["Channel", channel], ["Email", email], ["Name", f.name], ["Company", f.company], ["CR or MISA number", f.cr], ["Activity", f.activity],
    ...(channel === "brief" ? [["Mobile", f.phone], ["Best way to reach them", f.contact], ["Services", f.services], ["Details", f.details], ["Website", f.site], ["Start", f.timeline], ["Budget", f.budget], ["Notes", f.notes]] : []),
    ["Package", f.pkg], ["Documents ready", f.docs], ["Ejar lease in company name", f.ejar], ["Balady licence", f.balady], ["Activity added to CR", fmt(f.activityDate)], ["Activity licence deadline", channel !== "reminder" ? fmt(f.due) : ""],
    ["Annual confirmation due", fmt(f.confirmationDue)], ["Suspension risk after", fmt(f.suspensionAfter)],
    ["CR registration date", fmt(f.crDate)], ["Confirmation due", channel === "reminder" ? fmt(f.due) : ""], ["Send reminder on", fmt(f.remindOn)],
    ["Offer code", f.offer ? `${f.offer} (10% off the first year, valid until ${f.offerUntil})` : ""], ["Reference", f.ref],
    ["Page", f.page], ["Language", f.language], ["Region", f.region]
  ].filter(([, v]) => v);
  const text = rows.map(([k, v]) => `${k}: ${v}`).join("\n")
    + (attr.length ? `\n\nAd click\n${attr.join("\n")}` : "")
    + (f.message ? `\n\nMessage as written on the site\n${f.message}` : "")
    + (channel === "reminder" ? `\n\nAction: set a reminder to email ${email} on ${fmt(f.remindOn)}.` : "");

  const tx = nodemailer.createTransport({ host: HOST, port: 465, secure: true, auth: { user, pass } });
  try {
    await tx.sendMail({ from: `"Desk Pink website" <${user}>`, to: TO, cc: channel === "brief" ? BRIEF_CC : undefined, replyTo: EMAIL_RE.test(email) ? email : undefined, subject, text });
  } catch (e) {
    console.error("enquiry: send to sales failed", e && e.message);
    return res.status(502).json({ ok: false, error: "send" });
  }

  if (channel !== "whatsapp") {
    const offerLine = f.offer ? `\nYour offer code ${f.offer} gives you an extra 10% off your first year (valid until ${f.offerUntil}). Quote it when you reply.\n` : "";
    let subj = "Your Desk Pink enquiry", body = "";
    if (LANDING.includes(channel)) {
      subj = "Your Saudi CR deadlines";
      body = `Hello${f.name ? " " + f.name : ""},\n\nThanks for your enquiry. We'll reply with a quote within 24 hours.\n`
        + (f.due ? `\nYour dates (estimates):\n- Activity licence deadline: ${fmt(f.due)}\n- Annual CR confirmation due: ${fmt(f.confirmationDue)}\n- Suspension risk after: ${fmt(f.suspensionAfter)}\n` : "")
        + offerLine + `\nTo move faster, reply with your CR or MISA number and your activity.\n`;
    } else if (channel === "brief") {
      const ar = f.language === "ar";
      subj = ar ? "استلمنا ملخص مشروعك" : "We've received your project brief";
      body = ar ? `مرحباً${f.name ? " " + f.name : ""}،\n\nشكراً على ملخصك. سنتواصل معك خلال 24 ساعة.\n\nالخدمات: ${f.services}\n${f.timeline ? "موعد البدء: " + f.timeline + "\n" : ""}`
        : `Hello${f.name ? " " + f.name : ""},\n\nThanks for your brief. We'll get back to you within 24 hours.\n\nServices: ${f.services}\n${f.details ? "Details: " + f.details + "\n" : ""}${f.timeline ? "Start: " + f.timeline + "\n" : ""}`;
    } else if (channel === "reminder") {
      subj = "Your CR confirmation reminder is set";
      body = `Hello,\n\nWe'll email you a reminder before your CR confirmation is due on ${fmt(f.due)}.\n` + offerLine;
    } else {
      body = `Hello,\n\nThanks for your enquiry. We'll reply within 24 hours.\n\nCR or MISA number: ${f.cr || "-"}\nActivity: ${f.activity || "-"}\n${f.pkg ? "Package: " + f.pkg + "\n" : ""}` + offerLine;
    }
    body += `\nDesk Pink\nBalady-ready offices in Riyadh\nWhatsApp +966 55 615 1249 · sales@deskpink.com\n${f.ref ? "Reference: " + f.ref + "\n" : ""}`;
    try { await tx.sendMail({ from: `"Desk Pink" <${user}>`, to: email, replyTo: TO, subject: subj, text: body }); }
    catch (e) { console.error("enquiry: visitor copy failed", e && e.message); }
  }
  return res.status(200).json({ ok: true });
};

/* A WhatsApp tap on the website (no form): email sales@ where the visitor came from, so the chat can be matched by time.
   Location is approximate, from Vercel's IP lookup. Nothing goes to the visitor. */
async function waTap(req, res, b) {
  const from = String(req.headers.origin || req.headers.referer || "");
  if (!/^https:\/\/(www\.)?deskpink\.com(\/|$)/.test(from)) return res.status(403).json({ ok: false });
  const user = process.env.ZOHO_SMTP_USER, pass = process.env.ZOHO_SMTP_PASS;
  if (!user || !pass) return res.status(503).json({ ok: false, error: "not_configured" });
  const h = k => { try { return decodeURIComponent(String(req.headers[k] || "")); } catch (e) { return String(req.headers[k] || ""); } };
  const cc = h("x-vercel-ip-country").toUpperCase();
  let country = cc; try { if (cc) country = new Intl.DisplayNames(["en"], { type: "region" }).of(cc) || cc; } catch (e) {}
  const city = h("x-vercel-ip-city"), place = [city, country].filter(Boolean).join(", ") || "unknown";
  const ua = String(req.headers["user-agent"] || "");
  const device = /iPhone/.test(ua) ? "iPhone" : /iPad/.test(ua) ? "iPad" : /Android/.test(ua) ? (/Mobile/.test(ua) ? "Android phone" : "Android tablet") : /Macintosh/.test(ua) ? "Mac" : /Windows/.test(ua) ? "Windows PC" : /Linux/.test(ua) ? "Linux" : "other device";
  const browser = /Edg\//.test(ua) ? "Edge" : /OPR\//.test(ua) ? "Opera" : /SamsungBrowser/.test(ua) ? "Samsung Internet" : /CriOS|Chrome\//.test(ua) ? "Chrome" : /FxiOS|Firefox\//.test(ua) ? "Firefox" : /Safari\//.test(ua) ? "Safari" : "a browser";
  const when = tz => new Date().toLocaleString("en-GB", { timeZone: tz, day: "numeric", month: "short", hour: "2-digit", minute: "2-digit" });
  const fst = b.first && typeof b.first === "object" ? b.first : {};
  const firstWhen = Number(fst.ts) ? new Date(Number(fst.ts)).toLocaleString("en-GB", { timeZone: "Asia/Dubai", day: "numeric", month: "short", year: "numeric", hour: "2-digit", minute: "2-digit" }) : "";
  const trail = Array.isArray(b.trail) ? b.trail.slice(-12).map(oneLine).filter(Boolean) : [];
  const a = b.attr && typeof b.attr === "object" ? b.attr : {};
  const ad = ["gclid", "gbraid", "wbraid", "utm_source", "utm_medium", "utm_campaign", "utm_term", "landing"].filter(k => a[k]).map(k => `  ${k}: ${oneLine(a[k])}`);
  const visitFrom = oneLine(b.visitFrom) || "direct", src = oneLine(b.src), page = oneLine(b.page) || "/", ref = /^DP-\d{4}$/.test(oneLine(b.ref)) ? oneLine(b.ref) : "";
  const secs = Math.max(0, Math.min(86400, Number(b.secs) || 0)), mins = secs >= 60 ? `${Math.round(secs / 60)} min` : `${secs} s`;
  const lines = [
    `Someone tapped WhatsApp on deskpink.com. Match this to the chat that arrived around this time.`, ``,
    `Time: ${when("Asia/Dubai")} UAE (${when("Asia/Riyadh")} Riyadh)`,
    `Tapped: ${oneLine(b.where) || "WhatsApp button"} on ${page}`,
    `Ref code: ${ref || "-"}${ref ? " (at the end of their first message, unless they deleted it)" : ""}`,
    oneLine(b.offer) ? `Offer code shown: ${oneLine(b.offer)} (extra 10% off the first year)` : "",
    ``, `This visit came from: ${visitFrom}${src ? " (" + src + ")" : ""}`,
    `Pages this visit: ${trail.length ? trail.join(" > ") : page}`,
    `Time on site before tapping: ${mins}`,
    fst.ts ? `First visit: ${firstWhen} UAE, from ${oneLine(fst.from) || "direct"}, landed on ${oneLine(fst.landing) || "-"}${fst.src ? " (" + oneLine(fst.src) + ")" : ""}` : "",
    ad.length ? `\nAd click:\n${ad.join("\n")}` : "",
    ``, `Location (approximate): ${place}${b.tz ? " · time zone " + oneLine(b.tz) : ""}`,
    `Device: ${device}, ${browser}${b.screen ? " · screen " + oneLine(b.screen) : ""}`,
    `Language: ${oneLine(b.language) === "ar" ? "Arabic" : "English"} · Region: ${oneLine(b.region) || "-"}`,
  ].filter(x => x !== "");
  const subject = `WhatsApp tap${ref ? " " + ref : ""}: ${page} · from ${visitFrom} · ${city || country || "unknown"}`;
  try {
    const t = nodemailer.createTransport({ host: HOST, port: 465, secure: true, auth: { user, pass } });
    await t.sendMail({ from: `"Desk Pink website" <${user}>`, to: TO, subject, text: lines.join("\n") });
    return res.status(200).json({ ok: true });
  } catch (e) {
    return res.status(502).json({ ok: false, error: "send" });
  }
}
