# -*- coding: utf-8 -*-
"""HBX Solar V4.0 — build the redesigned homepage body + corporate footer.

Replaces:
  * the legacy Elementor homepage body (inside the wp-page wrapper) with the
    art-directed V4.0 sections;
  * the legacy white Elementor footer with the midnight-navy corporate footer
    on every mirrored page;
  * bumps the hbx-theme.css cache-busting version everywhere.

Idempotent: re-running re-applies the same output.
"""
import glob
import os
import re

ROOT = os.path.dirname(os.path.abspath(__file__))
THEME_VER = "20261227v13"
IMG = "/wp-content/uploads/2026/01/"

# ---------------------------------------------------------------------------
# Small SVG helpers
# ---------------------------------------------------------------------------
ARROW = ('<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
         'stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
         '<path d="M5 12h14M13 6l6 6-6 6"/></svg>')
CHECK = ('<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
         'stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
         '<path d="M20 6L9 17l-5-5"/></svg>')
FB = ('<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M13.5 21v-7.5h2.5l.4-2.9h-2.9V8.7c0-.84.23-1.4 1.44-1.4H16.5V4.7A20 20 0 0 0 14.2 4.6c-2.3 0-3.9 1.4-3.9 4v2H7.8v2.9h2.5V21z"/></svg>')
IG = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true">'
      '<rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/>'
      '<circle cx="17.5" cy="6.5" r="1" fill="currentColor" stroke="none"/></svg>')
WA = ('<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12.04 2C6.7 2 2.34 6.36 2.34 11.7c0 1.9.53 3.68 1.45 5.2L2 22l5.25-1.75a9.66 9.66 0 0 0 4.79 1.25c5.35 0 9.71-4.36 9.71-9.7 0-2.59-1.01-5.03-2.84-6.86A9.6 9.6 0 0 0 12.04 2Zm0 1.8a7.9 7.9 0 0 1 5.62 2.33 7.85 7.85 0 0 1 2.33 5.57c0 4.35-3.55 7.9-7.9 7.9a7.9 7.9 0 0 1-4.02-1.1l-.29-.17-2.99 1 .8-2.9-.19-.3a7.85 7.85 0 0 1-1.22-4.21c0-4.35 3.55-7.9 7.9-7.9Zm-2.4 4.1c-.15 0-.39.06-.6.28-.2.22-.78.76-.78 1.86s.8 2.16.91 2.31c.11.15 1.56 2.5 3.86 3.4 1.91.75 2.3.6 2.71.56.41-.04 1.33-.54 1.52-1.07.19-.53.19-.98.13-1.07-.06-.09-.22-.15-.46-.26-.24-.11-1.33-.66-1.54-.73-.2-.08-.36-.11-.5.11-.15.22-.58.73-.71.88-.13.15-.26.17-.48.06-.22-.11-.94-.35-1.79-1.1-.66-.59-1.11-1.31-1.24-1.53-.13-.22-.01-.34.1-.45.1-.1.22-.26.33-.39.11-.13.15-.22.22-.37.07-.15.04-.28-.02-.39-.06-.11-.49-1.19-.68-1.63-.18-.42-.36-.43-.5-.44l-.42-.01Z"/></svg>')


def _line(path):
    return ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" '
            'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="%s"/></svg>' % path)


# ---------------------------------------------------------------------------
# Footer
# ---------------------------------------------------------------------------
FOOTER_LINKS = {
    "Solar Solutions": [
        ("Residential Solar", "/services/"),
        ("Commercial Solar", "/services/"),
        ("Industrial Solar", "/services/"),
        ("Hybrid Solar", "/services/"),
        ("Off-Grid Solar", "/services/"),
        ("Energy Storage", "/services/"),
    ],
    "Technology": [
        ("HBX TitaniumMount\u2122", "/#technology"),
        ("Solar Panel Technology", "/#tech-categories"),
        ("Intelligent Inverters", "/#tech-categories"),
        ("Battery Technology", "/#tech-categories"),
        ("Safety & Protection", "/#technology"),
    ],
    "Company": [
        ("About HBX Solar", "/about/"),
        ("Careers", "/join-hbx-solar/"),
        ("Contact Us", "/contact/"),
        ("Customer Support", "/support/"),
    ],
}


def footer_cols():
    out = []
    for title, links in FOOTER_LINKS.items():
        items = "".join('<li><a href="%s">%s</a></li>' % (h, t) for t, h in links)
        out.append('<div class="hbx-footer__col"><h4>%s</h4><ul>%s</ul></div>' % (title, items))
    return "".join(out)


FOOTER = """<footer id="pix-page-footer" class="hbx-footer">
<div class="hbx-container">
<div class="hbx-footer__grid">
<div class="hbx-footer__brand">
<img src="{img}hbxsolar-whitelogo-png.jpg" width="500" height="316" alt="HBX Solar" loading="lazy" decoding="async">
<p>HBX Solar is a technology-driven solar energy company delivering professionally engineered solar solutions for residential, commercial and industrial applications across India.</p>
<div class="hbx-social">
<a href="https://www.facebook.com/profile.php?id=61594111736429" target="_blank" rel="noopener" aria-label="HBX Solar on Facebook">{fb}</a>
<a href="https://www.instagram.com/hbxsolar/" target="_blank" rel="noopener" aria-label="HBX Solar on Instagram">{ig}</a>
<a href="https://wa.me/918608692218" target="_blank" rel="noopener" aria-label="Chat with HBX Solar on WhatsApp">{wa}</a>
</div>
<span class="hbx-footer__tagline">Clean Energy. Brighter Tomorrow.</span>
</div>
{cols}
<div class="hbx-footer__col hbx-footer__contact">
<h4>Contact</h4>
<p><a href="tel:+918608692218">+91 86086 92218</a><br>
<a href="mailto:contact@hbxsolar.in">contact@hbxsolar.in</a><br>
<a href="/">www.hbxsolar.in</a></p>
</div>
</div>
<div class="hbx-footer__legal">
<nav aria-label="Legal">
<a href="/privacy-policy/">Privacy Policy</a>
<a href="/terms-and-conditions/">Terms &amp; Conditions</a>
<a href="/cookie-policy/">Cookie Policy</a>
</nav>
<span>&copy; <span class="hbx-year">2025</span> HBX Solar. All rights reserved.</span>
</div>
</div>
</footer>""".format(
    img=IMG, fb=FB, ig=IG, wa=WA, cols=footer_cols())

YEAR_SCRIPT = ("<script>document.querySelectorAll('.hbx-year').forEach("
               "function(e){e.textContent=new Date().getFullYear();});</script>")


# ---------------------------------------------------------------------------
# Homepage sections
# ---------------------------------------------------------------------------
BRANDS = [
    ("solis-solar.jpg", "Solis"),
    ("sungrow-solar.png", "Sungrow"),
    ("deye-solar.webp", "Deye"),
    ("premier-energies-solar.webp", "Premier Energies"),
    ("avaada-solar.webp", "Avaada"),
    ("tata-solarroof.webp", "Tata Solar"),
    ("adani-solar.webp", "Adani Solar"),
    ("warree-solar.jpeg", "Waaree"),
    ("polycab-solar.jpeg", "Polycab"),
    ("vikarm-solar.jpeg", "Vikram Solar"),
    ("utl-solar.webp", "UTL Solar"),
]

SOLUTIONS = [
    ("Residential Solar", "Professionally engineered rooftop solar solutions for modern homes.", "1.jpg"),
    ("Commercial Solar", "Energy solutions designed around business electricity requirements.", "2.jpg"),
    ("Industrial Solar", "Scalable solar systems for industrial operations and manufacturing.", "solar-panal-1.jpg"),
    ("Hybrid Solar & Energy Storage", "Solar combined with grid connectivity and battery backup.", "off-grid.jpeg"),
    ("Off-Grid Solar", "Independent solar energy solutions for reliable standalone power.", "7.jpg"),
    ("Solar for Atta Chakki", "Specialised solar energy solutions for flour mill operating loads.", "6.jpg"),
]

DIFF = [
    ("Professional Engineering", "Every solar solution is designed around site conditions, energy requirements and long-term performance.", "M12 3l7 4v5c0 4.4-3 8.4-7 9-4-.6-7-4.6-7-9V7z"),
    ("Premium Technology", "Carefully selected solar panels, inverters, batteries and electrical components.", "M4 7h16v10H4zM8 21h8M12 17v4"),
    ("Advanced Mounting Systems", "Professionally designed structures focused on strength, durability and installation quality.", "M4 4h16v6H4zM4 10l8 10 8-10"),
    ("Transparent Consultation", "Clear system recommendations, product choices and pricing.", "M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"),
    ("Installation Excellence", "Structured installation procedures with attention to workmanship and safety.", "M14 7l3 3-8 8H6v-3zM3 21h18"),
    ("Long-Term Customer Support", "Dedicated assistance throughout the customer journey and after installation.", "M12 2a10 10 0 1 0 0 20 10 10 0 0 0 0-20zM12 8v4l3 2"),
]

TECH = [
    ("High-Efficiency Solar Panels", "Tier-1 modules engineered for higher yield per square metre and stable long-term output.", "stock-photo-solar-cells-have-bee.jpg"),
    ("Intelligent Solar Inverters", "Smart inverters with monitoring for efficient conversion and system visibility.", "5.jpg"),
    ("Lithium Battery Energy Storage", "Safe, long-life lithium storage for backup and round-the-clock energy use.", "152488-xlpmzfrlql-1608903203.jpg"),
    ("Premium Mounting & Safety Systems", "Engineered mounting structures, protection devices and surge safeguards.", "imgi_209_ELEVATED-1-1024x850.jpeg"),
]

JOURNEY = [
    ("Free Consultation", "We understand your requirement and energy goals."),
    ("Professional Site Survey", "On-site assessment of roof, load and orientation."),
    ("Customised System Engineering", "System sized to your consumption and site."),
    ("Product Selection & Proposal", "Transparent component choices and pricing."),
    ("Professional Installation", "Structured, safety-first installation by trained teams."),
    ("Testing & Commissioning", "Full testing before the system is handed over."),
    ("After-Sales Support", "Ongoing service and performance assistance."),
]

PORTFOLIO = [
    ("Residential", "Rooftop Solar System", "On-grid rooftop installation", "solar-service-630-x-395-px.jpg"),
    ("Commercial", "Commercial Solar Plant", "Business-scale solar system", "Untitled-design-3.jpg"),
    ("Industrial", "Industrial Solar Array", "High-capacity engineering build", "solar-panal-1.jpg"),
]

def solutions_html():
    out = []
    for title, desc, img in SOLUTIONS:
        out.append(
            '<a class="hbx-sol" href="/services/">'
            '<img src="%s%s" alt="%s" loading="lazy" decoding="async">'
            '<div class="hbx-sol__body"><h3>%s</h3><p>%s</p>'
            '<span class="hbx-sol__link">Explore solution %s</span></div></a>'
            % (IMG, img, title, title, desc, ARROW))
    return "".join(out)


def diff_html():
    out = []
    for title, desc, path in DIFF:
        out.append('<div class="hbx-diff__card"><div class="hbx-diff__icon">%s</div>'
                   '<h3>%s</h3><p>%s</p></div>' % (_line(path), title, desc))
    return "".join(out)


def tech_html():
    out = []
    for title, desc, img in TECH:
        out.append('<article class="hbx-tech__card">'
                   '<div class="hbx-tech__media"><img src="%s%s" alt="%s" loading="lazy" decoding="async"></div>'
                   '<div class="hbx-tech__body"><h3>%s</h3><p>%s</p>'
                   '<a class="hbx-tech__link" href="/services/">Explore %s</a></div></article>'
                   % (IMG, img, title, title, desc, ARROW))
    return "".join(out)


def journey_html():
    out = []
    for i, (title, desc) in enumerate(JOURNEY, 1):
        out.append('<div class="hbx-step"><div class="hbx-step__dot">%02d</div>'
                   '<div><h4>%s</h4><p>%s</p></div></div>' % (i, title, desc))
    return "".join(out)


def portfolio_html():
    out = []
    for tag, title, meta, img in PORTFOLIO:
        out.append('<article class="hbx-proj"><div class="hbx-proj__media">'
                   '<img src="%s%s" alt="%s" loading="lazy" decoding="async"></div>'
                   '<div class="hbx-proj__body"><span class="hbx-proj__tag">%s</span>'
                   '<h3>%s</h3><div class="hbx-proj__meta"><span>Segment: %s</span>'
                   '<span>%s</span></div></div></article>'
                   % (IMG, img, title, tag, title, tag, meta))
    return "".join(out)


def brands_html():
    def item(f, alt):
        hidden = ' aria-hidden="true"' if alt == "" else ""
        return ('<figure class="hbx-brand-marquee__item"%s>'
                '<img src="%s%s" alt="%s" loading="lazy" decoding="async"></figure>'
                % (hidden, IMG, f, alt))
    first = "".join(item(f, a) for f, a in BRANDS)
    dup = "".join(item(f, "") for f, _ in BRANDS)
    return first + dup


OFFICES = [
    ("Tamil Nadu", "Chennai", "5/2, Lake View Street, Tharamani, Chennai, Tamil Nadu, India.",
     "5/2 Lake View Street Tharamani Chennai Tamil Nadu India"),
    ("Madhya Pradesh", "Bhopal", "A-5101, LIG A-5, Bhanpur Bridge, Ayodhya Bypass Road, Bhopal, Madhya Pradesh \u2013 462037, India.",
     "A-5101 LIG A-5 Bhanpur Bridge Ayodhya Bypass Road Bhopal Madhya Pradesh 462037 India"),
    ("Uttar Pradesh", "Azamgarh", "1012, Mau Road, Sidhari, Azamgarh, Uttar Pradesh \u2013 276001, India.",
     "1012 Mau Road Sidhari Azamgarh Uttar Pradesh 276001 India"),
]


def offices_html():
    from urllib.parse import quote_plus
    out = []
    for state, city, addr, q in OFFICES:
        maps = "https://www.google.com/maps/search/?api=1&query=" + quote_plus(q)
        out.append('<div class="hbx-office"><span class="hbx-office__state">%s</span>'
                   '<h3>%s</h3><address>%s</address>'
                   '<div class="hbx-office__links">'
                   '<a href="%s" target="_blank" rel="noopener">Get directions %s</a>'
                   '<a href="/contact/">Contact office</a></div></div>'
                   % (state, city, addr, maps, ARROW))
    return "".join(out)


FORM = """<form class="hbx-form-card" id="hbx-consult-form" novalidate>
<div class="hbx-form-grid">
<div class="hbx-field"><label for="hbx-type">Requirement</label>
<select id="hbx-type" name="type"><option>Residential</option><option>Commercial</option><option>Industrial</option></select></div>
<div class="hbx-field"><label for="hbx-bill">Monthly electricity bill (\u20b9)</label>
<input id="hbx-bill" name="bill" type="text" inputmode="numeric" placeholder="e.g. 3500"></div>
<div class="hbx-field"><label for="hbx-capacity">Required capacity (kWp)</label>
<input id="hbx-capacity" name="capacity" type="text" inputmode="decimal" placeholder="e.g. 5"></div>
<div class="hbx-field"><label for="hbx-battery">Battery backup</label>
<select id="hbx-battery" name="battery"><option>Not required</option><option>Required</option></select></div>
<div class="hbx-field"><label for="hbx-city">City</label>
<input id="hbx-city" name="city" type="text" placeholder="Your city"></div>
<div class="hbx-field"><label for="hbx-state">State</label>
<input id="hbx-state" name="state" type="text" placeholder="Your state"></div>
<div class="hbx-field hbx-field--full"><label for="hbx-name">Full name</label>
<input id="hbx-name" name="name" type="text" placeholder="Your name" required></div>
<div class="hbx-field hbx-field--full"><label for="hbx-phone">Phone</label>
<input id="hbx-phone" name="phone" type="tel" placeholder="Mobile number" required></div>
</div>
<div style="margin-top:1.35rem"><button class="hbx-btn hbx-btn--primary hbx-btn--lg hbx-btn--block" type="submit">Find the Right Solar Solution %s</button></div>
<p class="hbx-form-note">All figures are indicative estimates. The final system configuration and pricing are confirmed after a site survey.</p>
</form>""" % ARROW


HOME_BODY = """
<!-- ===================== HBX SOLAR V4.0 HOMEPAGE ===================== -->
<section class="hbx-hero4" id="hbx-home-hero" aria-label="HBX Solar \u2014 professional solar engineering">
<div class="hbx-hero4__bg" aria-hidden="true">
<img src="{img}hero%20section%20hbx%20solar.png" alt="" width="1020" height="408" fetchpriority="high" decoding="async">
</div>
<div class="hbx-hero4__scrim" aria-hidden="true"></div>
<div class="hbx-container hbx-hero4__inner">
<div class="hbx-hero4__copy">
<h1 class="hbx-hero4__title">Bharat Ki <span>#1</span><br>Home Solar Company</h1>
<p class="hbx-hero4__subhead">World-Class Technology. Professional Engineering.</p>
<p class="hbx-hero4__lead">Experience premium solar solutions engineered for superior performance, long-term savings and complete peace of mind.</p>
<ul class="hbx-hero4__benefits">
<li>{check}<span>Leading Global Solar Brands</span></li>
<li>{check}<span>Premium Engineering &amp; Installation</span></li>
<li>{check}<span>Government Subsidy Assistance</span></li>
<li>{check}<span>Dedicated After-Sales Support</span></li>
</ul>
<div class="hbx-hero4__actions">
<a class="hbx-btn hbx-btn--accent hbx-btn--lg" href="/contact/">Book FREE Site Survey</a>
<a class="hbx-btn hbx-btn--ghost hbx-btn--lg" href="/services/">Explore Solar Solutions</a>
</div>
</div>
<div class="hbx-hero4__visual" aria-hidden="true">
<picture>
<source media="(max-width: 640px)" srcset="{img}hbx-hero-mobile.jpg">
<source media="(max-width: 1279px)" srcset="{img}hbx-hero-tablet.jpg">
<img class="hbx-hero4__photo" src="{img}hbx-hero-tablet.jpg" alt="" width="1400" height="824" loading="lazy" decoding="async">
</picture>
</div>
</div>
</section>

<section class="hbx-truststrip" aria-label="Why choose HBX Solar">
<div class="hbx-container">
<ul class="hbx-truststrip__grid">
<li><span class="hbx-truststrip__ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="9" r="5"/><path d="M9 13.5 7 21l5-2.4L17 21l-2-7.5"/></svg></span><span>Premium Quality</span></li>
<li><span class="hbx-truststrip__ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.6 3.1 2.6 14.9 0 18M12 3c-2.6 3.1-2.6 14.9 0 18"/></svg></span><span>Global Technology</span></li>
<li><span class="hbx-truststrip__ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="3.2"/><path d="M12 2.6v3M12 18.4v3M2.6 12h3M18.4 12h3M5.1 5.1l2.1 2.1M16.8 16.8l2.1 2.1M18.9 5.1l-2.1 2.1M7.2 16.8l-2.1 2.1"/></svg></span><span>Professional Engineering</span></li>
<li><span class="hbx-truststrip__ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 13a8 8 0 0 1 16 0"/><rect x="2.5" y="13" width="4" height="6" rx="1.4"/><rect x="17.5" y="13" width="4" height="6" rx="1.4"/><path d="M20 19a4 4 0 0 1-4 4h-2"/></svg></span><span>Dedicated Service</span></li>
</ul>
</div>
</section>

<section class="hbx-section hbx-section--tight hbx-section--tint" id="technology-brands">
<div class="hbx-container">
<div class="hbx-section__head hbx-section__head--center">
<p class="hbx-eyebrow">Trusted Components</p>
<h2 class="hbx-h2">Powered by the World's Leading Solar Brands.</h2>
<p class="hbx-lead">World-class technology. Professional engineering.</p>
</div>
</div>
<div class="hbx-brand-marquee" role="region" aria-label="Powered by the world's leading solar brands">
<div class="hbx-brand-marquee__track">{brands}</div>
</div>
</section>

<section class="hbx-section hbx-section--deep" id="technology">
<div class="hbx-container">
<div class="hbx-product">
<div class="hbx-product__visual">
<img src="{img}HBX-titanium-mountX2.png" alt="HBX TitaniumMount X2 precision-engineered solar mounting structure" loading="lazy" decoding="async">
<span class="hbx-product__badge">HBX TitaniumMount\u2122 X2</span>
</div>
<div class="hbx-product__copy">
<p class="hbx-eyebrow">Flagship Mounting Platform</p>
<h2 class="hbx-h2">Precision Engineered. Built to Perform.</h2>
<p class="hbx-h3" style="color:var(--hbx-sky)">Next-Generation Solar Mounting Technology.</p>
<p class="hbx-lead">The HBX TitaniumMount\u2122 X2 is our flagship mounting structure, engineered for strength, installation precision and long-term durability.</p>
<ul class="hbx-specs">
<li>Poka-Yoke installation design</li>
<li>Tapered C-Channels</li>
<li>ZAM-coated steel</li>
<li>Specified coating thickness</li>
<li>Precision-engineered structural connections</li>
<li>Advanced anchoring &amp; sealing systems</li>
</ul>
<div style="margin-top:2rem"><a class="hbx-btn hbx-btn--accent hbx-btn--lg" href="#tech-categories">Discover TitaniumMount\u2122 Technology {arrow}</a></div>
</div>
</div>
</div>
</section>

<section class="hbx-section hbx-section--white" id="overview">
<div class="hbx-container">
<div class="hbx-section__head hbx-section__head--center">
<p class="hbx-eyebrow">Corporate Overview</p>
<h2 class="hbx-h2">Engineered for Performance. Built for the Future.</h2>
<p class="hbx-lead">HBX Solar delivers professionally engineered solar energy solutions for residential, commercial and industrial applications. We combine advanced solar technologies, premium components and dedicated service to deliver reliable, long-term energy performance.</p>
</div>
<div class="hbx-metrics">
<div class="hbx-metrics__cell"><div class="hbx-metrics__num">3</div><div class="hbx-metrics__label">Offices across India \u2014 UP \u00b7 MP \u00b7 TN</div></div>
<div class="hbx-metrics__cell"><div class="hbx-metrics__num">25 yr</div><div class="hbx-metrics__label">Solar module performance warranty</div></div>
<div class="hbx-metrics__cell"><div class="hbx-metrics__num">6</div><div class="hbx-metrics__label">Engineered solar solution categories</div></div>
<div class="hbx-metrics__cell"><div class="hbx-metrics__num">7</div><div class="hbx-metrics__label">Steps from survey to after-sales support</div></div>
</div>
</div>
</section>

<section class="hbx-section hbx-section--tint" id="solutions">
<div class="hbx-container">
<div class="hbx-section__head">
<p class="hbx-eyebrow">Solar Solutions</p>
<h2 class="hbx-h2">Intelligent Energy Solutions for Every Requirement.</h2>
<p class="hbx-lead">Professionally engineered systems, sized to your energy profile and site conditions.</p>
</div>
<div class="hbx-solutions">{solutions}</div>
</div>
</section>

<section class="hbx-section hbx-section--white" id="about">
<div class="hbx-container">
<div class="hbx-about">
<div class="hbx-about__media">
<img src="{img}imgi_209_ELEVATED-1.jpeg" alt="HBX Solar engineered solar installation" loading="lazy" decoding="async">
</div>
<div>
<p class="hbx-eyebrow">About HBX Solar</p>
<h2 class="hbx-h2">Engineering a Cleaner, Smarter and Brighter Energy Future.</h2>
<p class="hbx-lead">HBX Solar is a technology-driven solar energy company delivering professionally engineered solar solutions for residential, commercial and industrial applications.</p>
<p>With offices in Uttar Pradesh, Madhya Pradesh and Tamil Nadu, we are committed to making clean energy more reliable, efficient and accessible.</p>
<p>We combine leading solar technologies, premium-quality components, advanced system design and professional installation to deliver sustainable energy solutions engineered for long-term performance.</p>
<div class="hbx-statement">We don't just install solar. We engineer energy solutions.</div>
</div>
</div>
</div>
</section>

<section class="hbx-section hbx-section--tint" id="difference">
<div class="hbx-container">
<div class="hbx-section__head hbx-section__head--center">
<p class="hbx-eyebrow">Why HBX Solar</p>
<h2 class="hbx-h2">The HBX Solar Difference.</h2>
<p class="hbx-lead">Six commitments that define how we design, build and support every solar system.</p>
</div>
<div class="hbx-diff">{diff}</div>
</div>
</section>

<section class="hbx-section hbx-section--white" id="tech-categories">
<div class="hbx-container">
<div class="hbx-section__head hbx-section__head--center">
<p class="hbx-eyebrow">Product Technology</p>
<h2 class="hbx-h2">Advanced Technology. Smarter Energy.</h2>
<p class="hbx-lead">Premium components selected for efficiency, safety and long-term reliability.</p>
</div>
<div class="hbx-tech">{tech}</div>
</div>
</section>

<section class="hbx-section hbx-section--tint" id="journey">
<div class="hbx-container">
<div class="hbx-section__head hbx-section__head--center">
<p class="hbx-eyebrow">Our Process</p>
<h2 class="hbx-h2">Your Journey to Smarter Energy.</h2>
<p class="hbx-lead">A structured, transparent process from first consultation to long-term support.</p>
</div>
<div class="hbx-journey">{journey}</div>
</div>
</section>

<section class="hbx-section hbx-section--deep" id="consultation">
<div class="hbx-container">
<div class="hbx-consult">
<div class="hbx-consult__copy">
<p class="hbx-eyebrow">Free Consultation</p>
<h2 class="hbx-h2">Find the Right Solar Solution.</h2>
<p class="hbx-lead">Share a few details and our engineering team will size the right system for your requirement.</p>
<ul class="hbx-consult__list">
<li>{check}<span>On-grid, hybrid and off-grid system guidance</span></li>
<li>{check}<span>Solar capacity (kWp), inverter and battery sizing</span></li>
<li>{check}<span>Indicative generation, savings and subsidy eligibility</span></li>
<li>{check}<span>Transparent, estimate-based proposals \u2014 never internal costs</span></li>
</ul>
</div>
{form}
</div>
</div>
</section>

<section class="hbx-section hbx-section--white" id="projects">
<div class="hbx-container">
<div class="hbx-section__head hbx-section__head--center">
<p class="hbx-eyebrow">Project Portfolio</p>
<h2 class="hbx-h2">Engineering Excellence in Action.</h2>
<p class="hbx-lead">Representative installations across residential, commercial and industrial segments. Detailed project information is shared on request.</p>
</div>
<div class="hbx-portfolio">{portfolio}</div>
</div>
</section>

<section class="hbx-section hbx-section--deep" id="offices">
<div class="hbx-container">
<div class="hbx-section__head hbx-section__head--center">
<p class="hbx-eyebrow">Corporate Presence</p>
<h2 class="hbx-h2">A Growing Presence Across India.</h2>
<p class="hbx-lead">Offices in Uttar Pradesh, Madhya Pradesh and Tamil Nadu, serving customers nationwide.</p>
</div>
<div class="hbx-offices">{offices}</div>
</div>
</section>

<script>
(function () {{
  /* Consultation form \u2192 WhatsApp handoff (no backend required). */
  var form = document.getElementById('hbx-consult-form');
  if (form) {{
    form.addEventListener('submit', function (ev) {{
      ev.preventDefault();
      var v = function (id) {{ var el = document.getElementById(id); return el ? (el.value || '').trim() : ''; }};
      var name = v('hbx-name'), phone = v('hbx-phone');
      if (!name || !phone) {{ alert('Please enter your name and mobile number.'); return; }}
      var msg = 'HBX Solar enquiry\\n' +
        'Name: ' + name + '\\nPhone: ' + phone +
        '\\nRequirement: ' + v('hbx-type') +
        '\\nMonthly bill: ' + (v('hbx-bill') || '-') +
        '\\nCapacity (kWp): ' + (v('hbx-capacity') || '-') +
        '\\nBattery backup: ' + v('hbx-battery') +
        '\\nCity: ' + (v('hbx-city') || '-') + '\\nState: ' + (v('hbx-state') || '-');
      window.open('https://wa.me/918608692218?text=' + encodeURIComponent(msg), '_blank', 'noopener');
    }});
  }}
}})();
</script>
<!-- =================== /HBX SOLAR V4.0 HOMEPAGE =================== -->
""".format(
    img=IMG, brands=brands_html(), solutions=solutions_html(), diff=diff_html(),
    tech=tech_html(), journey=journey_html(), form=FORM, check=CHECK,
    arrow=ARROW, portfolio=portfolio_html(), offices=offices_html())

WHATSAPP = ('<a class="hbx-wa" href="https://wa.me/918608692218" target="_blank" rel="noopener" '
            'aria-label="Chat with HBX Solar on WhatsApp"><svg width="22" height="22" viewBox="0 0 24 24" '
            'fill="currentColor" aria-hidden="true"><path d="M12.04 2C6.7 2 2.34 6.36 2.34 11.7c0 1.9.53 3.68 '
            '1.45 5.2L2 22l5.25-1.75a9.66 9.66 0 0 0 4.79 1.25c5.35 0 9.71-4.36 9.71-9.7 0-2.59-1.01-5.03-2.84-6.86A9.6 '
            '9.6 0 0 0 12.04 2Z"/></svg><span>Chat on WhatsApp</span></a>')

# ---------------------------------------------------------------------------
# Apply
# ---------------------------------------------------------------------------
FOOTER_RE = re.compile(
    r'<footer id="pix-page-footer".*?</footer>(?:\s*</footer>)?'
    r'(?:\s*<script[^>]*>document\.querySelectorAll\([^)]*hbx-year[^)]*\)[^<]*</script>)?',
    re.S)
VER_RE = re.compile(r'hbx-theme\.css\?v=[^"\'&]*')
WP_RE = re.compile(r'(<div data-elementor-type="wp-page"[^>]*>).*?(?=<footer id="pix-page-footer")', re.S)


def replace_wp_body(html, new_body):
    """Replace the wp-page wrapper's inner content with new_body.

    The wrapper div is kept open and explicitly closed just before the shared
    footer, so the div tree stays balanced. Idempotent.
    """
    if '<div data-elementor-type="wp-page"' not in html:
        return html, 0
    html, n = WP_RE.subn(lambda m: m.group(1) + new_body + "</div>", html, count=1)
    return html, n


targets = sorted(set(glob.glob(os.path.join(ROOT, "**", "*.htm*"), recursive=True)))
targets = [t for t in targets if "node_modules" not in t]

report = []
for path in targets:
    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        html = f.read()
    original = html
    notes = []
    rel = os.path.relpath(path, ROOT).replace("\\", "/")
    is_home = rel in ("index.html", "index.htm", "index-1.htm")

    # Homepage body rebuild
    if is_home and '<div data-elementor-type="wp-page"' in html:
        html, n = replace_wp_body(html, HOME_BODY)
        if n:
            notes.append("body")

    # Shared corporate footer (legacy Elementor footer, or already migrated)
    if FOOTER_RE.search(html):
        html, n = FOOTER_RE.subn(lambda m: FOOTER + "\n" + YEAR_SCRIPT, html, count=1)
        if n:
            notes.append("footer")

    # Floating WhatsApp button on the homepage if missing
    if is_home and 'class="hbx-wa"' not in html:
        anchor = '<script src="wp-content/hbx-responsive.js'
        if anchor in html:
            html = html.replace(anchor, WHATSAPP + "\n" + anchor, 1)
            notes.append("whatsapp")

    # Cache-bust the central theme file everywhere
    html, n = VER_RE.subn('hbx-theme.css?v=' + THEME_VER, html)
    if n:
        notes.append("theme-css")

    if html != original:
        with open(path, "w", encoding="utf-8") as f:
            f.write(html)
        report.append((rel, notes))

print("Updated %d files:" % len(report))
for p, notes in report:
    print("  -", p, "[" + ", ".join(notes) + "]")
