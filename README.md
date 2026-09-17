# Misty S. — automation portfolio website

A complete, responsive, one-page portfolio site. Everything is in **`index.html`** —
markup, styles, and scripts — so you can open it directly in a browser or upload it to
any host without a build step.

```
index.html                 the whole website
assets/social-share.png    the image shown when the link is shared
```

## Viewing it

Double-click `index.html`, or upload both `index.html` and the `assets` folder to your
host (Netlify, Vercel, Hostinger, GitHub Pages, cPanel — anything that serves static files).

## Editing the content — no code needed

1. Open the site with `?edit=1` on the end of the address, for example
   `index.html?edit=1` or `https://yoursite.com/?edit=1`.
   An **Owner** toolbar appears at the bottom left. Visitors never see it.
2. Click **Edit content**. Every editable piece of text gets a dashed outline.
3. Click any text and type. Headlines, prices, package scopes, project titles,
   case studies, FAQ answers, retainer terms, the footer — all of it.
4. To change a picture, click **Replace image** on it and pick a file from your computer.
   **Reset** puts the original placeholder back.
5. Click **Save changes**. Your edits are stored in that browser.
6. Click **Download edited HTML** to get an `index.html` with your text and images baked
   in. Upload that file to your host to publish the changes.
7. **Hide this toolbar** puts the site back to visitor view. **Reset all edits** restores
   the original wording.

> Edits saved in step 5 live in your browser only. Step 6 is what makes them permanent,
> so always download and upload after an editing session.

## Adding a portfolio project

Each project is one `<article class="card">` block inside `<div class="cards">` in
`index.html`. The quickest route:

1. Copy an existing card block and paste it after the last one.
2. Change `data-tools="Make.com,Zapier"` to the tools that project used — this is what the
   filter buttons match, so spell them exactly: `Make.com`, `Zapier`, `n8n`, `Airtable`,
   `GoHighLevel`.
3. Set `data-status="draft"` while it is unfinished (drafts stay hidden from visitors;
   the toolbar's **Show draft projects** reveals them for you). Change it to
   `data-status="published"` and delete the `hidden` attribute when it is ready.
4. Give the buttons and case study matching ids: the card's
   `data-case="case-7"` must match a `<div id="case-7" class="case">` inside
   `<div hidden id="case-store">`, and the image slot's `data-img="proj-7"` must match the
   `data-target="proj-7"` on its Replace image button and the `data-for="proj-7"` on its
   View full size button.
5. Reload with `?edit=1` and fill in the wording and image through the toolbar.

Each project supports: image, image description, title, tools, problem, my role, solution,
outcome, and draft/published status.

## Changing prices, packages and retainer terms

All three rates, the package scopes, the negotiation message and the retainer wording are
editable text — use the toolbar. In the file itself they are in the
`<!-- PACKAGES -->` and `<!-- MONTHLY RETAINER -->` sections. Current confirmed rates:
Basic **$10/hr**, Standard **$20/hr**, Premium **$35/hr**, retainer **custom quote**.

The package buttons are inquiry actions — they scroll to the form and preselect the
package. They are not payment buttons.

## The inquiry form

Out of the box the form has no delivery service, so **Draft My Project Email** opens a
pre-filled message in the visitor's own email app addressed to mistyade03@gmail.com. The
page says clearly that nothing has been sent until they press send there.

To switch on real delivery, sign up with a form service (Formspree, Web3Forms, Basin,
or your own endpoint) and put its URL in the form tag:

```html
<form class="form" id="inquiry" novalidate data-endpoint="https://formspree.io/f/xxxxxxx">
```

The form then posts JSON and shows loading, success and failure states, with success shown
only after the service confirms it. Keep any private keys on the service's side, never in
this file.

## Replacing the logo

The header shows an **MS** monogram until you add your own. Open with `?edit=1`, click
**Edit content**, then **Replace image** on the logo square. A square logo keeps the
64×64 rounded frame (48×48 on phones); a wide wordmark automatically gets a wider frame.
The whole brand area links back to the top of the page.

## Colors and fonts

The palette lives at the top of the `<style>` block as CSS variables — change them once
and the whole site follows:

| Variable | Value | Used for |
| --- | --- | --- |
| `--sky` | `#00BFFF` | signature shapes, highlights, connecting paths |
| `--blue` | `#006CB8` | buttons and links on light backgrounds |
| `--white` | `#FFFFFF` | main surfaces |
| `--ice` | `#F3FAFF` | quiet section backgrounds |
| `--navy` | `#0B2545` | main text and dark panels |
| `--slate` | `#48657E` | supporting copy |

Fonts are Manrope (body and interface) with a Cormorant Garamond italic accent on selected
headline phrases, both from Google Fonts.

## Accessibility and motion

Keyboard navigation, visible focus, labelled fields, and headings follow a proper order.
Text colors were checked against WCAG 2.2 contrast minimums (4.5:1 body, 3:1 large text
and control boundaries), and the page reflows without horizontal scrolling down to 320px.
A **Pause motion** button stops the ambient animation, and visitors whose system asks for
reduced motion get a static version automatically.

## Still needed before launch

- [ ] **Real project screenshots.** Every gallery image is a clearly labelled preview
      placeholder. Remove private customer data, credentials and account identifiers from
      any screenshot before publishing it, and only publish work you are permitted to show.
- [ ] **A portrait photo** for the About section, if you want one. Without it the section
      shows a tasteful monogram composition.
- [ ] **Your logo file.**
- [ ] **Recheck the Upwork trust indicators** (Top Rated, 100% Job Success) before launch —
      they were taken from your profile on 13 September 2026 and profiles change.
- [ ] **Retainer pricing**, if you want a figure shown instead of "Custom quote".
- [ ] **A form endpoint**, if you want inquiries delivered automatically instead of through
      the email-draft fallback.
- [ ] **Your live domain**, so the canonical URL and the social-share image path can be set
      to the real address.
- [ ] **Certifications**, only with exact credential names and verification links you can
      confirm. None are published on the site yet.
- [ ] **Testimonials**, only if you have readable, accurately attributed feedback you are
      allowed to publish. None are published yet.

## Testing notes

The build was checked in Chromium at 320, 375, 390, 768, 820, 1024, 1440 and 1920px for
overflow, layout and console errors, and the navigation, menu, filters, carousel, case
studies, image viewer, accordion, package preselection, form validation, email draft,
motion pause, reduced-motion mode and content editing were each exercised. Performance
targets (LCP ≤ 2.5s, INP ≤ 200ms, CLS ≤ 0.1) should be measured on your real host with
real visitors — pre-launch testing on a local file cannot predict field results.
