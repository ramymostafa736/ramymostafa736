"""Back of the business card: a QR code that opens the Leverage links page.

usage: python3 tools/make_card_qr.py [URL] [out_dir]
Writes, in out_dir (default print/card):
  card-back-print.pdf   90 x 50 mm card + 3 mm bleed on every side (96 x 56 mm), for the printer
  card-back.png         the same at 600 dpi
  card-back-preview.png trimmed card (90 x 50 mm) for screens and mock-ups
  qr.svg / qr.png       the QR code alone (vector, and 2000 px)
Needs: pip install qrcode pillow, and Playwright with Chromium.
"""
import json, os, subprocess, sys, qrcode
from PIL import Image

URL = "https://leverage.eg/links"   # the links page (upload links/index.html to leverage.eg/links/)
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def qr_svg(url, size_mod=None):
    q = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_H, border=0)
    q.add_data(url); q.make(fit=True)
    m = q.get_matrix(); n = len(m)
    c = n / 2; r = n * 0.13          # cleared square for the logo: ~26% of the width, safe at level H
    keep = lambda x, y: not (abs(x + .5 - c) < r and abs(y + .5 - c) < r)
    d = "".join(f"M{x},{y}h1v1h-1z" for y, row in enumerate(m) for x, v in enumerate(row) if v and keep(x, y))
    s = r * 2 - 1.2; o = c - s / 2
    logo = (f'<rect x="{o:.2f}" y="{o:.2f}" width="{s:.2f}" height="{s:.2f}" rx="{s*.24:.2f}" fill="#0F2D52"/>'
            f'<g transform="translate({o + s*.12:.2f} {o + s*.22:.2f}) scale({s*.76/545:.5f})">'
            '<polygon points="245,12 357,8 255,219 108,268" fill="#F6F4EE"/>'
            '<path d="M10 317C190 260 360 202 532 142C370 220 190 285 10 317Z" fill="#22C2BA"/>'
            '<polygon points="322,313 386,208 452,313" fill="#F6F4EE"/></g>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-2 -2 {n+4} {n+4}" shape-rendering="crispEdges"><rect x="-2" y="-2" width="{n+4}" height="{n+4}" fill="#FFFFFF"/><path d="{d}" fill="#0F2D52"/><g shape-rendering="geometricPrecision">{logo}</g></svg>'

def card(url):
    q = qr_svg(url)
    return f'''<!DOCTYPE html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@500;600;700&family=IBM+Plex+Sans+Arabic:wght@500;600&family=Lora:ital,wght@1,500&display=swap" rel="stylesheet">
<style>
@page{{size:96mm 56mm;margin:0}}
*{{box-sizing:border-box;margin:0}}
html,body{{width:96mm;height:56mm}}
body{{position:relative;overflow:hidden;font-family:Montserrat,sans-serif;color:#F6F4EE;
  background:radial-gradient(70mm 50mm at 85% 0%,#16406f,#0F2D52 55%,#0A2140);-webkit-print-color-adjust:exact;print-color-adjust:exact}}
.grid{{position:absolute;inset:0;background-image:linear-gradient(rgba(255,255,255,.045) .2mm,transparent .2mm),linear-gradient(90deg,rgba(255,255,255,.045) .2mm,transparent .2mm);background-size:6mm 6mm}}
/* trim box starts 3mm in; safe area 4mm inside the trim */
.qr{{position:absolute;left:10mm;top:9.5mm;width:30mm;height:30mm;padding:2.2mm;background:#fff;border-radius:2.6mm;box-shadow:0 1mm 3mm rgba(0,0,0,.3)}}
.qr svg{{width:100%;height:100%;display:block}}
.qr i{{position:absolute;width:5mm;height:5mm;border:.7mm solid #19A7A1}}
.qr i:nth-of-type(1){{top:-1.4mm;left:-1.4mm;border-right:0;border-bottom:0;border-radius:1.6mm 0 0 0}}
.qr i:nth-of-type(2){{top:-1.4mm;right:-1.4mm;border-left:0;border-bottom:0;border-radius:0 1.6mm 0 0}}
.qr i:nth-of-type(3){{bottom:-1.4mm;left:-1.4mm;border-right:0;border-top:0;border-radius:0 0 0 1.6mm}}
.qr i:nth-of-type(4){{bottom:-1.4mm;right:-1.4mm;border-left:0;border-top:0;border-radius:0 0 1.6mm 0}}
.r{{position:absolute;left:46mm;right:8mm;top:9.5mm}}
.wm{{display:flex;align-items:baseline;font-weight:700;font-size:6.2mm;letter-spacing:.05em;line-height:1}}
.wm svg{{height:.74em;width:.84em;margin:0 .02em}}
.by{{font:italic 500 2.7mm Lora,serif;color:#DCE4EE;margin-top:1mm}}
.scan{{margin-top:4.2mm;font-weight:700;font-size:3.1mm;color:#22C2BA}}
.scan-ar{{font:600 3.1mm "IBM Plex Sans Arabic",sans-serif;color:#22C2BA;direction:rtl;text-align:left;margin-top:.4mm}}
ul{{list-style:none;padding:0;margin-top:2.6mm;display:grid;gap:1.3mm;font-size:2.35mm;font-weight:500;color:#DCE4EE}}
li{{display:flex;align-items:center;gap:1.6mm}}
li b{{width:3.6mm;height:3.6mm;border-radius:.8mm;background:#19A7A1;display:grid;place-items:center;flex:none}}
li b svg{{width:2.3mm;height:2.3mm}}
.base{{position:absolute;left:0;right:0;bottom:0;height:11mm}}
.base svg{{width:100%;height:100%;display:block}}
</style></head><body><div class="grid"></div>
<div class="qr"><i></i><i></i><i></i><i></i>{q}</div>
<div class="r">
  <div class="wm">LEVER<svg viewBox="0 0 100 100"><polygon points="0,100 37,0 63,0 100,100 77,100 50,26 23,100" fill="#F6F4EE"/><polygon points="36,100 50,66 64,100" fill="#22C2BA"/></svg>GE</div>
  <div class="by">By Mahmoud Antar</div>
  <div class="scan">Scan to connect</div>
  <div class="scan-ar">امسح للتواصل</div>
  <ul>
    <li><b><svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.4"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.6 2.6 3.9 5.6 3.9 9s-1.3 6.4-3.9 9c-2.6-2.6-3.9-5.6-3.9-9S9.4 5.6 12 3z"/></svg></b>leverage.eg</li>
    <li><b><svg viewBox="0 0 24 24"><path fill="#fff" d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5zM3 9.75h4v11H3zM9.5 9.75h3.8v1.5h.06c.53-1 1.83-2.06 3.77-2.06 4.03 0 4.77 2.65 4.77 6.1v5.46h-4v-4.84c0-1.16-.02-2.64-1.61-2.64-1.61 0-1.86 1.26-1.86 2.56v4.92h-4z"/></svg></b>Leverage</li>
    <li><b><svg viewBox="0 0 24 24"><path fill="#fff" d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5zM3 9.75h4v11H3zM9.5 9.75h3.8v1.5h.06c.53-1 1.83-2.06 3.77-2.06 4.03 0 4.77 2.65 4.77 6.1v5.46h-4v-4.84c0-1.16-.02-2.64-1.61-2.64-1.61 0-1.86 1.26-1.86 2.56v4.92h-4z"/></svg></b>Mahmoud Antar</li>
  </ul>
</div>
<div class="base"><svg viewBox="0 0 960 110" preserveAspectRatio="none">
  <polygon points="640,110 690,52 740,110" fill="#19A7A1"/><polygon points="690,52 740,110 692,110" fill="#12807B"/>
  <path d="M-20 104C260 90 600 66 990 20C600 80 260 108 -20 112Z" fill="#22C2BA"/>
</svg></div>
</body></html>'''

def main(url, out):
    os.makedirs(out, exist_ok=True)
    svg = qr_svg(url)
    open(os.path.join(out, "qr.svg"), "w").write(svg)
    page = os.path.join(out, "_card.html"); open(page, "w").write(card(url))
    qpage = os.path.join(out, "_qr.html"); open(qpage, "w").write(f'<html><body style="margin:0">{svg.replace("<svg ", "<svg width=2000 height=2000 ", 1)}</body></html>')
    js = f'''const {{chromium}}=require("playwright");(async()=>{{const b=await chromium.launch();
const mm=96/25.4, p=await b.newPage({{viewport:{{width:Math.round(96*mm),height:Math.round(56*mm)}},deviceScaleFactor:600/96}});
await p.goto("file://"+{json.dumps(os.path.abspath(page))},{{waitUntil:"networkidle"}});await p.evaluate(()=>document.fonts.ready);
await p.screenshot({{path:{json.dumps(os.path.join(out, "card-back.png"))}}});
await p.pdf({{path:{json.dumps(os.path.join(out, "card-back-print.pdf"))},width:"96mm",height:"56mm",printBackground:true,pageRanges:"1"}});
const q=await b.newPage({{viewport:{{width:2000,height:2000}}}});await q.goto("file://"+{json.dumps(os.path.abspath(qpage))});
await q.screenshot({{path:{json.dumps(os.path.join(out, "qr.png"))}}});await b.close()}})()'''
    subprocess.run(["node", "-e", js], check=True)
    os.remove(page); os.remove(qpage)
    im = Image.open(os.path.join(out, "card-back.png")); w, h = im.size; b = round(w * 3 / 96)
    im.crop((b, b, w - b, h - b)).save(os.path.join(out, "card-back-preview.png"))

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else URL, sys.argv[2] if len(sys.argv) > 2 else os.path.join(ROOT, "print", "card"))
