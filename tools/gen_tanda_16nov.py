# Semana 16/11: humor estacionamiento (GF Radar), estética horas de uso (GF Estética), equipos de alquiler (humor)
import os, random
from playwright.sync_api import sync_playwright
from PIL import Image

ROOT = os.path.abspath(os.path.dirname(__file__) + '/..')
A = f'file://{ROOT}/assets'
TMP = f'{ROOT}/2026-11/_tmp'
os.makedirs(TMP, exist_ok=True)
for n in ['radar_donde_esta', 'estetica_equipos', 'estetica_mantenimiento']:
    Image.open(f'{ROOT}/assets/apps/{n}.png').convert('RGB').crop((95, 290, 715, 1440)).save(f'{TMP}/{n}.png')

F = '/usr/share/fonts/truetype/google-fonts'
CSS = f'''@font-face{{font-family:P;src:url({F}/Poppins-Bold.ttf);font-weight:700}}
@font-face{{font-family:P;src:url({F}/Poppins-Medium.ttf);font-weight:500}}
*{{box-sizing:border-box}}body{{margin:0;width:1080px;height:1350px;font-family:P,'Noto Color Emoji';overflow:hidden;position:relative;background:#0F2A33;color:#fff}}
.t{{position:absolute;left:80px;right:80px;top:90px;z-index:3}}
.k{{display:inline-flex;align-items:center;gap:14px;background:rgba(255,255,255,.08);font-weight:700;font-size:24px;letter-spacing:3px;padding:10px 22px 10px 12px;border-radius:40px}}
.k img{{width:48px;height:48px;border-radius:12px}}
.k.n{{padding:10px 22px}}
h1{{font-weight:700;font-size:80px;line-height:1.05;margin:28px 0 18px}}h1 span{{color:#3FD6D2}}
p{{font-weight:500;font-size:34px;margin:0;line-height:1.35;color:#BFE6E4}}
.ph{{position:absolute;border-radius:48px 48px 0 0;overflow:hidden;box-shadow:0 40px 90px rgba(0,0,0,.5);border:10px solid #1b1f22;border-bottom:none}}
.ph img{{display:block;width:100%}}
.mk{{position:absolute;left:60px;bottom:44px;z-index:5}}.mk img{{height:62px;display:block}}
.pg{{position:absolute;right:60px;bottom:58px;font-weight:500;font-size:26px;color:#8FBFBD;z-index:5}}
.glow{{position:absolute;width:900px;height:900px;border-radius:50%;background:radial-gradient(circle,rgba(30,189,186,.33),rgba(30,189,186,0) 70%)}}
.fade{{position:absolute;left:0;right:0;bottom:0;height:200px;background:linear-gradient(180deg,rgba(15,42,51,0),#0F2A33 75%);z-index:4}}
.li{{font-weight:700;font-size:38px;line-height:1.3;margin:0 0 28px;display:flex;gap:22px;align-items:flex-start}}
.li b{{flex:none;width:54px;height:54px;border-radius:16px;background:#1EBDBA;color:#0F2A33;display:flex;align-items:center;justify-content:center;font-size:30px}}
.li small{{display:block;font-weight:500;font-size:27px;color:#BFE6E4}}
.cta{{position:absolute;left:80px;bottom:160px;font-weight:700;font-size:38px;line-height:1.45;z-index:5}}
.bubble{{background:#fff;color:#0F2A33;border-radius:36px;padding:34px 40px;font-weight:700;font-size:44px;line-height:1.25;position:relative}}
'''
MK = f'<div class="mk"><img src="{A}/logos/logo_blanco.png"></div>'
CTA = '<div class="cta">Consultanos<br><span style="color:#3FD6D2">www.gpsfacil.com</span> · 261 533-8863</div>'
def phone(src, style): return f'<div class="ph" style="{style}"><img src="file://{TMP}/{src}.png"></div><div class="fade"></div>'
def k(ic, txt): return f'<span class="k"><img src="{A}/logos/{ic}.png">{txt}</span>' if ic else f'<span class="k n">{txt}</span>'

# --- estacionamiento: grilla de autos vista desde arriba (SVG) ---
random.seed(7)
cols = ['#C9D3D6', '#8C9AA0', '#E8ECEE', '#5E6E74', '#B7C2C6', '#2F4A54', '#D9DFE1']
cars = ''
for r in range(4):
    y = 30 + r * 175
    for c in range(8):
        x = 18 + c * 128
        col = random.choice(cols)
        cars += (f'<g transform="translate({x},{y})"><rect width="96" height="150" rx="26" fill="{col}"/>'
                 f'<rect x="12" y="24" width="72" height="30" rx="10" fill="#0F2A33" opacity=".75"/>'
                 f'<rect x="12" y="100" width="72" height="24" rx="10" fill="#0F2A33" opacity=".6"/></g>')
    if r in (0, 2):
        pass
lines = ''.join(f'<line x1="{12+c*128}" y1="{20+r*175}" x2="{12+c*128}" y2="{190+r*175}" stroke="#fff" stroke-opacity=".35" stroke-width="4"/>' for r in range(4) for c in range(9))
LOT = f'<svg width="1040" height="740" style="position:absolute;left:20px;top:520px">{lines}{cars}</svg>'

pages = {
 'humor-estacionamiento': {
  1: f'''<div style="position:absolute;inset:0;background:#2A3F47"></div>{LOT}
<div style="position:absolute;left:0;right:0;top:0;height:560px;background:linear-gradient(180deg,#0F2A33 70%,rgba(15,42,51,0))"></div>
<div class="t"><div style="font-weight:700;font-size:40px;color:#3FD6D2;margin-bottom:22px">Yo saliendo del shopping:</div>
<div class="bubble">“Lo dejé al lado de un auto gris.”</div>
<div style="font-weight:500;font-size:34px;margin-top:26px;color:#BFE6E4">Todos los autos:</div></div>
<div style="position:absolute;left:470px;top:840px;font-size:150px;z-index:3;filter:drop-shadow(0 10px 20px rgba(0,0,0,.5))">😵‍💫</div>
<div style="position:absolute;left:0;right:0;bottom:0;height:200px;background:linear-gradient(180deg,rgba(15,42,51,0),#0F2A33 70%);z-index:4"></div>
{MK}<div class="pg">1/2 →</div>''',
  2: f'''<div class="glow" style="right:-350px;top:-250px"></div>
<div class="t">{k('ic_radar','GF RADAR')}<h1>Yo con<br><span>GF Radar:</span></h1>
<p>“346 metros, hacia el noroeste.”<br>Y me dice cómo llegar. 😎</p>
<div style="font-weight:700;font-size:30px;margin-top:22px">Gratis para <span style="color:#3FD6D2">clientes GPS Fácil</span></div></div>
{phone('radar_donde_esta','left:210px;right:210px;top:640px')}{MK}
<div class="pg">2/2</div>''',
 },
 'estetica-horas': {
  1: f'''<div class="glow" style="right:-300px;top:-200px"></div>
<div class="t">{k('ic_estetica','CENTROS DE ESTÉTICA')}<h1>¿Cuántas horas<br>de uso tiene<br><span>tu láser hoy?</span></h1>
<p>Si la respuesta es “ni idea”, deslizá →</p></div>
<div style="position:absolute;left:80px;top:800px;display:flex;gap:20px;align-items:flex-end">''' + ''.join('<div style="width:150px;height:200px;border-radius:24px;background:#123540;border:3px solid #1EBDBA;display:flex;align-items:center;justify-content:center;font-weight:700;font-size:120px;color:#3FD6D2">?</div>' for _ in range(4)) + '''<div style="font-weight:700;font-size:72px;margin-left:8px">h</div></div>
<div style="position:absolute;left:80px;top:1050px;font-weight:500;font-size:30px;color:#8FBFBD">Depiladoras láser, lipofrost y más.</div>''' + MK + '<div class="pg">1/4</div>',
  2: f'''<div class="glow" style="left:-350px;top:-250px"></div>
<div class="t">{k('ic_estetica','GF ESTÉTICA')}<h1>Todas tus máquinas,<br><span>de un vistazo.</span></h1>
<p>Horas de uso de cada equipo y<br>qué mantenimiento le toca.</p></div>
{phone('estetica_equipos','left:210px;right:210px;top:620px')}{MK}<div class="pg">2/4</div>''',
  3: f'''<div class="glow" style="right:-350px;top:-250px"></div>
<div class="t">{k('ic_estetica','GF ESTÉTICA')}<h1>Filtros, calibración<br><span>y service, al día.</span></h1>
<p>Y si hace falta, restringís el uso<br>con un botón.</p></div>
<div class="ph" style="left:210px;right:210px;top:560px"><img src="file://{TMP}/estetica_mantenimiento.png"></div>{MK}<div class="pg">3/4</div>''',
  4: f'''<div class="glow" style="left:-300px;bottom:-250px"></div>
<div class="t" style="top:150px">{k('ic_estetica','GF ESTÉTICA')}
<h1 style="font-size:78px">Gratis para<br><span>clientes GPS Fácil.</span></h1>
<div style="margin-top:80px">
<div class="li"><b>✓</b><div>Varias máquinas, varias sucursales<small>todo en una sola app</small></div></div>
<div class="li"><b>✓</b><div>Ubicación de cada equipo<small>en tiempo real, en tu celular</small></div></div>
<div class="li"><b>✓</b><div>Sin contrato ni permanencia</div></div>
</div></div>{CTA}{MK}<div class="pg">4/4</div>''',
 },
 'equipos-alquiler': {
  1: f'''<div class="glow" style="right:-300px;top:-200px"></div>
<div class="t">{k(None,'¿ALQUILÁS EQUIPOS?')}
<div style="font-weight:700;font-size:40px;color:#3FD6D2;margin:140px 0 24px">Lo que te dijo el cliente:</div>
<div class="bubble">“Lo uso el finde acá cerquita y te lo devuelvo el lunes.”</div>
<div style="font-weight:700;font-size:40px;color:#3FD6D2;margin:80px 0 24px">Lo que dice el mapa:</div>
<div style="display:flex;gap:24px;align-items:center"><div style="font-size:120px">👀</div><div style="font-weight:700;font-size:56px;line-height:1.15">Miércoles.<br>A 80 km.</div></div>
</div>{MK}<div class="pg">1/3 →</div>''',
  2: '''<svg width="1080" height="1350" style="position:absolute;left:0;top:0">
<defs><pattern id="g" width="90" height="90" patternUnits="userSpaceOnUse"><path d="M90 0H0V90" fill="none" stroke="#1EBDBA" stroke-opacity=".10" stroke-width="2"/></pattern></defs>
<rect width="1080" height="1350" fill="url(#g)"/>
<path d="M-20 1180 C 200 1100, 260 980, 420 930 S 700 820, 760 640 S 900 620, 1120 600" fill="none" stroke="#2C5260" stroke-width="34" stroke-linecap="round"/>
<path d="M-20 1180 C 200 1100, 260 980, 420 930 S 700 820, 760 640 S 900 620, 1120 600" fill="none" stroke="#3E6B79" stroke-width="4" stroke-dasharray="26 22"/>
<path d="M230 1060 C 330 990, 420 930, 520 890 S 700 800, 760 640 S 820 620, 840 600" fill="none" stroke="#3FD6D2" stroke-width="10" stroke-dasharray="4 26" stroke-linecap="round"/>
<circle cx="230" cy="1060" r="22" fill="#fff"/><circle cx="230" cy="1060" r="10" fill="#0F2A33"/>
</svg>
<div style="position:absolute;left:120px;top:1100px;font-weight:700;font-size:30px;color:#BFE6E4">“Acá cerquita”</div>
<img src="''' + A + '''/logos/pin.png" style="position:absolute;left:790px;top:470px;width:100px">
<div style="position:absolute;left:600px;top:400px;background:#fff;color:#0F2A33;border-radius:22px;padding:14px 24px;font-weight:700;font-size:30px;box-shadow:0 20px 40px rgba(0,0,0,.4)">Visto hace instantes</div>
<div class="t"><h1 style="margin-top:0;font-size:72px">Dónde está cada equipo,<br><span>en tiempo real.</span></h1>
<p>Desde tu celular. Sin llamar a nadie.</p></div>''' + MK + '<div class="pg">2/3</div>',
  3: f'''<div class="glow" style="left:-300px;bottom:-250px"></div>
<div class="t" style="top:130px">{k(None,'SI LE ENTRA UN GPS, LO VES')}
<h1 style="font-size:74px">Generadores, máquinas,<br>sillones masajeadores,<br><span>equipos de estética…</span></h1>
<div style="margin-top:60px">
<div class="li"><b>✓</b><div>Sin contrato ni permanencia</div></div>
<div class="li"><b>✓</b><div>Instalamos en Mendoza y Buenos Aires<small>o lo instala tu técnico</small></div></div>
</div></div>{CTA}{MK}<div class="pg">3/3</div>''',
 },
}
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1080, 'height': 1350})
    for piece, pp in pages.items():
        out = f'{ROOT}/2026-11/{piece}'; os.makedirs(out, exist_ok=True)
        for n, h in pp.items():
            tmp = f'{TMP}/_s.html'
            open(tmp, 'w').write(f'<html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{h}</body></html>')
            pg.goto(f'file://{tmp}'); pg.wait_for_timeout(400); pg.screenshot(path=f'{TMP}/_t.png')
            Image.open(f'{TMP}/_t.png').convert('RGB').save(f'{out}/{piece}_{n}.jpg', quality=92)
    b.close()
import shutil; shutil.rmtree(TMP)
print('ok')
