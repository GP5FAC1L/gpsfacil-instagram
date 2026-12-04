# 25/12: ¡Feliz Navidad! — árbol con el pin de GPS Fácil como estrella
import os, random
from playwright.sync_api import sync_playwright
from PIL import Image
ROOT = os.path.abspath(os.path.dirname(__file__) + '/..')
A = f'file://{ROOT}/assets'
F = '/usr/share/fonts/truetype/google-fonts'
OUT = f'{ROOT}/2026-12/feliz-navidad'; os.makedirs(OUT, exist_ok=True)
random.seed(9)
STARS = ''.join(f'<circle cx="{random.randint(0,1080)}" cy="{random.randint(0,800)}" r="{random.choice([1.5,2,3])}" fill="#fff" opacity="{random.uniform(.4,1):.2f}"/>' for _ in range(140))
SNOW = ''.join(f'<circle cx="{random.randint(0,1080)}" cy="{random.randint(0,1350)}" r="{random.choice([3,4,6])}" fill="#fff" opacity="{random.uniform(.3,.85):.2f}"/>' for _ in range(60))
cols = ["#FF5A5A","#FFD36B","#3FD6D2","#FFFFFF"]
# árbol: 3 triángulos
tiers = [(540,330,230,240),(540,470,300,280),(540,640,370,300)]
tree = ''.join(f'<polygon points="{cx},{y} {cx-w},{y+h} {cx+w},{y+h}" fill="{c}"/>' for (cx,y,w,h),c in zip(tiers,["#2E8B57","#287A4C","#216B42"]))
# guirnaldas de luces
lights = ''
for (cx,y,w,h) in tiers:
    for i in range(9):
        t = (i+0.5)/9; yy = y + h*0.75; xx = cx - w*0.8 + 2*w*0.8*t
        yy += 18*((-1)**i)
        c = cols[i%4]
        lights += f'<circle cx="{xx:.0f}" cy="{yy:.0f}" r="13" fill="{c}" style="filter:drop-shadow(0 0 12px {c})"/>'
CSS = f'''@font-face{{font-family:P;src:url({F}/Poppins-Bold.ttf);font-weight:700}}
@font-face{{font-family:P;src:url({F}/Poppins-Medium.ttf);font-weight:500}}
*{{box-sizing:border-box}}body{{margin:0;width:1080px;height:1350px;font-family:P,'Noto Color Emoji';overflow:hidden;position:relative;color:#fff;
background:radial-gradient(circle at 50% 25%,#163E4A 0%,#0F2A33 50%,#08171C 100%)}}'''
H = f'''<svg width="1080" height="1350" style="position:absolute;left:0;top:0">{STARS}
<path d="M0 1010 C 250 960, 500 1000, 760 970 S 1000 950, 1080 965 V1350 H0Z" fill="#E6F0F4"/>
<rect x="505" y="940" width="70" height="70" fill="#6B4423"/>
{tree}{lights}{SNOW}</svg>
<img src="{A}/logos/pin.png" style="position:absolute;left:465px;top:225px;width:150px;filter:drop-shadow(0 0 40px rgba(63,214,210,1)) drop-shadow(0 0 80px rgba(63,214,210,.7))">
<div style="position:absolute;left:330px;top:960px;font-size:90px">🎁</div>
<div style="position:absolute;left:640px;top:950px;font-size:100px">🎁</div>
<div style="position:absolute;left:0;right:0;top:60px;text-align:center;font-weight:700;font-size:96px;line-height:1">¡Feliz <span style="color:#3FD6D2">Navidad!</span></div>
<div style="position:absolute;left:0;right:0;top:1110px;text-align:center;color:#0F2A33;font-weight:700;font-size:50px">Que todo llegue a destino. 🎄</div>
<div style="position:absolute;left:0;right:0;bottom:50px;display:flex;justify-content:center"><img src="{A}/logos/logo_color.png" style="height:80px"></div>'''
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width':1080,'height':1350})
    tmp = f'{OUT}/_s.html'; open(tmp,'w').write(f'<html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{H}</body></html>')
    pg.goto(f'file://{tmp}'); pg.wait_for_timeout(500); pg.screenshot(path=f'{OUT}/_t.png')
    Image.open(f'{OUT}/_t.png').convert('RGB').save(f'{OUT}/feliz-navidad_1.jpg', quality=92)
    b.close()
os.remove(f'{OUT}/_s.html'); os.remove(f'{OUT}/_t.png'); print('ok')
