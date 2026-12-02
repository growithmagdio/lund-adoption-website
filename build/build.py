"""Generate the full Lund static site into the parent folder.  Run: python3 build/build.py"""
import os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from media import IMAGES, VIDEOS, LEADERS, BOARD, team_file, WP
from kit import layout, img
from pages import P

B = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(os.path.dirname(B), "site")
os.makedirs(ROOT, exist_ok=True)

# ---------- CSS / JS ----------
def min_css(css):
    css = re.sub(r'/\*.*?\*/', '', css, flags=re.S)
    css = re.sub(r'\s+', ' ', css)
    css = re.sub(r'\s*([{;,}])\s*', r'\1', css)
    css = re.sub(r':\s+', ':', css)
    return css.replace(';}', '}').strip()


base = open(os.path.join(B, "base.css")).read().replace(".mega{", ".mega-word{")
extra = open(os.path.join(B, "extra.css")).read()
extra = extra.replace(".menu a{", ".nav .menu a{").replace(".menu a:hover{", ".nav .menu a:hover{")
os.makedirs(os.path.join(ROOT, "assets/css"), exist_ok=True)
os.makedirs(os.path.join(ROOT, "assets/js"), exist_ok=True)
open(os.path.join(ROOT, "assets/css/site.css"), "w").write(min_css(base + extra))
open(os.path.join(ROOT, "assets/js/site.js"), "w").write(open(os.path.join(B, "site.js")).read())

# ---------- home ----------
home = open(os.path.join(B, "home_main.html")).read()
home = home.replace('poster="assets/hero-lake.png"', 'poster="assets/img/hero-lake.webp"')
by_url = {v: k for k, v in IMAGES.items()}
home = re.sub(r'<span style="background-image:url\(([^)]+)\)"></span>',
              lambda m: f'<span>{img(by_url[m.group(1)], sizes="40px")}</span>', home)

def _home_img(m):
    tag = m.group(0)
    name = m.group(1)
    cls_m = re.search(r'class="([^"]*)"', tag)
    alt_m = re.search(r'alt="([^"]*)"', tag)
    cls = cls_m.group(1) if cls_m else ""
    alt = alt_m.group(1) if alt_m else ""
    lazy = cls != "poster"
    sizes = "100vw" if cls == "poster" else "(max-width: 760px) 96vw, 50vw"
    out = img(name, alt=alt, cls=cls, lazy=lazy, sizes=sizes)
    return out.replace(' fetchpriority="high"', '') if cls == "poster" else out

home = re.sub(r'<img\b[^>]*\bsrc="assets/([\w-]+\.png)"[^>]*>', _home_img, home)
home = re.sub(r'<img loading="lazy" src="(https://lundvt\.org/wordpress/wp-content/uploads/[^"]+)" alt="([^"]*)">',
              lambda m: img(by_url[m.group(1)], m.group(2)) if m.group(1) in by_url else m.group(0), home)
home = home.replace('<form class="form" onsubmit="event.preventDefault();this.querySelector(\'button\').textContent=\'Thank you ✓\'">',
                    '<form class="form" id="newsletter" name="newsletter">')

LINKS = {
    "https://lundvt.org/adoption/private-adoption/": "private-adoption.html",
    "https://lundvt.org/adoption/older-child-adoption/": "older-child-adoption.html",
    "https://lundvt.org/adoption/options-counseling/": "options-counseling.html",
    "https://lundvt.org/adoption/ongoing-support/": "ongoing-support.html",
    "https://lundvt.org/adoption/discovering-your-roots/": "discovering-your-roots.html",
    "https://lundvt.org/adoption/": "adoption.html",
    "https://lundvt.org/child-and-family-services/early-childhood-education-program/": "early-education.html",
    "https://lundvt.org/child-and-family-services/home-visits/": "home-visits.html",
    "https://lundvt.org/child-and-family-services/kids-a-part/": "kids-a-part.html",
    "https://lundvt.org/child-and-family-services/supervised-visitation-exchange/": "supervised-visitation.html",
    "https://lundvt.org/child-and-family-services/family-resources-2/": "family-resources.html",
    "https://lundvt.org/first-steps-early-childhood-workforce-development-program/": "first-steps.html",
    "https://lundvt.org/child-and-family-services/": "family-services.html",
    "https://lundvt.org/treatment/residential-program/": "residential.html",
    "https://lundvt.org/treatment/outpatient-treatment-services/": "outpatient.html",
    "https://lundvt.org/treatment/regional-partnership-program/": "regional-partnership.html",
    "https://lundvt.org/treatment/": "treatment.html",
    "https://lundvt.org/pregnant-and-need-help/": "pregnant.html",
    "https://lundvt.org/are-you-are-parent-looking-for-help/": "parents.html",
    "https://lundvt.org/looking-to-adopt-a-child/": "adoption.html",
    "https://lundvt.org/want-to-donate-or-volunteer/": "get-involved.html",
    "https://lundvt.org/ways-to-give/planned-giving-2/": "give.html#planned",
    "https://lundvt.org/ways-to-give/in-kind-donations/": "in-kind.html",
    "https://lundvt.org/ways-to-give/holiday-giving/": "joy-drive.html",
    "https://lundvt.org/ways-to-give/": "give.html",
    "https://lundvt.org/get-involved/volunteers-internships/": "get-involved.html#volunteer",
    "https://lundvt.org/get-involved/fundraising-events/": "get-involved.html#events",
    "https://lundvt.org/get-involved/": "get-involved.html",
    "https://lundvt.org/about-lund/our-mission-history/": "about.html",
    "https://lundvt.org/about-lund/our-leadership/": "leadership.html",
    "https://lundvt.org/about-lund/employment/": "careers.html",
    "https://lundvt.org/category/news/": "news.html",
    "https://lundvt.org/contact/": "contact.html",
}
for k in sorted(LINKS, key=len, reverse=True):
    home = home.replace(f'href="{k}"', f'href="{LINKS[k]}"')
home = home.replace('<a class="link" href="news.html">More news →</a>', '<a class="link" href="news.html">All news →</a>')
home = home.replace('<a class="link" href="careers.html">Join our team →</a>', '<a class="link" href="leadership.html">Full leadership &amp; board →</a>')

pages = {"index": ("Lund | Strengthening families. Helping children thrive.",
                   "Since 1890, Lund has helped Vermont families through adoption, early childhood and family services, and family-centered treatment.",
                   home, "hero-lake.png")}
pages.update(P)

for slug, (title, desc, body, og) in pages.items():
    html = layout(slug, title, desc, body, home=(slug == "index"), og=og)
    open(os.path.join(ROOT, f"{slug}.html"), "w").write(html)

# ---------- sitemap / robots ----------
urls = "".join(f"<url><loc>https://lundvt.org/{'' if s == 'index' else s + '.html'}</loc></url>" for s in pages if s != "404")
open(os.path.join(ROOT, "sitemap.xml"), "w").write(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
open(os.path.join(ROOT, "robots.txt"), "w").write("User-agent: *\nAllow: /\nSitemap: https://lundvt.org/sitemap.xml\n")

# ---------- asset download scripts ----------
files = [(f"site/assets/img/{k}", v) for k, v in IMAGES.items()] + [(f"site/assets/video/{k}", v) for k, v in VIDEOS.items()]
TOP = os.path.dirname(B)
sh = ["#!/usr/bin/env bash", "# Downloads every image and video into ./assets so the site no longer depends on hosted copies.",
      'cd "$(dirname "$0")"', "mkdir -p site/assets/img/team site/assets/video", "set -e"]
sh += [f'curl -fsSL -o "{p}" "{u}" && echo "ok  {p}"' for p, u in files]
sh.append('echo "Done: all media saved in ./site/assets"')
open(os.path.join(TOP, "download-assets.sh"), "w").write("\n".join(sh) + "\n")
os.chmod(os.path.join(TOP, "download-assets.sh"), 0o755)
ps = ["# Downloads every image and video into .\\assets (Windows PowerShell).",
      "Set-Location -Path $PSScriptRoot", "New-Item -ItemType Directory -Force -Path site\\assets\\img\\team, site\\assets\\video | Out-Null",
      "$ProgressPreference = 'SilentlyContinue'"]
ps += [f'Invoke-WebRequest -Uri "{u}" -OutFile "{p.replace("/", chr(92))}"; Write-Host "ok  {p}"' for p, u in files]
ps.append('Write-Host "Done: all media saved in .\\site\\assets"')
open(os.path.join(TOP, "download-assets.ps1"), "w").write("\r\n".join(ps) + "\r\n")

print(f"built {len(pages)} pages, {len(files)} media files listed")
