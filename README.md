# lund-adoption-website

Lund website redesign

A static, 30-page redesign of lundvt.org. It has a cinematic Higgsfield hero film, a scroll-scrubbed story film on the home page, and all of Lund's real program, giving and contact content.

```
lund-website/
├── site/                 ← deploy THIS folder
│   ├── index.html + 29 pages
│   ├── 404.html, sitemap.xml, robots.txt
│   └── assets/
│       ├── css/site.css
│       ├── js/site.js
│       ├── img/          ← filled by the download script
│       └── video/        ← filled by the download script
├── download-assets.ps1   ← Windows: pulls all images and videos into site/assets
├── download-assets.sh    ← Mac/Linux: same thing
└── build/                ← generator source (edit content here, then rebuild)
```

## 1. Download the media (once)

Every image and video already has a hosted fallback, so the site works even if you skip this step. Downloading makes the site self-contained.

- **Windows:** right-click `download-assets.ps1` → *Run with PowerShell*
  (if blocked: `powershell -ExecutionPolicy Bypass -File .\download-assets.ps1`)
- **Mac / Linux:** `bash download-assets.sh`

The script saves 45 files: 14 Higgsfield images, 2 films, 28 staff and board headshots, and the United Way logo.

## 2. Deploy the `site` folder

**Cloudflare Pages:** Workers & Pages → Create → Pages → *Upload assets* → drag in the `site` folder → Deploy. Then add your custom domain under *Custom domains*.

**Netlify:** go to app.netlify.com/drop and drag in the `site` folder.

**Vercel:** `cd site && npx vercel --prod`

**GitHub Pages:** push the contents of `site/` to a repo, then Settings → Pages → deploy from the `main` branch, root folder.

No build step is needed. Every path is relative, so the site also works from a sub-folder.

## 3. Before going live

1. **Photos.** The Higgsfield images are AI-generated. They show hands, rooms and landscapes, never faces. Swap in real Lund photography where you can. Keep the file names in `site/assets/img/` and nothing else needs to change.
2. **Newsletter form** (home page, `id="newsletter"`). Add your email provider's form `action` URL, for example Mailchimp or Constant Contact. On Netlify you can add `data-netlify="true"` instead.
3. **Contact form.** This opens the visitor's email app, addressed to info@lundvt.org. To use a form service instead, give the form an `action` and remove the handler in `assets/js/site.js`.
4. **Links that still point to the current WordPress site.** Keep these pages live or migrate them:
   - `/give/`, the donation form
   - news articles, press, publications, privacy policy, and the stock and planned-giving detail pages
   - PDFs: volunteer form, respite job description, non-identifying info request, FAC nomination, and the food and thrift directory
5. **Canonical URLs and the sitemap** assume the domain `https://lundvt.org/`. Change `lundvt.org` in `build/kit.py` and `build/build.py` if the site lives elsewhere.
6. **Dated content to check:** the First Steps fall 2026 cohort, the Dec 19, 2026 comedy show, Lund by the Lake on May 6, 2027, and the JOY Drive.

## Editing content

All copy lives in `build/pages.py` (inner pages) and `build/home_main.html` (home). Shared header, footer and components are in `build/kit.py`, and styles are in `build/base.css` and `build/extra.css`. To rebuild:

```
python3 build/build.py
```

## Tech

Plain HTML, CSS and JS. Lenis handles smooth scroll and GSAP ScrollTrigger handles the scroll animation, both loaded from CDN. Fonts are Inter Tight and Instrument Serif from Google Fonts. Visitors with reduced motion turned on get a static version.
