/* Desk Pink website settings.
   Change a value, save the file, and the site uses it. There is no build step. */
window.DESK_PINK = {
  // WhatsApp number that receives "Start now" enquiries. Digits only, with the country code.
  whatsapp: "966556151249",

  // Email used by the "Email instead" button.
  email: "sales@deskpink.com",

  // Optional. Paste a form service URL (for example from formspree.io) to also save
  // a copy of every enquiry. Leave empty to use WhatsApp only.
  formEndpoint: "",

  // Where website enquiries go: the Desk Pink CRM. Each one becomes a lead with a planned next move.
  leadEndpoint: "https://crm.deskpink.com/api/intake",

  // Analytics. Paste an ID to switch a tool on; leave empty to keep it off.
  ga4: "G-GNCS9GFHF6",              // Google Analytics 4 measurement ID, like "G-XXXXXXXXXX"
  googleAds: "AW-18632792282",     // Google Ads tag ID, like "AW-1234567890". Loads on every page with Analytics.
  googleAdsLead: "AW-18632792282/FKnNCN-O5csdENqx57RF", // Google Ads "Contact" conversion. Counted once per page when someone sends an enquiry or taps WhatsApp or email.
  clarity: "zoz5yayzy0",          // Microsoft Clarity project ID, like "abcd1234ef"
  vercelAnalytics: true    // true once Web Analytics is enabled for this project in Vercel
};
