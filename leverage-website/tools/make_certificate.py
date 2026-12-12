"""Render a Leverage certificate (PNG 300dpi + PDF) with a QR code that opens its verification page.

usage: python3 tools/make_certificate.py <out_dir>
Edit CERT below (or import render()) to make another certificate.
"""
import json, os, sys, subprocess, qrcode

SITE = "https://ramymostafa736.github.io/ramymostafa736/leverage-website/"   # QR codes open SITE + "#verify-<number>"
CERT = {
  "id": "LEV-FAFI-0147",
  "name": "Omar Khaled Mansour", "name_ar": "عمر خالد منصور",
  "program": "Financial Analysis and Financial Indicators",
  "date": "3 December 2026", "hours": "24 Training Hours", "mode": "In-class · Cairo", "sample": True,
}

def qr_svg(url, color="#0F2D52"):
    q = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_Q, border=0)
    q.add_data(url); q.make(fit=True)
    m = q.get_matrix(); n = len(m)
    d = "".join(f"M{x},{y}h1v1h-1z" for y, row in enumerate(m) for x, v in enumerate(row) if v)
    return f'<svg viewBox="0 0 {n} {n}" shape-rendering="crispEdges"><path d="{d}" fill="{color}"/></svg>'

MARK = '''<svg viewBox="0 0 545 325"><polygon points="245,12 357,8 255,219 108,268" fill="#0F2D52"/><path d="M10 317C190 260 360 202 532 142C370 220 190 285 10 317Z" fill="#19A7A1"/><polygon points="322,313 386,208 390,313" fill="#1FB8B1"/><polygon points="386,208 452,313 390,313" fill="#128A85"/></svg>'''
A = '<svg viewBox="0 0 100 100"><polygon points="0,100 37,0 63,0 100,100 77,100 50,26 23,100" fill="#0F2D52"/><polygon points="36,100 50,66 64,100" fill="#19A7A1"/></svg>'

def html(c):
    url = f"{c.get('site', SITE)}#verify-{c['id']}"
    return f'''<!DOCTYPE html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@500;600;700&family=Lora:ital,wght@1,500;1,600&family=Amiri&display=swap" rel="stylesheet">
<style>
@page{{size:297mm 210mm;margin:0}}
*{{box-sizing:border-box;margin:0}}
html,body{{width:1754px;height:1240px}}
body{{font-family:Montserrat,sans-serif;color:#0F2D52;background:#F7F5F0;position:relative;overflow:hidden;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
.tex{{position:absolute;inset:0;background:radial-gradient(1200px 700px at 50% 30%,#FBFAF6,transparent 70%),repeating-linear-gradient(115deg,rgba(15,45,82,.012) 0 2px,transparent 2px 6px)}}
.frame{{position:absolute;inset:34px;border:1.5px solid rgba(15,45,82,.14)}}
.frame::after{{content:"";position:absolute;inset:10px;border:1px solid rgba(25,167,161,.25)}}
.c{{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;padding-top:84px;text-align:center}}
.top{{display:flex;align-items:center;gap:40px}}
.lg{{display:flex;align-items:center;gap:18px}}
.lg>svg{{width:150px;height:90px}}
.wm{{text-align:left}}
.wm b{{display:flex;align-items:baseline;font-weight:700;font-size:64px;letter-spacing:.03em;line-height:1}}
.wm b svg{{height:.72em;width:.82em;margin:0 .02em}}
.wm i{{font:500 30px Lora,serif;font-style:italic;display:block;margin-top:4px}}
.sep{{width:2px;height:92px;background:#0F2D52;opacity:.5}}
.ee{{text-align:left;font-weight:500;font-size:24px;letter-spacing:.32em;line-height:1.6}}
h1{{display:flex;align-items:center;gap:36px;margin-top:56px;font-weight:700;font-size:52px;letter-spacing:.2em}}
h1::before,h1::after{{content:"";width:120px;height:3px;background:#19A7A1}}
.cap{{font-weight:500;letter-spacing:.32em;font-size:21px}}
.t1{{margin-top:34px}}
.nm{{font:600 92px/1.1 Lora,serif;font-style:italic;margin-top:30px}}
.ar{{font:40px/1.3 Amiri,serif;color:#33475F;margin-top:4px}}
.ln{{width:1000px;height:3px;background:#19A7A1;margin-top:16px}}
.t2{{margin-top:38px}}
.pg{{font-weight:700;font-size:62px;margin-top:22px;letter-spacing:-.005em}}
.meta{{margin-top:18px;font-size:22px;font-weight:500;color:#4A5C74;letter-spacing:.04em}}
.meta span{{color:#19A7A1;margin:0 14px}}
.row{{position:absolute;left:150px;right:150px;bottom:206px;display:flex;align-items:flex-end;justify-content:space-between}}
.f{{display:flex;flex-direction:column;align-items:center;min-width:300px}}
.f .v{{font-weight:600;font-size:27px;height:62px;display:flex;align-items:flex-end;padding-bottom:10px}}
.f .v.sig svg{{width:270px;height:86px}}
.f .u{{width:100%;height:2px;background:#0F2D52;opacity:.55}}
.f .k{{margin-top:12px;font-size:19px;letter-spacing:.18em;font-weight:500}}
.f .k2{{font:italic 500 19px Lora,serif;margin-top:4px;color:#4A5C74}}
.vs{{width:2px;height:100px;background:#0F2D52;opacity:.25;align-self:center}}
.vda{{display:flex;align-items:center;gap:18px;text-align:left;font-weight:700;font-size:26px;line-height:1.25}}
.vda svg{{width:84px;height:84px}}
.vda .adv{{display:inline-block;background:#19A7A1;color:#fff;padding:2px 14px;transform:skewX(-10deg);margin-top:4px}}
.qr{{position:relative;width:200px;height:200px;padding:20px;background:#fff}}
.qr svg{{width:100%;height:100%}}
.qr i{{position:absolute;width:38px;height:38px;border:5px solid #19A7A1}}
.qr i:nth-child(1){{top:0;left:0;border-right:0;border-bottom:0;border-radius:10px 0 0 0}}
.qr i:nth-child(2){{top:0;right:0;border-left:0;border-bottom:0;border-radius:0 10px 0 0}}
.qr i:nth-child(3){{bottom:0;left:0;border-right:0;border-top:0;border-radius:0 0 0 10px}}
.qr i:nth-child(4){{bottom:0;right:0;border-left:0;border-top:0;border-radius:0 0 10px 0}}
.qrl{{font-size:15px;letter-spacing:.18em;margin-top:10px;font-weight:600;color:#12807B;text-align:center}}
.base{{position:absolute;left:0;right:0;bottom:0;height:240px}}
.base svg{{width:100%;height:100%}}
.spec{{position:absolute;right:70px;bottom:22px;font-size:14px;letter-spacing:.2em;color:rgba(255,255,255,.55);font-weight:600}}
</style></head><body>
<div class="tex"></div><div class="frame"></div>
<div class="c">
  <div class="top">
    <div class="lg">{MARK}<div class="wm"><b>LEVER{A}GE</b><i>By Mahmoud Antar</i></div></div>
    <div class="sep"></div><div class="ee">EXECUTIVE<br>EDUCATION</div>
  </div>
  <h1>CERTIFICATE OF COMPLETION</h1>
  <p class="cap t1">THIS IS TO CERTIFY THAT</p>
  <p class="nm">{c["name"]}</p>
  <p class="ar" dir="rtl">{c["name_ar"]}</p>
  <div class="ln"></div>
  <p class="cap t2">HAS SUCCESSFULLY COMPLETED THE TRAINING PROGRAM</p>
  <p class="pg">{c["program"]}</p>
  <p class="meta">{c["hours"]}<span>•</span>{c["mode"]}</p>
</div>
<div class="row">
  <div class="f"><div class="v sig"><svg viewBox="0 0 270 86"><path d="M12 62c18-4 30-30 44-46 6-7 10-4 6 6-6 16-14 34-8 40 6 5 18-14 26-26 4-6 8-4 6 3-3 10-2 20 6 18 12-3 22-26 34-28 7-1 4 12 10 13 10 2 24-14 36-16 12-2 8 10 20 8 14-2 34-8 56-12" fill="none" stroke="#0F2D52" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/><path d="M40 72c40-6 90-10 150-12" fill="none" stroke="#0F2D52" stroke-width="2" stroke-linecap="round" opacity=".6"/></svg></div><div class="u"></div><p class="k">PROGRAM DIRECTOR</p><p class="k2">Mahmoud Antar</p></div>
  <div class="vs"></div>
  <div class="f"><div class="v">{c["date"]}</div><div class="u"></div><p class="k">DATE</p><p class="k2">&nbsp;</p></div>
  <div class="vs"></div>
  <div class="f"><div class="v">{c["id"]}</div><div class="u"></div><p class="k">CERTIFICATE NO.</p><p class="k2">&nbsp;</p></div>
  <div class="vs"></div>
  <div class="vda"><svg viewBox="0 0 84 84" fill="none" stroke="#19A7A1" stroke-width="4" stroke-linejoin="round"><path d="M42 12 74 28 42 44 10 28Z"/><path d="M10 42 42 58 74 42"/><path d="M10 56 42 72 74 56"/></svg><div>VERIFY.<br>DOWNLOAD.<br><span class="adv">ADVANCE.</span></div></div>
  <div><div class="qr"><i></i><i></i><i></i><i></i>{qr_svg(url)}</div><p class="qrl">SCAN TO VERIFY</p></div>
</div>
<div class="base"><svg viewBox="0 0 1754 240" preserveAspectRatio="none">
  <defs><linearGradient id="g" x1="0" x2="1"><stop offset="0" stop-color="#0F2D52"/><stop offset=".55" stop-color="#12586F"/><stop offset="1" stop-color="#19A7A1"/></linearGradient>
  <linearGradient id="s" x1="0" x2="1"><stop offset="0" stop-color="#E9E5DB"/><stop offset="1" stop-color="#F3F0E8"/></linearGradient></defs>
  <polygon points="0,160 1754,30 1754,52 0,184" fill="url(#s)"/>
  <polygon points="0,184 1754,52 1754,64 0,200" fill="#DCD6C8"/>
  <polygon points="0,200 1754,64 1754,74 0,210" fill="#22C2BA"/>
  <polygon points="0,222 1754,188 1754,240 0,240" fill="url(#g)"/>
  <polygon points="1236,200 1300,111 1302,200" fill="#22C2BA"/><polygon points="1300,111 1364,200 1302,200" fill="#12807B"/>
</svg>{'<p class="spec">SPECIMEN</p>' if c.get('sample') else ''}</div>
</body></html>'''

def render(c, out):
    os.makedirs(out, exist_ok=True)
    p = os.path.join(out, c["id"] + ".html")
    open(p, "w").write(html(c))
    js = f'''const {{chromium}}=require("playwright");(async()=>{{const b=await chromium.launch();
const pg=await b.newPage({{viewport:{{width:1754,height:1240}},deviceScaleFactor:2}});
await pg.goto("file://{os.path.abspath(p)}",{{waitUntil:"networkidle"}});await pg.evaluate(()=>document.fonts.ready);
await pg.screenshot({{path:{json.dumps(os.path.join(out, c["id"] + ".png"))}}});
await pg.pdf({{path:{json.dumps(os.path.join(out, c["id"] + ".pdf"))},width:"297mm",height:"210mm",printBackground:true,pageRanges:"1"}});
await b.close()}})()'''
    subprocess.run(["node", "-e", js], check=True)
    os.remove(p)

if __name__ == "__main__":
    render(CERT, sys.argv[1] if len(sys.argv) > 1 else "out")
