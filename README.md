# Misty S. — automation portfolio website

A single-page, responsive marketing site. No framework, no dependencies to install.

**Two copies of the same site — pick the one that fits what you're doing:**

| File | Use it for |
| --- | --- |
| **`misty-website-single-file.html`** | Opening on your own computer, emailing to someone, or putting on a USB stick. Every image is embedded, so the pictures always show. Just double-click it. |
| **`index.html` + `assets/`** (also zipped as `misty-website.zip`) | Putting the site on a real host. Slightly faster for visitors because images are cached separately. Upload **both** the file and the folder. |

`index.html` is the one to edit. After changing it, run `python3 build-standalone.py`
to refresh the single-file copy.

```
index.html                    the whole website
netlify.toml                  Netlify settings (build command, publish folder, caching)
netlify-build.sh              assembles dist/ so the page and its images deploy together
assets/logo-ms.png            the supplied MS logo, framed for web use (320px, transparent)
assets/favicon.ico            browser tab icon, derived from the same logo
assets/favicon-32.png         32px PNG icon
assets/icon-192.png           192px PNG icon (Android / PWA)
assets/apple-touch-icon.png   180px iOS home-screen icon
assets/social-share.jpg       1200×630 preview when the link is shared
assets/misty-portrait.jpg     the About photo
assets/logo-ms-96.png         small copy of the logo for the footer and About caption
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

## Putting it on Netlify

Images only break on a host when `index.html` goes up without the `assets/` folder beside
it. Either route below keeps them together.

### Route 1 — drag and drop

1. Unzip `misty-website.zip`. You get `index.html` and an `assets` folder.
2. Go to <https://app.netlify.com/drop>.
3. Drag **the folder containing both** onto the page — not `index.html` on its own.
   (You can also drag the `.zip` itself; Netlify unpacks it. `index.html` must sit at the
   top level of the zip, which it does.)
4. Netlify gives you a `something.netlify.app` address. Open it and check the pictures.

Drag-and-drop deploys do not run a build, so the social-share image stays a relative path.
Once you know your address, open `index.html` and change this one line:

```html
<meta property="og:image" content="assets/social-share.jpg">
<!-- becomes -->
<meta property="og:image" content="https://your-site.netlify.app/assets/social-share.jpg">
```

That only affects the preview picture when the link is pasted into WhatsApp, Facebook or
LinkedIn. Everything on the page itself works either way.

### Route 2 — connect this repository (recommended)

1. In Netlify: **Add new site → Import an existing project → GitHub →** pick
   `misty-san/misty-web`.
2. Netlify reads `netlify.toml` and fills the settings in itself: build command
   `bash netlify-build.sh`, publish directory `dist`. Leave them as they are.
3. Deploy.

`netlify-build.sh` copies `index.html` and `assets/` into `dist/`, so the two can never be
separated, and it rewrites the social-share image to your real address and adds a canonical
link automatically. The README, the zip and the single-file copy are not copied into `dist`,
so they are not published. After that, every push to the branch redeploys the site.

### If a picture still does not show

- **Open the broken image in a new tab** (right-click → open image). A 404 means the file
  did not upload — check that `assets/` went up with the page.
- **Check capitalisation.** Netlify's servers are case-sensitive even though Windows is not:
  `Logo-MS.png` and `logo-ms.png` are different files there. Every name in this project is
  lower case — keep it that way when you add screenshots.
- **Hard-refresh** (Ctrl+F5, or Cmd+Shift+R) — the old page may be cached.
- **Never use a path starting with `C:\` or `file://`.** Image paths must stay relative,
  like `assets/your-file.png`.

### Route 3 — just the single file

Perfectly valid, and the simplest thing that can possibly work:

1. Rename `misty-website-single-file.html` to **`index.html`**.
2. Put it in an empty folder and drag that folder onto <https://app.netlify.com/drop>.

Every image is inside the file, so nothing can go missing. Tested: served on its own over
HTTP, all seven images render, no 404s, and the project dialogs, full-size viewer and
`?edit=1` editing all work.

Two things you give up:

- **The link-preview thumbnail.** Social networks need a real image URL, which a file cannot
  provide from inside itself. If you want the picture to appear when the link is pasted into
  WhatsApp, Facebook or LinkedIn, upload `assets/social-share.jpg` beside the page (so two
  files instead of one) and point the tag at it:
  `<meta property="og:image" content="https://your-site.netlify.app/assets/social-share.jpg">`.
- **A little speed.** The page is 400KB in one download instead of a small page plus images
  that the browser caches separately and loads as they scroll into view. On a normal
  connection that is a fraction of a second; on a slow phone connection it is noticeable.

Nothing else differs: same design, same content, same editing.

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

## Adding portfolio pieces (the daily routine)

Below the three featured builds is a **More from my portfolio** grid. It is built from
one list, so adding a piece never means copying HTML.

1. Save the picture into `assets/portfolio/` (a JPG around 700px wide is plenty).
2. Open `index.html`, search for `PORTFOLIO DATA`, and copy one `{ ... }` item.
3. Paste it **above the first item** (newest first), keep the comma after it, and change:
   `title`, `label`, `image` (e.g. `assets/portfolio/my-new-build.jpg`), `alt`,
   `summary` (the problem, one sentence), `details` (what the build does), `tools`
   (a list), `link` (the Upwork portfolio link) and `added` (year-month).
4. Run `python3 build-standalone.py` so the single-file copy includes the new picture.

Each item gets its own card, a "View full size" button and a "See how it works" dialog
with a link back to Upwork. The first 6 show straight away; the rest sit behind a
"Show all" button. If the list has a typo (a missing comma, say) the grid simply stays
hidden and the browser console says "Portfolio data is not valid JSON".

The six starting items are copied from the published Upwork portfolio, with the Upwork
preview images, which show only the Make.com canvas and no client details. Upwork
portfolio links use the form
`https://www.upwork.com/freelancers/~0180930b5939a20a21?p=<project id>`.

## Adding or changing a project

The three featured projects are hand-written `<article class="project">` blocks inside `<div class="projects">`.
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
details**. A hidden honeypot field catches most spam bots.

Submissions are delivered by **FormSubmit** to **mistyade03@gmail.com**. The address is in
one place — the form tag in `index.html`:

```html
<form class="form" id="inquiry" novalidate data-endpoint="https://formsubmit.co/ajax/mistyade03@gmail.com">
```

### One-time activation — do this before you rely on it

FormSubmit will not deliver anything until the address is confirmed:

1. Put the site somewhere you can open it (the single-file copy is fine).
2. Fill in the form yourself and press **Send my project details**.
3. FormSubmit emails **mistyade03@gmail.com** with a confirmation link. Click it.
4. Send one more test submission. It should now arrive in your inbox.

Until step 3 is done, the page shows the service's own "please activate" message and offers
the visitor your email address instead — it never pretends the message was sent.

What arrives: a table with the name, email, the workflow description, tools, interest,
pricing preference and budget, subject line "New project enquiry from your website — <name>",
with **reply-to set to the sender**, so hitting reply in Gmail answers the client directly.

Prefer a different service later (Formspree, Web3Forms, your own endpoint)? Swap the URL in
`data-endpoint`. The page expects JSON back and treats `success: true` as delivered.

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
- **Form:** validation, focus moved to the first invalid field, error messages, and all
  three delivery outcomes (accepted, service rejects, network failure) checked against a
  mocked endpoint — including the reply-to header and the honeypot being sent. **Actual
  delivery to the inbox could not be tested from the build environment**, which blocks
  outbound requests to form services; run the activation steps above to confirm it.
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

## Client reviews on the page

The four quotes in the **Client reviews** section are your Upwork reviews, quoted verbatim
from your profile, each labelled with its contract and month. Upwork hides client names, so
that is the attribution. The 60-minute consultation quote is truncated with an ellipsis
exactly as Upwork truncates it. To add another, copy an `article.quote` block in the
`<!-- TESTIMONIALS -->` section — only paste text that is publicly visible on your profile.

## Still needed

- [ ] **Permission to show the client work.** The three screenshots are your own builds, and
      identifiers are blurred, but one scenario name still reads "HomeCOO". Confirm you may
      show that name, or blur it too.
- [ ] **Activate FormSubmit** (steps above). Until then, enquiries are not delivered.
- [ ] **A live domain**, so the canonical URL and absolute social-image URL can be set.
- [ ] **Recheck the Upwork indicators** before launch — "Top Rated" and "100% Job Success"
      are dated 20 September 2026 on the page and profiles change.
- [ ] **A hosting decision.** Nothing is deployed yet.
- [ ] **Certifications or testimonials**, only with exact names and verifiable links. None
      are published.
