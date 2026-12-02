# Desk Pink website

Saudi Arabia first, with UAE and Global versions one tap away in the region bar at the top.
Plain HTML, CSS and JavaScript. No build step, no frameworks, nothing to install.

| Page | File | What it is |
|---|---|---|
| Saudi Arabia | `index.html` | The main site: Ejar virtual office in Riyadh, prices, CR law, setup, terms, questions |
| UAE | `uae/index.html` | Lighter enquiry page. No prices or legal claims yet |
| Global | `global/index.html` | Region chooser that sends people to Saudi Arabia first |

## The one thing it is built for: contact faster

Every page has the same short form, in the first screen and again at the end:

> **Share your company details.** We’ll respond within 24 hours.
> CR or MISA number · Your activity · **Start now**

Pressing **Start now** opens WhatsApp with a ready-written message to Anastasia, for example:

```
Hello Desk Pink, I'd like to start.

Region: Saudi Arabia
CR or MISA number: 7012345678
Activity: IT and software
Package: Ejar Virtual Office · paid yearly
Documents ready: 3 of 5
```

The package and the documents line are added automatically if the visitor picked a plan or ticked documents further down the page. If WhatsApp doesn't open, the form offers **Email instead** with the same text.

## Design thinking

1. **Two fields, one button.** The form asks only what you need to reply: the CR or MISA number and the activity. Activity chips (Consulting, IT and software, Trading…) make it a tap instead of typing.
2. **Show the outcome while they type.** The Ejar contract card on the hero photo fills in live with their CR number and activity, then switches from "Draft" to "Ready to start". People finish forms that already look like their result.
3. **Useful interaction, not decoration.** The CR calculator turns the 2025 law into the visitor's own dates (next confirmation, suspension risk, days left) on a 12-month dial. The document checklist shows how ready they are. The price toggle switches yearly and quarterly in place.
4. **Every path ends at the form.** "Choose this plan", "Start with what I have", the header button and the floating mobile bar all jump to the form with their choices carried over.
5. **Saudi first, regions visible.** The region bar shows Saudi Arabia, UAE and Global like a real multi-country site, with live Riyadh or Dubai time. UAE and Global stay generic and point back to Saudi Arabia.
6. **Calm, not busy.** Same system as the Desk Pink documents: sand and shell backgrounds, Funnel Display and Funnel Sans, soft corners, pink only for the logo, small markers and the main button. Motion is gentle and switches off for people who turn off animations on their device.
7. **Easy to find.** Search-friendly titles and descriptions, a question section marked up for Google, business and price details for search engines, sitemap, and region links between the three pages.

## Change things yourself

**WhatsApp number, email, contact name:** open `assets/js/config.js`, change the value between the quotes, save.

**Text on a page:** open the page file (for example `index.html`), search for the sentence (Cmd+F), change the words, save. Keep the tags around the words (`<p>…</p>`) as they are.

**Prices:** search `index.html` for `40500` and `72900`. Each price card has its yearly, quarterly and per-month numbers in one line (`data-yearly`, `data-quarterly`, `data-ym`, `data-qm`), plus the number shown when the page loads.

**Photos:** in `assets/img/`. Replace a file with one of the same name and shape (WebP or JPG).

**Save a copy of every enquiry by email (optional):** make a free form at formspree.io, copy its URL into `formEndpoint` in `assets/js/config.js`. WhatsApp still opens as before.

## See it on your computer

Double-click `index.html`. It opens in your browser and works without internet, apart from WhatsApp.

## Put it live (GitHub Pages, free)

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
404.html              Page not found
assets/css/site.css   All styles (colours and fonts at the top)
assets/js/config.js   WhatsApp, email, contact name, optional form URL
assets/js/site.js     All interactions
assets/img/           Logos, photos, social preview image
assets/fonts/         Funnel Display and Funnel Sans
robots.txt, sitemap.xml, favicon.svg
```

## Cursor prompt for later changes

Paste this into Cursor with the repository open, then describe the change:

```
This is the Desk Pink website: plain HTML, CSS and JavaScript, no build step.
Pages: index.html (Saudi Arabia, main), uae/index.html, global/index.html. Styles: assets/css/site.css. Interactions: assets/js/site.js. Settings: assets/js/config.js.
Rules:
- Keep the calm style: sand, shell and white backgrounds; Funnel Display for headings, Funnel Sans for text; pink #E8236F only for small accents and the main Start now button (under 10% of any screen).
- Supporting copy stays short: about 12 to 15 words. No em dashes.
- Every new call to action leads to the form with id "start".
- Keep the three pages in step: if you change the header, footer or form, change all three.
- Don't invent prices, legal facts or promises. Saudi prices: Ejar Virtual Office SAR 40,500 a year or SAR 10,650 a quarter; Ejar Dedicated Office SAR 72,900 a year or SAR 19,200 a quarter; all excluding 15% VAT.
- Test at 1440px and 390px wide before finishing.
Change: [describe what you want]
```
