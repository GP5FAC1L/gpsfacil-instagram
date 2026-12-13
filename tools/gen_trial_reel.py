"""Convierte un meme de placas 1080x1350 en un trial reel 1080x1920 (9:16) de ~7 s.

Uso: python3 tools/gen_trial_reel.py <salida.mp4> <seg_por_placa,...> <placa1.jpg> [placa2.jpg ...]
Tapa el paginado "1/2 →" de las placas, suma texto arriba (gancho) y abajo (seguí a @gpsfacil),
zoom lento en cada placa y pista de audio silenciosa.
"""
import subprocess, sys, tempfile, os
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30
BG = (15, 42, 51)
TURQ = (30, 189, 186)
FONT_B = "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"
FONT_M = "/usr/share/fonts/truetype/google-fonts/Poppins-Medium.ttf"

out, durs, plates = sys.argv[1], [float(x) for x in sys.argv[2].split(",")], sys.argv[3:]
TOP = os.environ.get("TOP", "¿A quién no le pasó?")
BOTTOM = os.environ.get("BOTTOM", "Seguí a @gpsfacil")

def prep(p):
    im = Image.open(p).convert("RGB")
    # tapa el paginado copiando el fondo de al lado (respeta grillas/degradés)
    im.paste(im.crop((920 - 180, 1240, 1060 - 180, 1305)), (920, 1240))
    return im

def frame(plate, z):
    c = Image.new("RGB", (W, H), BG)
    pw, ph = int(1080 * z), int(1350 * z)
    pl = plate.resize((pw, ph), Image.LANCZOS)
    # recorta al ancho de la pantalla manteniendo centro
    x0 = (pw - W) // 2
    pl = pl.crop((x0, 0, x0 + W, ph))
    # bordes superior/inferior difuminados al fondo para que no se vea el corte
    m = Image.new("L", (W, ph), 255)
    md = ImageDraw.Draw(m)
    for y in range(180):
        md.line([(0, y), (W, y)], fill=int(255 * y / 180))
    for y in range(30):
        md.line([(0, ph - 1 - y), (W, ph - 1 - y)], fill=int(255 * y / 30))
    c.paste(pl, (0, (H - ph) // 2), m)
    d = ImageDraw.Draw(c)
    ft = ImageFont.truetype(FONT_B, 62)
    fb = ImageFont.truetype(FONT_M, 44)
    tw = d.textlength(TOP, font=ft)
    d.text(((W - tw) / 2, 170), TOP, font=ft, fill=TURQ)
    bw = d.textlength(BOTTOM, font=fb)
    d.text(((W - bw) / 2, H - 230), BOTTOM, font=fb, fill=(255, 255, 255))
    return c

tmp = tempfile.mkdtemp()
n = 0
for p, dur in zip(plates, durs):
    plate = prep(p)
    k = int(dur * FPS)
    for i in range(k):
        frame(plate, 1.0 + 0.04 * i / k).save(f"{tmp}/f{n:05d}.png")
        n += 1
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", f"{tmp}/f%05d.png",
                "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo", "-shortest",
                "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
                "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", out], check=True)
print("ok", out, n / FPS, "s")
