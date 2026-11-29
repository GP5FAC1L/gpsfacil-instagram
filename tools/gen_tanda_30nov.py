# Semana 30/11: humor flotas "el taller", carrusel "Cosas a las que les pusimos GPS", humor "sin contrato"
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from playwright.sync_api import sync_playwright
from PIL import Image

ROOT = os.path.abspath(os.path.dirname(__file__) + '/..')
A = f'file://{ROOT}/assets'
TMP = f'{ROOT}/_tmp'; os.makedirs(TMP, exist_ok=True)
F = '/usr/share/fonts/truetype/google-fonts'
CSS = f'''@font-face{{font-family:P;src:url({F}/Poppins-Bold.ttf);font-weight:700}}
@font-face{{font-family:P;src:url({F}/Poppins-Medium.ttf);font-weight:500}}
*{{box-sizing:border-box}}body{{margin:0;width:1080px;height:1350px;font-family:P,'Noto Color Emoji';overflow:hidden;position:relative;background:#0F2A33;color:#fff}}
.t{{position:absolute;left:80px;right:80px;top:90px;z-index:3}}
.k{{display:inline-flex;align-items:center;gap:14px;background:rgba(255,255,255,.08);font-weight:700;font-size:24px;letter-spacing:3px;padding:10px 22px;border-radius:40px}}
h1{{font-weight:700;font-size:80px;line-height:1.05;margin:28px 0 18px}}h1 span{{color:#3FD6D2}}
p{{font-weight:500;font-size:34px;margin:0;line-height:1.35;color:#BFE6E4}}
.mk{{position:absolute;left:60px;bottom:44px;z-index:5}}.mk img{{height:62px;display:block}}
.pg{{position:absolute;right:60px;bottom:58px;font-weight:500;font-size:26px;color:#8FBFBD;z-index:5}}
.glow{{position:absolute;width:900px;height:900px;border-radius:50%;background:radial-gradient(circle,rgba(30,189,186,.33),rgba(30,189,186,0) 70%)}}
.li{{font-weight:700;font-size:38px;line-height:1.3;margin:0 0 28px;display:flex;gap:22px;align-items:flex-start}}
.li b{{flex:none;width:54px;height:54px;border-radius:16px;background:#1EBDBA;color:#0F2A33;display:flex;align-items:center;justify-content:center;font-size:30px}}
.li small{{display:block;font-weight:500;font-size:27px;color:#BFE6E4}}
.cta{{position:absolute;left:80px;bottom:160px;font-weight:700;font-size:38px;line-height:1.45;z-index:5}}
.bubble{{background:#fff;color:#0F2A33;border-radius:36px;padding:34px 40px;font-weight:700;font-size:44px;line-height:1.25;position:relative}}
.big{{width:300px;height:300px;border-radius:50%;background:#123540;border:6px solid #1EBDBA;display:flex;align-items:center;justify-content:center;font-size:170px;box-shadow:0 0 120px rgba(30,189,186,.35)}}
.num{{font-weight:700;font-size:130px;color:#1EBDBA;opacity:.25;position:absolute;right:80px;top:70px}}
'''
MK = f'<div class="mk"><img src="{A}/logos/logo_blanco.png"></div>'
CTA = '<div class="cta">Consultanos<br><span style="color:#3FD6D2">www.gpsfacil.com</span> · 261 533-8863</div>'
def k(t): return f'<span class="k">{t}</span>'

GRID = '''<defs><pattern id="g" width="90" height="90" patternUnits="userSpaceOnUse"><path d="M90 0H0V90" fill="none" stroke="#1EBDBA" stroke-opacity=".10" stroke-width="2"/></pattern></defs>
<rect width="1080" height="1350" fill="url(#g)"/>'''

def caso(n, tot, emoji, titulo, sub, pos='right:-350px;top:-250px'):
    return f'''<div class="glow" style="{pos}"></div><div class="num">0{n-1}</div>
<div class="t">{k('COSAS A LAS QUE LES PUSIMOS GPS')}</div>
<div class="big" style="position:absolute;left:80px;top:300px">{emoji}</div>
<div style="position:absolute;left:80px;right:80px;top:680px">
<h1 style="font-size:76px">{titulo}</h1><p>{sub}</p></div>{MK}<div class="pg">{n}/{tot} →</div>'''

TOT = 7
pages = {
 '2026-11/humor-taller': {
  1: f'''<div class="glow" style="right:-300px;top:-200px"></div>
<div class="t">{k('¿TENÉS FLOTA?')}
<div style="font-weight:700;font-size:46px;color:#3FD6D2;margin:170px 0 28px">El chofer:</div>
<div class="bubble" style="font-size:56px;padding:40px 48px">“Estuve toda la tarde en el taller.”</div>
<div style="font-weight:700;font-size:46px;color:#3FD6D2;margin:120px 0 28px">El mapa:</div>
<div style="display:flex;gap:30px;align-items:center"><div style="font-size:170px">👀</div><div style="font-weight:700;font-size:76px;line-height:1.12">Frente a<br>la parrilla. 🍖</div></div>
</div>{MK}<div class="pg">1/3 →</div>''',
  2: f'''<svg width="1080" height="1350" style="position:absolute;left:0;top:0">{GRID}
<path d="M-20 980 C 200 960, 300 860, 480 840 S 760 760, 1120 720" fill="none" stroke="#2C5260" stroke-width="34" stroke-linecap="round"/>
<path d="M300 -20 C 320 300, 420 600, 480 840 S 560 1200, 600 1380" fill="none" stroke="#2C5260" stroke-width="34" stroke-linecap="round"/>
<path d="M-20 980 C 200 960, 300 860, 480 840 S 760 760, 1120 720" fill="none" stroke="#3E6B79" stroke-width="4" stroke-dasharray="26 22"/>
</svg>
<div style="position:absolute;left:120px;top:1050px;display:flex;align-items:center;gap:16px;opacity:.75">
<div style="width:90px;height:90px;border-radius:24px;background:#1b3a45;display:flex;align-items:center;justify-content:center;font-size:54px">🔧</div>
<div style="font-weight:700;font-size:30px;color:#8FBFBD">Taller<br><span style="font-weight:500;font-size:24px">(vacío)</span></div></div>
<div style="position:absolute;left:760px;top:650px;font-size:80px">🍖</div>
<img src="{A}/logos/pin.png" style="position:absolute;left:620px;top:590px;width:150px">
<div style="position:absolute;left:420px;top:500px;background:#fff;color:#0F2A33;border-radius:22px;padding:14px 24px;font-weight:700;font-size:30px;box-shadow:0 20px 40px rgba(0,0,0,.4)">Visto hace instantes</div>
<div class="t"><h1 style="margin-top:0;font-size:72px">Dónde está cada<br>vehículo, <span>en tiempo real.</span></h1>
<p>Desde tu celular. Sin llamar a nadie.</p></div>{MK}<div class="pg">2/3 →</div>''',
  3: f'''<div class="glow" style="left:-300px;bottom:-250px"></div>
<div class="t" style="top:130px">{k('FLOTAS · REMISES · CAMIONES')}
<h1 style="font-size:76px">Toda tu flota,<br><span>en un mapa.</span></h1>
<div style="margin-top:60px">
<div class="li"><b>✓</b><div>Ubicación de cada vehículo<small>en tiempo real</small></div></div>
<div class="li"><b>✓</b><div>Km y services con GF Service<small>gratis para clientes GPS Fácil</small></div></div>
<div class="li"><b>✓</b><div>Sin contrato ni permanencia</div></div>
<div class="li"><b>✓</b><div>Instalamos en Mendoza y Buenos Aires<small>o lo instala tu técnico</small></div></div>
</div></div>{CTA}{MK}<div class="pg">3/3</div>''',
 },
 '2026-12/cosas-con-gps': {
  1: f'''<div class="glow" style="right:-300px;top:-200px"></div>
<div class="t"><h1 style="font-size:92px;margin-top:40px">Cosas a las que<br>les pusimos<br><span>GPS</span> 👇</h1>
<p style="font-size:40px">(sí, en serio)</p></div>
<div style="position:absolute;left:80px;right:80px;top:820px;display:flex;justify-content:space-between">''' +
  ''.join(f'<div style="width:160px;height:160px;border-radius:40px;background:#123540;border:3px solid #1EBDBA;display:flex;align-items:center;justify-content:center;font-size:90px">{e}</div>' for e in ['🚤','💆','🌏','✨','🏔️']) +
  f'''</div>{MK}<div class="pg">1/{TOT} →</div>''',
  2: caso(2, TOT, '🚤', 'Lanchas en el<br><span>río Paraná.</span>', 'Cada una en el mapa,<br>desde el celular del dueño.'),
  3: caso(3, TOT, '💆', 'Sillones masajeadores<br><span>en Barcelona.</span>', 'Sí, en España. El cliente sabía<br>dónde estaba cada sillón.', 'left:-350px;top:-250px'),
  4: caso(4, TOT, '🌏', 'Una persona en<br><span>Sídney, Australia.</span>', 'Del otro lado del mundo,<br>y en el mapa igual.'),
  5: caso(5, TOT, '✨', 'Depiladoras láser<br><span>y lipofrost.</span>', 'Ubicación y horas de uso<br>de cada máquina.', 'left:-350px;top:-250px'),
  6: caso(6, TOT, '🏔️', 'Un andinista hasta<br><span>la cumbre del Aconcagua.</span>', 'Donde no había señal,<br>montamos nuestra propia red.'),
  7: f'''<div class="glow" style="left:-300px;bottom:-250px"></div>
<div class="t" style="top:150px">{k('SI LE ENTRA UN GPS, LO VES')}
<h1 style="font-size:80px">¿Y vos qué<br>tenés para<br><span>ponerle GPS?</span></h1>
<div style="margin-top:60px">
<div class="li"><b>✓</b><div>Vehículos, flotas, máquinas, equipos</div></div>
<div class="li"><b>✓</b><div>Sin contrato ni permanencia</div></div>
</div></div>{CTA}{MK}<div class="pg">{TOT}/{TOT}</div>''',
 },
 '2026-12/sin-contrato': {
  1: f'''<div class="glow" style="right:-300px;top:-200px"></div>
<div class="t"><h1 style="font-size:70px;margin-top:20px">Cosas que duran más<br>que un contrato con<br><span>GPS Fácil:</span></h1>
<div style="margin-top:60px">''' + ''.join(f'<div class="li" style="font-size:44px;margin-bottom:34px"><span style="font-size:60px;line-height:1">{e}</span><div>{t}</div></div>' for e, t in [('🧉','Un mate lavado'),('📞','Un “te llamo mañana”'),('🍦','Un helado en enero en Mendoza'),('🚦','Un semáforo en rojo')]) +
  '''</div>
<div class="bubble" style="margin-top:40px;display:inline-block;font-size:40px;padding:24px 34px">Spoiler: no hay contrato. 🤷</div>
</div>''' + MK + '<div class="pg">1/2 →</div>',
  2: f'''<div class="glow" style="left:-300px;bottom:-250px"></div>
<div class="t" style="top:150px">{k('SIN LETRA CHICA')}
<h1 style="font-size:80px">Sin contrato.<br>Sin permanencia.<br><span>Lo usás mientras<br>te sirva.</span></h1>
<div style="margin-top:50px">
<div class="li"><b>✓</b><div>Tu auto, camión o flota en el mapa<small>en tiempo real, desde tu celular</small></div></div>
<div class="li"><b>✓</b><div>Instalamos en Mendoza y Buenos Aires<small>o lo instala tu técnico</small></div></div>
</div></div>{CTA}{MK}<div class="pg">2/2</div>''',
 },
}
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1080, 'height': 1350})
    for piece, pp in pages.items():
        out = f'{ROOT}/{piece}'; os.makedirs(out, exist_ok=True); name = piece.split('/')[1]
        for n, h in pp.items():
            tmp = f'{TMP}/_s.html'
            open(tmp, 'w').write(f'<html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{h}</body></html>')
            pg.goto(f'file://{tmp}'); pg.wait_for_timeout(400); pg.screenshot(path=f'{TMP}/_t.png')
            Image.open(f'{TMP}/_t.png').convert('RGB').save(f'{out}/{name}_{n}.jpg', quality=92)
    b.close()
import shutil; shutil.rmtree(TMP)
print('ok')
