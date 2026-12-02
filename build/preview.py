"""Bundle every page into one self-contained preview file (media loads from the hosted copies)."""
import os, re, json, glob, sys, base64
B = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, B)
from media import IMAGES
SITE = os.path.join(os.path.dirname(B), "site")
css = open(f"{SITE}/assets/css/site.css").read()
js64 = base64.b64encode(open(f"{SITE}/assets/js/site.js").read().encode()).decode()
router = """<script>
document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a');if(!a)return;var h=a.getAttribute('href')||'';
if(/^[\\w-]+\\.html(#.*)?$/.test(h)){e.preventDefault();parent.postMessage({lundNav:h},'*');}
else if(/^https?:/.test(h)){a.setAttribute('target','_blank');a.setAttribute('rel','noopener');}},true);
</script>"""
pages = {}
for f in sorted(glob.glob(f"{SITE}/*.html")):
    s = open(f).read()
    s = s.replace('<link rel="stylesheet" href="assets/css/site.css">', f"<style>{css}</style>")
    s = s.replace('<script src="assets/js/site.js" defer></script>', f'<script defer src="data:text/javascript;base64,{js64}"></script>')
    s = re.sub(r'src="assets/img/[^"]+" data-cdn="([^"]+)"', r'src="\1"', s)
    s = re.sub(r'poster="assets/img/([^"]+)"', lambda m: f'poster="{IMAGES[m.group(1)]}"', s)
    s = re.sub(r'<source src="assets/video/[^"]+" type="video/mp4">', "", s)
    pages[os.path.basename(f)[:-5]] = s.replace("</head>", router + "</head>")
data = json.dumps(pages).replace("</", "<\\/")
order = ["index","adoption","private-adoption","older-child-adoption","options-counseling","ongoing-support","discovering-your-roots","family-services","early-education","home-visits","kids-a-part","supervised-visitation","family-resources","first-steps","treatment","residential","outpatient","regional-partnership","pregnant","parents","give","in-kind","joy-drive","get-involved","about","leadership","careers","news","contact","404"]
shell = """<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Lund website preview</title>
<style>html,body{margin:0;height:100%;background:#0c110f}iframe{border:0;width:100%;height:100%;display:block}
#bar{position:fixed;left:50%;bottom:14px;transform:translateX(-50%);z-index:9;display:flex;gap:6px;align-items:center;background:rgba(17,24,20,.92);border:1px solid rgba(243,238,228,.16);padding:6px 6px 6px 14px;border-radius:999px;font:500 13px system-ui,sans-serif;color:#a9b2ab}
#bar select{background:#1c2621;color:#f3eee4;border:1px solid rgba(243,238,228,.16);border-radius:999px;padding:7px 10px;font:inherit}
#bar button{background:#f2a55e;color:#1a120a;border:0;border-radius:999px;padding:7px 12px;font:600 13px system-ui;cursor:pointer}</style></head>
<body><iframe id="f" title="Lund website preview" allow="autoplay"></iframe><div id="bar">Preview <select id="sel"></select><button id="back" title="Back">←</button></div>
<script>var P=__DATA__,ORDER=__ORDER__;
var f=document.getElementById('f'),sel=document.getElementById('sel'),hist=[];
ORDER.forEach(function(s){var o=document.createElement('option');o.value=s;o.textContent=s==='index'?'Home':s.replace(/-/g,' ');sel.appendChild(o)});
function go(href,push){var p=href.split('#'),slug=p[0].replace('.html','')||'index';if(!P[slug])return;
 if(push!==false)hist.push(sel.value);sel.value=slug;var html=P[slug];
 if(p[1])html=html.replace('</body>','<script>addEventListener("load",function(){setTimeout(function(){var e=document.getElementById("'+p[1]+'");e&&e.scrollIntoView()},300)})<\\/script></body>');
 f.srcdoc=html;}
addEventListener('message',function(e){if(e.data&&e.data.lundNav)go(e.data.lundNav)});
sel.onchange=function(){go(sel.value+'.html')};document.getElementById('back').onclick=function(){if(hist.length)go(hist.pop()+'.html',false)};
go('index.html',false);</script></body></html>""".replace("__DATA__", data).replace("__ORDER__", json.dumps(order))
out = os.path.join(os.path.dirname(B), "lund-preview.html")
open(out, "w").write(shell)
print("preview:", out, len(shell)//1024, "KB")
