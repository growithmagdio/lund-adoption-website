"""Shared layout and components for the Lund site generator."""
from media import IMAGES, VIDEOS

PHONE = '<a href="tel:+18028647467">(802) 864-7467</a>'
TOLL = '<a href="tel:+18006391741">(800) 639-1741</a>'
DONATE = "https://lundvt.org/give/"


def _img_stem(name):
    return name.rsplit(".", 1)[0]


def img(name, alt="", cls="", lazy=True, extra="", sizes="(max-width: 760px) 96vw, 50vw"):
    src = IMAGES[name]
    stem = _img_stem(name)
    is_team = name.startswith("team/")
    is_logo = name == "united-way.png"
    l = ' loading="lazy" decoding="async"' if lazy else ' decoding="async" fetchpriority="high"'
    c = f' class="{cls}"' if cls else ""
    if is_team or is_logo:
        return f'<img{c} src="assets/img/{stem}.webp" data-cdn="{src}" alt="{alt}"{l}{extra}>'
    srcset = f'assets/img/{stem}-m.webp 760w, assets/img/{stem}.webp 1600w'
    return (f'<img{c} src="assets/img/{stem}.webp" srcset="{srcset}" sizes="{sizes}" '
            f'data-cdn="{src}" alt="{alt}"{l}{extra}>')


def video_sources(name):
    return (f'<source src="assets/video/{name}" type="video/mp4">'
            f'<source src="{VIDEOS[name]}" type="video/mp4">')


def arrow(text):
    return f'{text} <span class="arr">→</span>'


def btn(text, href, kind="primary", ext=False):
    t = ' target="_blank" rel="noopener"' if ext else ""
    return f'<a class="btn btn-{kind}" href="{href}"{t}>{arrow(text)}</a>'


# ---------- navigation ----------
NAV = [
    ("Get help", None, [
        ("Pregnant and need help?", "pregnant.html"),
        ("Parents seeking help", "parents.html"),
        ("Looking to adopt?", "adoption.html"),
        ("Family resources", "family-resources.html"),
    ]),
    ("Programs", None, "MEGA"),
    ("About", None, [
        ("Mission &amp; history", "about.html"),
        ("Leadership", "leadership.html"),
        ("News", "news.html"),
        ("Careers", "careers.html"),
    ]),
    ("Give", None, [
        ("Ways to give", "give.html"),
        ("In-kind donations", "in-kind.html"),
        ("JOY Drive", "joy-drive.html"),
        ("Volunteer &amp; events", "get-involved.html"),
    ]),
    ("Contact", "contact.html", None),
]

MEGA = [
    ("Adoption", "adoption.html", [
        ("Private Adoption", "private-adoption.html"),
        ("Older Child Adoption", "older-child-adoption.html"),
        ("Options Counseling", "options-counseling.html"),
        ("Ongoing Support", "ongoing-support.html"),
        ("Discovering Your Roots", "discovering-your-roots.html"),
    ]),
    ("Child &amp; Family Services", "family-services.html", [
        ("Early Childhood Education", "early-education.html"),
        ("Home Visits", "home-visits.html"),
        ("Kids-A-Part", "kids-a-part.html"),
        ("Supervised Visitation", "supervised-visitation.html"),
        ("Family Resources", "family-resources.html"),
        ("First Steps", "first-steps.html"),
    ]),
    ("Treatment", "treatment.html", [
        ("Residential Program", "residential.html"),
        ("Outpatient Treatment", "outpatient.html"),
        ("Regional Partnership Program", "regional-partnership.html"),
    ]),
]


def nav_html():
    items = []
    for label, href, sub in NAV:
        if sub is None:
            items.append(f'<li><a href="{href}">{label}</a></li>')
        elif sub == "MEGA":
            cols = "".join(
                f'<div class="mcol"><a class="mhead" href="{h}">{t} <span class="arr">→</span></a>'
                + "".join(f'<a href="{sh}">{st}</a>' for st, sh in subs) + "</div>"
                for t, h, subs in MEGA)
            items.append(f'<li class="dd"><button class="ddbtn" aria-expanded="false">{label}<i></i></button>'
                         f'<div class="menu mega">{cols}</div></li>')
        else:
            links = "".join(f'<a href="{h}">{t}</a>' for t, h in sub)
            items.append(f'<li class="dd"><button class="ddbtn" aria-expanded="false">{label}<i></i></button>'
                         f'<div class="menu">{links}</div></li>')
    mobile = []
    for t, h, subs in MEGA:
        mobile.append(f'<a class="mm-big" href="{h}">{t}</a>')
    for label, href, sub in NAV:
        if isinstance(sub, list):
            mobile += [f'<a class="mm-small" href="{h}">{t}</a>' for t, h in sub]
    mobile.append('<a class="mm-big" href="contact.html">Contact</a>')
    return f'''
<header class="nav" id="nav">
  <div class="wrap">
    <a href="index.html" class="logo" aria-label="Lund home">{LOGO_IMG}</a>
    <ul class="navlist">{"".join(items)}</ul>
    <div class="nav-cta">
      <a class="help" href="tel:+18028647467">(802) 864-7467</a>
      {btn("Donate", DONATE)}
      <button class="burger" aria-label="Open menu" id="burger"><span></span><span></span></button>
    </div>
  </div>
</header>
<div class="mobile-menu" id="mm" aria-hidden="true">
  <div class="top"><a href="index.html" class="logo" aria-label="Lund home">{LOGO_IMG}</a><button class="burger close" id="mmClose" aria-label="Close menu"><span></span><span></span></button></div>
  <nav>{"".join(mobile)}</nav>
  <div class="mm-foot">{btn("Donate now", DONATE)}<a class="mm-phone" href="tel:+18028647467">(802) 864-7467</a></div>
</div>'''


LOGO_IMG = '<img class="logo-img" src="assets/img/lund-logo.webp" alt="Lund — Hope, Opportunity, Family" width="307" height="152" decoding="async">'
LOGO_IMG_LAZY = '<img class="logo-img" src="assets/img/lund-logo.webp" alt="Lund — Hope, Opportunity, Family" width="307" height="152" loading="lazy" decoding="async">'

FOOTER = f'''
<footer>
  <div class="wrap">
    <div class="f-top">
      <div>
        <a class="logo" href="index.html" aria-label="Lund home">{LOGO_IMG_LAZY}</a>
        <p>Strengthening families so children can thrive. Hope, opportunity and family, since 1890.</p>
        <div class="socials">
          <a href="https://www.facebook.com/LundVT/" target="_blank" rel="noopener">Facebook</a>
          <a href="https://www.instagram.com/lundvt/" target="_blank" rel="noopener">Instagram</a>
          <a href="https://www.linkedin.com/company/lund-family-center" target="_blank" rel="noopener">LinkedIn</a>
          <a href="https://twitter.com/lundvt" target="_blank" rel="noopener">X / Twitter</a>
          <a href="https://www.youtube.com/user/LundVT" target="_blank" rel="noopener">YouTube</a>
        </div>
      </div>
      <div class="f-col"><h6>Programs</h6>
        <a href="adoption.html">Adoption</a>
        <a href="family-services.html">Child &amp; Family Services</a>
        <a href="treatment.html">Treatment</a>
        <a href="pregnant.html">Pregnant and need help?</a>
        <a href="parents.html">Parents seeking help</a>
        <a href="family-resources.html">Family resources</a>
      </div>
      <div class="f-col"><h6>Get involved</h6>
        <a href="{DONATE}">Donate</a>
        <a href="give.html">Ways to give</a>
        <a href="give.html#planned">Planned giving</a>
        <a href="in-kind.html">In-kind donations</a>
        <a href="joy-drive.html">JOY Drive</a>
        <a href="get-involved.html">Volunteer &amp; events</a>
      </div>
      <div class="f-col"><h6>About</h6>
        <a href="about.html">Mission &amp; history</a>
        <a href="leadership.html">Leadership</a>
        <a href="news.html">News</a>
        <a href="https://lundvt.org/about-lund/press/">Press</a>
        <a href="careers.html">Careers</a>
        <a href="https://lundvt.org/about-lund/publications-and-financial-documents/">Publications &amp; financials</a>
      </div>
    </div>
    <div class="f-contact">
      <div><b>Hoehl Family Building</b>50 Joy Drive<br>South Burlington, VT 05403</div>
      <div><b>Residential Treatment</b>76 Glen Road<br>Burlington, VT</div>
      <div><b>Call us</b>{PHONE}<br>Toll-free {TOLL}</div>
      <div><b>Write to us</b><a href="mailto:info@lundvt.org">info@lundvt.org</a><br>PO Box 4009, Burlington, VT 05406</div>
    </div>
    <div class="f-bottom">
      <div class="uw">{img("united-way.png", "United Way of Northwest Vermont")}<span>Proud partner of United Way of Northwest Vermont</span></div>
      <div class="f-links">
        <a href="https://www.cigna.com/legal/compliance/machine-readable-files" target="_blank" rel="noopener">Transparency in Coverage</a>
        <a href="https://lundvt.org/privacypolicy/">Privacy Policy</a>
        <span>© 2026 Lund</span>
      </div>
    </div>
    <div class="mega-word" aria-hidden="true">Lund</div>
  </div>
</footer>'''

HEAD_FALLBACK = """<script>document.documentElement.classList.add('js');
/* Media loads from /assets first; if a file has not been downloaded yet it falls back to its hosted copy. */
document.addEventListener('error',function(e){var t=e.target;if(t&&t.tagName==='IMG'&&t.dataset.cdn&&t.src.indexOf(t.dataset.cdn)<0){t.removeAttribute('srcset');t.src=t.dataset.cdn}},true);
</script>"""


def layout(slug, title, desc, body, home=False, og="hero-lake.png"):
    full_title = title if home else f"{title} | Lund"
    url = "index.html" if slug == "index" else f"{slug}.html"
    hero_stem = _img_stem(og)
    preload = (
        f'<link rel="preload" as="image" href="assets/img/{hero_stem}.webp" '
        f'imagesrcset="assets/img/{hero_stem}-m.webp 760w, assets/img/{hero_stem}.webp 1600w" '
        f'imagesizes="100vw" fetchpriority="high">'
    )
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{full_title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{full_title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{IMAGES[og]}">
<meta property="og:type" content="website">
<meta name="theme-color" content="#0c110f">
<link rel="canonical" href="https://lundvt.org/{'' if slug == 'index' else url}">
<link rel="icon" href="https://lundvt.org/wordpress/wp-content/uploads/2015/09/cropped-favicon1-270x270.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
{preload}
<link href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Inter+Tight:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/css/site.css">
{HEAD_FALLBACK}
</head>
<body class="{'home' if home else 'inner'}" data-page="{slug}">
<a class="skip" href="#main">Skip to content</a>
{nav_html()}
<main id="main">
{body}
</main>
{FOOTER}
<script src="assets/js/vendor/lenis.min.js" defer></script>
<script src="assets/js/vendor/gsap.min.js" defer></script>
<script src="assets/js/vendor/ScrollTrigger.min.js" defer></script>
<script src="assets/js/site.js" defer></script>
</body>
</html>
'''


# ---------- inner page components ----------
def phero(eyebrow, title, lede, image, crumbs, ctas="", alt=""):
    crumb = '<a href="index.html">Home</a>' + "".join(
        f'<span>/</span><a href="{h}">{t}</a>' if h else f'<span>/</span><b>{t}</b>' for t, h in crumbs)
    return f'''
<section class="phero">
  <div class="phero-media">{img(image, alt, lazy=False, sizes="100vw")}</div>
  <div class="wrap phero-inner">
    <nav class="crumbs" aria-label="Breadcrumb">{crumb}</nav>
    <span class="eyebrow">{eyebrow}</span>
    <h1>{title}</h1>
    <p class="sub">{lede}</p>
    {f'<div class="ctas">{ctas}</div>' if ctas else ''}
  </div>
</section>'''


def sec(inner, eyebrow="", title="", lede="", cls="", id_=""):
    i = f' id="{id_}"' if id_ else ""
    head = ""
    if eyebrow or title:
        head = (f'<span class="eyebrow">{eyebrow}</span>' if eyebrow else "") + \
               (f'<h2 class="sec rv">{title}</h2>' if title else "") + \
               (f'<p class="lede rv">{lede}</p>' if lede else "")
    return f'<section class="pad {cls}"{i}><div class="wrap">{head}{inner}</div></section>'


def split(image, html, alt="", flip=False, badge=""):
    b = f'<span class="badge">{badge}</span>' if badge else ""
    return f'''<div class="split{' flip' if flip else ''}">
  <div class="split-media rv">{img(image, alt, cls="px")}{b}</div>
  <div class="split-body rv">{html}</div>
</div>'''


def cards(items, cols=3):
    out = []
    for it in items:
        title, text, href = it["t"], it.get("p", ""), it.get("href", "#")
        tag = f'<span class="tag">{it["tag"]}</span>' if it.get("tag") else ""
        go = it.get("go", "Learn more")
        ext = ' target="_blank" rel="noopener"' if href.startswith("http") and "lundvt.org" not in href else ""
        if it.get("img"):
            out.append(f'<a class="card rv" href="{href}"{ext}><div class="media">{img(it["img"], it.get("alt", ""))}</div>'
                       f'<div class="body">{tag}<h3>{title}</h3><p>{text}</p><span class="go">{arrow(go)}</span></div></a>')
        else:
            out.append(f'<a class="tcard rv" href="{href}"{ext}>{tag}<h3>{title}</h3><p>{text}</p><span class="go">{arrow(go)}</span></a>')
    return f'<div class="cgrid c{cols}">{"".join(out)}</div>'


def steps(items):
    return '<div class="steps">' + "".join(
        f'<div class="step rv"><div class="n">{i}</div><div><h4>{t}</h4><p>{p}</p></div></div>'
        for i, (t, p) in enumerate(items, 1)) + "</div>"


def facts(items):
    return '<div class="facts">' + "".join(f'<div><b>{b}</b><span>{s}</span></div>' for b, s in items) + "</div>"


def checks(items, cols=1):
    return f'<ul class="checks c{cols}">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def contact(name, role, phone="", email="", note=""):
    lines = []
    if phone:
        tel = "".join(ch for ch in phone if ch.isdigit())
        lines.append(f'<a href="tel:+1{tel[-10:]}">{phone}</a>')
    if email:
        lines.append(f'<a href="mailto:{email}">{email}</a>')
    n = f'<p>{note}</p>' if note else ""
    return f'''<div class="ccard rv">
  <span class="eyebrow">Your contact</span>
  <h4>{name}</h4><span class="role">{role}</span>{n}
  <div class="clines">{"".join(lines)}</div>
</div>'''


def quote(text, who):
    return f'<figure class="pquote rv"><blockquote>“{text}”</blockquote><figcaption>{who}</figcaption></figure>'


def related(items, title="Keep exploring"):
    chips = "".join(f'<a href="{h}">{t} <span class="arr">→</span></a>' for t, h in items)
    return f'<section class="pad related"><div class="wrap"><span class="eyebrow">{title}</span><div class="rel-links">{chips}</div></div></section>'


def cta_band(title, text, buttons, image="farmhouse.png"):
    return f'''<section class="pad" style="padding-top:0"><div class="wrap"><div class="cta-final rv">
  {img(image, sizes="100vw")}
  <h2>{title}</h2>
  <p>{text}</p>
  <div class="ctas center">{buttons}</div>
</div></div></section>'''


HELP_BAND = cta_band('Not sure where to start? <span class="serif it">Call us.</span>',
                     "You do not need to know which program you need. Our team will listen and point you to the right person.",
                     btn("(802) 864-7467", "tel:+18028647467") + btn("Contact Lund", "contact.html", "ghost"))

GIVE_BAND = cta_band('Help a Vermont family <span class="serif it">thrive.</span>',
                     "Every gift supports children and parents across Lund's adoption, family and treatment programs.",
                     btn("Donate now", DONATE) + btn("Ways to give", "give.html", "ghost"), "lake-event.png")
