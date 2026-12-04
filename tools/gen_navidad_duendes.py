# Navidad 2: "Papá Noel, re vigilante" (idea de Eze) — taller de duendes + mapa de trineos
import os, random
from playwright.sync_api import sync_playwright
from PIL import Image
ROOT = os.path.abspath(os.path.dirname(__file__) + '/..')
A = f'file://{ROOT}/assets'
F = '/usr/share/fonts/truetype/google-fonts'
OUT = f'{ROOT}/2026-12/navidad-duendes'; os.makedirs(OUT, exist_ok=True)
random.seed(5)
CSS = f'''@font-face{{font-family:P;src:url({F}/Poppins-Bold.ttf);font-weight:700}}
@font-face{{font-family:P;src:url({F}/Poppins-Medium.ttf);font-weight:500}}
*{{box-sizing:border-box}}body{{margin:0;width:1080px;height:1350px;font-family:P,'Noto Color Emoji';overflow:hidden;position:relative;color:#fff}}
.bubble{{background:#fff;color:#0F2A33;border-radius:36px;padding:30px 40px;font-weight:700;font-size:50px;line-height:1.2;display:inline-block;box-shadow:0 20px 50px rgba(0,0,0,.35);position:relative}}
.mk{{position:absolute;z-index:9}}.mk img{{display:block}}
.tag{{position:absolute;background:#fff;color:#0F2A33;border-radius:20px;padding:12px 22px;font-weight:700;font-size:28px;box-shadow:0 16px 34px rgba(0,0,0,.35);white-space:nowrap;z-index:4}}
.tag small{{display:block;font-weight:500;font-size:22px;color:#4A6670}}
'''
# --- placa 1: taller ---
lights = ''.join(f'<circle cx="{40+i*70}" cy="{60+ (18 if i%2 else 0)}" r="13" fill="{["#FF5A5A","#FFD36B","#5BE38A","#6FD3F0"][i%4]}" style="filter:drop-shadow(0 0 10px {["#FF5A5A","#FFD36B","#5BE38A","#6FD3F0"][i%4]})"/>' for i in range(16))
shelf = ''.join(f'<div style="position:absolute;left:{60+i*120}px;top:{y}px;font-size:80px">{random.choice("🎁🧸🚂🪀🎁🎈")}</div>' for y in (520, 700) for i in range(8))
p1 = f'''<div style="position:absolute;inset:0;background:linear-gradient(180deg,#7A1E2C 0%,#5A1522 60%,#3B0F18 100%)"></div>
<svg width="1080" height="200" style="position:absolute;left:0;top:390px"><path d="M0 60 Q 270 110 540 60 T 1080 60" fill="none" stroke="#2F5D3A" stroke-width="6"/>{lights}</svg>
<div style="position:absolute;left:30px;right:30px;top:610px;height:16px;background:#8B5A2B;border-radius:6px"></div>
<div style="position:absolute;left:30px;right:30px;top:790px;height:16px;background:#8B5A2B;border-radius:6px"></div>
{shelf}
<div style="position:absolute;left:0;right:0;top:900px;bottom:0;background:repeating-linear-gradient(90deg,#9C6B3C 0 120px,#8A5D33 120px 124px)"></div>
<div style="position:absolute;left:0;right:0;top:900px;height:60px;background:linear-gradient(180deg,rgba(0,0,0,.35),rgba(0,0,0,0))"></div>
<div style="position:absolute;left:330px;top:870px;font-size:300px;line-height:1">🎅</div>
<div style="position:absolute;left:600px;top:1010px;font-size:150px;transform:rotate(-14deg)">📱</div>
<div style="position:absolute;left:80px;right:80px;top:80px;z-index:6">
<div style="font-weight:700;font-size:40px;color:#FFD36B;margin-bottom:24px">Papá Noel, 20 de diciembre.<br>Le escriben los duendes:</div>
<div class="bubble" style="border-radius:36px 36px 36px 8px"><div style="font-size:26px;color:#14928F;margin-bottom:6px">🧝 Duendes</div>“Jefe, ya salimos<br>todos a repartir.” 🛷</div></div>
<div class="mk" style="left:60px;bottom:44px"><img src="{A}/logos/logo_blanco.png" style="height:62px"></div>
<div style="position:absolute;right:60px;bottom:58px;font-weight:700;font-size:26px;color:#fff;z-index:9">1/2 →</div>'''

# --- placa 2: mapa de trineos ---
p2 = f'''<div style="position:absolute;inset:0;background:#E9F1EF"></div>
<svg width="1080" height="1350" style="position:absolute;left:0;top:0">
<defs><pattern id="g" width="90" height="90" patternUnits="userSpaceOnUse"><path d="M90 0H0V90" fill="none" stroke="#0F2A33" stroke-opacity=".06" stroke-width="2"/></pattern></defs>
<rect width="1080" height="1350" fill="url(#g)"/>
<rect x="640" y="900" width="380" height="260" rx="30" fill="#BFE3D0"/>
<rect x="80" y="560" width="300" height="200" rx="30" fill="#A9D8F0"/>
<path d="M-20 820 C 300 780, 600 860, 1100 760" fill="none" stroke="#fff" stroke-width="46" stroke-linecap="round"/>
<path d="M520 420 C 540 700, 480 1000, 560 1380" fill="none" stroke="#fff" stroke-width="46" stroke-linecap="round"/>
<path d="M-20 1100 C 300 1080, 700 1150, 1100 1060" fill="none" stroke="#fff" stroke-width="34" stroke-linecap="round"/>
</svg>
<div style="position:absolute;left:0;right:0;top:0;height:400px;background:linear-gradient(180deg,#0F2A33 72%,rgba(15,42,51,0))"></div>
<div style="position:absolute;left:80px;right:80px;top:80px;z-index:6">
<div style="font-weight:700;font-size:40px;color:#3FD6D2;margin-bottom:12px">Papá Noel, con GPS Fácil: 👀</div>
<div style="font-weight:700;font-size:70px;line-height:1.05">Re vigilante.</div></div>
<img src="{A}/logos/pin.png" style="position:absolute;left:470px;top:440px;width:90px;z-index:3">
<div class="tag" style="left:570px;top:440px">🛷 Trineo 1 · repartiendo ✅<small>visto hace instantes</small></div>
<img src="{A}/logos/pin.png" style="position:absolute;left:190px;top:560px;width:90px;z-index:3">
<div class="tag" style="left:120px;top:660px">🛷 Trineo 2 · en la pileta 🏊<small>visto hace instantes</small></div>
<img src="{A}/logos/pin.png" style="position:absolute;left:780px;top:880px;width:90px;z-index:3">
<div class="tag" style="left:560px;top:980px">🛷 Trineo 3 · en la heladería 🍦<small>visto hace instantes</small></div>
<div style="position:absolute;left:0;right:0;bottom:0;height:190px;background:#0F2A33;z-index:8"></div>
<div style="position:absolute;left:80px;bottom:60px;z-index:9;font-weight:700;font-size:30px;line-height:1.4">Cada vehículo en el mapa, en tiempo real.<br><span style="color:#3FD6D2">www.gpsfacil.com</span> · 261 533-8863</div>
<div style="position:absolute;right:60px;bottom:66px;z-index:9;font-weight:700;font-size:26px">2/2</div>'''

with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width':1080,'height':1350})
    for n, h in {1: p1, 2: p2}.items():
        tmp = f'{OUT}/_s.html'; open(tmp,'w').write(f'<html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{h}</body></html>')
        pg.goto(f'file://{tmp}'); pg.wait_for_timeout(500); pg.screenshot(path=f'{OUT}/_t.png')
        Image.open(f'{OUT}/_t.png').convert('RGB').save(f'{OUT}/navidad-duendes_{n}.jpg', quality=92)
    b.close()
os.remove(f'{OUT}/_s.html'); os.remove(f'{OUT}/_t.png'); print('ok')
