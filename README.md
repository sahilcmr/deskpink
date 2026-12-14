# Desk Pink website

Saudi Arabia first, with UAE and Global versions one tap away under the flag next to the logo.
Plain HTML, CSS and JavaScript. No build step, no frameworks, nothing to install.

| Page | File | What it is |
|---|---|---|
| Saudi Arabia | `index.html` | The main site: Balady-ready office in Riyadh (Ejar contract, meets Balady minimums), prices, CR law, setup, terms, questions |
| UAE | `uae/index.html` | Lighter enquiry page. No prices or legal claims yet |
| Global | `global/index.html` | Region chooser that sends people to Saudi Arabia first |
| Business solutions | `solutions/index.html` | Bespoke branding and marketing, with a three-step project brief (services, project, contact) |

## Guides, AI search and tracking (December 2026)

**Guides (English and Arabic):** `/ejar-requirement/`, `/guides/90-day-activity-licence-rule/`, `/guides/national-address/`, `/guides/cr-annual-confirmation/`, `/guides/balady-licence/`, `/guides/misa-licence-address/`, `/guides/virtual-office-vs-office-lease/`, `/glossary/`, `/privacy/`. Arabic twins live under `/ar/`.

**Answers hub (English and Arabic):** `/answers/` plus 41 question pages at `/answers/<question>/`, grouped into six topics. Each opens with a short, dated answer, key facts, the price, related questions and official sources. Text lives in `tools/build/answers_1.py`, `answers_2.py` and `answers_3.py`; topics and the "Quick answers" shown on each guide are in `tools/build/content_answers.py`.

**Founders abroad (English):** `/abroad/` plus `/abroad/uk/`, `/abroad/uae/`, `/abroad/usa/`, `/abroad/india/`, `/abroad/pakistan/`, `/abroad/egypt/`.
Each of these pages has a large green WhatsApp button under the short answer and a WhatsApp-first bar on phones, with a ready-written message about a Riyadh office for a Saudi CR run from abroad (`wa_cta()` in `tools/build/guides.py`; any link can set its own message with `data-wa-msg`).

**AI search and search engines:** `llms.txt` and `llms-full.txt` (plain-text summaries for AI assistants), `robots.txt` (all crawlers, including AI search bots, allowed), `sitemap.xml` (every page with its Arabic twin), structured data on every page (organisation, service and prices, articles, FAQs, how-to steps, breadcrumbs), share images in `assets/og/`, and an IndexNow key file at the root. Every guide and answer also has a Markdown copy for AI readers: add `.md` to the address without the final slash (for example `/answers/what-is-ejar.md`), linked from each page's head.

**Tracking:** set the IDs in `assets/js/config.js`:
- `ga4`: Google Analytics 4 measurement ID (`G-...`)
- `googleAds`: Google Ads tag ID (`AW-...`); it rides on the same Google tag as Analytics, on every page
- `googleAdsLead`: the Google Ads "Contact" conversion (`AW-.../...`); counted once per page when someone sends an enquiry, taps WhatsApp, email or phone, or claims the offer
- `clarity`: Microsoft Clarity project ID
- `vercelAnalytics`: `true` once Web Analytics is switched on in Vercel

Events sent: `generate_lead` (Start now form and project brief), `whatsapp_click`, `email_click`, `select_plan`, `use_calculator`, `language_switch`, `ai_referral` (a visit arriving from ChatGPT, Perplexity, Gemini, Copilot, Claude or another AI assistant; the WhatsApp message then says "Source: AI: chatgpt" and so on). Visitors in Europe see a short consent bar first. Links tagged with `utm_source`, `utm_medium` and `utm_campaign` add a "Source" line to the WhatsApp message, and every message ends with the page it came from.

Search Console and Bing Webmaster Tools are both verified; their codes sit in `GOOGLE_VERIFY` and `BING_VERIFY` at the top of `tools/build/gen.py`.

**Editing and rebuilding:** page text lives in `tools/build/content_guides.py` (guides, English and Arabic side by side) and `tools/build/content_extra.py` (glossary and country pages). Rebuild everything with `tools/build/build.sh` (needs `pip install beautifulsoup4 matplotlib playwright` and `playwright install chromium`).

## Arabic and English

Every page has an Arabic twin under `/ar/` (`/ar/`, `/ar/solutions/`, `/ar/uae/`, `/ar/global/`). The **العربية / English** button in the header switches between them and keeps you on the same page. Arabic pages are right-to-left, use IBM Plex Sans Arabic and Noto Kufi Arabic, and send the WhatsApp message and the project brief in Arabic. The activity list is searchable in Arabic as well as English.

The Arabic pages are generated from the English ones, so the two never drift apart:

1. Edit the English page (or its text).
2. Edit any Arabic wording in `tools/i18n_ar.py` (each line is the exact English text, then its Arabic).
3. Run `pip install beautifulsoup4` once, then `python3 tools/arabize.py`. It rewrites everything under `ar/`, updates `sitemap.xml`, and lists any English text that still has no Arabic.
4. Commit and push.

Arabic activity names and search words are in `assets/js/activities.ar.js`. Interface messages (form errors, calculator, WhatsApp text) are at the top of `assets/js/site.js`.

## The one thing it is built for: contact faster

Every page has the same short form, in the first screen and again at the end:

> **Share your company details.** We’ll respond within 24 hours.
> CR or MISA number · Your activity · **Start now**

**Your activity** is a searchable list of every division of the Saudi activity classification (ISIC4), grouped by section, with a Popular group on top. Everyday words work too (software, contracting, e-commerce, logistics). **Other** lets people type their own activity.

Pressing **Start now** opens WhatsApp with a ready-written message to Desk Pink, for example:

```
Hello Desk Pink, I'd like to start.

Region: Saudi Arabia
CR or MISA number: 7012345678
Activity: Computer programming and IT consultancy (ISIC 62)
Package: Balady-Ready Office · paid yearly
Documents ready: 3 of 5
```

The package and the documents line are added automatically if the visitor picked a plan or ticked documents further down the page. If WhatsApp doesn't open, the form offers **Email instead** with the same text. A green **WhatsApp us** button also stays in the bottom-right corner of every page.

## Design thinking

1. **Two fields, one button, in the first screen.** The headline sits beside the form, so contacting you never needs a scroll. The activity list removes typing and gives you the ISIC division with every enquiry.
2. **One strong image.** A wide photo of a real conversation sits under the headline and form, with a short proof strip: Ejar contract in your company’s name, an address for your CR and national address, a reply within 24 hours.
3. **Useful interaction, not decoration.** The CR calculator turns the 2025 law into the visitor's own dates (next confirmation, suspension risk, days left) on a 12-month dial. The document checklist shows how ready they are. The price toggle switches yearly and quarterly in place.
4. **Every path ends at the form.** "Choose this plan", "Start with what I have", the header button and the floating mobile bar all jump to the form with their choices carried over.
5. **Saudi first, regions one tap away.** The flag next to the logo opens Saudi Arabia, United Arab Emirates and Global, like a real multi-country site. UAE and Global stay generic and point back to Saudi Arabia.
8. **More than an address.** Business solutions offers bespoke branding and marketing in four groups (Brand; Film, photo and 3D; Digital; Launches and spaces). Visitors tap the services they want and those go into the same WhatsApp message.
6. **Calm, not busy.** Same system as the Desk Pink documents: sand and shell backgrounds, Funnel Display and Funnel Sans, soft corners, pink only for the logo, small markers and the main button. Motion is gentle and switches off for people who turn off animations on their device.
7. **Easy to find.** Search-friendly titles and descriptions, a question section marked up for Google, business and price details for search engines, sitemap, and region links between the three pages.

## Change things yourself

**WhatsApp number and email:** open `assets/js/config.js`, change the value between the quotes, save.

**Text on a page:** open the page file (for example `index.html`), search for the sentence (Cmd+F), change the words, save. Keep the tags around the words (`<p>…</p>`) as they are.

**Prices:** search `index.html` for `40500` and `72900`. Each price card has its yearly, quarterly and per-month numbers in one line (`data-yearly`, `data-quarterly`, `data-ym`, `data-qm`), plus the number shown when the page loads.

**Activity list:** `assets/js/activities.js`. Each line is a code and a name. Search words for each code are at the bottom of the same file.

**Photos:** in `assets/img/`. Replace a file with one of the same name and shape (WebP or JPG).

**Receive enquiries and briefs by email (recommended):** make a free form at formspree.io, copy its URL into `formEndpoint` in `assets/js/config.js`.
- The Business solutions brief (services, company, timing, budget, name, email, phone, best way to reach) is then saved straight to your inbox and the visitor sees "Brief received". Without it, the brief opens in WhatsApp ready to send.
- The Start now forms still open WhatsApp and also send you a copy.

## See it on your computer

Double-click `index.html`. It opens in your browser and works without internet, apart from WhatsApp.

## How it's live

**deskpink.com runs on Vercel**, connected to this repository. Every push to `main` deploys within about a minute. `vercel.json` turns on clean addresses, so `/index.html` redirects to `/` and pages live at `/solutions/`, `/uae/` and `/global/`.

Vercel blocks a deployment when the commit author isn't linked to your GitHub account. Commit with your GitHub email or `256926476+sahilcmr@users.noreply.github.com`.

A copy also runs on GitHub Pages at `https://sahilcmr.github.io/deskpink/`.

## Alternative: GitHub Pages only (free)

1. On GitHub, open this repository, then **Settings → Pages**.
2. Under **Build and deployment**, choose **Deploy from a branch**, branch **main**, folder **/ (root)**, then **Save**.
3. After a minute the site is live at `https://sahilcmr.github.io/deskpink/`.

GitHub Pages sites are public. On a free GitHub plan the repository also needs to be public for Pages to work.

### Use deskpink.com

1. In **Settings → Pages → Custom domain**, type `deskpink.com` and save. Tick **Enforce HTTPS** when it appears.
2. At your domain provider, add these DNS records:
   - Four **A** records for `@`: `185.199.108.153`, `185.199.109.153`, `185.199.110.153`, `185.199.111.153`
   - One **CNAME** record for `www`: `sahilcmr.github.io`
3. DNS can take a few hours. The canonical links, sitemap and social preview already point to `https://deskpink.com/`.

## Files

```
index.html            Saudi Arabia
uae/index.html        UAE
global/index.html     Global
solutions/index.html  Business solutions (branding and marketing)
404.html              Page not found
assets/css/site.css   All styles (colours and fonts at the top)
assets/js/config.js   WhatsApp, email, optional form URL
assets/js/site.js     All interactions
assets/js/activities.js  Activity list (Saudi ISIC4 divisions) and search words
assets/img/           Logos, flags, photos, social preview image
assets/fonts/         Funnel Display and Funnel Sans
robots.txt, sitemap.xml, favicon.svg
```

## Cursor prompt for later changes

Paste this into Cursor with the repository open, then describe the change:

```
This is the Desk Pink website: plain HTML, CSS and JavaScript, no build step.
Pages: index.html (Saudi Arabia, main), solutions/index.html (branding and marketing), uae/index.html, global/index.html. Styles: assets/css/site.css. Interactions: assets/js/site.js. Settings: assets/js/config.js.
Rules:
- Keep the calm style: sand, shell and white backgrounds; Funnel Display for headings, Funnel Sans for text; pink #E8236F only for small accents and the main Start now button (under 10% of any screen).
- Supporting copy stays short: about 12 to 15 words. No em dashes.
- Every new call to action leads to the form with id "start".
- Keep the four pages in step: if you change the header, footer or form, change all of them.
- Naming: the plans are the **Balady-Ready Office** (مكتب جاهز لبلدي) and the **Dedicated Office** (مكتب مخصّص). Don't call the service a virtual office. Use "virtual office" only as a contrast ("a real office, not a virtual one") or in question pages people search for. URLs and the `#virtual-office` anchor stay as they are.
- Don't invent prices, legal facts or promises. Saudi prices: Balady-Ready Office SAR 40,500 a year or SAR 10,650 a quarter; Dedicated Office SAR 72,900 a year or SAR 19,200 a quarter; all excluding 15% VAT.
- Test at 1440px and 390px wide before finishing.
Change: [describe what you want]
```

## Credits

Flags from [flag-icons](https://github.com/lipis/flag-icons) (MIT licence). Activity divisions follow the Saudi national classification of economic activities (ISIC4).

## Brand guidelines page

`/brandguidelines/` is the public copy of the Desk Pink brand and document style guide. It is a single self-contained HTML file, built outside this repo by the docs pack (`docs/build_guide.py` with `DP_PUBLIC=1`, which leaves out internal references) and copied to `brandguidelines/index.html`. The site build does not touch it. It is in the sitemap and open to search engines.

## Email enquiries, personal offer and ad tracking (14 December 2026)

- **`/api/enquiry`** (`api/enquiry.js`) emails every email-form enquiry to sales@deskpink.com, with the visitor as reply-to, and sends the visitor a short copy. It also emails a copy of each WhatsApp "Start now" lead. It needs two Vercel environment variables: `ZOHO_SMTP_USER` (sales@deskpink.com) and `ZOHO_SMTP_PASS` (a Zoho app password). Until they exist, the forms open the visitor's own email app with the same details.
- **Email option:** every "Start now" form has "Prefer email? Get the details by email".
- **Ad landing pages:** `/uk/` (UK campaign) and `/ae/` (UAE campaign), not indexed. Same opening as the homepage, with a check card: "Office lease on Ejar?" and "Balady licence?" (Yes / Not yet / Not sure), an optional activity date, then equal Email and WhatsApp buttons. The answers go into the WhatsApp message and the email to sales@. Built by `build_landing()` in `tools/build/guides.py`.
- **Personal offer:** each visitor gets a code (`DP-` plus 4 digits) worth an extra 10% off the first year, valid 7 days from their first visit. It appears once they engage, or once (every 3 days) as they are about to leave, and is added to their WhatsApp or email message.
- **Tracking:** Google Ads click IDs (`gclid`, `gbraid`, `wbraid`) and UTM tags are kept for 90 days and sent with each enquiry; every message ends with `Ref: DP-xxxx`. New events: `offer_view`, `offer_claim`, `email_option_open`, `reminder_signup`.
- **Ad headlines:** `/?h=ejar`, `balady`, `90day`, `address` or `virtual` swaps the homepage headline to match the ad.
- **Legal line:** Unwan Corp Company, Saudi CR 7055719954, DotGo Space, near Kingdom Tower, Olaya Street, Riyadh 12214, in every footer, on About and on Privacy.
