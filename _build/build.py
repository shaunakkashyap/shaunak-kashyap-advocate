#!/usr/bin/env python3
"""Build interior pages by injecting shared header/footer/disclaimer into page-specific content."""
import os
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAGES_DIR = Path(__file__).resolve().parent / "pages"
OUT_DIR = ROOT

HEAD_COMMON = """<meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <link rel="icon" type="image/svg+xml" href="assets/img/favicon.svg">
  <meta name="theme-color" content="#11203a">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;1,400;1,500&family=Spectral:ital,wght@0,300;0,400;0,500;0,600;1,400&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="assets/css/base.css">"""

DISCLAIMER = """<div class="disclaimer" data-disclaimer role="dialog" aria-modal="true" aria-labelledby="disclaimer-title">
    <div class="disclaimer__box">
      <span class="eyebrow eyebrow--accent">Notice to Visitors</span>
      <h2 id="disclaimer-title">Disclaimer</h2>
      <p class="small">In accordance with the rules of the Bar Council of India, advocates are not permitted to solicit work or advertise. By proceeding, you acknowledge the following:</p>
      <ul>
        <li>You are visiting this website of your own accord and the information provided is for general informational purposes only.</li>
        <li>There has been no advertisement, personal communication, solicitation, invitation or inducement of any kind to solicit work through this website.</li>
        <li>The content of this website does not constitute legal advice and should not be relied upon as such; no lawyer–client relationship is created by your use of this website.</li>
        <li>Kashyap Chambers and the author are not liable for any consequence of action taken on the basis of the contents of this website.</li>
      </ul>
      <div class="disclaimer__actions">
        <button type="button" class="btn" data-disclaimer-agree>I Understand and Agree</button>
        <a href="disclaimer.html" class="btn btn--ghost">Read full disclaimer</a>
      </div>
    </div>
  </div>"""

LOGO_SVG = """<svg viewBox="0 0 64 64" width="38" height="38" fill="none" stroke="currentColor" stroke-width="1.4">
            <rect x="2" y="2" width="60" height="60" stroke-width="1.2"/>
            <line x1="2" y1="14" x2="62" y2="14" stroke-width="0.6" opacity="0.5"/>
            <line x1="2" y1="50" x2="62" y2="50" stroke-width="0.6" opacity="0.5"/>
            <path d="M 28 22 C 28 19, 21 19, 21 23 C 21 27, 28 27, 28 31 C 28 35, 21 35, 21 32" stroke-width="1.6" stroke-linecap="square"/>
            <line x1="35" y1="20" x2="35" y2="44" stroke-width="1.6"/>
            <line x1="35" y1="32" x2="44" y2="22" stroke-width="1.6"/>
            <line x1="35" y1="32" x2="44" y2="44" stroke-width="1.6"/>
            <circle cx="32" cy="56" r="1.4" fill="currentColor"/>
          </svg>"""

LOGO_SVG_SM = """<svg viewBox="0 0 64 64" width="32" height="32" fill="none" stroke="currentColor" stroke-width="1.4">
              <rect x="2" y="2" width="60" height="60" stroke-width="1.2"/>
              <path d="M 28 22 C 28 19, 21 19, 21 23 C 21 27, 28 27, 28 31 C 28 35, 21 35, 21 32" stroke-width="1.6" stroke-linecap="square"/>
              <line x1="35" y1="20" x2="35" y2="44" stroke-width="1.6"/>
              <line x1="35" y1="32" x2="44" y2="22" stroke-width="1.6"/>
              <line x1="35" y1="32" x2="44" y2="44" stroke-width="1.6"/>
            </svg>"""

NAV_ITEMS = [
    ("./", "Home", "home"),
    ("about.html", "About", "about"),
    ("practice.html", "Practice", "practice"),
    ("resources.html", "Resources", "resources"),
    ("record.html", "Record", "record"),
    ("contact.html", "Contact", "contact"),
]

def header(active):
    items = ""
    for href, label, key in NAV_ITEMS:
        ac = ' aria-current="page"' if key == active else ""
        items += f'          <li><a class="nav__link" href="{href}"{ac}>{label}</a></li>\n'
    return f"""<header class="site-header">
    <div class="container site-header__inner">
      <a href="./" class="brand" aria-label="Kashyap Chambers home">
        <span class="brand__mark" aria-hidden="true">
          {LOGO_SVG}
        </span>
        <span>
          <span class="brand__name">Kashyap Chambers</span>
          <span class="brand__chambers">Shaunak Kashyap · Advocate</span>
        </span>
      </a>
      <nav class="nav" aria-label="Primary">
        <ul class="nav__list">
{items.rstrip()}
        </ul>
        <button class="theme-toggle" data-theme-toggle aria-label="Switch theme" title="Switch theme">
          <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.93 4.93l1.41 1.41M17.66 17.66l1.41 1.41M2 12h2M20 12h2M4.93 19.07l1.41-1.41M17.66 6.34l1.41-1.41"/></svg>
        </button>
        <button class="nav__toggle" data-nav-toggle aria-label="Open menu" aria-expanded="false">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><line x1="3" y1="7" x2="21" y2="7"/><line x1="3" y1="12" x2="21" y2="12"/><line x1="3" y1="17" x2="21" y2="17"/></svg>
        </button>
      </nav>
    </div>
  </header>"""

FOOTER = f"""<footer class="site-footer">
    <div class="container">
      <div class="site-footer__grid">
        <div class="site-footer__col site-footer__col--brand">
          <span class="brand__mark" aria-hidden="true" style="color: var(--color-ink); display: inline-block; vertical-align: middle; margin-right: var(--space-3);">
            {LOGO_SVG_SM}
          </span>
          <span class="brand__name" style="vertical-align: middle;">Kashyap Chambers</span>
          <p class="muted small" style="margin-top: var(--space-4); max-width: 36ch;">A Delhi-based advocate's chambers practising in commercial, corporate, insolvency and regulatory matters.</p>
        </div>
        <div class="site-footer__col">
          <h4>The Practice</h4>
          <ul>
            <li><a href="about.html">About</a></li>
            <li><a href="practice.html">Practice Areas</a></li>
            <li><a href="record.html">Selected Record</a></li>
            <li><a href="contact.html">Contact</a></li>
          </ul>
        </div>
        <div class="site-footer__col">
          <h4>Resources</h4>
          <ul>
            <li><a href="resources.html">Resources &amp; Insights</a></li>
            <li><a href="https://shaunakkashyap.github.io/anti-defection-law-india/" target="_blank" rel="noopener">Anti-Defection Law Microsite</a></li>
            <li><a href="https://www.amazon.in/Anti-Defection-Law-Parliamentary-Privileges-vols/dp/8195609961" target="_blank" rel="noopener">Book on Amazon</a></li>
          </ul>
        </div>
        <div class="site-footer__col">
          <h4>Legal</h4>
          <ul>
            <li><a href="disclaimer.html">Disclaimer</a></li>
            <li><a href="#" data-disclaimer-open>View Notice</a></li>
          </ul>
        </div>
      </div>
      <div class="site-footer__legal">
        <span>© <span data-year>2025</span> Kashyap Chambers. All rights reserved.</span>
        <span>This website is for informational purposes only and does not constitute legal advice or solicitation.</span>
      </div>
    </div>
  </footer>"""


def build_page(meta, body):
    title = meta["title"]
    desc = meta["description"]
    slug = meta["slug"]
    active = meta["active"]
    url = f"https://shaunakkashyapadvocate.in/{slug if slug != 'index' else ''}"
    canonical = url if slug != 'index' else "https://shaunakkashyapadvocate.in/"
    html = f"""<!DOCTYPE html>
<html lang="en" data-theme="light">
<head>
  <title>{title}</title>
  <meta name="description" content="{desc}">
  {HEAD_COMMON}
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{desc}">
  <meta property="og:type" content="website">
  <meta property="og:url" content="{url}">
  <link rel="canonical" href="{canonical}">
</head>
<body>
  <a class="skip-link" href="#main">Skip to content</a>

  {DISCLAIMER}

  {header(active)}

  <main id="main">
{body}
  </main>

  {FOOTER}

  <script src="assets/js/site.js" defer></script>
</body>
</html>
"""
    out = OUT_DIR / f"{slug}.html"
    out.write_text(html, encoding="utf-8")
    print(f"Wrote {out}")


PAGES = {}


def page(slug, title, description, active, body):
    build_page({"slug": slug, "title": title, "description": description, "active": active}, body)


# --------------- ABOUT ---------------
page(
    slug="about",
    title="About — Shaunak Kashyap, Advocate — Kashyap Chambers",
    description="About Shaunak Kashyap, Advocate. A Delhi-based litigation and advisory practice in commercial, corporate, insolvency, regulatory and public-law matters.",
    active="about",
    body="""
    <section class="hero" style="padding-block: clamp(var(--space-12), 8vw, var(--space-20));">
      <div class="container">
        <span class="eyebrow">About</span>
        <h1 style="max-width: 22ch;">An advocate's chambers in Delhi.</h1>
        <p class="lede" style="max-width: 60ch;">Kashyap Chambers is the practice of Shaunak Kashyap, Advocate, working out of Delhi on commercial, corporate, insolvency and regulatory matters.</p>
      </div>
    </section>

    <section class="section section--tight">
      <div class="container">
        <div class="two-col">
          <div class="label-col">
            <span class="eyebrow eyebrow--accent">Profile</span>
            <h2 style="margin-top: 0;">Practice &amp; Outlook</h2>
          </div>
          <div class="prose flow">
            <p>The chambers undertakes contentious and advisory work for companies, promoters, financial creditors, statutory authorities and private clients. Engagements ordinarily move between the trial courts, the Delhi High Court, the National Company Law Tribunal and its appellate forum, and the Supreme Court of India.</p>
            <p>The practice is built around case-craft: careful reading of pleadings and the underlying record, ordered briefing of authorities, and arguments that try to leave the bench with the smallest number of questions necessary to decide the matter at hand.</p>
            <p>Outside contested work, the chambers advises on corporate governance, shareholder arrangements, insolvency strategy and statutory compliance, and undertakes constitutional and parliamentary-practice research.</p>
          </div>
        </div>
      </div>
    </section>

    <hr class="rule--ornament" aria-hidden="true">

    <section class="section section--tight">
      <div class="container">
        <div class="two-col">
          <div class="label-col">
            <span class="eyebrow eyebrow--accent">Forums</span>
            <h2 style="margin-top: 0;">Where the work is done.</h2>
          </div>
          <div>
            <ul class="prose" style="list-style: none; padding: 0;">
              <li style="padding-block: var(--space-3); border-bottom: 1px solid var(--color-divider);"><strong>Supreme Court of India</strong> — civil appeals, special leave petitions and writ petitions.</li>
              <li style="padding-block: var(--space-3); border-bottom: 1px solid var(--color-divider);"><strong>High Court of Delhi</strong> — original side suits, writ petitions, company and commercial appeals, arbitration-related matters.</li>
              <li style="padding-block: var(--space-3); border-bottom: 1px solid var(--color-divider);"><strong>NCLT &amp; NCLAT</strong> — insolvency proceedings, oppression and mismanagement, scheme and restructuring matters.</li>
              <li style="padding-block: var(--space-3); border-bottom: 1px solid var(--color-divider);"><strong>District Courts, Delhi</strong> — civil suits, commercial suits and execution.</li>
              <li style="padding-block: var(--space-3);"><strong>Tribunals and regulators</strong> — statutory appeals, representations and judicial review.</li>
            </ul>
          </div>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <div class="two-col">
          <figure class="hero__figure" style="aspect-ratio: 3/4; margin: 0;" aria-hidden="true">
            <img src="assets/img/corridor.png" alt="" loading="lazy" width="1024" height="1366">
          </figure>
          <div>
            <span class="eyebrow eyebrow--accent">Approach</span>
            <h2 style="margin-top: 0;">Restraint in pleading, patience in preparation.</h2>
            <p>The chambers tries to take on engagements where the client and the matter both reward considered work. Briefs are written to be read once, files are organised so that they answer the next question before it is asked, and oral arguments are kept as short as the issues will allow.</p>
            <p class="muted">The relationship with the client is treated as a long one — questions are answered before they become problems, and every step is explained in plain language.</p>
            <p style="margin-top: var(--space-6);"><a href="practice.html" class="btn btn--ghost">View Practice Areas</a></p>
          </div>
        </div>
      </div>
    </section>
""")

# --------------- PRACTICE ---------------
page(
    slug="practice",
    title="Practice Areas — Kashyap Chambers",
    description="Practice areas: civil and commercial litigation, corporate and shareholder disputes, insolvency and IBC, regulatory and administrative law, constitutional and public law.",
    active="practice",
    body="""
    <section class="hero" style="padding-block: clamp(var(--space-12), 8vw, var(--space-20));">
      <div class="container">
        <span class="eyebrow">Practice</span>
        <h1 style="max-width: 22ch;">Areas of practice.</h1>
        <p class="lede" style="max-width: 60ch;">The chambers undertakes both contentious and advisory work, with a working preference for matters where the underlying questions are technical, commercial or constitutional in nature.</p>
      </div>
    </section>

    <section class="section section--tight">
      <div class="container">

        <article class="two-col" style="margin-bottom: var(--space-16);">
          <div class="label-col">
            <span class="card__index">01</span>
            <h2 style="margin-top: 0;">Civil &amp; Commercial Litigation</h2>
          </div>
          <div class="prose flow">
            <p>Contractual, property, partnership and other commercial disputes at the trial courts and the Delhi High Court. The chambers regularly takes up matters involving interim relief, injunctive applications and execution proceedings.</p>
            <ul>
              <li>Commercial suits under the Commercial Courts Act</li>
              <li>Specific performance, declaratory and injunction suits</li>
              <li>Recovery, accounts and partnership matters</li>
              <li>Arbitration-related proceedings under the Arbitration and Conciliation Act, 1996</li>
            </ul>
          </div>
        </article>

        <article class="two-col" style="margin-bottom: var(--space-16);">
          <div class="label-col">
            <span class="card__index">02</span>
            <h2 style="margin-top: 0;">Corporate &amp; Shareholder Disputes</h2>
          </div>
          <div class="prose flow">
            <p>Representation of companies, promoters and shareholders in disputes arising under the Companies Act, 2013 and shareholder arrangements. Work spans both the original and appellate jurisdictions.</p>
            <ul>
              <li>Oppression and mismanagement petitions before the NCLT</li>
              <li>Derivative actions and class proceedings</li>
              <li>Disputes under shareholder and joint-venture agreements</li>
              <li>Schemes of arrangement, mergers and demergers</li>
            </ul>
          </div>
        </article>

        <article class="two-col" style="margin-bottom: var(--space-16);">
          <div class="label-col">
            <span class="card__index">03</span>
            <h2 style="margin-top: 0;">Insolvency &amp; IBC</h2>
          </div>
          <div class="prose flow">
            <p>Proceedings under the Insolvency and Bankruptcy Code, 2016 before the National Company Law Tribunal and the National Company Law Appellate Tribunal, acting for financial creditors, operational creditors, corporate debtors, resolution applicants and committees of creditors.</p>
            <ul>
              <li>Section 7, 9 and 10 applications and contested admissions</li>
              <li>Resolution-plan review and challenges</li>
              <li>Avoidance and preferential-transaction proceedings</li>
              <li>Liquidation, voluntary liquidation and connected litigation</li>
            </ul>
          </div>
        </article>

        <article class="two-col" style="margin-bottom: var(--space-16);">
          <div class="label-col">
            <span class="card__index">04</span>
            <h2 style="margin-top: 0;">Regulatory &amp; Administrative Law</h2>
          </div>
          <div class="prose flow">
            <p>Representations, statutory appeals and writs before regulators and tribunals, and judicial review of administrative action before the High Court.</p>
            <ul>
              <li>Writ petitions challenging executive and quasi-judicial orders</li>
              <li>Statutory appeals before sectoral tribunals</li>
              <li>Advisory work on compliance with regulatory frameworks</li>
            </ul>
          </div>
        </article>

        <article class="two-col" style="margin-bottom: var(--space-16);">
          <div class="label-col">
            <span class="card__index">05</span>
            <h2 style="margin-top: 0;">Constitutional &amp; Public Law</h2>
          </div>
          <div class="prose flow">
            <p>Constitutional questions arising in writ proceedings, and research-led work on parliamentary practice, anti-defection law and the privileges of the legislature.</p>
            <ul>
              <li>Article 32 and 226 writ petitions on public-law questions</li>
              <li>Matters under the Tenth Schedule and connected parliamentary practice</li>
              <li>Constitutional research and opinions</li>
            </ul>
            <p class="muted">A companion <a href="https://shaunakkashyap.github.io/anti-defection-law-india/" target="_blank" rel="noopener">research microsite</a> on the anti-defection law and parliamentary privileges is maintained as an open resource.</p>
          </div>
        </article>

        <article class="two-col">
          <div class="label-col">
            <span class="card__index">06</span>
            <h2 style="margin-top: 0;">Family &amp; Dispute Advisory</h2>
          </div>
          <div class="prose flow">
            <p>Limited engagements in personal-law and family-property disputes where the questions are predominantly civil and commercial in character — partition, testamentary matters, family settlements and the litigation that occasionally follows.</p>
          </div>
        </article>

      </div>
    </section>

    <hr class="rule--ornament" aria-hidden="true">

    <section class="section section--tight">
      <div class="container container--narrow text-center">
        <span class="eyebrow eyebrow--accent">Engagements</span>
        <h2 style="margin-top: 0;">Considering an engagement?</h2>
        <p class="muted">The chambers takes on a limited number of new matters at any time, and prefers an initial written note describing the matter, the forum and the timelines. Please write in for a preliminary review.</p>
        <div class="cta-row" style="justify-content: center; margin-top: var(--space-6);">
          <a href="contact.html" class="btn">Contact the Chambers</a>
        </div>
      </div>
    </section>
""")

# --------------- RESOURCES ---------------
page(
    slug="resources",
    title="Resources &amp; Insights — Kashyap Chambers",
    description="Resources from Kashyap Chambers: the anti-defection law microsite, published two-volume work on parliamentary privileges, and selected reading on Indian constitutional and commercial law.",
    active="resources",
    body="""
    <section class="hero" style="padding-block: clamp(var(--space-12), 8vw, var(--space-20));">
      <div class="container">
        <span class="eyebrow">Resources &amp; Insights</span>
        <h1 style="max-width: 22ch;">A small reading shelf.</h1>
        <p class="lede" style="max-width: 60ch;">A curated set of writings and references maintained by the chambers, with a focus on parliamentary practice, constitutional law and the procedural questions that the practice regularly engages with.</p>
      </div>
    </section>

    <section class="section section--tight">
      <div class="container">
        <div class="two-col">
          <figure class="hero__figure" style="aspect-ratio: 3/4; margin: 0;" aria-hidden="true">
            <img src="assets/img/library.png" alt="" loading="lazy" width="1024" height="1366">
          </figure>
          <div>
            <span class="eyebrow eyebrow--accent">Featured Work</span>
            <h2 style="margin-top: 0;">Anti-Defection Law and Parliamentary Privileges in India.</h2>
            <p>A two-volume compilation curated and highlighted by Shaunak Kashyap, Advocate. The work brings together the constitutional text, parliamentary practice and decided case law surrounding the Tenth Schedule and the privileges of the legislature.</p>
            <p class="muted">A companion microsite presents the structure of the work and its key references for researchers, students and practitioners of parliamentary law. The book is available in print.</p>
            <div class="cta-row" style="margin-top: var(--space-6);">
              <a href="https://shaunakkashyap.github.io/anti-defection-law-india/" class="btn" target="_blank" rel="noopener">Visit the Microsite</a>
              <a href="https://www.amazon.in/Anti-Defection-Law-Parliamentary-Privileges-vols/dp/8195609961" class="btn btn--ghost" target="_blank" rel="noopener">View on Amazon</a>
            </div>
          </div>
        </div>
      </div>
    </section>

    <hr class="rule--ornament" aria-hidden="true">

    <section class="section section--tight">
      <div class="container">
        <span class="eyebrow">Selected References</span>
        <h2 class="mt-0">Reading and reference.</h2>
        <p class="muted" style="max-width: 60ch;">Open references the chambers returns to in its work. The list is intentionally short — sources here are favoured for their primary value to the practice.</p>

        <div class="grid grid--2" style="margin-top: var(--space-10);">

          <a class="resource" href="https://shaunakkashyap.github.io/anti-defection-law-india/" target="_blank" rel="noopener">
            <span class="resource__kind">Microsite</span>
            <h3 class="resource__title">Anti-Defection Law &amp; Parliamentary Privileges</h3>
            <p class="muted small">A companion site to the two-volume work — structured notes on the Tenth Schedule, Speaker's jurisdiction and decided cases.</p>
            <span class="resource__meta">shaunakkashyap.github.io</span>
          </a>

          <a class="resource" href="https://www.amazon.in/Anti-Defection-Law-Parliamentary-Privileges-vols/dp/8195609961" target="_blank" rel="noopener">
            <span class="resource__kind">Book</span>
            <h3 class="resource__title">Anti-Defection Law &amp; Parliamentary Privileges in India — Two Volumes</h3>
            <p class="muted small">Print edition. Available on Amazon India.</p>
            <span class="resource__meta">amazon.in</span>
          </a>

          <a class="resource" href="https://www.sci.gov.in/" target="_blank" rel="noopener">
            <span class="resource__kind">Primary Source</span>
            <h3 class="resource__title">Supreme Court of India</h3>
            <p class="muted small">Cause-lists, judgments and notifications from the Supreme Court of India.</p>
            <span class="resource__meta">sci.gov.in</span>
          </a>

          <a class="resource" href="https://delhihighcourt.nic.in/" target="_blank" rel="noopener">
            <span class="resource__kind">Primary Source</span>
            <h3 class="resource__title">High Court of Delhi</h3>
            <p class="muted small">Daily cause-list, judgments and orders from the Delhi High Court.</p>
            <span class="resource__meta">delhihighcourt.nic.in</span>
          </a>

          <a class="resource" href="https://nclt.gov.in/" target="_blank" rel="noopener">
            <span class="resource__kind">Primary Source</span>
            <h3 class="resource__title">National Company Law Tribunal</h3>
            <p class="muted small">Cause-lists and orders of the NCLT.</p>
            <span class="resource__meta">nclt.gov.in</span>
          </a>

          <a class="resource" href="https://www.indiacode.nic.in/" target="_blank" rel="noopener">
            <span class="resource__kind">Primary Source</span>
            <h3 class="resource__title">India Code</h3>
            <p class="muted small">Updated Central legislation.</p>
            <span class="resource__meta">indiacode.nic.in</span>
          </a>

        </div>
      </div>
    </section>

    <hr class="rule--ornament" aria-hidden="true">

    <section class="section section--tight">
      <div class="container container--narrow">
        <span class="eyebrow eyebrow--accent">Notes</span>
        <h2 style="margin-top: 0;">Working notes.</h2>
        <p class="muted">Short writings on questions that the practice has worked through. The notes below are placeholders for forthcoming pieces — entries will be added as they are written.</p>
        <div class="grid grid--2" style="margin-top: var(--space-8);">
          <div class="card">
            <span class="card__index">Forthcoming</span>
            <h3>On the Tenth Schedule and the Speaker's jurisdiction</h3>
            <p class="muted small">A short note on the limits of the Speaker's adjudicatory power under the Tenth Schedule, read with recent constitutional bench decisions.</p>
          </div>
          <div class="card">
            <span class="card__index">Forthcoming</span>
            <h3>Section 9 IBC: contours of a pre-existing dispute</h3>
            <p class="muted small">A reading of the doctrine of pre-existing dispute as it has developed before the NCLT and NCLAT.</p>
          </div>
        </div>
      </div>
    </section>
""")

# --------------- RECORD ---------------
page(
    slug="record",
    title="Selected Public Record — Kashyap Chambers",
    description="A small selection of publicly reported orders and judgments referenced in connection with the chambers. Listed for informational and reference purposes only.",
    active="record",
    body="""
    <section class="hero" style="padding-block: clamp(var(--space-12), 8vw, var(--space-20));">
      <div class="container">
        <span class="eyebrow">Selected Public Record</span>
        <h1 style="max-width: 24ch;">A small public record.</h1>
        <p class="lede" style="max-width: 60ch;">The links below point to publicly available orders and judgments that the chambers has been associated with or has referenced in its work. The selection is illustrative and is not a complete record.</p>
        <p class="muted small" style="max-width: 60ch; margin-top: var(--space-4);">No claim of authorship, endorsement, success or outcome is made by listing these references. Visitors are encouraged to read the orders in their entirety and to draw their own conclusions.</p>
      </div>
    </section>

    <section class="section section--tight">
      <div class="container">
        <div class="record">

          <article class="record__item">
            <span class="record__forum">Delhi High Court</span>
            <div>
              <a class="record__title" href="https://www.casemine.com/judgement/in/5dd6b2da714d582abda0d8f4" target="_blank" rel="noopener">Ashish Bhalla v. State &amp; Ors.</a>
              <p class="muted small" style="margin-top: var(--space-2);">Reported on CaseMine. A criminal-side matter before the Delhi High Court.</p>
            </div>
            <a class="record__link" href="https://www.casemine.com/judgement/in/5dd6b2da714d582abda0d8f4" target="_blank" rel="noopener">View</a>
          </article>

          <article class="record__item">
            <span class="record__forum">Delhi High Court</span>
            <div>
              <a class="record__title" href="https://delhihighcourt.nic.in/app/downloadOrderbByDate/CS(OS)/76/2010/03-10-2023" target="_blank" rel="noopener">CS(OS) 76/2010 — Order dated 03.10.2023</a>
              <p class="muted small" style="margin-top: var(--space-2);">Order in a civil suit on the original side of the Delhi High Court.</p>
            </div>
            <a class="record__link" href="https://delhihighcourt.nic.in/app/downloadOrderbByDate/CS(OS)/76/2010/03-10-2023" target="_blank" rel="noopener">PDF</a>
          </article>

          <article class="record__item">
            <span class="record__forum">NCLT</span>
            <div>
              <a class="record__title" href="https://nclt.gov.in/gen_pdf.php?filepath=%2FEfile_Document%2Fncltdoc%2Fcasedoc%2F1010000002162017%2F04%2FOrder-Challenge%2F04_order-Challange_004_1702468983160429540465799d774d6da.pdf" target="_blank" rel="noopener">Insolvency proceedings — NCLT order</a>
              <p class="muted small" style="margin-top: var(--space-2);">An order of the National Company Law Tribunal in insolvency proceedings under the IBC.</p>
            </div>
            <a class="record__link" href="https://nclt.gov.in/gen_pdf.php?filepath=%2FEfile_Document%2Fncltdoc%2Fcasedoc%2F1010000002162017%2F04%2FOrder-Challenge%2F04_order-Challange_004_1702468983160429540465799d774d6da.pdf" target="_blank" rel="noopener">PDF</a>
          </article>

        </div>

        <p class="muted small" style="margin-top: var(--space-10); max-width: 60ch;">The list above is not exhaustive. It is maintained for informational purposes and includes neutral references to publicly available material. Where an order is reported on a third-party platform, the link is provided for ease of access and does not amount to an endorsement of that platform.</p>
      </div>
    </section>

    <hr class="rule--ornament" aria-hidden="true">

    <section class="section section--tight">
      <div class="container container--narrow text-center">
        <p class="muted">For substantive enquiries about the practice or its work, please write to <a href="mailto:kashyapshaunak@gmail.com">kashyapshaunak@gmail.com</a>.</p>
      </div>
    </section>
""")

# --------------- CONTACT ---------------
page(
    slug="contact",
    title="Contact — Kashyap Chambers",
    description="Contact details for Kashyap Chambers. For professional enquiries, write to kashyapshaunak@gmail.com.",
    active="contact",
    body="""
    <section class="hero" style="padding-block: clamp(var(--space-12), 8vw, var(--space-20));">
      <div class="container">
        <span class="eyebrow">Contact</span>
        <h1 style="max-width: 22ch;">Write to the chambers.</h1>
        <p class="lede" style="max-width: 60ch;">For professional enquiries, please write to the email below with a short note describing the matter, the forum and the timelines involved. The chambers takes on a limited number of new engagements at any time.</p>
      </div>
    </section>

    <section class="section section--tight">
      <div class="container">
        <div class="two-col">
          <div class="label-col">
            <span class="eyebrow eyebrow--accent">Reach the Chambers</span>
            <h2 style="margin-top: 0;">Email is the most reliable way.</h2>
          </div>
          <div>
            <div class="card" style="margin-bottom: var(--space-6);">
              <span class="card__index">Email</span>
              <h3 style="margin-top: 0;"><a href="mailto:kashyapshaunak@gmail.com">kashyapshaunak@gmail.com</a></h3>
              <p class="muted small">Please include a short description of the matter and the forum (court / tribunal). Confidential and privileged communications are treated as such.</p>
            </div>
            <div class="card" style="margin-bottom: var(--space-6);">
              <span class="card__index">Location</span>
              <h3 style="margin-top: 0;">Delhi, India</h3>
              <p class="muted small">The chambers is based in Delhi. The detailed chambers address is shared on a case-by-case basis with engaging clients and counsel.</p>
            </div>
            <div class="card">
              <span class="card__index">Working Notes</span>
              <h3 style="margin-top: 0;">A short engagement note</h3>
              <p class="muted small">Where possible, a written note of one to two pages — facts, the forum and the relief sought — helps the chambers form a quick view on whether it can take the matter on, and on what timelines.</p>
            </div>
          </div>
        </div>
      </div>
    </section>

    <hr class="rule--ornament" aria-hidden="true">

    <section class="section section--tight">
      <div class="container container--narrow">
        <span class="eyebrow eyebrow--accent">Notice</span>
        <h2 style="margin-top: 0;">A word before you write.</h2>
        <p>Writing to the chambers does not, by itself, create an advocate–client relationship. Until the chambers has formally accepted an engagement, please do not share confidential, privileged or sensitive material. The first communication should be limited to a short factual outline.</p>
        <p class="muted">The chambers may decline engagements without giving reasons, including where a conflict of interest exists or where the matter is outside the chambers' present work.</p>
        <p style="margin-top: var(--space-6);"><a href="disclaimer.html" class="btn btn--ghost">Read the full disclaimer</a></p>
      </div>
    </section>
""")

# --------------- DISCLAIMER ---------------
page(
    slug="disclaimer",
    title="Disclaimer — Kashyap Chambers",
    description="Disclaimer for the website of Kashyap Chambers and Shaunak Kashyap, Advocate. This website is informational only and does not constitute solicitation or legal advice.",
    active=None,
    body="""
    <section class="hero" style="padding-block: clamp(var(--space-12), 8vw, var(--space-16));">
      <div class="container">
        <span class="eyebrow">Notice to Visitors</span>
        <h1 style="max-width: 24ch;">Disclaimer.</h1>
        <p class="lede" style="max-width: 60ch;">In accordance with the rules of the Bar Council of India, advocates are not permitted to solicit work or advertise. The notice below sets out the basis on which this website is made available.</p>
      </div>
    </section>

    <section class="section section--tight">
      <div class="container container--narrow prose flow-lg">

        <h2>1. Purpose of the website</h2>
        <p>This website is maintained by Kashyap Chambers and Shaunak Kashyap, Advocate, for the limited purpose of providing general information about the practice. It is not a marketing or solicitation platform.</p>

        <h2>2. No solicitation or advertising</h2>
        <p>By accessing this website, the visitor acknowledges that there has been no advertisement, personal communication, solicitation, invitation or inducement of any sort whatsoever from Kashyap Chambers or any of its members to solicit work through this website.</p>
        <p>The visitor further acknowledges that he or she is accessing this website of his or her own volition and that any information obtained or material downloaded from this website is at the visitor's own choice and risk.</p>

        <h2>3. No legal advice</h2>
        <p>The content of this website is for general informational purposes only and is not intended to be, nor should it be construed as, legal advice or a substitute for legal advice. The reading or use of any content on this website does not, by itself, create an advocate–client relationship.</p>
        <p>For advice on a specific matter, the visitor should consult an advocate qualified to advise on that matter.</p>

        <h2>4. No liability</h2>
        <p>Kashyap Chambers, its members and the author of this website disclaim all liability for any consequence of any action taken or not taken by any person on the basis of any content of this website.</p>

        <h2>5. Third-party links</h2>
        <p>This website may contain links to third-party websites, including primary sources of law, judgments and external platforms. These links are provided for the convenience of visitors. Kashyap Chambers does not endorse, control or take responsibility for the content of any linked third-party website.</p>

        <h2>6. Confidentiality</h2>
        <p>The transmission of an electronic mail or any other form of communication to Kashyap Chambers does not, by itself, give rise to an advocate–client relationship or to an obligation of confidentiality. Until the chambers has formally accepted an engagement in writing, no person should transmit confidential, privileged or sensitive material.</p>

        <h2>7. Jurisdiction</h2>
        <p>This website is operated from Delhi, India, and any dispute arising in connection with its content shall be governed by the laws of India and subject to the exclusive jurisdiction of the courts at Delhi.</p>

        <h2>8. Acknowledgement</h2>
        <p>By proceeding to use this website, the visitor acknowledges that he or she has read and understood the above notice and the disclaimers contained in it, and agrees to be bound by them.</p>

        <p style="margin-top: var(--space-10);"><a href="./" class="btn btn--ghost">Return to Home</a></p>

      </div>
    </section>
""")

# --------------- 404 ---------------
page(
    slug="404",
    title="Page Not Found — Kashyap Chambers",
    description="The page you are looking for is not on this website.",
    active=None,
    body="""
    <section class="section">
      <div class="container container--narrow text-center" style="padding-block: var(--space-20);">
        <span class="eyebrow eyebrow--accent">404</span>
        <h1 style="margin-bottom: var(--space-4);">Page not found.</h1>
        <p class="muted">The page you are looking for is not on this website. It may have been moved, or the link you followed may be incorrect.</p>
        <div class="cta-row" style="justify-content: center; margin-top: var(--space-8);">
          <a href="./" class="btn">Return to Home</a>
          <a href="resources.html" class="btn btn--ghost">Visit Resources</a>
        </div>
      </div>
    </section>
""")

print("Build complete.")
