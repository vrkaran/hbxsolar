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
THEME_VER = "20261228v32"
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
        ("Residential Solar", "/services/#residential-solar"),
        ("Commercial Solar", "/services/#commercial-solar"),
        ("Industrial Solar", "/services/#industrial-solar"),
        ("On-Grid Solar", "/services/#on-grid-solar"),
        ("Hybrid Solar", "/services/#hybrid-solar"),
        ("Off-Grid Solar", "/services/#off-grid-solar"),
        ("Solar for Atta Chakki", "/services/#atta-chakki-solar"),
        ("Battery Energy Storage", "/services/#battery-energy-storage"),
    ],
    "Technology": [
        ("HBX TitaniumMount\u2122 X2", "/services/#titaniummount-x2"),
        ("HBX Aegis 360\u2122", "/services/#aegis-360"),
        ("HBX FutureScale", "/services/#futurescale"),
        ("Cleaning & Maintenance", "/services/#maintenance"),
    ],
    "Company": [
        ("Home", "/"),
        ("Plant Calculator", "/plant-calculator/"),
        ("Customer Support", "/support/"),
        ("Careers", "/join-hbx-solar/"),
        ("Get Free Consultation", "/contact/"),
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
<img src="{img}hbxsolar-whitelogo-png.png" width="500" height="316" alt="HBX Solar" loading="lazy" decoding="async">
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
<p><a href="tel:+918608692978">+91 86086 92978</a><br>
<a href="tel:+918608692218">+91 86086 92218</a><br>
<a href="mailto:contact@hbxsolar.in">contact@hbxsolar.in</a></p>
</div>
</div>
<div class="hbx-footer__legal">
<nav aria-label="Legal">
<a href="/privacy-policy/">Privacy Policy</a>
<a href="/terms-and-conditions/">Terms &amp; Conditions</a>
<a href="/cookie-policy/">Cookie Policy</a>
</nav>
<span>&copy; <span class="hbx-year">2025</span> HBX Private Limited. All rights reserved.</span>
</div>
</div>
</footer>""".format(
    img=IMG, fb=FB, ig=IG, wa=WA, cols=footer_cols())

YEAR_SCRIPT = ("<script>document.querySelectorAll('.hbx-year').forEach("
               "function(e){e.textContent=new Date().getFullYear();});</script>")


# ---------------------------------------------------------------------------
# Header / navigation (single source of truth for every page)
# ---------------------------------------------------------------------------
MEGA_ARROW = ('<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
              'stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
              '<path d="M4 12h10M10 6l6 6-6 6"/></svg>')

CHEV = ('<svg class="hbx-chev" width="13" height="13" viewBox="0 0 16 16" fill="none" stroke="currentColor" '
        'stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
        '<path d="M4 6l4 4 4-4"/></svg>')

MEGA_SEGMENT = [
    ("/services/#residential-solar", "Residential Solar", "Rooftop systems engineered for modern homes"),
    ("/services/#commercial-solar", "Commercial Solar", "Scalable solar systems for business electricity requirements"),
    ("/services/#industrial-solar", "Industrial Solar", "High-capacity systems for manufacturing and industrial operations"),
]
MEGA_SYSTEM = [
    ("/services/#on-grid-solar", "On-Grid Solar", "Grid-connected systems designed for electricity savings"),
    ("/services/#hybrid-solar", "Hybrid Solar", "Solar power with battery backup and grid connectivity"),
    ("/services/#off-grid-solar", "Off-Grid Solar", "Independent solar systems for reliable standalone power"),
    ("/services/#atta-chakki-solar", "Solar for Atta Chakki", "Purpose-built solar systems for flour mill operations"),
    ("/services/#battery-energy-storage", "Battery Energy Storage", "Lithium energy storage for backup and energy independence"),
]


def _mega_item(href, title, desc):
    return ('<a href="%s">%s<span>%s<small>%s</small></span></a>'
            % (href, MEGA_ARROW, title, desc))


HEADER = ("""<header class="hbx-header" aria-label="Site header">
<link rel="stylesheet" href="/wp-content/hbx-header.css?v=20261228v8">
<div class="hbx-header__inner">
<a class="hbx-header__brand" href="/" aria-label="HBX Solar home"><img src="/wp-content/uploads/2026/01/hbxsolar-navyblue-silver-logo-png.png?v=20261227img" width="128" height="64" alt="HBX Solar" fetchpriority="high"></a>
<button class="hbx-header__toggle" type="button" aria-label="Open navigation" aria-expanded="false" aria-controls="hbx-header-menu"><span></span><span></span></button>
<nav class="hbx-header__nav" id="hbx-header-menu" aria-label="Main navigation">
<ul class="hbx-header__links">
<li><a href="/">Home</a></li>
<li class="hbx-has-mega"><a href="/services/">Solar Solutions __CHEV__</a>
<div class="hbx-mega" role="region" aria-label="Solar Solutions">
<div class="hbx-mega__grid">
<div class="hbx-mega__col"><h5>By Segment</h5>__SEGMENT__</div>
<div class="hbx-mega__col"><h5>By System</h5>__SYSTEM__</div>
</div>
</div>
</li>
<li><a class="hbx-nav-cta" href="/plant-calculator/">Plant Calculator</a></li>
<li><a href="/support/">Customer Support</a></li>
<li><a href="/join-hbx-solar/">Careers</a></li>
</ul>
<div class="hbx-header__cta">
<a class="hbx-header__call" href="/contact/">Get Free Consultation</a>
</div>
</nav>
</div>
<script src="/wp-content/hbx-header.js?v=20261228v8" defer></script>
</header>""").replace("__CHEV__", CHEV)\
    .replace("__SEGMENT__", "".join(_mega_item(*i) for i in MEGA_SEGMENT))\
    .replace("__SYSTEM__", "".join(_mega_item(*i) for i in MEGA_SYSTEM))


# ---------------------------------------------------------------------------
# Homepage sections
# ---------------------------------------------------------------------------
BRANDS = [
    ("solis-solar.jpg", "Solis"),
    ("sungrow-solar.png", "Sungrow"),
    ("deye-solar.webp", "Deye"),
    ("premier-energies-solar.webp", "Premier Energies"),
    ("avaada-solar.jpg", "Avaada"),
    ("tata-solarroof.webp", "Tata Solar"),
    ("adani-solar.webp", "Adani Solar"),
    ("warree-solar.jpeg", "Waaree"),
    ("polycab-solar.jpeg", "Polycab"),
    ("vikarm-solar.jpeg", "Vikram Solar"),
    ("utl-solar.webp", "UTL Solar"),
]

SOLUTIONS = [
    ("Residential Solar", "Professionally engineered rooftop solar solutions for modern homes.", "Modern%20Indian%20Home%20with%20Silver%20Solar%20Canopy-2.webp"),
    ("Commercial Solar", "Energy solutions designed around business electricity requirements.", "Modern%20Indian%20Commercial%20Rooftop%20Solar-5.webp"),
    ("Industrial Solar", "Scalable solar systems for industrial operations and manufacturing.", "Industrial%20solar%20campus%20in%20India-6.webp"),
    ("Hybrid Solar & Energy Storage", "Solar combined with grid connectivity and battery backup.", "Hybrid%20solar%20system%20on%20an%20Indian%20terrace-1.webp"),
    ("Off-Grid Solar", "Independent solar energy solutions for reliable standalone power.", "Remote%20Indian%20Home%20Powered%20by%20Solar-4.webp"),
    ("Solar for Atta Chakki", "Specialised solar energy solutions for flour mill operating loads.", "Solar-Powered%20Indian%20Flour%20Mill-3.webp"),
]

DIFF = [
    ("Professional Engineering", "Every solar solution is designed around site conditions, energy requirements and long-term performance.", "M12 3l7 4v5c0 4.4-3 8.4-7 9-4-.6-7-4.6-7-9V7z"),
    ("Premium Technology", "Carefully selected solar panels, inverters, batteries and electrical components.", "M4 7h16v10H4zM8 21h8M12 17v4"),
    ("Advanced Mounting Systems", "Professionally designed structures focused on strength, durability and installation quality.", "M4 4h16v6H4zM4 10l8 10 8-10"),
    ("Transparent Consultation", "Clear system recommendations, product choices and pricing.", "M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"),
    ("Installation Excellence", "Structured installation procedures with attention to workmanship and safety.", "M14 7l3 3-8 8H6v-3zM3 21h18"),
    ("Long-Term Customer Support", "Dedicated assistance throughout the customer journey and after installation.", "M12 2a10 10 0 1 0 0 20 10 10 0 0 0 0-20zM12 8v4l3 2"),
]

DIFF_IMG = [
    "Engineers%20Planning%20a%20Solar%20Canopy%20Design-5.webp",
    "Premium%20Solar%20Power%20Equipment-1.webp",
    "Precision%20Solar%20Canopy%20Mounting%20System-3.webp",
    "Solar%20proposal%20consultation%20in%20a%20sunlit%20home-4.webp",
    "Precision%20Rooftop%20Solar%20Installation-6.webp",
    "Solar%20Customer%20Support%20in%20Action-2.webp",
]

# Solar Solutions page \u2014 eight solution cards (By Segment + By System)
SOLUTIONS8 = [
    ("Residential Solar", "Rooftop systems engineered for modern homes", "Modern%20Indian%20Home%20with%20Silver%20Solar%20Canopy-2.webp", "residential-solar"),
    ("Commercial Solar", "Scalable solar systems for business electricity requirements", "Modern%20Indian%20Commercial%20Rooftop%20Solar-5.webp", "commercial-solar"),
    ("Industrial Solar", "High-capacity systems for manufacturing and industrial operations", "Industrial%20solar%20campus%20in%20India-6.webp", "industrial-solar"),
    ("On-Grid Solar", "Grid-connected systems designed for electricity savings", "On-grid%20rooftop%20solar,%20built%20for%20savings.webp", "on-grid-solar"),
    ("Hybrid Solar", "Solar power with battery backup and grid connectivity", "Hybrid%20solar%20system%20on%20an%20Indian%20terrace-1.webp", "hybrid-solar"),
    ("Off-Grid Solar", "Independent solar systems for reliable standalone power", "Remote%20Indian%20Home%20Powered%20by%20Solar-4.webp", "off-grid-solar"),
    ("Solar for Atta Chakki", "Purpose-built solar systems for flour mill operations", "Solar-Powered%20Indian%20Flour%20Mill-3.webp", "atta-chakki-solar"),
    ("Battery Energy Storage", "Lithium energy storage for backup and energy independence", "Premium%20Solar%20Power%20Equipment-1.webp", "battery-energy-storage"),
]

# HBX Solar Engineering Platform (Solar Solutions page)
ENG_ITEMS = [
    ("HBX TitaniumMount\u2122 X2", "Precision-engineered solar mounting architecture designed for strength, durability, clean installation and long-term rooftop performance.", "HBX-titanium-mountX2.webp", "Explore TitaniumMount\u2122 X2", "titaniummount-x2"),
    ("HBX Aegis 360\u2122", "A complete solar safety and protection system covering electrical protection, grounding, surge safeguards, cable management and installation safety.", "Premium%20Solar%20Power%20Equipment-1.webp", "Explore Aegis 360\u2122", "aegis-360"),
    ("HBX FutureScale", "A planned solar upgradation framework that helps customers prepare their system for future capacity expansion, higher energy demand and battery integration.", "Precision%20Solar%20Canopy%20Mounting%20System-3.webp", "Plan Future Expansion", "futurescale"),
]

# Cleaning & Maintenance checklist
MAINT_ITEMS = [
    "Solar panel cleaning",
    "Mounting structure inspection",
    "Cable and connector inspection",
    "Inverter health check",
    "Battery system inspection",
    "Generation performance review",
    "Preventive maintenance plans",
    "Post-installation service support",
]

INSTALL_FEATURES = [
    ("Solar PV Installation", "Professionally engineered solar photovoltaic systems for every roof type.", "M4 20V4m0 16h17M8 20l3-8 3 5 2-3 3 6M7 9l4-2 4 3 3-4"),
    ("Rooftop System Design", "Systems sized precisely to your roof, consumption and budget.", "M3 11l9-7 9 7M5 10v10h14V10M9 20v-6h6v6"),
    ("Energy Consulting", "Honest guidance on capacity, subsidy eligibility and real savings.", "M9 18h6M10 22h4M12 2a7 7 0 0 0-4 12.7V17h8v-2.3A7 7 0 0 0 12 2z"),
    ("Monitoring Services", "Performance monitoring and preventive maintenance support.", "M3 12h4l3 8 4-16 3 8h4"),
    ("Commercial Energy Projects", "Scalable solar systems for businesses, shops and factories.", "M3 21h18M5 21V7l7-4 7 4v14M9 21v-5h6v5M9 11h.01M15 11h.01"),
    ("Subsidy Assistance", "End-to-end help with documentation and subsidy processing.", "M12 2v20M17 5H9.5a3.5 3.5 0 0 0 0 7h5a3.5 3.5 0 0 1 0 7H6"),
]

INSTALL_STATS = [
    ("98%", "Customer Satisfaction \u2014 our clients recommend us to family and friends"),
    ("120+", "Total Installations \u2014 homes, shops and factories across Varanasi and Uttar Pradesh"),
    ("5+", "Years of Combined Expertise \u2014 our team has solved every challenge"),
    ("100+", "Kilowatts of Clean Power \u2014 generated and counting every single day"),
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


def solutions_page_html():
    """Eight solution cards for the dedicated Solar Solutions page."""
    out = []
    for title, desc, img, slug in SOLUTIONS8:
        out.append(
            '<div class="hbx-sol" id="%s">'
            '<img src="%s%s" alt="%s" loading="lazy" decoding="async">'
            '<div class="hbx-sol__body"><h3>%s</h3><p>%s</p>'
            '<div class="hbx-sol__links">'
            '<a class="hbx-sol__link" href="/contact/">Explore Solution %s</a>'
            '<a class="hbx-sol__link hbx-sol__link--alt" href="/plant-calculator/">Calculate %s</a>'
            '</div></div></div>'
            % (slug, IMG, img, title, title, desc, ARROW, ARROW))
    return "".join(out)


def eng_cards():
    """HBX Solar Engineering Platform cards (TitaniumMount / Aegis / FutureScale)."""
    out = []
    for title, desc, img, cta, slug in ENG_ITEMS:
        out.append(
            '<article class="hbx-eng__card" id="%s">'
            '<div class="hbx-eng__media"><img src="%s%s" alt="%s" loading="lazy" decoding="async"></div>'
            '<div class="hbx-eng__body"><h3>%s</h3><p>%s</p>'
            '<a class="hbx-eng__link" href="/contact/">%s %s</a></div></article>'
            % (slug, IMG, img, title, title, desc, cta, ARROW))
    return "".join(out)


def maint_html():
    """Cleaning & Maintenance checklist with check icons."""
    return "".join('<li>%s<span>%s</span></li>' % (CHECK, t) for t in MAINT_ITEMS)


def diff_html():
    out = []
    for title, desc, path in DIFF:
        out.append('<div class="hbx-diff__card"><div class="hbx-diff__icon">%s</div>'
                   '<h3>%s</h3><p>%s</p></div>' % (_line(path), title, desc))
    return "".join(out)


def home_diff_html():
    """Homepage-only variant: replace the icon with a lead photo per card."""
    out = []
    for (title, desc, _), img in zip(DIFF, DIFF_IMG):
        out.append(
            '<div class="hbx-diff__card">'
            '<img class="hbx-diff__img" src="%s%s" alt="%s" loading="lazy" decoding="async">'
            '<h3>%s</h3><p>%s</p></div>' % (IMG, img, title, title, desc))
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


# ---------------------------------------------------------------------------
# Shared sections reused by the home page and the inner pages
# ---------------------------------------------------------------------------
TRUSTSTRIP = """<section class="hbx-truststrip" aria-label="Why choose HBX Solar">
<div class="hbx-container">
<ul class="hbx-truststrip__grid">
<li><span class="hbx-truststrip__ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="9" r="5"/><path d="M9 13.5 7 21l5-2.4L17 21l-2-7.5"/></svg></span><span>Premium Quality</span></li>
<li><span class="hbx-truststrip__ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.6 3.1 2.6 14.9 0 18M12 3c-2.6 3.1-2.6 14.9 0 18"/></svg></span><span>Global Technology</span></li>
<li><span class="hbx-truststrip__ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="3.2"/><path d="M12 2.6v3M12 18.4v3M2.6 12h3M18.4 12h3M5.1 5.1l2.1 2.1M16.8 16.8l2.1 2.1M18.9 5.1l-2.1 2.1M7.2 16.8l-2.1 2.1"/></svg></span><span>Professional Engineering</span></li>
<li><span class="hbx-truststrip__ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 13a8 8 0 0 1 16 0"/><rect x="2.5" y="13" width="4" height="6" rx="1.4"/><rect x="17.5" y="13" width="4" height="6" rx="1.4"/><path d="M20 19a4 4 0 0 1-4 4h-2"/></svg></span><span>Dedicated Service</span></li>
</ul>
</div>
</section>"""

CONSULT_SECTION = """<section class="hbx-section hbx-section--deep" id="consultation">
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
</section>""".format(check=CHECK, form=FORM)

OFFICES_SECTION = """<section class="hbx-section hbx-section--deep" id="offices">
<div class="hbx-container">
<div class="hbx-section__head hbx-section__head--center">
<p class="hbx-eyebrow">Corporate Presence</p>
<h2 class="hbx-h2">A Growing Presence Across India.</h2>
<p class="hbx-lead">25+ offices across India, serving customers nationwide \u2014 with regional hubs in Uttar Pradesh, Madhya Pradesh and Tamil Nadu.</p>
</div>
<div class="hbx-offices">{offices}</div>
</div>
</section>""".format(offices=offices_html())


def diff_cards(items):
    return "".join(
        '<div class="hbx-diff__card"><div class="hbx-diff__icon">%s</div>'
        '<h3>%s</h3><p>%s</p></div>' % (_line(p), t, d) for t, d, p in items)


def journey_steps(items):
    return "".join(
        '<div class="hbx-step"><div class="hbx-step__dot">%02d</div>'
        '<div><h4>%s</h4><p>%s</p></div></div>' % (i, t, d)
        for i, (t, d) in enumerate(items, 1))


# ---------------------------------------------------------------------------
# Careers-specific content
# ---------------------------------------------------------------------------
CAREERS_WHY = [
    ("Professional Training", "Build practical solar and sales knowledge with structured onboarding.", "M12 3 2 8l10 5 10-5-10-5zM6 10.5V15c0 1.5 2.7 3 6 3s6-1.5 6-3v-4.5"),
    ("Work From Home", "Develop your career from your own location with flexible working.", "M3 10 12 3l9 7M5 9v12h14V9M10 21v-6h4v6"),
    ("Performance-Based Earnings", "Verified results unlock additional monthly bonuses and rewards.", "M4 20V4m0 16h17M7 15l5-5 4 2 5-7m-5 0h5v5"),
    ("Sales & Business Development", "Build real customer relationships and professional sales skills.", "M16 21v-3a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v3M9 10a4 4 0 1 0 0-8 4 4 0 0 0 0 8"),
    ("Recognition & Rewards", "Eligible milestones earn achievement rewards and recognition.", "M12 3l2.6 5.6 6 .8-4.4 4.2 1.1 6-5.3-2.9L6.7 19.6l1.1-6L3.4 9.4l6-.8z"),
    ("Career Growth", "Progress toward greater responsibility and leadership over time.", "M5 10h14l3 10H2l3-10Zm3 0-1 10m9-10 1 10M4 15h16"),
]

CAREERS_JOURNEY = [
    ("Apply", "Submit your application online."),
    ("Learn", "Complete the structured 30-day training program."),
    ("Start Selling", "Use HBX Solar's training, tools and sales resources."),
    ("Build Customers", "Generate and manage genuine new customer opportunities."),
    ("Grow Your Earnings", "Performance determines additional earning opportunities."),
    ("Grow Your Career", "Consistent performance can lead to greater responsibility."),
]

CAREERS_TRAINING = [
    ("Solar Fundamentals", "Understand solar systems, products and basic system requirements.", "M12 8a4 4 0 1 0 0 8 4 4 0 0 0 0-8zM12 3v2M12 19v2M3 12h2M19 12h2M5.6 5.6 7 7M17 17l1.4 1.4M18.4 5.6 17 7M7 17l-1.4 1.4"),
    ("Customer Handling", "Understand customer requirements and communicate professionally.", "M16 21v-3a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v3M9 10a4 4 0 1 0 0-8 4 4 0 0 0 0 8"),
    ("Sales Skills", "Develop calling, presentation, objection-handling and closing skills.", "M6 2h12v20H6V2Zm4 17h4"),
    ("HBX Solar Process", "Lead management, follow-ups, quotations, CRM and reporting.", "M3 7h18v14H3V7Zm5 0V3h8v4M3 12h18M10 12v3h4v-3"),
]

# ---------------------------------------------------------------------------
# Inner page bodies (About / Customer Support / Careers)
# ---------------------------------------------------------------------------
ABOUT_BODY = ("""
<!-- ===================== HBX SOLAR \u2014 ABOUT PAGE ===================== -->
<section class="hbx-pagehero" aria-label="About HBX Solar">
<div class="hbx-container hbx-pagehero__inner">
<div>
<p class="hbx-eyebrow">About HBX Solar</p>
<h1 class="hbx-pagehero__title">Engineering a Cleaner, Smarter and Brighter Energy Future.</h1>
<p class="hbx-pagehero__lead">HBX Solar is a technology-driven solar energy company delivering professionally engineered solar solutions for residential, commercial and industrial applications across India.</p>
<div class="hbx-pagehero__actions">
<a class="hbx-btn hbx-btn--accent hbx-btn--lg" href="/contact/">Book FREE Consultation</a>
<a class="hbx-btn hbx-btn--ghost hbx-btn--lg" href="/services/">Explore Solar Solutions</a>
</div>
</div>
<div class="hbx-pagehero__media">
<img src="{img}imgi_209_ELEVATED-1.jpeg" alt="HBX Solar professionally engineered solar installation" width="1024" height="683" loading="eager" decoding="async">
</div>
</div>
</section>
""" + TRUSTSTRIP + """
<section class="hbx-section hbx-section--white" id="who-we-are">
<div class="hbx-container">
<div class="hbx-about">
<div class="hbx-about__media">
<img src="{img}imgi_209_ELEVATED-1.jpeg" alt="HBX Solar installation engineering" loading="lazy" decoding="async">
</div>
<div>
<p class="hbx-eyebrow">Who We Are</p>
<h2 class="hbx-h2">A Technology-Driven Solar Energy Company.</h2>
<p class="hbx-lead">With offices in Uttar Pradesh, Madhya Pradesh and Tamil Nadu, we are committed to making clean energy more reliable, efficient and accessible.</p>
<p>We combine leading solar technologies, premium-quality components, advanced system design and professional installation to deliver sustainable energy solutions engineered for long-term performance.</p>
<div class="hbx-statement">We don't just install solar. We engineer energy solutions.</div>
</div>
</div>
</div>
</section>

<section class="hbx-section hbx-section--tint" id="by-the-numbers">
<div class="hbx-container">
<div class="hbx-section__head hbx-section__head--center">
<p class="hbx-eyebrow">Vision in Numbers</p>
<h2 class="hbx-h2">Built on Substance. Measured in Results.</h2>
</div>
<div class="hbx-metrics">
<div class="hbx-metrics__cell"><div class="hbx-metrics__num">\u20b978,000</div><div class="hbx-metrics__label">Eligible residential solar subsidy</div></div>
<div class="hbx-metrics__cell"><div class="hbx-metrics__num">25 yr</div><div class="hbx-metrics__label">Solar panel performance warranty</div></div>
<div class="hbx-metrics__cell"><div class="hbx-metrics__num">90%</div><div class="hbx-metrics__label">Potential electricity bill savings</div></div>
<div class="hbx-metrics__cell"><div class="hbx-metrics__num">25+</div><div class="hbx-metrics__label">Pan-India Offices</div></div>
</div>
</div>
</section>
""" + OFFICES_SECTION + CONSULT_SECTION).format(img=IMG)

ENGINEERING_SECTION = ("""
<section class="hbx-section hbx-section--deep" id="engineering">
<div class="hbx-container">
<div class="hbx-section__head hbx-section__head--center">
<p class="hbx-eyebrow">HBX Solar Engineering Platform</p>
<h2 class="hbx-h2">Engineered to Perform. Built to Outlast.</h2>
<p class="hbx-lead">A complete engineering stack \u2014 mounting architecture, system protection and future-ready upgradation \u2014 built into every HBX Solar installation.</p>
</div>
<div class="hbx-eng">__ENG__</div>
</div>
</section>""").replace("__ENG__", eng_cards())

MAINTENANCE_SECTION = ("""
<section class="hbx-section hbx-section--white" id="maintenance">
<div class="hbx-container">
<div class="hbx-section__head hbx-section__head--center">
<p class="hbx-eyebrow">Service &amp; Care</p>
<h2 class="hbx-h2">HBX Solar Cleaning &amp; Maintenance.</h2>
<p class="hbx-lead">Protect your system\u2019s performance with professional solar cleaning, inspection and maintenance support.</p>
</div>
<div class="hbx-maint">
<div class="hbx-maint__media"><img src="__IMG__Precision%20Rooftop%20Solar%20Installation-6.webp" alt="HBX Solar cleaning and maintenance service" loading="lazy" decoding="async"></div>
<div>
<ul class="hbx-maint__list">__MAINT__</ul>
<div class="hbx-maint__cta">
<a class="hbx-btn hbx-btn--primary hbx-btn--lg" href="/contact/">Book Maintenance Service</a>
<a class="hbx-btn hbx-btn--ghost hbx-btn--lg" href="/support/">Contact Customer Support</a>
</div>
</div>
</div>
</div>
</section>""").replace("__IMG__", IMG).replace("__MAINT__", maint_html())

SERVICES_BODY = ("""
<!-- ===================== HBX SOLAR \u2014 SOLAR SOLUTIONS PAGE ===================== -->
<section class="hbx-pagehero" aria-label="HBX Solar solar solutions">
<div class="hbx-container hbx-pagehero__inner">
<div>
<p class="hbx-eyebrow">Solar Solutions</p>
<h1 class="hbx-pagehero__title">Intelligent Energy Solutions for Every Requirement.</h1>
<p class="hbx-pagehero__lead">Professionally engineered solar systems designed around your energy profile, site conditions and long-term performance goals.</p>
<div class="hbx-pagehero__actions">
<a class="hbx-btn hbx-btn--accent hbx-btn--lg" href="/contact/">Book FREE Site Survey</a>
<a class="hbx-btn hbx-btn--ghost hbx-btn--lg" href="/plant-calculator/">Calculate Your Plant</a>
</div>
</div>
<div class="hbx-pagehero__media">
<img src="__IMG__Modern%20villa%20solar%20canopy%20with%20engineer.webp" alt="HBX Solar professional engineering team inspecting a residential solar installation" width="630" height="395" loading="eager" decoding="async">
</div>
</div>
</section>

<section class="hbx-section hbx-section--white" id="solutions">
<div class="hbx-container">
<div class="hbx-section__head hbx-section__head--center">
<p class="hbx-eyebrow">Our Solar Solutions</p>
<h2 class="hbx-h2">Built for Every Segment and System.</h2>
<p class="hbx-lead">Explore residential, commercial and industrial systems across on-grid, hybrid and off-grid configurations \u2014 each designed, installed and supported by HBX Solar.</p>
</div>
<div class="hbx-solutions">__SOLUTIONS__</div>
</div>
</section>
""" + ENGINEERING_SECTION + MAINTENANCE_SECTION + CONSULT_SECTION + OFFICES_SECTION)\
    .replace("__IMG__", IMG).replace("__SOLUTIONS__", solutions_page_html())

CONTACT_BODY = ("""
<!-- ===================== HBX SOLAR \u2014 CONTACT PAGE ===================== -->
<section class="hbx-pagehero" aria-label="Contact HBX Solar">
<div class="hbx-container hbx-pagehero__inner">
<div>
<p class="hbx-eyebrow">Contact HBX Solar</p>
<h1 class="hbx-pagehero__title">Let\u2019s Engineer Your Solar Solution.</h1>
<p class="hbx-pagehero__lead">Have questions about solar energy or planning to install solar panels for your home or business? Get in touch with HBX Solar for expert guidance, honest advice and a free solar consultation.</p>
<div class="hbx-pagehero__actions">
<a class="hbx-btn hbx-btn--accent hbx-btn--lg" href="#contact-form">Book FREE Solar Consultation</a>
<a class="hbx-btn hbx-btn--ghost hbx-btn--lg" href="tel:+918608692218">Call +91 86086 92218</a>
</div>
</div>
<div class="hbx-pagehero__media">
<img src="{img}solar-service-630-x-395-px.jpg" alt="HBX Solar consultation and site survey" width="630" height="395" loading="eager" decoding="async">
</div>
</div>
</section>
""" + TRUSTSTRIP + """
<section class="hbx-section hbx-section--white" id="contact-methods">
<div class="hbx-container">
<div class="hbx-section__head hbx-section__head--center">
<p class="hbx-eyebrow">Reach Us</p>
<h2 class="hbx-h2">Talk to the HBX Solar Team.</h2>
<p class="hbx-lead">Speak with our solar experts, visit a regional office or send us a message \u2014 we respond during working hours.</p>
</div>
<div class="hbx-diff">
<div class="hbx-diff__card"><div class="hbx-diff__icon"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 10c0 5-8 12-8 12s-8-7-8-12a8 8 0 0 1 16 0Z"/><circle cx="12" cy="10" r="3"/></svg></div><h3>Corporate Address</h3><p><strong>Chennai Office</strong><br>5/2, Lake View Street, Tharamani, Chennai, Tamil Nadu, India<br><br><strong>Bhopal Office</strong><br>A-5101, LIG A-5, Bhanpur Bridge, Ayodhya Bypass Road, Bhopal, Madhya Pradesh \u2013 462037<br><br><strong>Azamgarh Office</strong><br>1012, Mau Road, Sidhari, Azamgarh, Uttar Pradesh \u2013 276001</p></div>
<div class="hbx-diff__card"><div class="hbx-diff__icon"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3 19.5 19.5 0 0 1-6-6 19.8 19.8 0 0 1-3-8.6A2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.5c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.8 2.1Z"/></svg></div><h3>Phone</h3><p><a href="tel:+918608692978">+91 86086 92978</a><br><a href="tel:+918608692218">+91 86086 92218</a></p></div>
<div class="hbx-diff__card"><div class="hbx-diff__icon"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg></div><h3>Email</h3><p><a href="mailto:contact@hbxsolar.in">contact@hbxsolar.in</a></p></div>
</div>
</div>
</section>

<section class="hbx-section hbx-section--tint" id="contact-form">
<div class="hbx-container hbx-container--narrow">
<div class="hbx-section__head hbx-section__head--center">
<p class="hbx-eyebrow">Request a Callback</p>
<h2 class="hbx-h2">Let\u2019s Talk About Your Solar Needs.</h2>
<p class="hbx-lead">Fill in the details below and our solar expert will contact you shortly.</p>
</div>
{form}
</div>
</section>
""" + OFFICES_SECTION).format(img=IMG, form=FORM)

SOLAR_INSTALL_BODY = ("""
<!-- ===================== HBX SOLAR \u2014 SOLAR PANEL INSTALLATION (LANDING) ===================== -->
<section class="hbx-pagehero" aria-label="Solar panel installation by HBX Solar">
<div class="hbx-container hbx-pagehero__inner">
<div>
<p class="hbx-eyebrow">Solar Panel Installation</p>
<h1 class="hbx-pagehero__title">Solar Panel Installation in <span id="hbx-city-rotator" class="hbx-city-rotator" aria-live="polite">Varanasi</span></h1>
<p class="hbx-pagehero__lead">Tired of rising power bills? Switch to clean, affordable energy with HBX Solar. We design professional rooftop solar systems for homes, shops and industries \u2014 engineered to fit your roof, budget and energy needs.</p>
<div class="hbx-pagehero__actions">
<a class="hbx-btn hbx-btn--accent hbx-btn--lg" href="/contact/">Get a Free Solar Estimate</a>
<a class="hbx-btn hbx-btn--ghost hbx-btn--lg" href="#solutions">Explore Solar Solutions</a>
</div>
</div>
<div class="hbx-pagehero__media">
<img src="{img}solar-panal-1.jpg" alt="Solar panel installation in Varanasi by HBX Solar" width="630" height="395" loading="eager" decoding="async">
</div>
</div>
</section>
""" + TRUSTSTRIP + """
<section class="hbx-section hbx-section--white" id="under-one-roof">
<div class="hbx-container">
<div class="hbx-section__head hbx-section__head--center">
<p class="hbx-eyebrow">Solar Installation, Done Right</p>
<h2 class="hbx-h2">Everything You Need Under One Roof.</h2>
<p class="hbx-lead">Choosing the wrong installer can cost you lakhs over the life of your system. As certified solar installers, our proven process protects your investment and maximises your output.</p>
</div>
<div class="hbx-diff">{features}</div>
</div>
</section>

<section class="hbx-section hbx-section--tint" id="numbers">
<div class="hbx-container">
<div class="hbx-section__head hbx-section__head--center">
<p class="hbx-eyebrow">Powering a Cleaner Future</p>
<h2 class="hbx-h2">The Numbers Speak for Themselves.</h2>
</div>
<div class="hbx-metrics">{stats}</div>
</div>
</section>

<section class="hbx-section hbx-section--white" id="solutions">
<div class="hbx-container">
<div class="hbx-section__head hbx-section__head--center">
<p class="hbx-eyebrow">Smart Energy Solutions</p>
<h2 class="hbx-h2">Smart Energy Solutions That Actually Work for You.</h2>
<p class="hbx-lead">An affordable solar installation that delivers real, measurable savings from day one \u2014 from first consultation through commissioning and after-sales support.</p>
</div>
<div class="hbx-solutions">{solutions}</div>
</div>
</section>

<section class="hbx-section hbx-section--tint" id="process">
<div class="hbx-container">
<div class="hbx-section__head hbx-section__head--center">
<p class="hbx-eyebrow">Our Process</p>
<h2 class="hbx-h2">Your Journey to Smarter Energy.</h2>
<p class="hbx-lead">A structured, transparent process from first consultation to long-term support.</p>
</div>
<div class="hbx-journey">{journey}</div>
</div>
</section>
""" + CONSULT_SECTION + OFFICES_SECTION).format(
    img=IMG, features=diff_cards(INSTALL_FEATURES),
    stats="".join('<div class="hbx-metrics__cell"><div class="hbx-metrics__num">%s</div><div class="hbx-metrics__label">%s</div></div>' % (n, l) for n, l in INSTALL_STATS),
    solutions=solutions_html(), journey=journey_html())

SUPPORT_BODY = """
<!-- ===================== HBX SOLAR \u2014 CUSTOMER SUPPORT ===================== -->
<section class="hbx-pagehero" aria-label="Customer Support">
<div class="hbx-container hbx-pagehero__inner">
<div>
<p class="hbx-eyebrow">Customer Support</p>
<h1 class="hbx-pagehero__title">Dedicated Support. Complete Peace of Mind.</h1>
<p class="hbx-pagehero__lead">Our customer care team assists you with service requests, warranty assistance and complaint resolution throughout the life of your solar system.</p>
<div class="hbx-pagehero__actions">
<a class="hbx-btn hbx-btn--accent hbx-btn--lg" href="#complaint-form">Raise a Service Request</a>
<a class="hbx-btn hbx-btn--ghost hbx-btn--lg" href="https://wa.me/918608692218" target="_blank" rel="noopener">Chat on WhatsApp</a>
</div>
</div>
<div class="hbx-pagehero__media">
<img src="/wp-content/uploads/2026/01/Professional%20solar%20customer%20care%20specialist.webp" alt="HBX Solar customer care specialist assisting a customer" width="1024" height="1024" loading="eager" decoding="async">
</div>
</div>
</section>

<section class="hbx-truststrip" aria-label="HBX Solar support channels">
<div class="hbx-container">
<ul class="hbx-truststrip__grid">
<li><span class="hbx-truststrip__ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3 19.5 19.5 0 0 1-6-6 19.8 19.8 0 0 1-3-8.6A2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.5c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.8 2.1Z"/></svg></span><span>Phone Support</span></li>
<li><span class="hbx-truststrip__ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/></svg></span><span>WhatsApp Help</span></li>
<li><span class="hbx-truststrip__ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg></span><span>Email Support</span></li>
<li><span class="hbx-truststrip__ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3l7 4v5c0 4.4-3 8.4-7 9-4-.6-7-4.6-7-9V7zM9.5 12l1.8 1.8L15 10"/></svg></span><span>Warranty Assistance</span></li>
</ul>
</div>
</section>

<section class="hbx-section hbx-section--white" id="complaint-form">
<div class="hbx-container">
<div class="hbx-section__head hbx-section__head--center">
<p class="hbx-eyebrow">Complaint Request Form</p>
<h2 class="hbx-h2">Raise a Service Request.</h2>
<p class="hbx-lead">Share your system details and issue below. Our support team will review your request and get in touch with you.</p>
</div>
<form class="hbx-form-card" name="customer-complaint" method="post" novalidate>
<div class="hbx-form-grid hbx-form-grid--app">
<div class="hbx-field"><label for="c-name">Customer Name *</label><input id="c-name" name="customer_name" type="text" autocomplete="name" required></div>
<div class="hbx-field"><label for="c-mobile">Mobile Number *</label><input id="c-mobile" name="mobile_number" type="tel" inputmode="tel" autocomplete="tel" required></div>
<div class="hbx-field"><label for="c-email">Email Address</label><input id="c-email" name="email_address" type="email" autocomplete="email"></div>
<div class="hbx-field"><label for="c-product">Product Type</label><select id="c-product" name="product_type"><option>Solar Panel</option><option>Solar Inverter</option><option>Battery</option><option>Inverter</option><option>Solar + Battery Combo</option></select></div>
<div class="hbx-field"><label for="c-brand">Brand / Company</label><select id="c-brand" name="brand"><option>Waaree</option><option>Adani Solars</option><option>Luminous</option><option>Polycab</option><option>Solar Gold</option><option>Su-Kam Solars</option><option>Okaya</option><option>Vikram Solars</option><option>Tata Power Solars</option></select></div>
<div class="hbx-field"><label for="c-model">Model Name</label><input id="c-model" name="model" type="text"></div>
<div class="hbx-field"><label for="c-serial">Serial Number</label><input id="c-serial" name="serial" type="text"></div>
<div class="hbx-field"><label for="c-complaint">Complaint Type</label><select id="c-complaint" name="complaint_type"><option>Not Working</option><option>Low Power Output</option><option>Physical Damage</option><option>Performance Issue</option><option>Warranty Claim</option><option>Other</option></select></div>
<div class="hbx-field"><label for="c-invoice">Upload Purchase Invoice</label><input id="c-invoice" name="invoice" type="file" multiple accept="image/*,.pdf"></div>
<div class="hbx-field"><label for="c-warranty">Upload Warranty Card</label><input id="c-warranty" name="warranty" type="file" multiple accept="image/*,.pdf"></div>
<div class="hbx-field hbx-field--span2"><label for="c-address">Complete Address</label><textarea id="c-address" name="address" rows="2"></textarea></div>
<div class="hbx-field hbx-field--full"><label for="c-desc">Complaint Description</label><textarea id="c-desc" name="description" rows="2"></textarea></div>
</div>
<div style="margin-top:1.35rem"><button class="hbx-btn hbx-btn--primary hbx-btn--lg hbx-btn--block" type="submit">Raise Service Request {arrow}</button></div>
<p class="hbx-form-note">Please keep your purchase invoice and warranty card ready. Our team responds to service requests during working hours.</p>
</form>
</div>
</section>

<section class="hbx-section hbx-section--tint" id="support-faq">
<div class="hbx-container">
<div class="hbx-section__head hbx-section__head--center">
<p class="hbx-eyebrow">Customer Help</p>
<h2 class="hbx-h2">Frequently Asked Questions.</h2>
</div>
<div class="hbx-faq">
<details><summary>How do I raise a complaint?</summary><p>Fill in the complaint request form on this page with your system details and issue. Our support team will review your request and contact you.</p></details>
<details><summary>What documents should I keep ready?</summary><p>Your purchase invoice and warranty card help us verify the product and process your service request faster.</p></details>
<details><summary>Do solar panels and inverters carry a warranty?</summary><p>Yes. Solar modules and inverters are covered by manufacturer warranties. Our team assists you with the applicable warranty process.</p></details>
<details><summary>How can I reach HBX Solar quickly?</summary><p>Call +91 86086 92218, chat with us on WhatsApp, or email contact@hbxsolar.in during working hours.</p></details>
</div>
</div>
</section>
""".format(arrow=ARROW)

CAREERS_BODY = """
<!-- ===================== HBX SOLAR \u2014 CAREERS ===================== -->
<section class="hbx-pagehero" aria-label="Careers at HBX Solar">
<div class="hbx-container hbx-pagehero__inner">
<div>
<p class="hbx-eyebrow">Careers \u00b7 Solar \u00b7 Work From Home</p>
<h1 class="hbx-pagehero__title">Build Your Career in India's Growing Solar Industry.</h1>
<p class="hbx-pagehero__lead">Join HBX Solar as a Work From Home sales and business development professional. Start with \u20b910,000 monthly salary plus performance bonuses \u2014 high performers can earn up to \u20b923,000 per month.</p>
<div class="hbx-pagehero__actions">
<a class="hbx-btn hbx-btn--accent hbx-btn--lg" href="#application">Apply Now</a>
<a class="hbx-btn hbx-btn--ghost hbx-btn--lg" href="#how-it-works">Explore the Opportunity</a>
</div>
</div>
<div class="hbx-pagehero__media">
<img src="/wp-content/uploads/2026/04/img-1-1024x683.webp" alt="Solar panels capturing sunlight under a clear sky" width="1024" height="683" loading="eager" decoding="async">
</div>
</div>
</section>

<section class="hbx-truststrip" aria-label="Why build your career with HBX Solar">
<div class="hbx-container">
<ul class="hbx-truststrip__grid">
<li><span class="hbx-truststrip__ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 10 12 3l9 7M5 9v12h14V9M10 21v-6h4v6"/></svg></span><span>Work From Home</span></li>
<li><span class="hbx-truststrip__ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3 2 8l10 5 10-5-10-5zM6 10.5V15c0 1.5 2.7 3 6 3s6-1.5 6-3v-4.5"/></svg></span><span>30-Day Structured Training</span></li>
<li><span class="hbx-truststrip__ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 20V4m0 16h17M7 15l5-5 4 2 5-7m-5 0h5v5"/></svg></span><span>Performance-Based Growth</span></li>
<li><span class="hbx-truststrip__ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 10h14l3 10H2l3-10Zm3 0-1 10m9-10 1 10M4 15h16"/></svg></span><span>Career Progression</span></li>
</ul>
</div>
</section>

<section class="hbx-section hbx-section--white" id="why-join">
<div class="hbx-container">
<div class="hbx-section__head hbx-section__head--center">
<p class="hbx-eyebrow">Build Skills. Build a Future.</p>
<h2 class="hbx-h2">Why Build Your Career with HBX Solar?</h2>
<p class="hbx-lead">Structured training, real customer interaction and performance-linked growth in a fast-growing industry.</p>
</div>
<div class="hbx-diff">{why}</div>
</div>
</section>

<section class="hbx-section hbx-section--tint" id="how-it-works">
<div class="hbx-container">
<div class="hbx-section__head hbx-section__head--center">
<p class="hbx-eyebrow">Learn. Perform. Progress.</p>
<h2 class="hbx-h2">Your Journey with HBX Solar.</h2>
</div>
<div class="hbx-journey hbx-journey--six">{journey}</div>
</div>
</section>

<section class="hbx-section hbx-section--white" id="training">
<div class="hbx-container">
<div class="hbx-section__head hbx-section__head--center">
<p class="hbx-eyebrow">Your 30-Day Foundation</p>
<h2 class="hbx-h2">Start Strong with Structured Training.</h2>
<p class="hbx-lead">You don't need to be a solar expert to start. HBX Solar provides structured training to help you understand the industry and represent the company confidently.</p>
</div>
<div class="hbx-diff">{training}</div>
</div>
</section>

<section class="hbx-section hbx-section--deep" id="compensation">
<div class="hbx-container">
<div class="hbx-section__head hbx-section__head--center">
<p class="hbx-eyebrow">Performance &amp; Growth</p>
<h2 class="hbx-h2">Your Performance Can Take Your Earnings Higher.</h2>
<p class="hbx-lead">The more verified new customers you acquire, the greater your performance-based earning opportunity.</p>
</div>
<div class="hbx-metrics">
<div class="hbx-metrics__cell"><div class="hbx-metrics__num">\u20b910,000</div><div class="hbx-metrics__label">Monthly salary + performance bonuses</div></div>
<div class="hbx-metrics__cell"><div class="hbx-metrics__num">\u20b923,000</div><div class="hbx-metrics__label">Up to, at 10 verified new customers</div></div>
<div class="hbx-metrics__cell"><div class="hbx-metrics__num">4</div><div class="hbx-metrics__label">New customers for salary eligibility</div></div>
<div class="hbx-metrics__cell"><div class="hbx-metrics__num">30</div><div class="hbx-metrics__label">Days of structured sales training</div></div>
</div>
<p class="hbx-form-note" style="text-align:center;color:var(--hbx-on-dark-muted)">Earnings, bonuses and eligibility are subject to HBX Solar's applicable performance and employment policies. Customer counts reset every month.</p>
</div>
</section>

<section class="hbx-section hbx-section--white" id="eligibility">
<div class="hbx-container">
<div class="hbx-section__head hbx-section__head--center">
<p class="hbx-eyebrow">Bring Your Potential</p>
<h2 class="hbx-h2">Who We're Looking For.</h2>
</div>
<ul class="hbx-eligible">
<li>Freshers and experienced candidates</li>
<li>Strong communication skills</li>
<li>Comfortable speaking with customers</li>
<li>Smartphone and reliable internet connection</li>
<li>Willingness to learn</li>
<li>Customer-focused mindset</li>
<li>Sales-oriented attitude</li>
<li>Ability to work independently from home</li>
</ul>
<p class="hbx-form-note" style="text-align:center">Primary recruitment focus: Azamgarh District and eligible surrounding areas.</p>
</div>
</section>

<section class="hbx-section hbx-section--tint" id="application">
<div class="hbx-container hbx-container--narrow">
<div class="hbx-section__head hbx-section__head--center">
<p class="hbx-eyebrow">Take the First Step</p>
<h2 class="hbx-h2">Ready to Build Your Career with HBX Solar?</h2>
<p class="hbx-lead">Complete the form and click Submit Application to open a pre-filled email to careers@hbxsolar.in.</p>
</div>
<form class="hbx-form-card" id="career-form" method="post" enctype="multipart/form-data" novalidate>
<div class="hbx-form-grid">
<div class="hbx-field"><label for="full_name">Full Name *</label><input id="full_name" name="full_name" type="text" autocomplete="name" maxlength="160" required></div>
<div class="hbx-field"><label for="mobile_number">Mobile Number *</label><input id="mobile_number" name="mobile_number" type="tel" inputmode="tel" autocomplete="tel" pattern="[+0-9 ()-]{{10,18}}" required></div>
<div class="hbx-field"><label for="whatsapp_number">WhatsApp Number *</label><input id="whatsapp_number" name="whatsapp_number" type="tel" inputmode="tel" autocomplete="tel" pattern="[+0-9 ()-]{{10,18}}" required></div>
<div class="hbx-field"><label for="email_address">Email Address *</label><input id="email_address" name="email_address" type="email" autocomplete="email" maxlength="160" required></div>
<div class="hbx-field"><label for="city">City *</label><input id="city" name="city" type="text" autocomplete="address-level2" maxlength="160" required></div>
<div class="hbx-field"><label for="district">District *</label><input id="district" name="district" type="text" autocomplete="off" maxlength="160" required></div>
<div class="hbx-field"><label for="education">Highest Education *</label><input id="education" name="education" type="text" autocomplete="off" maxlength="160" required></div>
<div class="hbx-field"><label for="current_occupation">Current Occupation *</label><input id="current_occupation" name="current_occupation" type="text" autocomplete="organization-title" maxlength="160" required></div>
<div class="hbx-field hbx-field--full"><label for="sales_experience">Sales Experience *</label><select id="sales_experience" name="sales_experience" required><option value="">Select experience</option><option>No experience</option><option>Less than 1 year</option><option>1\u20133 years</option><option>More than 3 years</option></select></div>
<div class="hbx-field hbx-field--full"><label for="motivation">Why do you want to join HBX Solar? *</label><textarea id="motivation" name="motivation" rows="3" maxlength="3000" required></textarea></div>
<div class="hbx-field hbx-field--full"><label for="consent" style="display:flex;gap:.6rem;align-items:flex-start;font-weight:500"><input id="consent" name="consent" type="checkbox" style="width:auto;margin-top:.25rem" required><span>I confirm my information is accurate and agree to be contacted by HBX Solar about this opportunity.</span></label></div>
</div>
<p class="hbx-field-note">Resume is optional \u2014 attach it in your email app after clicking Submit.</p>
<div style="margin-top:1.35rem"><button class="hbx-btn hbx-btn--primary hbx-btn--lg hbx-btn--block" type="submit">Submit Application</button></div>
<p class="hbx-form-note" id="application-status" role="status" tabindex="-1">Submit Application opens your email app with all details filled in for careers@hbxsolar.in. Review the email and click Send to complete your application.</p>
<div id="email-draft" hidden>
<p class="hbx-form-note">No email app opened? Copy your details and email them to <a href="mailto:careers@hbxsolar.in">careers@hbxsolar.in</a>.</p>
<div class="hbx-field"><label for="email-body">Your application email</label><textarea id="email-body" rows="6" readonly></textarea></div>
<div class="hbx-pagehero__actions">
<a id="open-email" class="hbx-btn hbx-btn--ghost hbx-btn--onlight" href="mailto:careers@hbxsolar.in">Open Email Again</a>
<button id="copy-application" class="hbx-btn hbx-btn--ghost hbx-btn--onlight" type="button">Copy Application Details</button>
</div>
</div>
<p class="hbx-field-note">For any doubt call <a href="tel:+918608692978">+91 86086 92978</a>.</p>
</form>
</div>
</section>

<section class="hbx-section hbx-section--white" id="faq">
<div class="hbx-container">
<div class="hbx-section__head hbx-section__head--center">
<p class="hbx-eyebrow">Good to Know</p>
<h2 class="hbx-h2">A Few Quick Answers.</h2>
</div>
<div class="hbx-faq">
<details><summary>Is this a Work From Home opportunity?</summary><p>Yes, the role is designed as a Work From Home sales/business development opportunity, subject to the applicable role requirements.</p></details>
<details><summary>Do I need previous solar experience?</summary><p>No. HBX Solar provides structured training for eligible candidates.</p></details>
<details><summary>Is there a salary and performance bonus?</summary><p>Yes. The compensation structure includes a monthly salary component along with performance-based bonuses, subject to applicable eligibility criteria.</p></details>
<details><summary>Can high performers earn more?</summary><p>Yes. At 10 verified NEW customers in one month, total monthly cash is \u20b923,000: \u20b910,000 salary + \u20b912,000 performance bonus + \u20b91,000 achievement bonus. Customer counts reset monthly.</p></details>
<details><summary>How do I apply?</summary><p>Complete the form and click Submit Application to open a pre-filled email to careers@hbxsolar.in. Attach your resume if needed, then click Send. For any doubt call +91 86086 92978.</p></details>
</div>
</div>
</section>
""".format(why=diff_cards(CAREERS_WHY), journey=journey_steps(CAREERS_JOURNEY),
           training=diff_cards(CAREERS_TRAINING))


# ---------------------------------------------------------------------------
# Homepage SEO \u2014 metadata, structured data and extra content sections
# ---------------------------------------------------------------------------
HOME_TITLE = "HBX Solar | Home, Commercial & Industrial Solar Solutions"
HOME_META_DESC = ("HBX Solar delivers professionally engineered residential, commercial "
                  "and industrial solar solutions with premium technology, expert installation, "
                  "battery storage and long-term support.")
HOME_CANONICAL = "https://hbxsolar.in/"
HOME_LOGO = "https://hbxsolar.in/wp-content/uploads/2026/01/hbxsolar-navyblue-silver-logo-png.png"
HOME_SOCIAL = [
    "https://www.facebook.com/profile.php?id=61594111736429",
    "https://www.instagram.com/hbxsolar/",
]

FAQ_ITEMS = [
    ("What solar solutions does HBX Solar provide?",
     "HBX Solar provides residential, commercial and industrial solar solutions across on-grid, hybrid and off-grid configurations, along with solar battery storage, professional mounting structures, installation and maintenance."),
    ("Does HBX Solar help with government solar subsidy?",
     "Yes. HBX Solar assists eligible customers with government solar subsidy documentation and application support as part of its consultation service."),
    ("Which locations does HBX Solar serve?",
     "HBX Solar serves customers across Uttar Pradesh and supports solar projects in key cities and regions across India through its pan-India office network."),
    ("How much does a solar plant cost?",
     "Solar plant cost depends on system capacity, configuration, components, mounting structure and backup requirements. Use the HBX Solar Plant Calculator for an indicative estimate; the final quotation is confirmed after a site survey."),
    ("What is the HBX TitaniumMount\u2122 X2?",
     "The HBX TitaniumMount\u2122 X2 is HBX Solar's flagship rooftop mounting structure, engineered for strength, installation precision and long-term durability."),
    ("How long does solar installation take?",
     "Most residential rooftop systems are installed within a few days after the site survey and design approval. Timelines for commercial and industrial projects depend on system size and site conditions."),
]


def faq_html():
    return "".join("<details><summary>%s</summary><p>%s</p></details>" % (q, a)
                   for q, a in FAQ_ITEMS)


def home_schema_json():
    """Valid JSON-LD @graph for the homepage:
    Organization/LocalBusiness, WebSite, Service, BreadcrumbList, FAQPage."""
    import json
    graph = [
        {
            "@type": ["Organization", "LocalBusiness"],
            "@id": "https://hbxsolar.in/#organization",
            "name": "HBX Solar",
            "url": "https://hbxsolar.in/",
            "logo": {"@type": "ImageObject", "@id": "https://hbxsolar.in/#logo",
                     "url": HOME_LOGO, "contentUrl": HOME_LOGO, "caption": "HBX Solar"},
            "image": {"@id": "https://hbxsolar.in/#logo"},
            "description": HOME_META_DESC,
            "email": "contact@hbxsolar.in",
            "telephone": "+91 86086 92978",
            "sameAs": HOME_SOCIAL,
            "areaServed": [
                {"@type": "Country", "name": "India"},
                {"@type": "State", "name": "Uttar Pradesh"},
                {"@type": "State", "name": "Madhya Pradesh"},
                {"@type": "State", "name": "Tamil Nadu"},
            ],
        },
        {
            "@type": "WebSite",
            "@id": "https://hbxsolar.in/#website",
            "url": "https://hbxsolar.in/",
            "name": "HBX Solar",
            "publisher": {"@id": "https://hbxsolar.in/#organization"},
            "inLanguage": "en-IN",
        },
        {
            "@type": "Service",
            "@id": "https://hbxsolar.in/#service",
            "serviceType": "Residential, commercial and industrial solar solutions",
            "provider": {"@id": "https://hbxsolar.in/#organization"},
            "areaServed": {"@type": "Country", "name": "India"},
            "description": "Professional solar plant design, engineering, installation, battery storage and maintenance for homes, businesses and industries.",
        },
        {
            "@type": "BreadcrumbList",
            "@id": "https://hbxsolar.in/#breadcrumb",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Home", "item": "https://hbxsolar.in/"},
            ],
        },
        {
            "@type": "FAQPage",
            "@id": "https://hbxsolar.in/#faq",
            "mainEntity": [
                {"@type": "Question", "name": q,
                 "acceptedAnswer": {"@type": "Answer", "text": a}}
                for q, a in FAQ_ITEMS
            ],
        },
    ]
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False)


HOME_SCHEMA = ('<script type="application/ld+json" class="rank-math-schema">'
               + home_schema_json() + "</script>")

HOME_ENGINEERING_SECTION = ("""
<section class="hbx-section hbx-section--tint" id="professional-engineering">
<div class="hbx-container">
<div class="hbx-section__head hbx-section__head--center">
<p class="hbx-eyebrow">Engineering Approach</p>
<h2 class="hbx-h2">Professional Solar Engineering.</h2>
<p class="hbx-lead">Every HBX Solar system is engineered around your site rather than assembled from a catalogue. We assess roof structure, shading, energy load and backup requirements before a single panel is mounted.</p>
</div>
<div class="hbx-maint">
<div class="hbx-maint__media"><img src="{img}Engineers%20Planning%20a%20Solar%20Canopy%20Design-5.webp" alt="HBX Solar professional engineering team inspecting a solar installation" loading="lazy" decoding="async"></div>
<div>
<ul class="hbx-maint__list">
<li>{check}<span>Site survey and shadow analysis</span></li>
<li>{check}<span>Roof structure and load assessment</span></li>
<li>{check}<span>System sizing based on consumption</span></li>
<li>{check}<span>Component selection and matching</span></li>
<li>{check}<span>Backup and future-expansion planning</span></li>
<li>{check}<span>Safety, earthing and protection design</span></li>
</ul>
<div class="hbx-maint__cta">
<a class="hbx-btn hbx-btn--primary hbx-btn--lg" href="/contact/">Book a Free Site Survey</a>
<a class="hbx-btn hbx-btn--ghost hbx-btn--lg" href="/services/">Explore Solar Solutions</a>
</div>
</div>
</div>
</div>
</section>""").format(img=IMG, check=CHECK)

HOME_AEGIS_SECTION = ("""
<section class="hbx-section hbx-section--deep" id="aegis-360">
<div class="hbx-container">
<div class="hbx-product">
<div class="hbx-product__copy">
<p class="hbx-eyebrow">Complete Solar Protection</p>
<h2 class="hbx-h2">HBX Aegis 360\u2122</h2>
<p class="hbx-h3" style="color:var(--hbx-sky)">Protection for Every Component.</p>
<p class="hbx-lead">Aegis 360\u2122 is HBX Solar\u2019s end-to-end safety and protection system, covering electrical protection, grounding, surge safeguards, cable management and installation safety.</p>
<ul class="hbx-specs">
<li>DC &amp; AC electrical protection</li>
<li>Earthing and grounding systems</li>
<li>Surge and lightning safeguards</li>
<li>Structured cable management</li>
<li>Fire-safety and installation checks</li>
<li>Compliance-focused workmanship</li>
</ul>
<div style="margin-top:2rem"><a class="hbx-btn hbx-btn--accent hbx-btn--lg" href="/services/#aegis-360">Explore Aegis 360\u2122 {arrow}</a></div>
</div>
<div class="hbx-product__visual">
<img src="{img}Premium%20Solar%20Power%20Equipment-1.webp" alt="HBX Solar Aegis 360 solar safety and protection system" loading="lazy" decoding="async">
</div>
</div>
</div>
</section>""").format(img=IMG, arrow=ARROW)

HOME_CALC_SECTION = ("""
<section class="hbx-section hbx-section--tint" id="solar-plant-calculator">
<div class="hbx-container">
<div class="hbx-section__head hbx-section__head--center">
<p class="hbx-eyebrow">Plan With Confidence</p>
<h2 class="hbx-h2">Solar Plant Calculator.</h2>
<p class="hbx-lead">Estimate your recommended system, expected generation, battery backup and indicative project cost in a few steps. Final system design and quotation are confirmed after a site survey.</p>
<div style="margin-top:1.5rem"><a class="hbx-btn hbx-btn--primary hbx-btn--lg" href="/plant-calculator/">Calculate Your Solar Plant {arrow}</a></div>
</div>
</div>
</section>""").format(arrow=ARROW)

HOME_INSTALL_SECTION = ("""
<section class="hbx-section hbx-section--deep" id="installation-service">
<div class="hbx-container">
<div class="hbx-product">
<div class="hbx-product__visual">
<img src="{img}Precision%20Rooftop%20Solar%20Installation-6.webp" alt="HBX Solar professional installation and service team on site" loading="lazy" decoding="async">
<span class="hbx-product__badge">Installation &amp; Service</span>
</div>
<div class="hbx-product__copy">
<p class="hbx-eyebrow">Installation &amp; Service</p>
<h2 class="hbx-h2">Professional Installation &amp; Service.</h2>
<p class="hbx-h3" style="color:var(--hbx-sky)">Installed Right. Supported for Life.</p>
<p class="hbx-lead">From structured installation to long-term maintenance, HBX Solar supports your system throughout its operating life with verified workmanship and responsive service.</p>
<ul class="hbx-specs">
<li>Certified installation teams</li>
<li>Structured installation procedures</li>
<li>Performance monitoring support</li>
<li>Preventive maintenance plans</li>
<li>Genuine spare parts</li>
<li>Responsive after-sales service</li>
</ul>
<div style="margin-top:2rem"><a class="hbx-btn hbx-btn--accent hbx-btn--lg" href="/contact/">Book a Free Site Survey {arrow}</a></div>
</div>
</div>
</div>
</section>""").format(img=IMG, arrow=ARROW)

HOME_FAQ_SECTION = ("""
<section class="hbx-section hbx-section--white" id="faq">
<div class="hbx-container">
<div class="hbx-section__head hbx-section__head--center">
<p class="hbx-eyebrow">FAQ</p>
<h2 class="hbx-h2">Frequently Asked Questions.</h2>
<p class="hbx-lead">Answers to common questions about HBX Solar solutions, subsidy, service areas and cost.</p>
</div>
<div class="hbx-faq">{faq}</div>
</div>
</section>""").format(faq=faq_html())


HOME_BODY = """
<!-- ===================== HBX SOLAR V4.0 HOMEPAGE ===================== -->
<section class="hbx-hero4" id="hbx-home-hero" aria-label="HBX Solar \u2014 professional solar engineering">
<div class="hbx-hero4__bg" aria-hidden="true">
<img src="{img}hero%20section%20hbx%20solar.webp?v=20261228hero" alt="" width="1440" height="600" fetchpriority="high" decoding="async">
</div>
<div class="hbx-hero4__scrim" aria-hidden="true"></div>
<div class="hbx-hero4__inner">
<div class="hbx-hero4__copy">
<p class="hbx-eyebrow hbx-hero4__eyebrow">HBX Solar \u00b7 Solar Energy &amp; Engineering</p>
<h1 class="hbx-hero4__title">Bharat Ki <span>#1</span><br>Home Solar Company</h1>
<p class="hbx-hero4__subhead">World-Class Technology. Professional Engineering.</p>
<ul class="hbx-hero4__benefits">
<li>{check}<span>Leading Global Solar Brands</span></li>
<li>{check}<span>Premium Engineering &amp; Installation</span></li>
<li>{check}<span>Government Subsidy Assistance</span></li>
<li>{check}<span>Dedicated After-Sales Support</span></li>
</ul>
<div class="hbx-hero4__actions">
<a class="hbx-btn hbx-btn--accent hbx-btn--lg" href="/contact/">Book a Free Site Survey</a>
<a class="hbx-btn hbx-btn--ghost hbx-btn--lg" href="/plant-calculator/">Calculate Your Solar Plant</a>
</div>
</div>
<div class="hbx-hero4__visual" aria-hidden="true">
<img class="hbx-hero4__photo" src="{img}hbx-hero-mobile.webp?v=20261228hero" alt="" width="1080" height="1350" loading="lazy" decoding="async">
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
<img src="{img}HBX-titanium-mountX2.webp" alt="HBX TitaniumMount X2 precision-engineered solar mounting structure" loading="lazy" decoding="async">
</div>
<div class="hbx-product__copy">
<p class="hbx-eyebrow">HBX Solar Engineering Platform</p>
<h2 class="hbx-h2">HBX TitaniumMount\u2122 X2</h2>
<p class="hbx-h3" style="color:var(--hbx-sky)">Precision Engineered. Built to Perform.</p>
<p class="hbx-lead">The HBX TitaniumMount\u2122 X2 is our flagship mounting structure, engineered for strength, installation precision and long-term durability.</p>
<ul class="hbx-specs">
<li>Poka-Yoke installation design</li>
<li>Tapered C-Channels</li>
<li>ZAM-coated steel</li>
<li>Specified coating thickness</li>
<li>Precision-engineered structural connections</li>
<li>Advanced anchoring &amp; sealing systems</li>
</ul>
<div style="margin-top:2rem"><a class="hbx-btn hbx-btn--accent hbx-btn--lg" href="#hbx-app">Discover TitaniumMount\u2122 Technology {arrow}</a></div>
</div>
</div>
</div>
</section>

{engineering_section}

<section class="hbx-section hbx-section--white" id="overview">
<div class="hbx-container">
<div class="hbx-section__head hbx-section__head--center">
<p class="hbx-eyebrow">Corporate Overview</p>
<h2 class="hbx-h2">Engineered for Performance. Built for the Future.</h2>
<p class="hbx-lead">HBX Solar is a professional solar energy and engineering company delivering residential, commercial and industrial solar solutions across India. We design complete solar systems based on energy requirements, site conditions, roof structure, backup needs and long-term performance goals.</p>
</div>
<div class="hbx-metrics">
<div class="hbx-metrics__cell"><div class="hbx-metrics__num">25+</div><div class="hbx-metrics__label">Pan-India Offices</div></div>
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

{aegis_section}

{calc_section}

<!-- HBX Solar App introduction. Pre-launch: "Coming Soon" badge. On launch,
     swap the .hbx-app__soon badge for verified Google Play + App Store links. -->
<section class="hbx-section hbx-app" id="hbx-app" aria-labelledby="hbx-app-title">
<div class="hbx-container">
<div class="hbx-app__grid">
<div class="hbx-app__content">
<p class="hbx-app__intro">Introducing</p>
<h2 class="hbx-app__title" id="hbx-app-title">HBX Solar App</h2>
<p class="hbx-app__tagline">Your solar. In your hands.</p>
<p class="hbx-app__desc">Monitor your solar plant, track energy generation, check your HBX Solar Health Score and connect with our technical experts \u2014 all from one app.</p>
<ul class="hbx-app__features">
<li>{check}<span>Solar Plant Monitoring</span></li>
<li>{check}<span>HBX Solar Health Score</span></li>
<li>{check}<span>Energy &amp; Savings Analytics</span></li>
<li>{check}<span>Free Remote Technical Support</span></li>
</ul>
<div class="hbx-app__cta">
<span class="hbx-app__soon">Coming Soon</span>
<p class="hbx-app__soon-note">Launching soon on Google Play and the App Store.</p>
</div>
<p class="hbx-app__note">Monitoring features subject to compatible inverter models and supported integrations.</p>
</div>
<div class="hbx-app__visual">
<img src="{img}Full-length%20woman%20with%20HBX%20Solar%20phone.webp" alt="HBX Solar brand ambassador using the HBX Solar mobile app" width="1122" height="1402" loading="lazy" decoding="async">
</div>
</div>
</div>
</section>

{install_section}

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
<h2 class="hbx-h2">Solar Solutions Across India.</h2>
<p class="hbx-lead">HBX Solar serves customers across Uttar Pradesh and supports solar projects in key cities and regions across India \u2014 through 25+ offices nationwide.</p>
</div>
<div class="hbx-offices">{offices}</div>
</div>
</section>
{faq_section}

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
    img=IMG, brands=brands_html(), solutions=solutions_html(), diff=home_diff_html(),
    journey=journey_html(), form=FORM, check=CHECK,
    arrow=ARROW, portfolio=portfolio_html(), offices=offices_html(),
    engineering_section=HOME_ENGINEERING_SECTION, aegis_section=HOME_AEGIS_SECTION,
    calc_section=HOME_CALC_SECTION, install_section=HOME_INSTALL_SECTION,
    faq_section=HOME_FAQ_SECTION)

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
HEADER_RE = re.compile(r'<header class="hbx-header".*?</header>', re.S)
WP_RE = re.compile(r'(<div data-elementor-type="wp-page"[^>]*>).*?(?=<footer id="pix-page-footer")', re.S)
MAIN_RE = re.compile(r'<main id="main">.*?</main>', re.S)
COOKIE_RE = re.compile(r'<div class="pix-cookie-banner[\s\S]*?</div>\s*</div>\s*</div>', re.S)


def replace_wp_body(html, new_body):
    """Replace the wp-page wrapper's inner content with new_body.

    The wrapper div is kept open and explicitly closed just before the shared
    footer, so the div tree stays balanced. Idempotent.
    """
    if '<div data-elementor-type="wp-page"' not in html:
        return html, 0
    html, n = WP_RE.subn(lambda m: m.group(1) + new_body + "</div>", html, count=1)
    return html, n


# --- Homepage <head> SEO refresh -------------------------------------------
TITLE_RE = re.compile(r"<title>.*?</title>", re.S)
META_DESC_RE = re.compile(r'<meta name="description" content="[^"]*">')
OG_TITLE_RE = re.compile(r'<meta property="og:title" content="[^"]*">')
OG_DESC_RE = re.compile(r'<meta property="og:description" content="[^"]*">')
OG_URL_RE = re.compile(r'<meta property="og:url" content="[^"]*">')
TW_TITLE_RE = re.compile(r'<meta name="twitter:title" content="[^"]*">')
TW_DESC_RE = re.compile(r'<meta name="twitter:description" content="[^"]*">')
CANON_RE = re.compile(r'<link rel="canonical" href="[^"]*">')
RANKMATH_RE = re.compile(
    r'<script type="application/ld\+json" class="rank-math-schema">.*?</script>', re.S)
BREADCRUMB_RE = re.compile(
    r'<script type="application/ld\+json">\s*\{\s*"@context":\s*"https://schema\.org/"\s*,'
    r'\s*"@type":\s*"BreadcrumbList".*?</script>', re.S)


def apply_home_seo(html):
    """Refresh homepage SEO metadata + structured data (brand-led, index-safe)."""
    html = TITLE_RE.sub("<title>" + HOME_TITLE + "</title>", html, count=1)
    html = META_DESC_RE.sub('<meta name="description" content="' + HOME_META_DESC + '">', html, count=1)
    html = OG_TITLE_RE.sub('<meta property="og:title" content="' + HOME_TITLE + '">', html, count=1)
    html = OG_DESC_RE.sub('<meta property="og:description" content="' + HOME_META_DESC + '">', html, count=1)
    html = TW_TITLE_RE.sub('<meta name="twitter:title" content="' + HOME_TITLE + '">', html, count=1)
    html = TW_DESC_RE.sub('<meta name="twitter:description" content="' + HOME_META_DESC + '">', html, count=1)
    html = OG_URL_RE.sub('<meta property="og:url" content="' + HOME_CANONICAL + '">', html, count=1)
    html = _ensure_og_image(html, DEFAULT_OG_IMAGE)
    html = CANON_RE.sub('<link rel="canonical" href="' + HOME_CANONICAL + '">', html, count=1)
    # Swap the legacy Rank Math graph for the brand-aligned @graph.
    html = RANKMATH_RE.sub(HOME_SCHEMA, html, count=1)
    # The legacy breadcrumb block is now covered by HOME_SCHEMA.
    html = BREADCRUMB_RE.sub("", html)
    return html


# --- Site-wide page SEO normalisation --------------------------------------
# Brand-led titles/descriptions + absolute canonical/Open Graph for inner
# pages, plus a clean JSON-LD graph. Section key -> (title, description, path).
SITE = "https://hbxsolar.in"
DEFAULT_OG_IMAGE = (SITE + "/wp-content/uploads/2026/01/"
                    "Modern%20Indian%20Home%20with%20Silver%20Solar%20Canopy-2.webp")

PAGE_SEO = {
    "about": (
        "About HBX Solar | Solar Energy & Engineering Company in India",
        "Learn about HBX Solar, a professional solar energy and engineering company "
        "delivering residential, commercial and industrial solar solutions across India.",
        "/about/"),
    "services": (
        "Solar Solutions & Engineering Services | HBX Solar",
        "Explore HBX Solar residential, commercial and industrial solar solutions, "
        "including on-grid, hybrid, off-grid, battery storage and expert installation.",
        "/services/"),
    "contact": (
        "Contact HBX Solar | Book a Free Solar Site Survey",
        "Contact HBX Solar for a free consultation and site survey. Speak to our team "
        "about residential, commercial and industrial solar solutions across India.",
        "/contact/"),
    "support": (
        "Customer Support & Complaint | HBX Solar",
        "Raise a service request or complaint with the HBX Solar support team and get "
        "fast assistance for installation, maintenance and after-sales service.",
        "/support/"),
    "plant-calculator": (
        "Solar Plant Calculator | Compare Solar Systems | HBX Solar",
        "Compare HBX Solar systems, battery backup, warranties, energy benefits "
        "and personalized installation options.",
        "/plant-calculator/"),
    "solar-panel-installation-in-varanasi": (
        "Solar Panel Installation in Varanasi | HBX Solar",
        "HBX Solar provides professional rooftop solar panel installation in Varanasi "
        "for homes and businesses, with expert engineering and dependable after-sales support.",
        "/solar-panel-installation-in-varanasi/"),
    "join-hbx-solar": (
        "Join HBX Solar | Careers & Solar Opportunities",
        "Explore career opportunities with HBX Solar and join our solar sales, "
        "engineering and business development teams with structured training and growth.",
        "/join-hbx-solar/"),
}

OG_IMG_RE = re.compile(r'<meta property="og:image" content="[^"]*">')
OG_IMG_S_RE = re.compile(r'<meta property="og:image:secure_url" content="[^"]*">')
TW_IMG_RE = re.compile(r'<meta name="twitter:image" content="[^"]*">')
OG_IMG_ALT_RE = re.compile(r'<meta property="og:image:alt" content="[^"]*">')
MS_TILE_RE = re.compile(r'<meta name="msapplication-TileImage" content="[^"]*">')
OEMBED_HOST_RE = re.compile(r'url=https%3A%2F%2Fkusaaasolar\.com')
GTAG_DOMAIN_RE = re.compile(r'("domains":\[")kusaaasolar\.com(")')


def _abs_asset(value):
    """Return an absolute hbxsolar.in URL for a site-relative asset path."""
    if value.startswith("http"):
        return value
    return SITE + "/" + value.lstrip("/")


def _abs_meta(pattern, html, template):
    def repl(m):
        val = re.search(r'content="([^"]*)"', m.group(0)).group(1)
        return template % _abs_asset(val)
    return pattern.sub(repl, html)


def _ensure_og_image(html, image_url):
    """Add Open Graph / Twitter image tags when the page has none."""
    if OG_IMG_RE.search(html):
        return html
    tags = ('<meta property="og:image" content="' + image_url + '">'
            '<meta name="twitter:image" content="' + image_url + '">')
    if OG_URL_RE.search(html):
        return OG_URL_RE.sub(lambda m: m.group(0) + tags, html, count=1)
    return html.replace("</title>", "</title>" + tags, 1)


def page_schema_json(section):
    """Brand-aligned JSON-LD graph for an inner page."""
    import json
    title, desc, path = PAGE_SEO[section]
    url = SITE + path
    graph = [
        {"@type": ["Organization", "LocalBusiness"], "@id": SITE + "/#organization",
         "name": "HBX Solar", "url": SITE + "/",
         "logo": {"@type": "ImageObject", "@id": SITE + "/#logo", "url": HOME_LOGO,
                  "contentUrl": HOME_LOGO, "caption": "HBX Solar"},
         "email": "contact@hbxsolar.in", "telephone": "+91 86086 92978",
         "sameAs": HOME_SOCIAL,
         "areaServed": [{"@type": "Country", "name": "India"},
                        {"@type": "State", "name": "Uttar Pradesh"}]},
        {"@type": "WebSite", "@id": SITE + "/#website", "url": SITE + "/",
         "name": "HBX Solar", "publisher": {"@id": SITE + "/#organization"},
         "inLanguage": "en-IN"},
        {"@type": "WebPage", "@id": url + "#webpage", "url": url, "name": title,
         "description": desc, "isPartOf": {"@id": SITE + "/#website"},
         "inLanguage": "en-IN"},
        {"@type": "BreadcrumbList", "@id": url + "#breadcrumb",
         "itemListElement": [
             {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
             {"@type": "ListItem", "position": 2, "name": title.split("|")[0].strip(),
              "item": url}]},
    ]
    return json.dumps({"@context": "https://schema.org", "@graph": graph},
                      ensure_ascii=False)


def apply_page_seo(html, section):
    """Normalise an inner page <head> with brand-led metadata and schema."""
    title, desc, path = PAGE_SEO[section]
    url = SITE + path
    changed = 0

    def sub(pattern, repl):
        nonlocal changed
        new, n = pattern.subn(repl, html, count=1)
        changed += n
        return new

    html = sub(TITLE_RE, "<title>" + title + "</title>")
    html = sub(META_DESC_RE, '<meta name="description" content="' + desc + '">')
    html = sub(OG_TITLE_RE, '<meta property="og:title" content="' + title + '">')
    html = sub(OG_DESC_RE, '<meta property="og:description" content="' + desc + '">')
    html = sub(TW_TITLE_RE, '<meta name="twitter:title" content="' + title + '">')
    html = sub(TW_DESC_RE, '<meta name="twitter:description" content="' + desc + '">')
    ogurl_tag = '<meta property="og:url" content="' + url + '">'
    if OG_URL_RE.search(html):
        html = sub(OG_URL_RE, ogurl_tag)
    else:
        html = html.replace("</title>", "</title>" + ogurl_tag, 1)
        changed += 1

    canon = '<link rel="canonical" href="' + url + '">'
    if CANON_RE.search(html):
        html = sub(CANON_RE, canon)
    else:
        html = html.replace("</title>", "</title>\n" + canon, 1)
        changed += 1

    html = _abs_meta(OG_IMG_RE, html, '<meta property="og:image" content="%s">')
    html = _abs_meta(OG_IMG_S_RE, html, '<meta property="og:image:secure_url" content="%s">')
    html = _abs_meta(TW_IMG_RE, html, '<meta name="twitter:image" content="%s">')
    html = sub(OG_IMG_ALT_RE, '<meta property="og:image:alt" content="HBX Solar solar energy solutions">')
    html = _ensure_og_image(html, DEFAULT_OG_IMAGE)

    schema_tag = ('<script type="application/ld+json" class="rank-math-schema">'
                  + page_schema_json(section) + "</script>")
    if RANKMATH_RE.search(html):
        html = sub(RANKMATH_RE, schema_tag)
    else:
        html = html.replace("</head>", schema_tag + "</head>", 1)
        changed += 1
    html = BREADCRUMB_RE.sub("", html)
    return html, changed


def clean_legacy_domain(html):
    """Point remaining brand metadata at hbxsolar.in. Asset/script srcs are
    intentionally left untouched so third-party bundles keep loading."""
    n = 0
    html, k = MS_TILE_RE.subn('<meta name="msapplication-TileImage" content="'
                              + HOME_LOGO + '">', html)
    n += k
    html, k = OEMBED_HOST_RE.subn('url=https%3A%2F%2Fhbxsolar.in', html)
    n += k
    html, k = GTAG_DOMAIN_RE.subn(r'\1hbxsolar.in\2', html)
    n += k
    return html, n


# ---------------------------------------------------------------------------
# Official brand display typography (Cinzel) — applied selectively, never as a
# blanket heading/body font. Cinzel is used only for prominent HBX-branded
# headings (.hbx-brand-heading), proprietary system names (.hbx-system-name)
# and the brand portion of mixed headlines (.hbx-brand-highlight). Body copy,
# navigation, buttons, forms, pricing and footer content keep their own fonts.
# <script>/<style> bodies (incl. JSON-LD) are protected, so SEO metadata and
# structured data are never altered. Idempotent — safe on every build.
# ---------------------------------------------------------------------------
BRAND_NAME = "HBX Solar"
SYSTEM_NAMES = ("HBX TitaniumMount\u2122 X2",
                "HBX Aegis 360\u2122",
                "HBX FutureScale")
BRAND_HEADINGS = ("HBX Solar App",)
_HEADING_RE = re.compile(r"<h([1-6])\b([^>]*)>(.*?)</h\1>", re.S | re.I)
_BRAND_SPAN_RE = re.compile(
    r'<span class="hbx-brand-(?:highlight|heading|system-name)">(.*?)</span>', re.S)
_PROTECT_RE = re.compile(
    r"<!--.*?-->|<(script|style)\b[^>]*>.*?</\1\s*>", re.I | re.S)

# Optimised font loading — Cinzel joins the single Google Fonts stylesheet
# already used site-wide (one request, two weights, display=swap) instead of a
# blocking @import. Idempotent.
BRAND_FONTS_LINK_RE = re.compile(r'<link[^>]*id="hbx-brand-fonts-css"[^>]*>')
CINZEL_FAMILY = "Cinzel:wght@600;700"
GOOGLEAPIS_PRECONNECT = ('<link rel="preconnect" href="https://fonts.googleapis.com" '
                         'crossorigin>')
GSTATIC_PRECONNECT = '<link rel="preconnect" href="https://fonts.gstatic.com"'


def _with_class(attrs, cls):
    m = re.search(r'class="([^"]*)"', attrs)
    if m:
        if cls in m.group(1).split():
            return attrs
        return attrs[:m.end(1)] + " " + cls + attrs[m.end(1):]
    return attrs + ' class="%s"' % cls


def apply_brand_typography(html):
    """Wrap/annotate only HBX-branded headings with the Cinzel classes."""
    # Legacy cleanup: unwrap any earlier wordmark spans.
    html = html.replace('<span class="hbx-brand-name">HBX Solar</span>', BRAND_NAME)

    def _repl(m):
        level, attrs, inner = m.group(1), m.group(2), m.group(3)
        text = _BRAND_SPAN_RE.sub(lambda s: s.group(1), inner)
        plain = text.strip()
        if plain in SYSTEM_NAMES:
            attrs = _with_class(attrs, "hbx-system-name")
        elif plain in BRAND_HEADINGS:
            attrs = _with_class(attrs, "hbx-brand-heading")
        elif BRAND_NAME in text:
            text = text.replace(
                BRAND_NAME, '<span class="hbx-brand-highlight">HBX Solar</span>')
        return "<h%s%s>%s</h%s>" % (level, attrs, text, level)

    store = []

    def _keep(m):
        store.append(m.group(0))
        return "\x00%d\x00" % (len(store) - 1)

    html = _PROTECT_RE.sub(_keep, html)
    html = _HEADING_RE.sub(_repl, html)
    return re.sub(r"\x00(\d+)\x00", lambda m: store[int(m.group(1))], html)


def ensure_brand_font(html):
    """Add Cinzel to the shared Google Fonts request + preconnect (idempotent)."""
    changed = 0
    if ('href="https://fonts.googleapis.com"' not in html
            and GSTATIC_PRECONNECT in html):
        html = html.replace(GSTATIC_PRECONNECT,
                            GOOGLEAPIS_PRECONNECT + "\n" + GSTATIC_PRECONNECT, 1)
        changed += 1
    m = BRAND_FONTS_LINK_RE.search(html)
    if m and "Cinzel" not in m.group(0):
        tag = m.group(0)
        new = tag.replace("&amp;display=swap",
                          "&amp;family=" + CINZEL_FAMILY + "&amp;display=swap")
        if new == tag:
            new = tag.replace("&display=swap",
                              "&family=" + CINZEL_FAMILY + "&display=swap")
        if new == tag:
            new = re.sub(r'href="([^"]*)"',
                         lambda mm: 'href="' + mm.group(1)
                         + "&amp;family=" + CINZEL_FAMILY + '"', tag, count=1)
        html = html.replace(tag, new, 1)
        changed += 1
    return html, changed

targets = sorted(set(glob.glob(os.path.join(ROOT, "**", "*.htm*"), recursive=True)))
targets = [t for t in targets if "node_modules" not in t]

# Hand-authored legal pages — keep the user's bespoke header/footer/styles/script
# exactly as written. The build must never overwrite these.
HAND_AUTHORED = {
    "privacy-policy/index.html",
    "privacy-policy/index.htm",
    "terms-and-conditions/index.html",
    "terms-and-conditions/index.htm",
    "cookie-policy/index.html",
    "cookie-policy/index.htm",
    "account-deletion/index.html",
    "account-deletion/index.htm",
}
targets = [t for t in targets
           if os.path.relpath(t, ROOT).replace("\\", "/") not in HAND_AUTHORED]

report = []
for path in targets:
    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        html = f.read()
    original = html
    notes = []
    rel = os.path.relpath(path, ROOT).replace("\\", "/")
    is_home = rel in ("index.html", "index.htm", "index-1.htm")

    # Plant Calculator is hand-authored directly in plant-calculator/index.html —
    # that file is the single source of truth. Its .htm twin is kept identical by
    # mirroring the .html variant here, so the build never rewrites (and never
    # loses) the bespoke V5.5 comparison design.
    if rel == "plant-calculator/index.htm":
        src = os.path.join(ROOT, "plant-calculator", "index.html")
        if os.path.exists(src):
            with open(src, "r", encoding="utf-8", errors="ignore") as sf:
                html = sf.read()
            notes.append("mirror")

    # Homepage body rebuild
    if is_home and '<div data-elementor-type="wp-page"' in html:
        html, n = replace_wp_body(html, HOME_BODY)
        if n:
            notes.append("body")
        html = apply_home_seo(html)
        notes.append("seo")

    # Inner-page SEO normalisation: brand-led title/description, absolute
    # canonical + Open Graph and a clean JSON-LD graph.
    if not is_home:
        section = rel.split("/")[0] if "/" in rel else ""
        if section in PAGE_SEO:
            html, n = apply_page_seo(html, section)
            if n:
                notes.append("seo")

    # Keep brand metadata on the official domain (asset/script srcs untouched).
    html, n = clean_legacy_domain(html)
    if n:
        notes.append("domain")

    # Inner page bodies — rendered through the same home-page section system so
    # About / Customer Support read exactly like the homepage.
    if rel in ("about/index.htm", "about/index.html"):
        html, n = replace_wp_body(html, ABOUT_BODY)
        if n:
            notes.append("body")
    if rel in ("support/index.htm", "support/index.html"):
        html, n = replace_wp_body(html, SUPPORT_BODY)
        if n:
            notes.append("body")
    if rel in ("services/index.htm", "services/index.html"):
        html, n = replace_wp_body(html, SERVICES_BODY)
        if n:
            notes.append("body")
    if rel in ("contact/index.htm", "contact/index.html"):
        html, n = replace_wp_body(html, CONTACT_BODY)
        if n:
            notes.append("body")
    if rel in ("solar-panel-installation-in-varanasi/index.htm",
               "solar-panel-installation-in-varanasi/index.html",
               "solar-panel-installation-in-varanasi/index-1.htm"):
        html, n = replace_wp_body(html, SOLAR_INSTALL_BODY)
        if n:
            notes.append("body")

    # Careers is a standalone document — drop its bespoke shell and render the
    # shared home-page system instead, so it no longer breaks the site layout.
    if rel == "join-hbx-solar/index.html":
        for link in ('<link rel="stylesheet" href="/join-hbx-solar/careers.css">',
                     '<link rel="stylesheet" href="/join-hbx-solar/opportunity.css">'):
            if link in html:
                html = html.replace(link, "", 1)
                notes.append("careers-css")
        if '<body class="hbx-careers">' in html:
            html = html.replace('<body class="hbx-careers">', "<body>", 1)
            notes.append("careers-body")
        html = html.replace('<a class="skip-link" href="#main">Skip to content</a>', "", 1)
        if "hbx-responsive.css" not in html:
            anchor = '<link rel="stylesheet" id="hbx-theme-css"'
            if anchor in html:
                html = html.replace(
                    anchor,
                    '<link rel="stylesheet" href="/wp-content/hbx-responsive.css?ver=20261226-responsive" media="all">\n'
                    + anchor, 1)
                notes.append("responsive-css")
        html, n = MAIN_RE.subn(lambda m: '<main id="main">' + CAREERS_BODY + "</main>", html, count=1)
        if n:
            notes.append("body")

    # Shared premium navbar — single source of truth for every page.
    if HEADER_RE.search(html):
        html, n = HEADER_RE.subn(lambda m: HEADER, html, count=1)
        if n:
            notes.append("header")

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

    # Drop the legacy Pixfort cookie notice — it reads as generic/cheap and
    # undercuts the premium brand.
    html, n = COOKIE_RE.subn("", html)
    if n:
        notes.append("cookie-banner")

    # Cache-bust the central theme file everywhere
    html, n = VER_RE.subn('hbx-theme.css?v=' + THEME_VER, html)
    if n:
        notes.append("theme-css")

    # Official brand display typography (Cinzel) — selective, heading-only.
    html2 = apply_brand_typography(html)
    if html2 != html:
        html = html2
        notes.append("brand-font")

    # Optimised Cinzel font loading on the shared Google Fonts request.
    html3, n = ensure_brand_font(html)
    if n:
        html = html3
        notes.append("brand-fonts")

    if html != original:
        with open(path, "w", encoding="utf-8") as f:
            f.write(html)
        report.append((rel, notes))

print("Updated %d files:" % len(report))
for p, notes in report:
    print("  -", p, "[" + ", ".join(notes) + "]")
