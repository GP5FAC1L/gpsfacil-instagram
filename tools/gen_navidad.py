# Navidad: "¿Alguien vio a los renos?" — ilustración nocturna con colores (no la placa plana turquesa)
import os, random
from playwright.sync_api import sync_playwright
from PIL import Image
ROOT = os.path.abspath(os.path.dirname(__file__) + '/..')
A = f'file://{ROOT}/assets'
F = '/usr/share/fonts/truetype/google-fonts'
OUT = f'{ROOT}/2026-12/navidad-renos'; os.makedirs(OUT, exist_ok=True)
random.seed(3)
STARS = ''.join(f'<circle cx="{random.randint(0,1080)}" cy="{random.randint(0,900)}" r="{random.choice([1.5,2,2.5,3.5])}" fill="#fff" opacity="{random.uniform(.4,1):.2f}"/>' for _ in range(160))
SNOW = ''.join(f'<circle cx="{random.randint(0,1080)}" cy="{random.randint(0,1350)}" r="{random.choice([3,4,5,7])}" fill="#fff" opacity="{random.uniform(.35,.9):.2f}"/>' for _ in range(70))
CSS = f'''@font-face{{font-family:P;src:url({F}/Poppins-Bold.ttf);font-weight:700}}
@font-face{{font-family:P;src:url({F}/Poppins-Medium.ttf);font-weight:500}}
*{{box-sizing:border-box}}body{{margin:0;width:1080px;height:1350px;font-family:P,'Noto Color Emoji';overflow:hidden;position:relative;color:#fff;
background:linear-gradient(180deg,#0B1530 0%,#1B1F4B 45%,#3A2C6B 75%,#5B3F7E 100%)}}
.bubble{{background:#fff;color:#0F2A33;border-radius:36px;padding:30px 40px;font-weight:700;font-size:50px;line-height:1.2;display:inline-block;box-shadow:0 20px 50px rgba(0,0,0,.35)}}
.mk{{position:absolute;left:60px;bottom:44px;z-index:9}}.mk img{{height:62px;display:block}}
.pg{{position:absolute;right:60px;bottom:58px;font-weight:500;font-size:26px;color:#D9D6F2;z-index:9}}
.sil{{filter:brightness(0);}}
'''
HILLS = '''<svg width="1080" height="1350" style="position:absolute;left:0;top:0">
<path d="M0 1080 C 200 1000, 380 1040, 560 1010 S 900 960, 1080 1000 V1350 H0Z" fill="#DCE8F2"/>
<path d="M0 1150 C 260 1090, 520 1140, 760 1100 S 1000 1080, 1080 1100 V1350 H0Z" fill="#F4F8FB"/>
</svg>'''
def houses(lit=True):
    h = ''
    for i, (x, w, hh) in enumerate([(70,150,150),(250,120,120),(700,170,170),(900,130,130)]):
        y = 1095 - hh
        h += (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{hh}px;background:#2A2550;border-radius:8px">'
              f'<div style="position:absolute;left:-14px;right:-14px;top:-{w//2-10}px;height:0;border-left:{w//2+14}px solid transparent;border-right:{w//2+14}px solid transparent;border-bottom:{w//2-10}px solid #F4F8FB"></div>'
              f'<div style="position:absolute;left:{w//2-22}px;top:{hh//3}px;width:44px;height:44px;border-radius:6px;background:#FFD36B;box-shadow:0 0 30px #FFC23A"></div></div>')
    return h
MOON = '<div style="position:absolute;left:560px;top:330px;width:400px;height:400px;border-radius:50%;background:radial-gradient(circle at 40% 40%,#FFF6D8,#FFE08A 60%,#F7C860);box-shadow:0 0 160px 40px rgba(255,224,138,.35)"></div>'
TEAM = '<div style="position:absolute;left:{x}px;top:{y}px;font-size:{s}px;white-space:nowrap;transform:rotate(-8deg)" class="{c}">🦌🦌🦌🛷</div>'
MK = f'<div class="mk"><img src="{A}/logos/logo_blanco.png"></div>'
MKC = f'<div class="mk"><img src="{A}/logos/logo_color.png" style="height:70px"></div>'

p1 = f'''<svg width="1080" height="1350" style="position:absolute;left:0;top:0">{STARS}</svg>{MOON}
{TEAM.format(x=470,y=470,s=110,c="sil")}
{HILLS}{houses()}
<svg width="1080" height="1350" style="position:absolute;left:0;top:0;z-index:5">{SNOW}</svg>
<div style="position:absolute;left:80px;right:80px;top:90px;z-index:6">
<div style="font-weight:700;font-size:40px;color:#7FE3E0;margin-bottom:24px">24 de diciembre, 23:59.</div>
<div class="bubble">Papá Noel:<br>“¿Alguien vio<br>a los renos?” 😰</div></div>
{MKC}<div class="pg" style="color:#0F2A33;font-weight:700">1/2 →</div>'''

p2 = f'''<div style="position:absolute;inset:0;background:radial-gradient(circle at 70% 35%,#24205A 0%,#0B1530 55%,#050914 100%)"></div>
<svg width="1080" height="1350" style="position:absolute;left:0;top:0">
<defs><pattern id="g" width="90" height="90" patternUnits="userSpaceOnUse"><path d="M90 0H0V90" fill="none" stroke="#1EBDBA" stroke-opacity=".13" stroke-width="2"/></pattern></defs>
<rect width="1080" height="1350" fill="url(#g)"/>{STARS}
<circle cx="700" cy="420" r="300" fill="none" stroke="#1EBDBA" stroke-opacity=".25" stroke-width="2" stroke-dasharray="6 14"/>
<path d="M300 1065 C 860 1075, 1060 820, 875 520" fill="none" stroke="#3FD6D2" stroke-width="8" stroke-dasharray="4 24" stroke-linecap="round"/>
</svg>
<div style="position:absolute;left:60px;top:1000px;width:230px;height:230px;border-radius:50%;background:radial-gradient(circle at 35% 35%,#6FD3F0,#2B7BB9 55%,#1B4F7A);overflow:hidden;box-shadow:0 0 60px rgba(111,211,240,.45)">
<div style="position:absolute;left:40px;top:50px;width:90px;height:70px;border-radius:50% 40% 60% 45%;background:#5DBB7A"></div>
<div style="position:absolute;left:120px;top:130px;width:70px;height:60px;border-radius:40% 60% 45% 55%;background:#5DBB7A"></div></div>
<div style="position:absolute;left:105px;top:1235px;font-weight:700;font-size:24px;color:#9FB3D9">Tierra</div>
<div style="position:absolute;left:530px;top:250px;width:340px;height:340px;border-radius:50%;background:radial-gradient(circle at 40% 38%,#FFF6D8,#E9E2CF 55%,#C9C1AE);box-shadow:0 0 120px 30px rgba(255,240,200,.25)">
<div style="position:absolute;left:60px;top:90px;width:70px;height:70px;border-radius:50%;background:rgba(150,140,120,.35)"></div>
<div style="position:absolute;left:200px;top:180px;width:90px;height:90px;border-radius:50%;background:rgba(150,140,120,.3)"></div>
<div style="position:absolute;left:150px;top:60px;width:40px;height:40px;border-radius:50%;background:rgba(150,140,120,.3)"></div></div>
<img src="{A}/logos/pin.png" style="position:absolute;left:625px;top:220px;width:150px;z-index:4;filter:drop-shadow(0 0 30px rgba(30,189,186,.9))">
<div style="position:absolute;left:520px;top:130px;background:#fff;color:#0F2A33;border-radius:22px;padding:14px 26px;font-weight:700;font-size:30px;box-shadow:0 20px 40px rgba(0,0,0,.4);z-index:4">Renos · visto hace instantes</div>
<div style="position:absolute;left:600px;top:600px;font-size:90px;white-space:nowrap;transform:rotate(-12deg);z-index:4">🦌🦌🦌🛷</div>
<div style="position:absolute;left:80px;right:80px;top:770px;z-index:6">
<div style="font-weight:700;font-size:72px;line-height:1.05;text-shadow:0 6px 30px rgba(0,0,0,.5)">Este año, los renos<br>salen con <span style="color:#3FD6D2">GPS Fácil.</span></div>
<div style="font-weight:500;font-size:32px;color:#C9D6F0;margin-top:18px;margin-left:290px">Hasta la Luna y volver. 🎄</div></div>
<div style="position:absolute;left:340px;bottom:150px;z-index:9;font-weight:700;font-size:32px;line-height:1.4">¿Lo tuyo también se escapa?<br><span style="color:#3FD6D2">www.gpsfacil.com</span> · 261 533-8863</div>
<div class="mk" style="left:auto;right:60px;bottom:60px"><img src="{A}/logos/logo_blanco.png" style="height:56px"></div>'''

with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width':1080,'height':1350})
    for n, h in {1: p1, 2: p2}.items():
        tmp = f'{OUT}/_s.html'; open(tmp,'w').write(f'<html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{h}</body></html>')
        pg.goto(f'file://{tmp}'); pg.wait_for_timeout(500); pg.screenshot(path=f'{OUT}/_t.png')
        Image.open(f'{OUT}/_t.png').convert('RGB').save(f'{OUT}/navidad-renos_{n}.jpg', quality=92)
    b.close()
os.remove(f'{OUT}/_s.html'); os.remove(f'{OUT}/_t.png'); print('ok')
