# Tanda 31/12 (adelantada por viaje de Eze): mié 6/1 Reyes (2 placas) + vie 8/1 "¿Sabías que…? GPS" (6 placas)
import os
from playwright.sync_api import sync_playwright
from PIL import Image

ROOT = os.path.abspath(os.path.dirname(__file__) + '/..')
A = f'file://{ROOT}/assets'
TMP = f'{ROOT}/2027-01/_tmp'
os.makedirs(TMP, exist_ok=True)
F = '/usr/share/fonts/truetype/google-fonts'

CSS = f'''@font-face{{font-family:P;src:url({F}/Poppins-Bold.ttf);font-weight:700}}
@font-face{{font-family:P;src:url({F}/Poppins-Medium.ttf);font-weight:500}}
*{{box-sizing:border-box}}body{{margin:0;width:1080px;height:1350px;font-family:P,'Noto Color Emoji';overflow:hidden;position:relative;background:#0F2A33;color:#fff}}
.t{{position:absolute;left:80px;right:80px;z-index:3}}
h1{{font-weight:700;font-size:84px;line-height:1.06;margin:22px 0 16px}}
p{{font-weight:500;font-size:36px;margin:0;line-height:1.35}}
.mk{{position:absolute;left:60px;bottom:44px;z-index:5}}.mk img{{height:62px;display:block}}
.pg{{position:absolute;right:60px;bottom:58px;font-weight:500;font-size:26px;z-index:5;color:#CFEDEC}}
.big{{font-weight:700;font-size:230px;line-height:1;color:#3FD6D2;letter-spacing:-6px}}
.chip{{display:inline-block;background:#1EBDBA;color:#0F2A33;border-radius:18px;padding:10px 22px;font-weight:700;font-size:30px}}
'''
LOGO_W = f'<div class="mk"><img src="{A}/logos/logo_blanco.png"></div>'

import random
random.seed(7)
STARS = ''.join(f'<circle cx="{random.randint(0,1080)}" cy="{random.randint(0,900)}" r="{random.choice([1.5,2,2.5,3])}" fill="#fff" opacity="{random.choice([.4,.6,.9])}"/>' for _ in range(120))

def desert(extra=''):
    return f'''<svg width="1080" height="1350" style="position:absolute;inset:0">
<defs><linearGradient id="n" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#140F3A"/><stop offset=".6" stop-color="#3B2466"/><stop offset="1" stop-color="#9A4E6E"/></linearGradient>
<radialGradient id="g"><stop offset="0" stop-color="#FFF6C8"/><stop offset=".25" stop-color="#FFE27A" stop-opacity=".8"/><stop offset="1" stop-color="#FFE27A" stop-opacity="0"/></radialGradient></defs>
<rect width="1080" height="1350" fill="url(#n)"/>{STARS}
<path d="M0 1030 C 200 980, 380 1010, 560 990 S 900 960, 1080 1000 L1080 1350 L0 1350Z" fill="#C9894F"/>
<path d="M0 1120 C 260 1080, 520 1130, 760 1100 S 980 1080, 1080 1100 L1080 1350 L0 1350Z" fill="#A86A3A"/>
{extra}</svg>'''

CAMELS = '''<div style="position:absolute;left:130px;top:905px;font-size:130px;z-index:3;letter-spacing:20px;transform:scaleX(-1)">🐪🐪🐪</div>
<div style="position:absolute;left:175px;top:850px;font-size:64px;z-index:4;letter-spacing:104px">👑👑👑</div>'''

pages = {
 'reyes-estrella': {
  1: desert('<circle cx="820" cy="330" r="190" fill="url(#g)"/><path d="M820 270 L834 316 L882 330 L834 344 L820 390 L806 344 L758 330 L806 316Z" fill="#FFF8D6"/>') + CAMELS + f'''
<div class="t" style="top:470px"><h1 style="font-size:76px">Los Reyes Magos llegaron siguiendo una estrella. ⭐</h1></div>
{LOGO_W}<div class="pg">1/2 →</div>''',
  2: desert('<circle cx="820" cy="330" r="190" fill="url(#g)"/>') + CAMELS + f'''
<img src="{A}/logos/pin.png" style="position:absolute;left:745px;top:215px;width:150px;filter:drop-shadow(0 0 30px rgba(255,240,180,.8));z-index:3">
<div class="t" style="top:470px"><h1 style="font-size:74px">El primer GPS de la historia. 📍</h1>
<p style="font-size:40px;color:#FFE9B0">¡Feliz Día de Reyes!</p></div>
{LOGO_W}<div class="pg">2/2</div>''',
 },
}

def space(extra=''):
    return f'''<svg width="1080" height="1350" style="position:absolute;inset:0">
<defs><radialGradient id="e" cx=".5" cy=".3"><stop offset="0" stop-color="#3FD6D2"/><stop offset=".6" stop-color="#1E7E9A"/><stop offset="1" stop-color="#123F57"/></radialGradient></defs>
<rect width="1080" height="1350" fill="#0B1E26"/>{STARS}
<circle cx="540" cy="1650" r="720" fill="url(#e)"/>
<path d="M120 1180 C 260 1060, 420 1080, 520 1010 S 760 1000, 860 1080" fill="none" stroke="#7CCB6A" stroke-width="40" stroke-linecap="round" opacity=".35"/>
{extra}</svg>'''

def sat(x, y, s=1, r=0):
    return f'''<g transform="translate({x},{y}) rotate({r}) scale({s})">
<rect x="-110" y="-26" width="80" height="52" rx="4" fill="#1EBDBA"/><rect x="30" y="-26" width="80" height="52" rx="4" fill="#1EBDBA"/>
<path d="M-110 0 H-30 M30 0 H110 M-70 -26 V26 M70 -26 V26" stroke="#0F2A33" stroke-width="3"/>
<rect x="-30" y="-6" width="60" height="12" fill="#9FB3BA"/>
<rect x="-24" y="-34" width="48" height="68" rx="8" fill="#E6EEF0"/><circle cx="0" cy="44" r="10" fill="#E6EEF0"/></g>'''

def fact(n, num, title, body, extra=''):
    return space(extra) + f'''<div class="t" style="top:110px">
<div class="chip">¿Sabías que…? {n}/4</div>
<div class="big" style="margin-top:40px">{num}</div>
<h1 style="font-size:66px;margin-top:10px">{title}</h1>
<p style="color:#CFEDEC">{body}</p></div>
{LOGO_W}<div class="pg">{n+1}/6 →</div>'''

pages['sabias-gps'] = {
  1: space(sat(800, 560, 1.3, -18) + sat(250, 700, .8, 14) + '<path d="M800 600 L540 1000 M250 730 L540 1000" stroke="#3FD6D2" stroke-width="3" stroke-dasharray="8 12" opacity=".7"/>') + f'''
<img src="{A}/logos/pin.png" style="position:absolute;left:480px;top:890px;width:120px;z-index:3;filter:drop-shadow(0 10px 14px rgba(0,0,0,.4))">
<div class="t" style="top:110px"><div class="chip">Guardalo 📌</div>
<h1 style="font-size:88px;margin-top:30px">¿Sabías que…?<br><span style="color:#3FD6D2">4 datos del GPS</span></h1>
<p style="color:#CFEDEC">que casi nadie conoce.</p></div>
{LOGO_W}<div class="pg">1/6 →</div>''',
  2: fact(1, '+30', 'satélites GPS dan vueltas alrededor de la Tierra.', 'Ahora mismo, mientras leés esto. 🛰️', sat(800, 720, .9, -10)),
  3: fact(2, '20.200', 'km de altura: ahí vuelan.', 'Unas 50 veces más alto que la Estación Espacial Internacional. 🚀', sat(820, 720, .9, 12)),
  4: fact(3, '2', 'vueltas al planeta por día da cada satélite.', 'Una vuelta cada 12 horas, más o menos. 🌍', sat(780, 720, .9, -6)),
  5: fact(4, '4', 'satélites (o más) necesita tu GPS para saber dónde estás.', 'Y desde casi cualquier punto del planeta siempre hay al menos 4 a la vista. 📡', sat(820, 720, .9, 8)),
  6: f'''<div style="position:absolute;inset:0;background:radial-gradient(circle at 80% 15%,#1EBDBA55,transparent 45%),linear-gradient(160deg,#0F2A33,#12414D)"></div>
<div class="t" style="top:220px">
<h1 style="font-size:78px">Todo eso trabaja para que veas tu auto en el mapa. 📍</h1>
<p style="font-size:40px;color:#CFEDEC;margin-top:10px">En tiempo real, con <span style="color:#3FD6D2;font-weight:700">GPS Fácil.</span></p>
<div style="margin-top:70px;display:inline-block;background:#1EBDBA;color:#0F2A33;border-radius:26px;padding:22px 34px;font-weight:700;font-size:38px">Sin contrato ni permanencia · Consultanos</div>
<p style="margin-top:40px;font-size:36px">www.gpsfacil.com · 261 533-8863</p></div>
{LOGO_W}<div class="pg">6/6</div>''',
}

with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1080, 'height': 1350})
    for piece, pp in pages.items():
        out = f'{ROOT}/2027-01/{piece}'; os.makedirs(out, exist_ok=True)
        for n, h in pp.items():
            tmp = f'{TMP}/_s.html'
            open(tmp, 'w').write(f'<html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{h}</body></html>')
            pg.goto(f'file://{tmp}'); pg.wait_for_timeout(500); pg.screenshot(path=f'{TMP}/_t.png')
            Image.open(f'{TMP}/_t.png').convert('RGB').save(f'{out}/{piece}_{n}.jpg', quality=92)
    b.close()
import shutil; shutil.rmtree(TMP)
print('ok')
