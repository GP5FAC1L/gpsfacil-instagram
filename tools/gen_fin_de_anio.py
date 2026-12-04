# 30/12 "Si tu auto tuviera su resumen 2026" + 1/1 "¡Feliz 2027!" con fuegos artificiales y pin
import os, random, math
from playwright.sync_api import sync_playwright
from PIL import Image
ROOT = os.path.abspath(os.path.dirname(__file__) + '/..')
A = f'file://{ROOT}/assets'
F = '/usr/share/fonts/truetype/google-fonts'
CSS = f'''@font-face{{font-family:P;src:url({F}/Poppins-Bold.ttf);font-weight:700}}
@font-face{{font-family:P;src:url({F}/Poppins-Medium.ttf);font-weight:500}}
*{{box-sizing:border-box}}body{{margin:0;width:1080px;height:1350px;font-family:P,'Noto Color Emoji';overflow:hidden;position:relative;color:#fff}}
.card{{background:rgba(255,255,255,.12);border:2px solid rgba(255,255,255,.25);border-radius:32px;padding:24px 34px;margin-bottom:22px;display:flex;gap:26px;align-items:center}}
.card .e{{font-size:72px;line-height:1}}
.card small{{display:block;font-weight:500;font-size:26px;opacity:.85}}
.card b{{display:block;font-weight:700;font-size:40px;line-height:1.15}}
'''
WR_BG = 'background:linear-gradient(155deg,#1EBDBA 0%,#2D6CDF 38%,#7B3FE4 68%,#E0457B 100%)'
blobs = '<div style="position:absolute;left:-200px;top:820px;width:700px;height:700px;border-radius:50%;background:rgba(255,211,107,.35);filter:blur(10px)"></div><div style="position:absolute;right:-250px;top:-200px;width:700px;height:700px;border-radius:50%;background:rgba(63,214,210,.35);filter:blur(10px)"></div>'
LOGO = f'<div style="position:absolute;left:60px;bottom:44px;z-index:9"><img src="{A}/logos/logo_blanco.png" style="height:62px"></div>'
r1 = f'''<div style="position:absolute;inset:0;{WR_BG}"></div>{blobs}
<div style="position:absolute;left:80px;right:80px;top:120px;z-index:3">
<div style="display:inline-block;background:#0F2A33;border-radius:40px;padding:12px 26px;font-weight:700;font-size:26px;letter-spacing:3px">RESUMEN 2026</div>
<div style="font-weight:700;font-size:96px;line-height:1.02;margin-top:40px">Si tu auto<br>tuviera su<br>resumen<br>del año…</div></div>
<div style="position:absolute;right:70px;top:760px;font-size:300px;transform:rotate(-8deg);z-index:3">🚗</div>
<div style="position:absolute;right:300px;top:740px;font-size:110px;z-index:3">✨</div>
{LOGO}<div style="position:absolute;right:60px;bottom:58px;font-weight:700;font-size:26px;z-index:9">1/2 →</div>'''
cards = [('⛽','Lugar más visitado','La estación de servicio'),('😵‍💫','Veces que lo buscaste en el estacionamiento','Perdimos la cuenta'),('🎶','Canción más escuchada','La misma de siempre'),('🛣️','Kilómetros recorridos','Un montón 🤷')]
r2 = f'''<div style="position:absolute;inset:0;{WR_BG}"></div>{blobs}
<div style="position:absolute;left:70px;right:70px;top:90px;z-index:3">
<div style="font-weight:700;font-size:58px;line-height:1.1;margin-bottom:40px">Tu auto en 2026 🚗</div>''' + ''.join(f'<div class="card"><div class="e">{e}</div><div><small>{t}</small><b>{v}</b></div></div>' for e,t,v in cards) + f'''
<div style="margin-top:36px;background:#0F2A33;border-radius:32px;padding:28px 34px;font-weight:700;font-size:36px;line-height:1.35">En 2027, con GPS Fácil sabés<br>dónde está y cuántos km hizo. 📍<br><span style="color:#3FD6D2">www.gpsfacil.com</span> · 261 533-8863</div></div>
{LOGO}<div style="position:absolute;right:60px;bottom:58px;font-weight:700;font-size:26px;z-index:9">2/2</div>'''

# Año nuevo: fuegos artificiales
random.seed(11)
def burst(cx, cy, r, col, n=22):
    s = ''
    for i in range(n):
        a = 2*math.pi*i/n
        x2, y2 = cx + r*math.cos(a), cy + r*math.sin(a)
        x1, y1 = cx + r*.35*math.cos(a), cy + r*.35*math.sin(a)
        s += f'<line x1="{x1:.0f}" y1="{y1:.0f}" x2="{x2:.0f}" y2="{y2:.0f}" stroke="{col}" stroke-width="6" stroke-linecap="round" opacity=".95"/><circle cx="{x2:.0f}" cy="{y2:.0f}" r="7" fill="{col}"/>'
    return f'<g style="filter:drop-shadow(0 0 14px {col})">{s}</g>'
STARS = ''.join(f'<circle cx="{random.randint(0,1080)}" cy="{random.randint(0,1350)}" r="{random.choice([1.5,2,2.5])}" fill="#fff" opacity="{random.uniform(.3,.9):.2f}"/>' for _ in range(120))
CONF = ''.join(f'<rect x="{random.randint(0,1080)}" y="{random.randint(600,1350)}" width="14" height="26" rx="4" fill="{random.choice(["#FFD36B","#3FD6D2","#FF5A8A","#FFFFFF"])}" transform="rotate({random.randint(0,180)} 0 0)" opacity=".0"/>' for _ in range(0))
an = f'''<div style="position:absolute;inset:0;background:radial-gradient(circle at 50% 35%,#1F2D6B 0%,#0F1A3D 45%,#070B1C 100%)"></div>
<svg width="1080" height="1350" style="position:absolute;left:0;top:0">{STARS}
{burst(200,260,150,"#FFD36B")}{burst(880,220,130,"#FF5A8A")}{burst(170,780,110,"#3FD6D2")}{burst(910,760,120,"#FFD36B")}{burst(540,420,230,"#3FD6D2",30)}

</svg>
<img src="{A}/logos/pin.png" style="position:absolute;left:455px;top:300px;width:170px;filter:drop-shadow(0 0 40px rgba(63,214,210,1))">
<div style="position:absolute;left:0;right:0;top:880px;text-align:center;z-index:3">
<div style="font-weight:700;font-size:84px;line-height:1">¡Feliz</div>
<div style="font-weight:700;font-size:220px;line-height:1;color:#3FD6D2;text-shadow:0 0 60px rgba(63,214,210,.6)">2027!</div></div>
<div style="position:absolute;left:0;right:0;bottom:44px;display:flex;justify-content:center;z-index:9"><img src="{A}/logos/logo_blanco.png" style="height:62px"></div>'''

jobs = {'2026-12/resumen-2026': {1: r1, 2: r2}, '2027-01/feliz-2027': {1: an}}
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width':1080,'height':1350})
    for d, pp in jobs.items():
        out = f'{ROOT}/{d}'; os.makedirs(out, exist_ok=True); name = d.split('/')[1]
        for n, h in pp.items():
            tmp = f'{out}/_s.html'; open(tmp,'w').write(f'<html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{h}</body></html>')
            pg.goto(f'file://{tmp}'); pg.wait_for_timeout(500); pg.screenshot(path=f'{out}/_t.png')
            Image.open(f'{out}/_t.png').convert('RGB').save(f'{out}/{name}_{n}.jpg', quality=92)
            os.remove(tmp); os.remove(f'{out}/_t.png')
    b.close()
print('ok')
