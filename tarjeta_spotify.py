"""Genera la tarjetita del regalo de Spotify.
Uso:  python tarjeta_spotify.py "correo@ejemplo.com" "contraseña" ["Para Yajayra"]
"""
import sys, math, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter

CORREO = sys.argv[1] if len(sys.argv) > 1 else "tu.correo@ejemplo.com"
CLAVE = sys.argv[2] if len(sys.argv) > 2 else "contraseña123"
PARA = sys.argv[3] if len(sys.argv) > 3 else "Para Yajayra"
OUT = sys.argv[4] if len(sys.argv) > 4 else "regalo-spotify.png"

W, H = 1080, 1350
F = "C:/Windows/Fonts/"
def font(name, size):
    try: return ImageFont.truetype(F + name, size)
    except OSError: return ImageFont.truetype(F + "arial.ttf", size)

GREEN = (30, 215, 96)
PINK = (255, 120, 180)
LAV = (200, 170, 255)
WHITE = (255, 255, 255)

# fondo degradado morado oscuro → vino
img = Image.new("RGB", (W, H))
px = img.load()
for y in range(H):
    t = y / H
    for x in range(W):
        u = x / W
        r = int(28 + 40 * t + 20 * u)
        g = int(12 + 10 * t)
        b = int(48 + 30 * (1 - t) + 10 * u)
        px[x, y] = (r, g, b)

# brillos difusos
glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
gd = ImageDraw.Draw(glow)
gd.ellipse((-200, -150, 600, 600), fill=(160, 90, 220, 110))
gd.ellipse((600, 850, 1350, 1550), fill=(255, 110, 170, 90))
gd.ellipse((650, -100, 1200, 400), fill=(30, 215, 96, 60))
glow = glow.filter(ImageFilter.GaussianBlur(120))
img = Image.alpha_composite(img.convert("RGBA"), glow)
d = ImageDraw.Draw(img)

# estrellitas
random.seed(7)
for _ in range(70):
    x, y, r = random.randint(0, W), random.randint(0, H), random.choice([1, 1, 2, 2, 3])
    d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 255, 255, random.randint(90, 220)))

def note(cx, cy, s, col):
    d.ellipse((cx - s, cy - s * .7, cx + s, cy + s * .7), fill=col)
    d.rectangle((cx + s * .75, cy - s * 3.2, cx + s, cy), fill=col)
    d.polygon([(cx + s * .75, cy - s * 3.2), (cx + s * 2.2, cy - s * 2.4), (cx + s * 2.2, cy - s * 1.8), (cx + s, cy - s * 2.5)], fill=col)

def heart(cx, cy, s, col):
    d.ellipse((cx - s, cy - s * .6, cx, cy + s * .4), fill=col)
    d.ellipse((cx, cy - s * .6, cx + s, cy + s * .4), fill=col)
    d.polygon([(cx - s * .96, cy - s * .02), (cx + s * .96, cy - s * .02), (cx, cy + s * 1.05)], fill=col)

for cx, cy, s, col in [(130, 260, 22, PINK), (950, 200, 18, LAV), (880, 400, 14, GREEN), (90, 420, 12, LAV)]:
    note(cx, cy, s, col)
for cx, cy, s in [(220, 150, 18), (860, 300, 14), (240, 380, 10), (60, 1300, 14), (1020, 1300, 14)]:
    heart(cx, cy, s, PINK)

# audífonos
cx, cy = W // 2, 250
d.arc((cx - 130, cy - 120, cx + 130, cy + 140), 180, 360, fill=WHITE, width=22)
for sx in (-1, 1):
    x = cx + sx * 130
    d.rounded_rectangle((x - 38, cy, x + 38, cy + 120), 26, fill=GREEN)
heart(cx, cy + 40, 34, PINK)

def centered(y, text, f, col):
    w = d.textlength(text, font=f)
    d.text(((W - w) / 2, y), text, font=f, fill=col)

centered(430, PARA, font("segoesc.ttf", 54), (255, 220, 236))
centered(510, "Tu Spotify Premium", font("segoeuib.ttf", 82), WHITE)
centered(615, "Para que escuches todas tus canciones sin anuncios", font("segoeui.ttf", 34), (225, 210, 240))

# tarjeta con los datos
card = (110, 710, W - 110, 1110)
sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
ImageDraw.Draw(sh).rounded_rectangle((card[0], card[1] + 18, card[2], card[3] + 18), 44, fill=(0, 0, 0, 120))
img = Image.alpha_composite(img, sh.filter(ImageFilter.GaussianBlur(22)))
d = ImageDraw.Draw(img)
d.rounded_rectangle(card, 44, fill=(255, 250, 253))

lab = font("segoeuib.ttf", 30)
val_f = font("consolab.ttf", 46)
def field(y, label, value):
    d.text((card[0] + 60, y), label, font=lab, fill=(150, 90, 170))
    size = 46
    vf = val_f
    while d.textlength(value, font=vf) > card[2] - card[0] - 120 and size > 24:
        size -= 2; vf = font("consolab.ttf", size)
    box = (card[0] + 45, y + 44, card[2] - 45, y + 124)
    d.rounded_rectangle(box, 22, fill=(243, 234, 250))
    d.text((card[0] + 70, y + 84), value, font=vf, fill=(40, 20, 50), anchor="lm")

field(755, "CORREO", CORREO)
field(925, "CONTRASEÑA", CLAVE)

centered(1150, "Ya es todo tuyo. Ponle play a lo que quieras", font("segoeui.ttf", 34), (235, 220, 245))
centered(1215, "Con amor, tu enamorado", font("segoesc.ttf", 44), (255, 170, 205))

img.convert("RGB").save(OUT, quality=95)
print("ok", OUT)
