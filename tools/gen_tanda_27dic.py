# Tanda 27/12: lunes 28/12 (Día de los Inocentes) caso real lanchas en el Paraná, 3 placas ilustradas
import os
from playwright.sync_api import sync_playwright
from PIL import Image

ROOT = os.path.abspath(os.path.dirname(__file__) + '/..')
A = f'file://{ROOT}/assets'
TMP = f'{ROOT}/2026-12/_tmp'
os.makedirs(TMP, exist_ok=True)
F = '/usr/share/fonts/truetype/google-fonts'

CSS = f'''@font-face{{font-family:P;src:url({F}/Poppins-Bold.ttf);font-weight:700}}
@font-face{{font-family:P;src:url({F}/Poppins-Medium.ttf);font-weight:500}}
*{{box-sizing:border-box}}body{{margin:0;width:1080px;height:1350px;font-family:P,'Noto Color Emoji';overflow:hidden;position:relative;background:#0F2A33;color:#fff}}
.t{{position:absolute;left:80px;right:80px;z-index:3}}
h1{{font-weight:700;font-size:84px;line-height:1.04;margin:22px 0 16px}}
p{{font-weight:500;font-size:36px;margin:0;line-height:1.35}}
.mk{{position:absolute;left:60px;bottom:44px;z-index:5}}.mk img{{height:62px;display:block}}
.mkc{{position:absolute;left:60px;bottom:40px;z-index:5}}.mkc img{{height:70px;display:block}}
.pg{{position:absolute;right:60px;bottom:58px;font-weight:500;font-size:26px;z-index:5}}
.tag{{position:absolute;white-space:nowrap;background:#fff;color:#0F2A33;border-radius:20px;padding:12px 22px;font-weight:700;font-size:28px;box-shadow:0 16px 34px rgba(0,0,0,.22);z-index:4}}
.tag small{{display:block;font-weight:500;font-size:22px;color:#14918F}}
'''
LOGO_W = f'<div class="mk"><img src="{A}/logos/logo_blanco.png"></div>'
LOGO_C = f'<div class="mkc"><img src="{A}/logos/logo_color.png"></div>'

def boat(x, y, s=1.0, c='#fff'):
    return f'''<g transform="translate({x},{y}) scale({s})">
<path d="M-150 30 C -60 60, 60 60, 150 30" fill="none" stroke="#fff" stroke-width="8" opacity=".55" stroke-linecap="round"/>
<path d="M-200 50 C -120 80, -40 80, 20 64" fill="none" stroke="#fff" stroke-width="6" opacity=".4" stroke-linecap="round"/>
<path d="M-110 0 L120 0 L80 40 L-90 40Z" fill="{c}"/>
<path d="M-110 0 L120 0 L112 10 L-104 10Z" fill="#0F2A33" opacity=".15"/>
<path d="M-40 0 L-20 -44 L50 -44 L70 0Z" fill="#1EBDBA"/>
<path d="M-10 -38 L40 -38 L52 -8 L-20 -8Z" fill="#BFF1F0"/>
</g>'''

pages = {
 'lanchas-parana': {
  1: f'''<svg width="1080" height="1350" style="position:absolute;inset:0">
<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7FD3F0"/><stop offset="1" stop-color="#D9F3FB"/></linearGradient>
<linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2E9FB8"/><stop offset="1" stop-color="#1A6F86"/></linearGradient></defs>
<rect width="1080" height="1350" fill="url(#sky)"/>
<circle cx="880" cy="640" r="70" fill="#FFD35C"/>
<path d="M0 820 C 120 790, 260 800, 360 780 C 470 760, 560 790, 700 775 C 840 760, 960 790, 1080 770 L1080 860 L0 860Z" fill="#5E9E48"/>
<g fill="#3F7F33"><circle cx="90" cy="800" r="40"/><circle cx="150" cy="790" r="34"/><circle cx="420" cy="780" r="38"/><circle cx="480" cy="790" r="28"/><circle cx="760" cy="775" r="36"/><circle cx="1000" cy="778" r="42"/></g>
<rect y="840" width="1080" height="510" fill="url(#w)"/>
<path d="M60 900 h120 M300 940 h90 M700 910 h140 M880 980 h100 M120 1060 h110 M620 1200 h130 M880 1150 h90" stroke="#fff" stroke-width="6" stroke-linecap="round" opacity=".45"/>
{boat(560, 1040, 1.25)}
</svg>
<img src="{A}/logos/pin.png" style="position:absolute;left:575px;top:820px;width:120px;filter:drop-shadow(0 10px 14px rgba(0,0,0,.3));z-index:3">
<div class="t" style="top:80px;color:#0F2A33">
<div style="display:inline-block;background:#0F2A33;color:#fff;border-radius:18px;padding:10px 22px;font-weight:700;font-size:30px">28 de diciembre · Día de los Inocentes</div>
<h1 style="margin:28px 0 16px;font-size:80px">Le pusimos GPS a lanchas en el río Paraná. 🚤</h1>
<p style="font-size:38px">Y no, no es una inocentada.</p></div>
<div style="position:absolute;left:0;right:0;bottom:0;height:150px;background:linear-gradient(180deg,rgba(15,42,51,0),rgba(15,42,51,.7));z-index:2"></div>
{LOGO_W}<div class="pg" style="color:#fff">1/3 →</div>''',
  2: f'''<svg width="1080" height="1350" style="position:absolute;inset:0">
<rect width="1080" height="1350" fill="#E8F3E1"/>
<g fill="#CFE5C2"><ellipse cx="200" cy="520" rx="160" ry="70"/><ellipse cx="880" cy="1180" rx="190" ry="80"/></g>
<path d="M760 380 C 600 560, 820 700, 600 860 S 300 1000, 420 1350 L 700 1350 C 560 1050, 860 980, 900 820 S 820 560, 1080 420 L1080 380Z" fill="#7CCBE0"/>
<path d="M760 380 C 600 560, 820 700, 600 860 S 300 1000, 420 1350" fill="none" stroke="#5BB4CC" stroke-width="6"/>
<g fill="#A9D594" stroke="#8CC276" stroke-width="4"><ellipse cx="770" cy="640" rx="56" ry="26" transform="rotate(-40 770 640)"/><ellipse cx="600" cy="1040" rx="70" ry="28" transform="rotate(-60 600 1040)"/><ellipse cx="820" cy="900" rx="38" ry="18"/></g>
<path d="M0 760 C 200 740, 380 800, 560 790" fill="none" stroke="#fff" stroke-width="22" stroke-linecap="round"/>
<path d="M0 1120 C 160 1100, 300 1150, 470 1140" fill="none" stroke="#fff" stroke-width="18" stroke-linecap="round"/>
<g fill="none" stroke="#14918F" stroke-width="7" stroke-dasharray="4 16" stroke-linecap="round">
<path d="M900 470 C 820 540, 760 600, 790 700"/><path d="M560 1290 C 520 1180, 560 1100, 640 980"/></g>
</svg>
<img src="{A}/logos/pin.png" style="position:absolute;left:740px;top:600px;width:110px;filter:drop-shadow(0 10px 14px rgba(0,0,0,.3))">
<img src="{A}/logos/pin.png" style="position:absolute;left:600px;top:850px;width:110px;filter:drop-shadow(0 10px 14px rgba(0,0,0,.3))">
<img src="{A}/logos/pin.png" style="position:absolute;left:590px;top:1140px;width:110px;filter:drop-shadow(0 10px 14px rgba(0,0,0,.3))">
<div class="tag" style="left:520px;top:520px">🚤 Lancha 1<small>Navegando</small></div>
<div class="tag" style="left:330px;top:870px">🚤 Lancha 2<small>Visto hace instantes</small></div>
<div class="tag" style="left:330px;top:1140px">🚤 Lancha 3<small>Navegando</small></div>
<div class="t" style="top:80px;color:#0F2A33"><div style="font-weight:700;font-size:44px;color:#14918F">En el mapa:</div>
<h1 style="margin:6px 0 18px;font-size:74px">Cada lancha,<br>en tiempo real.</h1>
<p style="font-size:34px">Dónde está, si se está moviendo<br>y por dónde anduvo.</p></div>
{LOGO_C}<div class="pg" style="color:#0F2A33">2/3 →</div>''',
  3: f'''<div style="position:absolute;inset:0;background:radial-gradient(circle at 80% 15%,#1EBDBA55,transparent 45%),linear-gradient(160deg,#0F2A33,#12414D)"></div>
<div class="t" style="top:200px">
<div style="font-size:120px;line-height:1">🚗 🚚 🚤</div>
<h1 style="font-size:82px;margin-top:44px">Autos, flotas, equipos… y lanchas.</h1>
<p style="font-size:42px;color:#CFEDEC;margin-top:10px">Si se mueve, le ponemos<br><span style="color:#3FD6D2;font-weight:700">GPS Fácil.</span></p>
<div style="margin-top:70px;display:inline-block;background:#1EBDBA;color:#0F2A33;border-radius:26px;padding:22px 34px;font-weight:700;font-size:38px">Sin contrato ni permanencia · Consultanos</div>
<p style="margin-top:40px;font-size:36px">www.gpsfacil.com · 261 533-8863</p></div>
{LOGO_W}<div class="pg" style="color:#CFEDEC">3/3</div>''',
 },
}
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1080, 'height': 1350})
    for piece, pp in pages.items():
        out = f'{ROOT}/2026-12/{piece}'; os.makedirs(out, exist_ok=True)
        for n, h in pp.items():
            tmp = f'{TMP}/_s.html'
            open(tmp, 'w').write(f'<html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{h}</body></html>')
            pg.goto(f'file://{tmp}'); pg.wait_for_timeout(500); pg.screenshot(path=f'{TMP}/_t.png')
            Image.open(f'{TMP}/_t.png').convert('RGB').save(f'{out}/{piece}_{n}.jpg', quality=92)
    b.close()
import shutil; shutil.rmtree(TMP)
print('ok')
