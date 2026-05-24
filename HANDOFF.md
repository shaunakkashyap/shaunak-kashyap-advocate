# Kashyap Chambers — Shaunak Kashyap, Advocate

Static informational website for the intended domain **shaunakkashyapadvocate.in**.

---

## 1. What is in this folder

```
shaunak-advocate-site/
├── index.html                  # Home
├── about.html                  # About the chambers
├── practice.html               # Practice areas
├── resources.html              # Resources & Insights (links to book + microsite)
├── record.html                 # Selected public record (3 neutral references)
├── contact.html                # Contact / professional enquiries
├── disclaimer.html             # Full Bar-Council–style disclaimer
├── 404.html                    # Not-found page
├── sitemap.xml                 # XML sitemap
├── robots.txt                  # Robots policy
├── CNAME                       # GitHub Pages custom-domain file
├── .nojekyll                   # Prevent Jekyll on GitHub Pages
├── assets/
│   ├── css/base.css            # All styling (single stylesheet)
│   ├── js/site.js              # Theme toggle, mobile nav, disclaimer modal
│   └── img/
│       ├── logo.svg            # Standalone SVG mark (also inlined in pages)
│       ├── favicon.svg
│       ├── hero-chambers.png   # Atmospheric hero image
│       ├── corridor.png        # Court-corridor image (About)
│       └── library.png         # Library image (Home / Resources)
└── _build/
    ├── build.py                # Regenerates interior HTML pages from one source
    ├── pages/                  # (unused; build script holds content inline)
    └── qa/                     # Visual-QA screenshots taken during build
```

`_build/` is a development directory. It can be left in place or excluded from
deployment — nothing else in the site links to it.

---

## 2. Design choices

### Voice
- Restrained, measured, third-person where possible.
- No claims of authorship of outcomes, no testimonials, no awards, no statistics.
- Practice areas described in conservative, ethics-safe terms (Bar Council of India compliant).
- Resources page references the existing book/microsite using the same language
  as the live microsite ("curated and highlighted by").

### Visual identity
- **Palette** — Ivory parchment (`#f6f1e7`) surface, deep ink-navy (`#11203a`) text,
  restrained oxblood (`#8a2a2a`) accent, soft gold (`#a6803a`) ornament.
  Dark mode inverts to deep navy ground with ivory text and a softer gold.
- **Typography** — Cormorant Garamond (display, serif) + Spectral (body, serif)
  + Inter (UI/labels). Refined, legal-treatise feel, screen-readable.
- **Logo** — Custom inline SVG monogram: a thin square with a stylised S+K ligature
  and a gold dot. Drawn at 64×64 viewBox; scales cleanly. Reproduced inline in the
  header and footer of every page so it picks up `currentColor` in light/dark themes.
- **Imagery** — Three atmospheric generated photographs (chambers desk + library
  shelves + High Court corridor). No people, no flags, no insignia. Slightly
  desaturated, archival feel. Used as full-bleed editorial moments — not decorative.
- **Layout** — Editorial two-column blocks, restrained ornament rule (`§`),
  practice list with Roman-numeral indices. No animated gradients, no AI clichés.

### Accessibility
- Sticky header with skip-link.
- All interactive controls keyboard-reachable; visible focus rings (oxblood).
- Color contrast meets WCAG AA in both themes.
- Theme respects `prefers-color-scheme` and offers a manual toggle (sun icon).
- Semantic HTML: `<header>`, `<nav>`, `<main>`, `<article>`, `<footer>`, single `<h1>` per page.
- Reduced text below 12 px is avoided.

### Bar Council of India advertising rules
- Site is informational; no solicitation language, no CTAs offering services,
  no quantitative claims, no client names, no testimonials.
- A first-visit disclaimer modal appears (session-only, no persistent storage)
  with an explicit "I Understand and Agree" acknowledgement.
- A standalone `disclaimer.html` page mirrors the modal text in full.
- The disclaimer is also linked from the footer of every page and from a "Read
  the Disclaimer" button on the homepage.

---

## 3. Tech notes

- **Pure static HTML/CSS/JS.** No build step required to serve; the `_build/build.py`
  script only regenerates the interior pages so the shared header/footer/disclaimer
  partial stays consistent. To regenerate after a content change in `build.py`:

  ```
  python3 _build/build.py
  ```

  The homepage (`index.html`) is hand-edited — it has a slightly richer hero.
  Keep the navigation/footer in `index.html` in sync with `_build/build.py`.

- **Fonts** loaded from Google Fonts (Cormorant Garamond, Spectral, Inter). A
  Fontshare alternative can be swapped in later if preferred — change the
  `<link href="https://fonts.googleapis.com/...">` and the `--font-display`,
  `--font-body` declarations in `assets/css/base.css`.

- **No localStorage.** The theme preference and disclaimer-acknowledgement state
  use `sessionStorage` only, which works in sandboxed iframes and respects the
  Bar Council requirement that visitors actively acknowledge the disclaimer.

- **Images** are PNGs at roughly 2 MB each. Before going live, run them through
  `cwebp` or an image-optimiser to halve page weight:

  ```
  for f in assets/img/*.png; do cwebp -q 82 "$f" -o "${f%.png}.webp"; done
  ```

  Then update the `<img src>` references to the `.webp` files (or add
  `<picture><source>` blocks).

---

## 4. Deployment

### Option A — `deploy_website` (immediate preview)
The main agent should call `deploy_website(project_path="/home/user/workspace/shaunak-advocate-site", entry_point="index.html")`. This produces a private S3 preview URL for review.

### Option B — GitHub Pages on the existing user account
The existing book/resource site is already hosted under
`shaunakkashyap.github.io/anti-defection-law-india/`. The advocate site is best
hosted in a new repository, e.g. `shaunakkashyap/shaunakkashyapadvocate.in`, with
GitHub Pages serving from the `main` branch root.

Steps once the main agent / user is ready to publish:

1. Create a new public repo `shaunakkashyapadvocate.in` (or any name).
2. Push the contents of `shaunak-advocate-site/` to the repo root.
3. In **Settings → Pages**, set source to `main` / `/` (root).
4. The `CNAME` file in the repo will set the custom domain automatically.
5. In the DNS panel of the registrar for `shaunakkashyapadvocate.in`, add:

   ```
   A     @   185.199.108.153
   A     @   185.199.109.153
   A     @   185.199.110.153
   A     @   185.199.111.153
   AAAA  @   2606:50c0:8000::153
   AAAA  @   2606:50c0:8001::153
   AAAA  @   2606:50c0:8002::153
   AAAA  @   2606:50c0:8003::153
   CNAME www <github-username>.github.io.
   ```

   GitHub Pages IP addresses are documented at
   <https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/managing-a-custom-domain-for-your-github-pages-site>.
6. Wait for DNS to propagate, then in GitHub Pages settings tick "Enforce HTTPS".

The domain `shaunakkashyapadvocate.in` does not currently resolve; the registrar
DNS must be pointed first (see above).

---

## 5. Placeholders to confirm with the client

The following pieces of information were **not** invented. Confirm and replace
where appropriate before going live:

| Where | What to confirm |
| --- | --- |
| `index.html`, all pages — hero meta | Practice forums listed (Delhi HC, NCLT, NCLAT, SC). Adjust if narrower. |
| `about.html` — Forums list | Verify the chambers regularly appears at each forum listed. |
| `contact.html` — Email | Currently `kashyapshaunak@gmail.com`. Replace with a chambers email if one is preferred for professional enquiries. |
| `contact.html` — Location | Currently "Delhi, India" with note that the exact chambers address is shared case-by-case. Replace with a postal address when ready. |
| `practice.html` — Family & Dispute Advisory | This is included as a small block. Remove the block if the chambers does not take family-law work. |
| `resources.html` — "Forthcoming" working notes | Two placeholder titles. Replace with real notes when ready, or delete the "Working notes" section. |
| `record.html` — Three references | The three links provided in the brief are listed neutrally. Add/remove as the chambers prefers. |
| Bar enrolment number, education, year of call | **Not added.** Add to `about.html` only if and when the client wishes to publish them. |
| Phone number | **Not added.** Email-only contact, as discussed. |

---

## 6. Out-of-scope items by design

- **No contact form.** All enquiries are routed via `mailto:`. A backend form
  would invite spam and would also push the website into "solicitation" territory.
- **No analytics / cookies.** Adding GA4 or similar should be a deliberate
  later choice — privacy notice would then be required.
- **No blog CMS.** Working-notes cards are static. If the chambers wants to
  publish often, the simplest upgrade is a `notes/` folder of static HTML files
  plus a hand-maintained index in `resources.html`.

---

## 7. Quick local preview

```
cd shaunak-advocate-site
python3 -m http.server 8000
# open http://localhost:8000/
```

End of handoff.
