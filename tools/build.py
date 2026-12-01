# Generates index.html and 404.html (in the repository root) from tools/content.py.
# Usage, from the repository root:  python3 tools/build.py
import html, json

def e(s): return html.escape(s, quote=True)

import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from content import ART, MONO, GALLERY, CATS, PARTNERS, BRANDS, LAUNCH

ARROW = '<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'

def initials(name):
    w = [x for x in name.replace("&", " ").split() if x[0].isalpha()]
    return (w[0][0] + (w[1][0] if len(w) > 1 else "")).upper()

WIDE = {"arnold-andre"}

def badge(slug, name):
    """Small square tile: artwork when available, monogram placeholder otherwise.
    Without artwork, the page tries assets/img/brands/<slug>.png so a logo can simply be dropped in."""
    mono = MONO.get(slug, initials(name))
    if slug in ART:
        src, theme, fit, pos = ART[slug]
    else:
        src, theme, fit, pos = f"assets/img/brands/{slug}.png", "paper", "logo", "50% 50%"
    cls = f"badge badge--{theme} badge--{fit}" + (" badge--wide" if slug in WIDE else "")
    return (f'<span class="{cls}" aria-hidden="true"><span class="badge__mono">{e(mono)}</span>'
            f'<img src="{e(src)}" alt="" loading="lazy" decoding="async" style="object-position:{pos}" '
            f'onload="this.parentNode.classList.add(\'has-img\')" onerror="this.remove()"></span>')

def opener(slug, name):
    return (f'<button class="card__open" type="button" data-open="{slug}" aria-haspopup="dialog">{e(name)}</button>')

MORE = f'<span class="card__more" aria-hidden="true">View details {ARROW}</span>'

def brand_card(b):
    out = [f'      <article class="brand card reveal" data-cat="{b["cat"]}">']
    out.append(f'        <div class="card__head">{badge(b["slug"], b["name"])}<span class="brand__cat">{e(CATS[b["cat"]])}</span></div>')
    out.append(f'        <h3>{opener(b["slug"], b["name"])}</h3>')
    out.append(f'        <p class="brand__maker">{e(b["maker"])}</p>')
    if b["origin"]: out.append(f'        <p class="brand__origin">{e(b["origin"])}</p>')
    out.append(f'        <p class="brand__desc">{e(b["desc"])}</p>')
    if b["chips"]:
        out.append('        <ul class="chips">' + "".join(f'<li>{e(c)}</li>' for c in b["chips"]) + '</ul>')
    out.append(f'        {MORE}')
    out.append('      </article>')
    return "\n".join(out)

def partner_card(p):
    return (f'      <article class="partner card reveal">\n'
            f'        <div class="card__head">{badge(p["slug"], p["name"])}<span class="partner__country">{e(p["country"])}</span></div>\n'
            f'        <h3>{opener(p["slug"], p["name"])}</h3>\n        <p>{e(p["brands"])}</p>\n'
            f'        {MORE}\n      </article>')

# ---------- detail templates (one per card, cloned into the dialog by main.js) ----------
BY_SLUG = {b["slug"]: b for b in BRANDS}
BY_SLUG.update({p["slug"]: p for p in PARTNERS})

def facts_html(facts):
    return '<dl class="facts">' + "".join(f'<div><dt>{e(k)}</dt><dd>{e(v)}</dd></div>' for k, v in facts) + '</dl>'

def spec_html(sp):
    head = "".join(f'<th scope="col">{e(h)}</th>' for h in sp["head"])
    rows = "".join("<tr>" + "".join(f'<td class="n">{e(c)}</td>' if len(c) <= 12 else f'<td>{e(c)}</td>' for c in r) + "</tr>" for r in sp["rows"])
    note = f'<p class="specs__note">{e(sp["note"])}</p>' if sp.get("note") else ""
    return (f'<div class="specs"><h3>{e(sp["caption"])}</h3>'
            f'<div class="table-wrap" tabindex="0" role="region" aria-label="{e(sp["caption"])}, scrollable">'
            f'<table><thead><tr>{head}</tr></thead><tbody>{rows}</tbody></table></div>{note}</div>')

def chip_links(slugs):
    return "".join(f'<button type="button" class="linkchip" data-open="{s}">{e(BY_SLUG[s]["name"] if s in BY_SLUG else s)}</button>' for s in slugs)

def media_html(slug, theme):
    imgs = GALLERY.get(slug)
    if not imgs:
        mono = MONO.get(slug, initials(slug))
        return f'<div class="dlg__media dlg__media--mono" aria-hidden="true"><span>{e(mono)}</span></div>'
    cls = "dlg__media dlg__media--" + theme
    pics = "".join(f'<img src="{e(src)}" alt="{e(alt)}" loading="lazy" decoding="async" onerror="this.remove()">' for src, alt in imgs)
    return f'<div class="{cls}">{pics}</div>'

def template(slug, kicker, name, paras, facts, specs=(), links_label="", links=(), note="", media=None):
    theme = ART[slug][1] if slug in ART else "paper"
    body = "".join(f'<p>{e(x)}</p>' for x in paras)
    parts = [media_html(slug, theme),
             '<div class="dlg__main">',
             f'<p class="dlg__kicker">{e(kicker)}</p>',
             f'<h2 id="dlg-title" tabindex="-1">{e(name)}</h2>',
             f'<div class="dlg__text">{body}</div>',
             facts_html(facts)]
    parts += [spec_html(sp) for sp in specs]
    if note: parts.append(f'<p class="specs__note">{e(note)}</p>')
    if links:
        parts.append(f'<div class="dlg__links"><span>{e(links_label)}</span>{chip_links(links)}</div>')
    parts.append(f'<div class="dlg__actions"><a class="btn" href="#contact" data-enquire="{e(name)}">Enquire about {e(name)}</a></div>')
    parts.append('</div>')
    return f'<template id="d-{slug}">{"".join(parts)}</template>'

def build_templates():
    out = []
    for p in PARTNERS:
        out.append(template(p["slug"], f'Associated company, {p["country"]}', p["name"], p["paras"], p["facts"],
                            links_label="Brands in our portfolio", links=p["links"]))
    for b in BRANDS:
        out.append(template(b["slug"], f'{CATS[b["cat"]]}, {b["maker"]}', b["name"], b["paras"], b["facts"],
                            specs=b["specs"], links_label="Made by", links=[b["maker_slug"]], note=b.get("note", "")))
    for slug, d in LAUNCH.items():
        out.append(template(slug, d["kicker"], d["name"], d["paras"], d["facts"]))
    return "\n".join(out)

filters = ['<button class="filter" type="button" data-filter="all" aria-pressed="true">All brands</button>'] + \
          [f'<button class="filter" type="button" data-filter="{k}" aria-pressed="false">{e(v)}</button>' for k, v in CATS.items()]

ld = {
  "@context": "https://schema.org",
  "@type": "Organization",
  "name": "Alliance Global Inc.",
  "alternateName": "The Cigar Company",
  "foundingDate": "2015",
  "founder": {"@type": "Person", "name": "Sandeep Kumar"},
  "telephone": "+91-11-46010146",
  "address": {"@type": "PostalAddress", "streetAddress": "Level 5, Punj Essen House, 17-18 Nehru Place",
              "addressLocality": "New Delhi", "postalCode": "110019", "addressCountry": "IN"}
}

PAGE = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>The Cigar Company | Alliance Global Inc.</title>
<meta name="description" content="The Cigar Company (Alliance Global Inc.): India's leading B2B company for the import and distribution of some of the world's finest premium handrolled and machine made cigar brands, since 2015.">
<meta name="theme-color" content="#070d1c">
<meta property="og:title" content="The Cigar Company | Alliance Global Inc.">
<meta property="og:description" content="India's leading B2B company for the import and distribution of some of the world's finest cigar brands, since 2015.">
<meta property="og:type" content="website">
<link rel="icon" type="image/png" href="assets/img/logo-icon-small.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;0,700;1,500&family=Figtree:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/css/style.css">
<script>
  document.documentElement.classList.add("js");
</script>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>

<div id="age-gate" role="dialog" aria-modal="true" aria-labelledby="gate-title">
  <div class="gate__card">
    <img src="assets/img/logo-icon-small.png" alt="">
    <h2 id="gate-title">Welcome to The Cigar Company</h2>
    <p>This website presents tobacco products and is intended for adults of legal smoking age in their country of residence. Please confirm your age to continue.</p>
    <div class="gate__actions">
      <button class="btn" id="age-enter" type="button">I am of legal age, enter</button>
      <a class="btn btn--ghost" href="https://www.google.com">Leave</a>
    </div>
    <p class="gate__fine">Tobacco products can damage your health and are addictive.</p>
  </div>
</div>

<header class="site-header">
  <div class="wrap">
    <a class="brandmark" href="#top" aria-label="The Cigar Company, Alliance Global Inc., back to top">
      <img src="assets/img/logo-icon-small.png" alt="">
      <span><strong>The Cigar Company</strong><small>Alliance Global Inc.</small></span>
    </a>
    <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="primary-nav" aria-label="Menu"><span></span></button>
    <nav class="nav" id="primary-nav" aria-label="Primary">
      <a href="#launches">New brands</a>
      <a href="#about">About</a>
      <a href="#partners">Partners</a>
      <a href="#portfolio">Portfolio</a>
      <a class="btn" href="#contact">Contact</a>
    </nav>
  </div>
</header>

<main id="main">

<section class="hero" id="top">
  <div class="wrap">
    <div class="hero__text">
      <span class="eyebrow">Alliance Global Inc.</span>
      <h1>The Cigar <em>Company</em></h1>
      <hr class="hero__rule">
      <p class="hero__lead">India's leading B2B company for the import and distribution of some of the world's finest cigar brands, since 2015.</p>
      <div class="hero__actions">
        <a class="btn" href="#portfolio">Explore the portfolio</a>
        <a class="btn btn--ghost" href="#contact">Get in touch</a>
      </div>
    </div>
    <div class="hero__art">
      <img src="assets/img/logo-icon.png" width="501" height="786" alt="The Cigar Company emblem: a gentleman in a top hat with a cigar">
    </div>
  </div>
</section>

<section class="launch" id="launches" aria-labelledby="launch-title">
  <div class="wrap">
    <div class="section__head reveal">
      <span class="eyebrow">What is next</span>
      <h2 id="launch-title">New brands on the way.</h2>
      <p>We are growing beyond cigars into premium accessories, and adding two new premium cigar brands in early 2027.</p>
    </div>

    <h3 class="group">Premium cigar accessories</h3>
    <div class="grid">
      <article class="newcard card reveal">
        <div class="newcard__logo"><img src="assets/img/les-fines-lames.png" width="1035" height="814" alt="Les Fines Lames, France: three crossed rapiers"></div>
        <div class="newcard__body">
          <span class="tag">Launching soon</span>
          <h3>{opener("les-fines-lames", "Les Fines Lames")}</h3>
          <p class="newcard__origin">France</p>
          <p>French luxury cigar accessories, designed and made in France. Founded in Marseille in 2015, the brand draws on a family tradition of French cutlery to create refined cutters and accessories.</p>
          {MORE}
        </div>
      </article>
      <article class="newcard newcard--dark card reveal">
        <div class="newcard__logo"><img src="assets/img/cedar-and-calf.jpg" width="576" height="325" alt="Cedar and Calf: the mark of a modern gentleman"></div>
        <div class="newcard__body">
          <span class="tag">Our own brand</span>
          <h3>{opener("cedar-and-calf", "Cedar & Calf")}</h3>
          <p class="newcard__origin">The mark of a modern gentleman</p>
          <p>Cedar &amp; Calf is The Cigar Company's own brand of premium cigar accessories. The collection will be introduced here as the launch approaches.</p>
          {MORE}
        </div>
      </article>
    </div>

    <h3 class="group">Premium cigars, early 2027</h3>
    <div class="grid">
      <article class="soon card reveal">
        <span class="tag">Early 2027</span>
        <span class="soon__country">Dominican Republic</span>
        <h3>{opener("artista", "Artista")}</h3>
        <p>A new premium cigar brand from the Dominican Republic, joining our portfolio.</p>
        <p class="soon__when">Launching in early 2027 {ARROW}</p>
      </article>
      <article class="soon card reveal">
        <span class="tag">Early 2027</span>
        <span class="soon__country">Nicaragua</span>
        <h3>{opener("barreda", "Barreda")}</h3>
        <p>A new premium cigar brand from Nicaragua, joining our portfolio.</p>
        <p class="soon__when">Launching in early 2027 {ARROW}</p>
      </article>
    </div>
  </div>
</section>

<section class="section" id="about" aria-labelledby="about-title">
  <div class="wrap about">
    <div class="reveal">
      <span class="eyebrow">About us</span>
      <h2 id="about-title">A passion for cigars, built into a business.</h2>
    </div>
    <div class="about__body reveal">
      <p>The Cigar Company, Alliance Global Inc., is India's leading B2B company for the import and distribution of some of the world's finest brands in premium handrolled and machine made cigars. We have been doing so since 2015.</p>
      <p>Alliance Global was started by Sandeep Kumar, who brought long experience in the FMCG and tobacco industry. He entered the cigar industry in 2006 in a leadership role, where he helped establish several leading global brands in the machine made category, across domestic and duty free business in India.</p>
      <p>Today we work with four associated companies, Swisher, Arnold André, J. Cortès Cigars and Imperial Brands, and we are growing into premium cigar accessories and new premium cigar brands.</p>
      <div class="founder">
        <div class="founder__mark" aria-hidden="true">S</div>
        <div><strong>Sandeep Kumar, Founder</strong><span>MBA and PG Diploma in International Business Operations</span></div>
      </div>
    </div>
  </div>
</section>

<section class="stats" aria-label="Company at a glance">
  <div class="wrap">
    <div class="stat"><b>2015</b><span>Importing since</span></div>
    <div class="stat"><b>4</b><span>Associated companies</span></div>
    <div class="stat"><b>10</b><span>Brands today</span></div>
    <div class="stat"><b>4</b><span>New brands launching</span></div>
  </div>
</section>

<section class="section section--paper" id="partners" aria-labelledby="partners-title">
  <div class="wrap">
    <div class="section__head reveal">
      <span class="eyebrow">Associated companies</span>
      <h2 id="partners-title">Working with established makers.</h2>
      <p>We import and distribute the brands of manufacturers from the United States and Europe, each with deep roots in tobacco. Select a company to see more.</p>
    </div>
    <div class="partners">
{chr(10).join(partner_card(p) for p in PARTNERS)}
    </div>
  </div>
</section>

<section class="section" id="portfolio" aria-labelledby="portfolio-title">
  <div class="wrap">
    <div class="section__head reveal">
      <span class="eyebrow">Brand portfolio</span>
      <h2 id="portfolio-title">Cigars for every occasion.</h2>
      <p>From everyday machine made cigars to premium handrolled blends, plus roll your own papers. Select a brand to see its range and specifications.</p>
    </div>
    <div class="filters" role="group" aria-label="Filter brands by category">
      {chr(10).join(filters)}
    </div>
    <div class="brands">
{chr(10).join(brand_card(b) for b in BRANDS)}
    </div>
  </div>
</section>

<section class="section contact" id="contact" aria-labelledby="contact-title">
  <div class="wrap contact__grid">
    <div class="reveal">
      <span class="eyebrow">Contact</span>
      <h2 id="contact-title">Let us talk.</h2>
      <p>For trade enquiries, brand information and availability, please get in touch with our team.</p>
      <form class="form" id="contact-form" hidden>
        <label>Name <input name="name" type="text" autocomplete="name" required></label>
        <label>Company <input name="company" type="text" autocomplete="organization"></label>
        <label>Message <textarea name="message" required></textarea></label>
        <button class="btn" type="submit">Send enquiry</button>
      </form>
    </div>
    <div class="details reveal">
      <dl>
        <div><dt>Company</dt><dd>Alliance Global Inc., The Cigar Company</dd></div>
        <div><dt>Address</dt><dd>Level 5, Punj Essen House,<br>17-18 Nehru Place,<br>New Delhi 110019, India</dd></div>
        <div><dt>Telephone</dt><dd><a href="tel:+911146010146">+91-11-46010146</a></dd></div>
        <div class="email-row" hidden><dt>Email</dt><dd><a data-email href="#"></a></dd></div>
        <div><dt>Corporate site</dt><dd><a href="https://www.cigarglobal.in" rel="noopener">www.cigarglobal.in</a></dd></div>
      </dl>
    </div>
  </div>
</section>

</main>

<footer class="site-footer">
  <div class="wrap">
    <div class="foot__top">
      <div class="foot__brand">
        <img src="assets/img/logo-icon-small.png" alt="">
        <div><strong>The Cigar Company</strong><small>Alliance Global Inc.</small></div>
      </div>
      <nav class="foot__nav" aria-label="Footer">
        <a href="#launches">New brands</a>
        <a href="#about">About</a>
        <a href="#partners">Partners</a>
        <a href="#portfolio">Portfolio</a>
        <a href="#contact">Contact</a>
        <a href="#top">Back to top</a>
      </nav>
    </div>
    <div class="foot__legal">
      <p>This website is intended for adult visitors and trade enquiries only. Tobacco products can damage your health and are addictive. Not for sale to minors.</p>
      <p>Brand names and trademarks are the property of their respective owners. Alliance Global Inc. acts as importer and distributor.</p>
      <p>&copy; <span id="year">2026</span> Alliance Global Inc. All rights reserved.</p>
    </div>
  </div>
</footer>

<dialog class="dlg" id="detail" aria-labelledby="dlg-title">
  <button class="dlg__close" type="button" aria-label="Close details" data-close>
    <svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg>
  </button>
  <div class="dlg__inner" id="detail-body"></div>
</dialog>

{build_templates()}

<script src="assets/js/config.js"></script>
<script src="assets/js/main.js"></script>
</body>
</html>
'''
open(os.path.join(ROOT, 'index.html'), 'w', encoding='utf-8').write(PAGE)

NF = '''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Page not found | The Cigar Company</title>
<link rel="stylesheet" href="/assets/css/style.css"></head>
<body>
<section class="hero"><div class="wrap" style="min-height:70vh">
<div class="hero__text"><span class="eyebrow">Error 404</span><h1>Page <em>not found</em></h1><hr class="hero__rule">
<p class="hero__lead">The page you are looking for does not exist.</p>
<div class="hero__actions"><a class="btn" href="/">Back to the home page</a></div></div>
<div class="hero__art"><img src="/assets/img/logo-icon.png" alt=""></div></div></section>
</body></html>
'''
open(os.path.join(ROOT, '404.html'), 'w', encoding='utf-8').write(NF)
print('built')
