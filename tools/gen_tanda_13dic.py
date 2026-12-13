# Tanda 13/12: lunes 14/12 "Hace un año, en el Aconcagua" (3 placas) · miércoles 16/12 meme perro "a la vuelta" (2 placas)
import os, csv, math
from playwright.sync_api import sync_playwright
from PIL import Image

ROOT = os.path.abspath(os.path.dirname(__file__) + '/..')
A = f'file://{ROOT}/assets'
TMP = f'{ROOT}/2026-12/_tmp'
os.makedirs(TMP, exist_ok=True)
F = '/usr/share/fonts/truetype/google-fonts'

# perro: recorte sin el collar
Image.open(f'{ROOT}/assets/fotos/mascota_perro_tag.png').convert('RGB').crop((0, 90, 649, 643)).save(f'{TMP}/perro.jpg', quality=95)

# --- track real 5–8/12/2025 ---
def dist(a, b):
    R = 6371000; p1, p2 = math.radians(a[0]), math.radians(b[0]); dp = p2 - p1; dl = math.radians(b[1] - a[1])
    return 2 * R * math.asin(math.sqrt(math.sin(dp/2)**2 + math.cos(p1)*math.cos(p2)*math.sin(dl/2)**2))
P = sorted([r for r in csv.DictReader(open(f'{ROOT}/assets/datos/aconcagua_track_dic2025.csv')) if '2025-12-05' <= r['t'][:10] <= '2025-12-08'], key=lambda r: r['t'])
pts = [(float(r['lat']), float(r['lon'])) for r in P]
clean = [pts[0]]
for p in pts[1:]:
    if dist(clean[-1], p) < 600: clean.append(p)
for _ in range(3):
    out = [clean[0]]
    for i in range(1, len(clean) - 1):
        a, b, c = out[-1], clean[i], clean[i+1]
        if dist(a, b) > 120 and dist(b, c) > 120 and dist(a, c) < 0.6 * min(dist(a, b), dist(b, c)): continue
        out.append(b)
    out.append(clean[-1]); clean = out
clean = [(sum(p[0] for p in clean[max(0,i-2):i+3])/len(clean[max(0,i-2):i+3]), sum(p[1] for p in clean[max(0,i-2):i+3])/len(clean[max(0,i-2):i+3])) for i in range(len(clean))]
S = (-32.6532, -70.0109)
k = min(range(len(clean)), key=lambda i: dist(clean[i], S)); clean = clean[:k+1]
MK = [('Plaza de Mulas', '4.300 m', (-32.6476, -70.0508)), ('Nido de Cóndores', '5.560 m', (-32.6373, -70.0295)), ('Cumbre', '6.962 m', S)]
lats = [p[0] for p in clean]; lons = [p[1] for p in clean] + [S[1]]
la0, la1, lo0, lo1 = min(lats), max(lats), min(lons), max(lons)
cs = math.cos(math.radians((la0 + la1) / 2))
BW, BH, PAD = 920, 560, 70
s = min((BW - 2*PAD) / ((lo1 - lo0) * cs), (BH - 2*PAD) / (la1 - la0))
ox = (BW - (lo1 - lo0) * cs * s) / 2; oy = (BH - (la1 - la0) * s) / 2
pr = lambda la, lo: (ox + (lo - lo0) * cs * s, oy + (la1 - la) * s)
path = 'M' + ' L'.join(f'{x:.1f} {y:.1f}' for x, y in (pr(*p) for p in clean))
marks = ''
for name, alt, (la, lo) in MK:
    x, y = pr(la, lo)
    ty = y + 66 if name == 'Plaza de Mulas' else y - 70
    marks += (f'<circle cx="{x:.0f}" cy="{y:.0f}" r="15" fill="#0F2A33" stroke="#fff" stroke-width="5"/><circle cx="{x:.0f}" cy="{y:.0f}" r="7" fill="#3FD6D2"/>'
              f'<text x="{x:.0f}" y="{ty:.0f}" text-anchor="middle" font-size="30" font-weight="700" fill="#fff">{name}</text>'
              f'<text x="{x:.0f}" y="{ty+36:.0f}" text-anchor="middle" font-size="26" font-weight="500" fill="#3FD6D2">{alt}</text>')
TRACK = f'''<svg width="{BW}" height="{BH}" style="position:absolute;left:80px;top:330px;font-family:P">
<defs><filter id="b"><feGaussianBlur stdDeviation="9"/></filter></defs>
<path d="{path}" fill="none" stroke="#1EBDBA" stroke-width="16" filter="url(#b)" opacity=".8"/>
<path d="{path}" fill="none" stroke="#7FF0EC" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"/>{marks}</svg>'''

CSS = f'''@font-face{{font-family:P;src:url({F}/Poppins-Bold.ttf);font-weight:700}}
@font-face{{font-family:P;src:url({F}/Poppins-Medium.ttf);font-weight:500}}
*{{box-sizing:border-box}}body{{margin:0;width:1080px;height:1350px;font-family:P,'Noto Color Emoji';overflow:hidden;position:relative;background:#0F2A33;color:#fff}}
.bg{{position:absolute;inset:0;background-size:cover}}
.t{{position:absolute;left:80px;right:80px;z-index:3}}
.k{{display:inline-block;background:#1EBDBA;color:#0F2A33;font-weight:700;font-size:24px;letter-spacing:3px;padding:9px 22px;border-radius:40px}}
h1{{font-weight:700;font-size:84px;line-height:1.04;margin:22px 0 16px;text-shadow:0 4px 24px rgba(0,0,0,.35)}}h1 span{{color:#3FD6D2}}
p{{font-weight:500;font-size:36px;margin:0;line-height:1.35;text-shadow:0 2px 12px rgba(0,0,0,.45)}}
.mk{{position:absolute;left:60px;bottom:44px;z-index:5}}.mk img{{height:62px;display:block}}
.mkc{{position:absolute;left:60px;bottom:40px;z-index:5}}.mkc img{{height:70px;display:block}}
.pg{{position:absolute;right:60px;bottom:58px;font-weight:500;font-size:26px;color:#CFEDEC;z-index:5}}
.bubble{{background:#fff;color:#0F2A33;border-radius:36px;padding:30px 38px;font-weight:700;font-size:46px;line-height:1.22;position:relative;box-shadow:0 20px 50px rgba(0,0,0,.35)}}
.row{{display:flex;gap:26px;align-items:center;margin:0 0 30px}}
.row b{{flex:none;width:150px;font-size:30px;color:#3FD6D2}}
.row div{{font-weight:700;font-size:38px;line-height:1.2}}.row small{{display:block;font-weight:500;font-size:28px;color:#BFE6E4}}
'''
LOGO_W = f'<div class="mk"><img src="{A}/logos/logo_blanco.png"></div>'
LOGO_C = f'<div class="mkc"><img src="{A}/logos/logo_color.png"></div>'

pages = {
 'aconcagua-un-anio': {
  1: f'''<div class="bg" style="background-image:url({A}/fotos/aconcagua_refugio.jpg);background-position:38% 50%"></div>
<div class="bg" style="background:linear-gradient(180deg,rgba(6,25,35,.85) 0%,rgba(6,25,35,.35) 38%,rgba(0,0,0,0) 55%,rgba(6,25,35,.75) 100%)"></div>
<div class="t" style="top:90px"><span class="k">5 AL 8 DE DICIEMBRE DE 2025</span>
<h1>Hace un año,<br><span>en el Aconcagua…</span></h1><p>seguimos a un andinista<br>hasta la cumbre. En tiempo real.</p></div>{LOGO_W}<div class="pg">1/3 →</div>''',
  2: f'''<div class="bg" style="background:radial-gradient(circle at 80% 10%,rgba(30,189,186,.28),rgba(30,189,186,0) 55%)"></div>
<div class="t" style="top:90px"><h1 style="font-size:70px;margin-top:0">Así lo veíamos<br><span>desde Mendoza.</span></h1></div>
{TRACK}
<div class="t" style="top:930px">
<div class="row"><b>5/12</b><div>Plaza de Mulas<small>4.300 m</small></div></div>
<div class="row"><b>6 y 7/12</b><div>Nido de Cóndores<small>5.560 m</small></div></div>
<div class="row"><b>8/12</b><div>Cumbre 🏔️<small>6.962 m</small></div></div></div>
{LOGO_W}<div class="pg">2/3 →</div>''',
  3: f'''<div class="bg" style="background-image:url({A}/fotos/aconcagua_andinista.jpg);background-position:54% 50%"></div>
<div class="bg" style="background:linear-gradient(180deg,rgba(6,25,35,.88) 0%,rgba(6,25,35,.55) 42%,rgba(6,25,35,.2) 60%,rgba(6,25,35,.9) 100%)"></div>
<div class="t" style="top:90px"><h1 style="font-size:76px">Donde no había señal,<br><span>montamos nuestra<br>propia red.</span></h1>
<p>¿Tu operación está donde no hay señal?<br>Consultanos.</p></div>
<div class="t" style="bottom:150px;font-weight:700;font-size:38px;line-height:1.45">www.gpsfacil.com<br><span style="color:#3FD6D2">261 533-8863</span></div>
{LOGO_W}<div class="pg">3/3</div>''',
 },
 'perro-a-la-vuelta': {
  1: f'''<div style="position:absolute;left:0;right:0;top:430px;bottom:0;background:url(file://{TMP}/perro.jpg) center 0/cover"></div>
<div style="position:absolute;left:0;right:0;top:0;height:520px;background:linear-gradient(180deg,#0F2A33 80%,rgba(15,42,51,0))"></div>
<div class="t" style="top:70px"><div style="font-weight:700;font-size:50px;line-height:1.18">—¿Adónde fuiste con el auto?</div>
<div class="bubble" style="margin-top:34px;display:inline-block">“A lo de un amigo,<br>acá a la vuelta.” 😇
<svg width="60" height="50" style="position:absolute;left:330px;bottom:-44px"><path d="M0 0 L60 0 L18 48Z" fill="#fff"/></svg></div></div>
<div style="position:absolute;left:0;right:0;bottom:0;height:150px;background:linear-gradient(180deg,rgba(15,42,51,0),rgba(15,42,51,.85));z-index:2"></div>
{LOGO_W}<div class="pg">1/2 →</div>''',
  2: f'''<svg width="1080" height="1350" style="position:absolute;inset:0">
<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#BFEFF6"/><stop offset="1" stop-color="#EAF9F6"/></linearGradient>
<linearGradient id="lake" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#3FC9E0"/><stop offset="1" stop-color="#1EBDBA"/></linearGradient></defs>
<rect width="1080" height="1350" fill="url(#sky)"/>
<circle cx="900" cy="420" r="70" fill="#FFD66B"/>
<path d="M0 760 L170 520 L300 660 L470 430 L640 690 L790 500 L960 700 L1080 600 L1080 1350 L0 1350Z" fill="#9AA9B8"/>
<path d="M470 430 L420 500 L450 495 L470 470 L500 505 L525 500Z M170 520 L140 565 L170 560 L195 575Z M790 500 L760 545 L790 540 L815 552Z" fill="#fff"/>
<path d="M0 860 C 200 790, 400 820, 560 780 S 900 760, 1080 800 L1080 1350 L0 1350Z" fill="#C9B48A"/>
<path d="M0 960 C 260 900, 520 940, 760 900 S 1000 920, 1080 930 L1080 1350 L0 1350Z" fill="#B59C6C"/>
<path d="M300 905 C 380 860, 640 850, 760 880 C 840 900, 820 960, 700 975 C 560 995, 380 985, 310 960 C 270 945, 270 920, 300 905Z" fill="url(#lake)"/>
<path d="M360 925 h80 M520 945 h110 M640 915 h60" stroke="#fff" stroke-width="6" stroke-linecap="round" opacity=".6"/>
<path d="M-20 1330 C 150 1240, 120 1150, 260 1110 S 420 1040, 470 990" fill="none" stroke="#5E6E74" stroke-width="30" stroke-linecap="round"/>
<path d="M-20 1330 C 150 1240, 120 1150, 260 1110 S 420 1040, 470 990" fill="none" stroke="#fff" stroke-width="4" stroke-dasharray="22 20"/>
</svg>
<img src="{A}/logos/pin.png" style="position:absolute;left:470px;top:650px;width:190px;filter:drop-shadow(0 12px 16px rgba(0,0,0,.3))">
<div style="position:absolute;left:620px;top:600px;background:#fff;color:#0F2A33;border-radius:22px;padding:14px 24px;font-weight:700;font-size:30px;box-shadow:0 20px 40px rgba(0,0,0,.2)">Visto hace instantes</div>
<div style="position:absolute;left:170px;top:1150px;background:rgba(255,255,255,.85);color:#0F2A33;border-radius:18px;padding:8px 18px;font-weight:700;font-size:26px">“Acá a la vuelta” 🏠</div>
<div class="t" style="top:80px;color:#0F2A33"><div style="font-weight:700;font-size:44px;color:#14918F">El mapa:</div>
<h1 style="text-shadow:none;margin:6px 0 18px;font-size:80px">Dique Potrerillos. 🏞️</h1>
<p style="text-shadow:none;font-size:34px;color:#0F2A33">Con GPS Fácil ves dónde está tu auto,<br>en tiempo real. Sin contrato.</p></div>
<div style="position:absolute;right:60px;bottom:52px;font-weight:700;font-size:28px;color:#0F2A33;text-align:right;z-index:5;background:rgba(255,255,255,.8);padding:10px 18px;border-radius:16px">www.gpsfacil.com · 261 533-8863</div>{LOGO_C}''',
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
