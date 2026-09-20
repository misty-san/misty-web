# Misty S. — automation portfolio website

A single-page, responsive marketing site. Everything is in **`index.html`** — markup,
styles and scripts — plus an `assets/` folder for the logo, icons and sharing image.
No build step, no framework, no dependencies to install.

```
index.html                    the whole website
assets/logo-ms.png            the supplied MS logo, framed for web use (320px, transparent)
assets/favicon.ico            browser tab icon, derived from the same logo
assets/favicon-32.png         32px PNG icon
assets/icon-192.png           192px PNG icon (Android / PWA)
assets/apple-touch-icon.png   180px iOS home-screen icon
assets/social-share.jpg       1200×630 preview when the link is shared
assets/work-autoresponder.png Make.com scenario screenshot (Gmail → AI → router → SMS/email)
assets/work-intake.png        Make.com scenario screenshot (Tally → Airtable → Drive)
assets/work-reports.png       Make.com scenario screenshot (Airtable → Drive → Sheets, redacted)
```

## Platform and hosting

- **Platform:** no website builder or framework. This is hand-written HTML5, CSS and
  vanilla JavaScript in one file. GitHub reports the repository language as HTML.
- **Repository:** `github.com/misty-san/misty-web` (public). The default branch is
  `claude/responsive-editable-website-ldqzna`.
- **Hosting:** none configured that can be verified. GitHub Pages is switched off for the
  repository (`has_pages: false`), and there is no `netlify.toml`, `vercel.json`, `CNAME`
  or deployment workflow. **The site is not deployed anywhere yet** — to publish, upload
  `index.html` and `assets/` to any static host, or enable GitHub Pages on this branch.
- **Form delivery:** not configured. See "The enquiry form" below.

## The logo

The supplied blue MS tile is the only brand mark on the site: header, footer, the small
supporting mark in About, and the favicon set all use it. The source image was 1254×1254
with transparent margins around a 1052×1014 tile. The web copy crops to exactly that tile
(nothing clipped) and re-centres it on a square transparent canvas with ~3.5% clear space,
so `object-fit: contain` renders it centred at any size with no stretching and no extra
background box.

Displayed sizes: **56px desktop**, **44px tablet**, **40px small phones**, 48px in the
footer, 46px in About. The header slot is a fixed, non-shrinking wrapper, so navigation can
never squash it, and the whole brand area links to the top of the page.

To swap the logo later, replace `assets/logo-ms.png` with a square transparent PNG (320px
or larger). For a wide wordmark instead of a square tile, widen `.brand__logo` in the CSS
(`width`) — the image will letterbox rather than distort.

## Colour palette

Sampled from the logo and set as CSS variables at the top of the `<style>` block:

| Variable | Value | Used for |
| --- | --- | --- |
| `--brand` | `#01B3FD` | hero accents, workflow connectors, icons, badges, colour blocks |
| `--navy` | `#062B49` | headings, body text, text on bright blue, dark sections |
| `--white` | `#FFFFFF` | main backgrounds and card surfaces |
| `--ice` | `#F0FAFF` | supporting backgrounds and section transitions |
| `--act` | `#006EAD` | buttons and links needing contrast on white |
| `--act-dark` | `#005B91` | hover and active states |

Rule of thumb kept throughout: **navy labels on bright `#01B3FD`**, **white labels on
`#006EAD`**. Bright-blue buttons also carry a deeper-blue rim, because the bright fill on
its own is only 2.4:1 against white and would be hard to perceive as a control.

## Editing the content — no code needed

1. Open the site with `?edit=1` on the end of the address (`index.html?edit=1`). An
   **Owner** toolbar appears at the bottom left. Visitors never see it.
2. Click **Edit content** — every editable text gets a dashed outline. Click and type.
   Headlines, prices, service copy, project details, FAQs, contact text: all editable.
3. **Replace image** on a project preview swaps in your own screenshot from your computer.
4. **Save changes** stores your edits in that browser.
5. **Download edited HTML** gives you an `index.html` with the changes baked in — upload
   that (with the `assets` folder) to publish them.
6. **Hide this toolbar** returns to visitor view; **Reset all edits** restores the original.

Edits from step 4 live in your browser only. Step 5 is what makes them permanent.

## Adding or changing a project

The three projects are `<article class="project">` blocks inside `<div class="projects">`.
Each **See how it works** button carries `data-case="case-N"`, which must match a
`<div id="case-N" class="case">` inside `<div hidden id="case-store">`.

To add a fourth, copy an `article.project` block, give it a new `data-case`, `data-img`
and `data-target` id, add the matching case block, and write the title, problem, tools,
what it does and what the client receives.

**Screenshots.** The three previews are real Make.com screenshots. Before publishing any
new one, blur record IDs, base and table IDs, document URLs, email addresses and client
names — the Airtable run panel in `work-reports.png` shows how much of that a single
screenshot can leak. Add them with the owner toolbar's **Replace image**, or drop a file
into `assets/` and point the `<img src>` at it. Keep the `alt` text describing the modules
in order, and keep the "View full size" button so the detail is readable.

## Pricing

Rates are USD per hour and appear with the currency and unit spelled out:
**Basic $10/hour**, **Standard $20/hour**, **Premium $35/hour**. Ongoing support sits
directly beside the tiers, priced per arrangement, with its own "Discuss ongoing support"
action so project delivery and continuing support stay separate. All of this is editable
text — use the toolbar, or edit the `<!-- PRICING + ONGOING SUPPORT -->` section.

## The enquiry form

Required: name, email, and what they'd like to stop doing manually. Tools, interest,
pricing preference, budget and timing are optional. One submit button: **Send my project
details**.

**No delivery service is connected yet.** With no endpoint, submitting validates the form
and then opens the details as a draft in the visitor's own email app addressed to
mistyade03@gmail.com, and says plainly that nothing has been sent until they press send.
It never shows a false success message.

To switch on real delivery, sign up with a form service (Formspree, Web3Forms, Basin, or
your own endpoint) and add its URL:

```html
<form class="form" id="inquiry" novalidate data-endpoint="https://formspree.io/f/xxxxxxx">
```

The form then posts JSON and shows sending, success and failure states, with success shown
only after the service confirms receipt. Keep any private keys on the service's side.

## Checks completed

- **Layout:** 320, 375, 390, 768, 820, 1024, 1280, 1440 and 1920px — no horizontal
  scrolling, no overflow, no overlap, no clipped text. Content maximum 1200px.
- **Logo:** measured in the real header at desktop, tablet and phone — 56 / 44 / 40px,
  aspect ratio preserved, contained not cropped, centred, sharp at 2x and 3x, no collision
  with the menu.
- **Navigation:** every header, mobile-menu and footer link resolves, and each anchor lands
  with its heading clear of the sticky header (113–212px below it) with focus moved to the
  section.
- **Interactive:** all six project dialogs open, close on Escape and return their content;
  the "View all projects" toggle, FAQ accordion (mouse and keyboard), pricing and service
  buttons (which preselect the form) and the support button all work.
- **Form:** validation, focus moved to the first invalid field, error messages, and the
  email-draft fallback. Real delivery could **not** be tested — no endpoint is configured.
- **Contrast:** every text pair checked against WCAG 2.2 — lowest is 5.08:1 (navy body copy
  on the bright-blue block), all above the 4.5:1 minimum. Control borders are 3.27:1 on
  white. One deliberate exception: the bright-blue border emphasising the Standard tier is
  2.37:1; it is decorative, and the tier is also named by its text label.
- **Motion:** reveal animations are gentle and one-shot; reduced-motion preference renders
  everything static and fully visible. No continuous background animation.
- **Assets and SEO:** one `<h1>`, ordered headings, alt text on meaningful images, lazy
  loading below the fold, title and meta description set, favicon set generated, social
  preview regenerated. Page weight is roughly 200KB in total.
- **Console:** no JavaScript errors at any tested width.

Core Web Vitals targets (LCP ≤2.5s, INP ≤200ms, CLS ≤0.1) should be measured on the real
host with real visitors; a local file cannot predict field results.

## Still needed

- [ ] **Permission to show the client work.** The three screenshots are your own builds, and
      identifiers are blurred, but one scenario name still reads "HomeCOO". Confirm you may
      show that name, or blur it too.
- [ ] **A photo of you**, or a short video of you explaining a workflow, for the About
      section. None was supplied, so About uses a text-led layout with the small MS mark —
      no stand-in person has been generated.
- [ ] **A genuine client quote.** The proof band near the top currently uses your verified
      Upwork indicators and a link to a worked example. A real, attributable quote would be
      stronger — it is not added until you supply one.
- [ ] **A form endpoint**, if you want enquiries delivered automatically.
- [ ] **A live domain**, so the canonical URL and absolute social-image URL can be set.
- [ ] **Recheck the Upwork indicators** before launch — "Top Rated" and "100% Job Success"
      are dated 20 September 2026 on the page and profiles change.
- [ ] **A hosting decision.** Nothing is deployed yet.
- [ ] **Certifications or testimonials**, only with exact names and verifiable links. None
      are published.
