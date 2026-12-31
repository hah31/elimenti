#!/usr/bin/env python3
"""Draw the two pictures anyone can reuse from the custom home builder study (CC BY 4.0).

Usage (from the repo root, after the summary JSON or the drawings change):
    python3 seo/tools/research/home_builders/pictures.py

Writes the sixteen houses and the average homepage as PNGs beside the study page, and the average homepage's
first screen for /custom-home-builder-websites/. Needs Playwright and Pillow.
"""
import functools
import http.server
import os
import threading

from PIL import Image
from playwright.sync_api import sync_playwright

from average import NOTES, window
from house import house, pieces_for, sprite
from questions import Q, ROOT, ROWS, S, asked, share, straight

OUT = os.path.join(ROOT, 'research', 'custom-home-builder-website-study')
N = f'{S["funnel"]["builders"]:,}'
SRC = f'Source: Elimenti, custom home builder website study, 2026. {N} websites, read December 31, 2026.<br>elimenti.com/research/custom-home-builder-website-study'
HEAD = '''<!doctype html><html lang="en"><head><meta charset="utf-8"><link rel="stylesheet" href="/assets/css/style.css"><style>
body { width: %dpx; margin: 0; padding: 52px 60px 40px; background: #FAF8F5; }
h1 { max-width: none; font-size: 50px; line-height: 1.08; }
.sub { margin-top: 12px; font-size: 21px; color: #6A6266; }
.src { margin-top: 30px; font-size: 16px; line-height: 1.45; color: #6A6266; }
.houses { margin: 30px 0 0; } .houses__set { gap: 24px 48px; } .houses__q { font-size: 19px; } .houses__n { font-size: 16px; } .houses__n strong { font-size: 42px; } .houses__cap { font-size: 17px; }
.avgsite { margin: 30px 0 0; grid-template-columns: 1.6fr 1fr; } .avgsite__notes li { font-size: 17px; }
</style></head><body>'''

rows = ''.join(f'<div class="houses__row"><p class="houses__cap">{cap}</p><ol class="houses__set">' + ''.join(
    f'<li class="houses__item">{house(pieces_for(share(c)))}<p class="houses__q">{Q[c][1]}</p><p class="houses__n"><strong>{share(c)}%</strong>{asked(c)} of 40 lists ask it</p></li>' for c in codes) + '</ol></div>' for cap, codes in ROWS)
PAGES = {
    'sixteen-questions-sixteen-houses.png': (1200, HEAD % 1200 + sprite() + f'''<h1>What buyers are told to ask a custom home builder, and how many builders’ websites answer</h1>
<p class="sub">Each house is as finished as the share of websites that answer the question under it.</p><div class="houses">{rows}</div><p class="src">{SRC}</p></body></html>'''),
    'average-custom-home-builder-homepage.png': (1300, HEAD % 1300 + f'''<h1>The average custom home builder’s homepage</h1>
<p class="sub">Drawn from the most common choice for each part. The company is made up.</p><div class="avgsite">{window(eager=True)}<ol class="avgsite__notes">{''.join(f'<li><b class="pin">{i}</b><span>{t}</span></li>' for i, t in enumerate(NOTES, 1))}</ol></div><p class="src">{SRC}</p></body></html>'''),
}
# The same homepage as a visitor's first screen, to sit beside a real first screen at the same size.
SCREEN = '''<!doctype html><html lang="en"><head><meta charset="utf-8"><link rel="stylesheet" href="/assets/css/style.css"><style>
body { margin: 0; width: 1440px; height: 900px; overflow: hidden; background: #fff; color: #2B2B2B; }
nav { display: flex; justify-content: space-between; align-items: center; height: 104px; padding: 0 64px; }
.logo { font: 400 30px/1.15 Georgia, "Times New Roman", serif; letter-spacing: 0.04em; } .logo small { display: block; font-size: 15px; letter-spacing: 0.3em; }
.menu { display: flex; gap: 40px; font-size: 18px; }
.hero { position: relative; box-sizing: border-box; width: 1440px; max-width: none; margin: 0; padding: 0; height: 796px; display: grid; grid-template-columns: 1fr; place-items: center; text-align: center; color: #fff; }
.hero img { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; filter: brightness(0.58); }
.hero div { position: relative; } .hero b { display: block; font: 400 82px/1.12 Georgia, "Times New Roman", serif; } .hero p { margin-top: 22px; font-size: 25px; color: #fff; }
.hero em { display: inline-block; margin-top: 40px; padding: 19px 46px; border: 2px solid #fff; font-style: normal; font-size: 19px; letter-spacing: 0.12em; }
</style></head><body><nav><span class="logo">[LAST NAME]<small>CUSTOM HOMES</small></span><span class="menu"><span>Home</span><span>About</span><span>Services</span><span>Gallery</span><span>Contact</span></span></nav>
<div class="hero"><img src="/assets/img/builders/average-homepage-1280.webp" alt=""><div><b>Building Your Dream Home</b><p>Quality craftsmanship. Attention to detail. A builder you can trust.</p><em>CONTACT US</em></div></div></body></html>'''
PAGES['first-screen'] = (1440, SCREEN)


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def do_GET(self):
        name = self.path.strip('/')
        if name in PAGES:
            body = straight(PAGES[name][1]).encode()
            self.send_response(200)
            self.send_header('Content-Type', 'text/html; charset=utf-8')
            self.send_header('Content-Length', str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        else:
            super().do_GET()


srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Quiet, directory=ROOT))
threading.Thread(target=srv.serve_forever, daemon=True).start()
with sync_playwright() as p:
    b = p.chromium.launch()
    for name, (w, _) in PAGES.items():
        g = b.new_page(viewport={'width': w, 'height': 900}, device_scale_factor=1.5)
        g.goto(f'http://127.0.0.1:{srv.server_port}/{name}', wait_until='networkidle')
        g.evaluate('document.fonts.ready')
        if name == 'first-screen':
            g.screenshot(path='/tmp/first-screen.png')
            im = Image.open('/tmp/first-screen.png').convert('RGB')
            for size in ((1200, 750), (600, 375)):
                im.resize(size, Image.LANCZOS).save(os.path.join(ROOT, 'assets', 'img', 'builders', f'average-first-screen-{size[0]}.webp'), quality=80, method=6)
            print(name, im.size)
            continue
        out = os.path.join(OUT, name)
        g.screenshot(path=out, full_page=True)
        im = Image.open(out).convert('RGB')
        im.quantize(192, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.FLOYDSTEINBERG if 'average' in name else Image.Dither.NONE).save(out, optimize=True)
        print(name, im.size, os.path.getsize(out) // 1024, 'KB')
    b.close()
srv.shutdown()
