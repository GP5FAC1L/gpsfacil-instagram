# Tanda 20/12: miércoles 23/12 meme perro "vacaciones" (2 placas): foto del perro + mapa ilustrado Valle Grande
import os
from playwright.sync_api import sync_playwright
from PIL import Image

ROOT = os.path.abspath(os.path.dirname(__file__) + '/..')
A = f'file://{ROOT}/assets'
TMP = f'{ROOT}/2026-12/_tmp'
os.makedirs(TMP, exist_ok=True)
F = '/usr/share/fonts/truetype/google-fonts'

Image.open(f'{ROOT}/assets/fotos/mascota_perro_tag.png').convert('RGB').crop((0, 90, 649, 643)).save(f'{TMP}/perro.jpg', quality=95)

CSS = f'''@font-face{{font-family:P;src:url({F}/Poppins-Bold.ttf);font-weight:700}}
@font-face{{font-family:P;src:url({F}/Poppins-Medium.ttf);font-weight:500}}
*{{box-sizing:border-box}}body{{margin:0;width:1080px;height:1350px;font-family:P,'Noto Color Emoji';overflow:hidden;position:relative;background:#0F2A33;color:#fff}}
.t{{position:absolute;left:80px;right:80px;z-index:3}}
h1{{font-weight:700;font-size:84px;line-height:1.04;margin:22px 0 16px}}
p{{font-weight:500;font-size:36px;margin:0;line-height:1.35}}
.mk{{position:absolute;left:60px;bottom:44px;z-index:5}}.mk img{{height:62px;display:block}}
.mkc{{position:absolute;left:60px;bottom:40px;z-index:5}}.mkc img{{height:70px;display:block}}
.pg{{position:absolute;right:60px;bottom:58px;font-weight:500;font-size:26px;color:#CFEDEC;z-index:5}}
.bubble{{background:#fff;color:#0F2A33;border-radius:36px;padding:30px 38px;font-weight:700;font-size:46px;line-height:1.22;position:relative;box-shadow:0 20px 50px rgba(0,0,0,.35)}}
'''
LOGO_W = f'<div class="mk"><img src="{A}/logos/logo_blanco.png"></div>'
LOGO_C = f'<div class="mkc"><img src="{A}/logos/logo_color.png"></div>'

pages = {
 'perro-vacaciones': {
  1: f'''<div style="position:absolute;left:0;right:0;top:430px;bottom:0;background:url(file://{TMP}/perro.jpg) center 0/cover"></div>
<div style="position:absolute;left:0;right:0;top:0;height:520px;background:linear-gradient(180deg,#0F2A33 80%,rgba(15,42,51,0))"></div>
<div class="t" style="top:70px"><div style="font-weight:700;font-size:48px;line-height:1.18">Vos, desde la playa:<br><span style="color:#3FD6D2">—¿El auto sigue en el garage?</span></div>
<div class="bubble" style="margin-top:34px;display:inline-block">“Sí, ni lo toqué.” 😇
<svg width="60" height="50" style="position:absolute;left:300px;bottom:-44px"><path d="M0 0 L60 0 L18 48Z" fill="#fff"/></svg></div></div>
<div style="position:absolute;left:0;right:0;bottom:0;height:150px;background:linear-gradient(180deg,rgba(15,42,51,0),rgba(15,42,51,.85));z-index:2"></div>
{LOGO_W}<div class="pg">1/2 →</div>''',
  2: f'''<svg width="1080" height="1350" style="position:absolute;inset:0">
<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFE3B8"/><stop offset="1" stop-color="#FFF4E2"/></linearGradient>
<linearGradient id="riv" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#2FB6C9"/><stop offset="1" stop-color="#1EBDBA"/></linearGradient></defs>
<rect width="1080" height="1350" fill="url(#sky)"/>
<circle cx="930" cy="560" r="62" fill="#FFB547"/>
<path d="M0 720 L150 560 L260 640 L420 480 L560 650 L700 540 L860 680 L1080 560 L1080 1350 L0 1350Z" fill="#C98B5E"/>
<path d="M0 800 L120 700 L240 760 L380 640 L520 780 L700 690 L880 790 L1080 700 L1080 1350 L0 1350Z" fill="#B0704A"/>
<path d="M0 900 C 220 860, 420 890, 600 860 S 920 850, 1080 880 L1080 1350 L0 1350Z" fill="#8FB36B"/>
<path d="M-40 1010 C 160 960, 300 1040, 480 1000 S 780 930, 1120 990" fill="none" stroke="url(#riv)" stroke-width="70" stroke-linecap="round"/>
<path d="M60 1000 h70 M400 1010 h90 M760 965 h80" stroke="#fff" stroke-width="6" stroke-linecap="round" opacity=".6"/>
<path d="M0 1080 C 240 1050, 460 1110, 700 1080 S 960 1060, 1080 1070 L1080 1350 L0 1350Z" fill="#7CA35A"/>
<g fill="#4E7F3A"><circle cx="140" cy="1120" r="34"/><circle cx="190" cy="1135" r="26"/><circle cx="930" cy="1110" r="36"/><circle cx="880" cy="1130" r="24"/></g>
<path d="M-20 1185 C 200 1170, 420 1150, 560 1120 S 640 1100, 650 1090" fill="none" stroke="#5E6E74" stroke-width="30" stroke-linecap="round"/>
<path d="M-20 1185 C 200 1170, 420 1150, 560 1120 S 640 1100, 650 1090" fill="none" stroke="#fff" stroke-width="4" stroke-dasharray="22 20"/>
</svg>
<img src="{A}/logos/pin.png" style="position:absolute;left:560px;top:760px;width:190px;filter:drop-shadow(0 12px 16px rgba(0,0,0,.3))">
<div style="position:absolute;left:700px;top:730px;white-space:nowrap;background:#fff;color:#0F2A33;border-radius:22px;padding:14px 24px;font-weight:700;font-size:30px;box-shadow:0 20px 40px rgba(0,0,0,.2)">Visto hace instantes</div>
<div class="t" style="top:80px;color:#0F2A33"><div style="font-weight:700;font-size:44px;color:#14918F">El mapa:</div>
<h1 style="margin:6px 0 18px;font-size:76px">Valle Grande,<br>San Rafael. 🏞️</h1>
<p style="font-size:34px;color:#0F2A33">Con GPS Fácil ves dónde está tu auto,<br>en tiempo real. Aunque estés de vacaciones.</p></div>
<div style="position:absolute;right:60px;bottom:52px;font-weight:700;font-size:28px;color:#0F2A33;text-align:right;z-index:5;background:rgba(255,255,255,.85);padding:10px 18px;border-radius:16px">www.gpsfacil.com · 261 533-8863</div>{LOGO_C}''',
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
