from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor, white, black
from reportlab.lib.units import cm
import math

W, H = A4
OUT = "stickers_lunita.pdf"

PINK = HexColor("#FF9EC7")
HOTPINK = HexColor("#FF5FA2")
PURPLE = HexColor("#9B6BD3")
LAV = HexColor("#E9DDFB")
INK = HexColor("#2B2233")
YELLOW = HexColor("#FFD86B")

def heart(c, x, y, s, color):
    c.setFillColor(color)
    c.setStrokeColor(color)
    p = c.beginPath()
    p.moveTo(x, y - s * 0.9)
    p.curveTo(x - s * 1.4, y + s * 0.1, x - s * 0.6, y + s * 1.1, x, y + s * 0.4)
    p.curveTo(x + s * 0.6, y + s * 1.1, x + s * 1.4, y + s * 0.1, x, y - s * 0.9)
    c.drawPath(p, fill=1, stroke=0)

def star(c, x, y, r, color):
    c.setFillColor(color)
    p = c.beginPath()
    for i in range(10):
        a = math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.45
        px, py = x + rr * math.cos(a), y + rr * math.sin(a)
        (p.moveTo if i == 0 else p.lineTo)(px, py)
    p.close()
    c.drawPath(p, fill=1, stroke=0)

def moon(c, x, y, r, color, bg):
    c.setFillColor(color)
    c.circle(x, y, r, fill=1, stroke=0)
    c.setFillColor(bg)
    c.circle(x + r * 0.45, y + r * 0.3, r * 0.85, fill=1, stroke=0)

def character(c, x, y, s, eyes="open", accessory=None, bg=white):
    """Lunita: a round little black kitty-bat (original character)."""
    # wings
    c.setFillColor(INK)
    for side in (-1, 1):
        p = c.beginPath()
        p.moveTo(x + side * s * 0.75, y + s * 0.1)
        p.lineTo(x + side * s * 1.55, y + s * 0.55)
        p.lineTo(x + side * s * 1.35, y + s * 0.05)
        p.lineTo(x + side * s * 1.6, y - s * 0.25)
        p.lineTo(x + side * s * 1.2, y - s * 0.2)
        p.lineTo(x + side * s * 1.25, y - s * 0.5)
        p.lineTo(x + side * s * 0.75, y - s * 0.25)
        p.close()
        c.drawPath(p, fill=1, stroke=0)
    # ears
    for side in (-1, 1):
        p = c.beginPath()
        p.moveTo(x + side * s * 0.3, y + s * 0.7)
        p.lineTo(x + side * s * 0.75, y + s * 1.25)
        p.lineTo(x + side * s * 0.85, y + s * 0.45)
        p.close()
        c.drawPath(p, fill=1, stroke=0)
        c.setFillColor(PINK)
        p = c.beginPath()
        p.moveTo(x + side * s * 0.45, y + s * 0.72)
        p.lineTo(x + side * s * 0.72, y + s * 1.07)
        p.lineTo(x + side * s * 0.76, y + s * 0.6)
        p.close()
        c.drawPath(p, fill=1, stroke=0)
        c.setFillColor(INK)
    # body
    c.circle(x, y, s * 0.9, fill=1, stroke=0)
    # face patch
    c.setFillColor(LAV)
    c.ellipse(x - s * 0.62, y - s * 0.62, x + s * 0.62, y + s * 0.38, fill=1, stroke=0)
    # eyes
    c.setFillColor(INK)
    c.setStrokeColor(INK)
    c.setLineWidth(s * 0.07)
    c.setLineCap(1)
    for side in (-1, 1):
        ex, ey = x + side * s * 0.28, y - s * 0.05
        mode = eyes
        if eyes == "wink" and side == 1:
            mode = "closed"
        elif eyes == "wink":
            mode = "open"
        if mode == "open":
            c.ellipse(ex - s * 0.1, ey - s * 0.13, ex + s * 0.1, ey + s * 0.13, fill=1, stroke=0)
            c.setFillColor(white)
            c.circle(ex + s * 0.03, ey + s * 0.05, s * 0.04, fill=1, stroke=0)
            c.setFillColor(INK)
        elif mode == "closed":
            p = c.beginPath()
            p.arc(ex - s * 0.11, ey - s * 0.08, ex + s * 0.11, ey + s * 0.1, 20, 140)
            c.drawPath(p, stroke=1, fill=0)
        elif mode == "heart":
            heart(c, ex, ey, s * 0.12, HOTPINK)
            c.setFillColor(INK)
        elif mode == "star":
            star(c, ex, ey, s * 0.15, PURPLE)
            c.setFillColor(INK)
    # cheeks
    c.setFillColor(PINK)
    for side in (-1, 1):
        c.ellipse(x + side * s * 0.45 - s * 0.1, y - s * 0.3, x + side * s * 0.45 + s * 0.1, y - s * 0.2, fill=1, stroke=0)
    # mouth + fang
    c.setLineWidth(s * 0.045)
    p = c.beginPath()
    p.arc(x - s * 0.12, y - s * 0.32, x, y - s * 0.2, 200, 140)
    p.arc(x, y - s * 0.32, x + s * 0.12, y - s * 0.2, 200, 140)
    c.drawPath(p, stroke=1, fill=0)
    c.setFillColor(white)
    p = c.beginPath()
    p.moveTo(x + s * 0.03, y - s * 0.31)
    p.lineTo(x + s * 0.09, y - s * 0.31)
    p.lineTo(x + s * 0.06, y - s * 0.4)
    p.close()
    c.drawPath(p, fill=1, stroke=0)
    # purple bow on head
    c.setFillColor(PURPLE)
    bx, by = x + s * 0.35, y + s * 0.78
    for side in (-1, 1):
        p = c.beginPath()
        p.moveTo(bx, by)
        p.lineTo(bx + side * s * 0.28, by + s * 0.15)
        p.lineTo(bx + side * s * 0.28, by - s * 0.15)
        p.close()
        c.drawPath(p, fill=1, stroke=0)
    c.setFillColor(HOTPINK)
    c.circle(bx, by, s * 0.07, fill=1, stroke=0)
    # accessory held in front
    if accessory == "heart":
        heart(c, x, y - s * 0.75, s * 0.28, HOTPINK)
    elif accessory == "star":
        star(c, x + s * 0.7, y - s * 0.6, s * 0.3, YELLOW)
    elif accessory == "moon":
        moon(c, x - s * 1.0, y - s * 0.85, s * 0.22, YELLOW, bg)
    elif accessory == "hearts":
        heart(c, x - s * 0.95, y + s * 0.85, s * 0.15, HOTPINK)
        heart(c, x + s * 1.0, y + s * 0.95, s * 0.12, PINK)
        heart(c, x + s * 1.15, y + s * 0.6, s * 0.08, HOTPINK)

STICKERS = [
    ("Te quiero", "open", "heart", LAV),
    ("Eres mi persona favorita", "heart", "hearts", HexColor("#FFE3EF")),
    ("Mi amor bonito", "wink", "star", LAV),
    ("Contigo todo es mejor", "open", "moon", HexColor("#FFE3EF")),
    ("Te extraño", "closed", "heart", LAV),
    ("Eres mi lunita", "star", "moon", HexColor("#FFE3EF")),
    ("Un besito para ti", "wink", "hearts", LAV),
    ("Solo tuya / tuyo", "heart", "heart", HexColor("#FFE3EF")),
    ("Mi lugar seguro", "closed", "star", LAV),
    ("Eres preciosa", "star", "hearts", HexColor("#FFE3EF")),
    ("Abrazo gigante", "open", "hearts", LAV),
    ("Siempre tú", "heart", "star", HexColor("#FFE3EF")),
]

def fit_text(c, text, maxw, size):
    while c.stringWidth(text, "Helvetica-Bold", size) > maxw and size > 7:
        size -= 0.5
    return size

def draw_page(c, items, title):
    c.setFillColor(INK)
    c.setFont("Helvetica-Bold", 16)
    c.drawCentredString(W / 2, H - 1.3 * cm, title)
    c.setFont("Helvetica", 9)
    c.setFillColor(PURPLE)
    c.drawCentredString(W / 2, H - 1.8 * cm, "Recorta por la línea punteada")
    cols, rows = 3, 4
    cw = (W - 2 * cm) / cols
    rh = (H - 3 * cm) / rows
    R = min(cw, rh) / 2 - 0.35 * cm
    for i, (text, eyes, acc, bg) in enumerate(items):
        col, row = i % cols, i // cols
        cx = 1 * cm + cw * col + cw / 2
        cy = H - 2.3 * cm - rh * row - rh / 2
        # cut line
        c.setDash(4, 3)
        c.setStrokeColor(HexColor("#B9A6CF"))
        c.setLineWidth(0.8)
        c.circle(cx, cy, R + 0.2 * cm, fill=0, stroke=1)
        c.setDash()
        # sticker background + white border
        c.setFillColor(white)
        c.circle(cx, cy, R, fill=1, stroke=0)
        c.setFillColor(bg)
        c.circle(cx, cy, R - 0.18 * cm, fill=1, stroke=0)
        character(c, cx, cy + R * 0.12, R * 0.42, eyes, acc, bg)
        # label ribbon
        c.setFillColor(HOTPINK)
        rw, rhh = R * 1.55, R * 0.3
        c.roundRect(cx - rw / 2, cy - R * 0.78, rw, rhh, rhh / 2, fill=1, stroke=0)
        c.setFillColor(white)
        size = fit_text(c, text, rw - 0.3 * cm, 11)
        c.setFont("Helvetica-Bold", size)
        c.drawCentredString(cx, cy - R * 0.78 + rhh / 2 - size * 0.35, text)

c = canvas.Canvas(OUT, pagesize=A4)
c.setTitle("Stickers de Lunita")
draw_page(c, STICKERS, "Stickers de Lunita")
c.showPage()
c.save()
print("ok")
