# -*- coding: utf-8 -*-
"""HBX Solar V4.0 — replace the shared header across every mirrored page."""
import glob
import os
import re

ROOT = os.path.dirname(os.path.abspath(__file__))
CSS_VER = "20261227v5"

ICON = ('<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
        'stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
        '<path d="M4 12h10M10 6l6 6-6 6"/></svg>')
CHEV = ('<svg class="hbx-chev" width="13" height="13" viewBox="0 0 16 16" fill="none" '
        'stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" '
        'aria-hidden="true"><path d="M4 6l4 4 4-4"/></svg>')


def link(href, title, desc=""):
    small = '<small>%s</small>' % desc if desc else ""
    return '<a href="%s">%s<span>%s%s</span></a>' % (href, ICON, title, small)


SOLUTIONS = [
    ("Residential Solar", "Rooftop systems engineered for modern homes"),
    ("Commercial Solar", "Scaled to your business electricity demand"),
    ("Industrial Solar", "High-capacity systems for manufacturing"),
    ("On-Grid Solar", "Grid-connected for maximum savings"),
    ("Hybrid Solar", "Solar + battery backup with grid connection"),
    ("Off-Grid Solar", "Reliable standalone power, anywhere"),
    ("Solar for Atta Chakki", "Purpose-built for flour mill loads"),
    ("Battery Energy Storage", "Lithium storage for round-the-clock energy"),
]

TECHNOLOGY = [
    ("HBX TitaniumMount\u2122", "Precision-engineered mounting structures"),
    ("Solar Panel Technology", "High-efficiency modules from leading brands"),
    ("Intelligent Inverters", "Smart conversion and monitoring"),
    ("Lithium Energy Storage", "Safe, long-life battery systems"),
    ("Electrical Safety & Protection", "Protection and surge safeguards"),
]

sol_items = "".join(link("/services/", t, d) for t, d in SOLUTIONS)
tech_items = "".join(link("/#technology", t, d) for t, d in TECHNOLOGY)

NEW_HEADER = """<header class="hbx-header" aria-label="Site header">
<link rel="stylesheet" href="/wp-content/hbx-header.css?v={ver}">
<div class="hbx-header__inner">
<a class="hbx-header__brand" href="/" aria-label="HBX Solar home"><img src="/wp-content/uploads/2026/01/hbxsolar-navyblue-silver-logo-png.png" width="128" height="64" alt="HBX Solar" fetchpriority="high"></a>
<button class="hbx-header__toggle" type="button" aria-label="Open navigation" aria-expanded="false" aria-controls="hbx-header-menu"><span></span><span></span></button>
<nav class="hbx-header__nav" id="hbx-header-menu" aria-label="Main navigation">
<ul class="hbx-header__links">
<li><a href="/">Home</a></li>
<li class="hbx-has-mega"><a href="/services/">Solar Solutions {chev}</a>
<div class="hbx-mega" role="region" aria-label="Solar Solutions">
<div class="hbx-mega__grid">
<div class="hbx-mega__col"><h5>By Segment</h5>{sol_seg}</div>
<div class="hbx-mega__col"><h5>By System</h5>{sol_sys}</div>
</div>
</div>
</li>
<li class="hbx-has-mega"><a href="/#technology">Technology {chev}</a>
<div class="hbx-mega" role="region" aria-label="Technology">
<div class="hbx-mega__grid"><div class="hbx-mega__col"><h5>Platform &amp; Components</h5>{tech}</div></div>
</div>
</li>
<li><a href="/about/">About HBX Solar</a></li>
<li><a href="/support/">Customer Support</a></li>
<li><a href="/join-hbx-solar/">Careers</a></li>
</ul>
<div class="hbx-header__cta">
<a class="hbx-header__call" href="/contact/">Get Free Consultation</a>
</div>
</nav>
</div>
<script src="/wp-content/hbx-header.js?v={ver}" defer></script>
</header>""".format(
    ver=CSS_VER,
    chev=CHEV,
    sol_seg="".join(link("/services/", t, d) for t, d in SOLUTIONS[:3]),
    sol_sys="".join(link("/services/", t, d) for t, d in SOLUTIONS[3:]),
    tech=tech_items,
)

HEADER_RE = re.compile(r'<header class="hbx-header".*?</header>', re.S)

targets = sorted(set(glob.glob(os.path.join(ROOT, "**", "*.htm*"), recursive=True)))
targets = [t for t in targets if "node_modules" not in t and "\\s\\" not in t]

changed = []
for path in targets:
    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        html = f.read()
    if '<header class="hbx-header"' not in html:
        continue
    new_html, n = HEADER_RE.subn(lambda m: NEW_HEADER, html, count=1)
    if n and new_html != html:
        with open(path, "w", encoding="utf-8") as f:
            f.write(new_html)
        changed.append(os.path.relpath(path, ROOT))

print("Updated headers in %d files:" % len(changed))
for c in changed:
    print("  -", c)
