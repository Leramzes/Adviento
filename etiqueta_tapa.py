"""Cartita para pegar por dentro de la tapa de la cajita (lo primero que ve al abrirla).
Uso:  python etiqueta_tapa.py   -> genera etiqueta-tapa.pdf (A4, listo para imprimir)
"""
import os, html, subprocess, tempfile

SALUDO = "Mi amor:"
CARTA = ("Antes de abrir la primera bolsita, quiero que sepas algo: cada una guarda "
         "un pedacito de todo lo que siento por ti. No son solo sorpresas, son "
         "<b>24 maneras de decirte que eres lo más bonito que me ha pasado</b>. "
         "Ojalá cada mañana de diciembre empiece con una sonrisa… "
         "porque las mías empiezan contigo.")
FIRMA = "Te amo hoy, en Navidad y siempre"
CORTA = "Cada bolsita es un pedacito<br>de lo mucho que te amo."  # versión para las pequeñas

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "etiqueta-tapa.pdf")
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
e = html.escape

HEART = '<svg viewBox="0 0 20 18" class="hrt"><path d="M10,17 C-4,8 2,-3 10,4 C18,-3 24,8 10,17Z" fill="#c0263a"/></svg>'
# Guirnalda de luces colgando arriba (SVG original)
LIGHTS = ('<svg viewBox="0 0 200 22" class="lights" preserveAspectRatio="none">'
          '<path d="M0,3 Q25,12 50,4 T100,4 T150,4 T200,3" fill="none" stroke="#2f5d3a" stroke-width="1.2"/>'
          + "".join(
              f'<g transform="translate({x},{4 + (6 if (x // 25) % 2 == 0 else 3):.0f})">'
              f'<rect x="-1.6" y="0" width="3.2" height="2.4" fill="#6b5a3a"/>'
              f'<ellipse cx="0" cy="6" rx="2.6" ry="4" fill="{c}"/></g>'
              for x, c in zip(range(12, 200, 22),
                              ["#d63447", "#e0b03a", "#3d7a4a", "#d63447", "#e0b03a", "#3d7a4a", "#d63447", "#e0b03a", "#3d7a4a"]))
          + '</svg>')


def letter(cls):
    return f"""<div class="cut {cls}"><div class="lab"><div class="in">
  {LIGHTS}
  <div class="hi">{e(SALUDO)}</div>
  <div class="txt">{CARTA}</div>
  <div class="rule"><i></i>{HEART}<i></i></div>
  <div class="sign">{e(FIRMA)}</div>
</div></div></div>"""


def mini():
    return f"""<div class="cut S"><div class="lab"><div class="in">
  {LIGHTS}
  <div class="txt">{CORTA}</div>
  <div class="rule"><i></i>{HEART}<i></i></div>
</div></div></div>"""


PAGE = f"""<!DOCTYPE html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Great+Vibes&family=Playfair+Display:ital,wght@0,700;1,500;1,700&family=Kalam:wght@400;700&display=block" rel="stylesheet">
<style>
@page{{size:A4;margin:0}}
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:210mm;height:297mm}}
body{{font-family:Kalam,cursive;color:#3a2030;-webkit-print-color-adjust:exact;print-color-adjust:exact;
  display:flex;flex-direction:column;align-items:center;padding-top:10mm}}
.hint{{font-size:9pt;color:#9a7a8a;margin-bottom:5mm}}
.row{{display:flex;gap:6mm;margin-top:8mm;align-items:flex-start}}
.cut{{border:1px dashed #b9a6b4;padding:2.5mm;border-radius:6mm}}
.lab{{border-radius:4.5mm;position:relative;overflow:hidden;
  background-image:radial-gradient(circle at 12% 85%,rgba(192,38,58,.06) 0 3mm,transparent 3.2mm),
  radial-gradient(circle at 90% 30%,rgba(47,93,58,.06) 0 2.4mm,transparent 2.6mm),linear-gradient(165deg,#fffaf1,#f7e8d4)}}
.in{{position:absolute;inset:3.2mm;border:.6mm solid #c9a24a;border-radius:3mm;display:flex;flex-direction:column;
  align-items:center;justify-content:center;text-align:center}}
.in::after{{content:'';position:absolute;inset:1.4mm;border:.25mm dashed rgba(201,162,74,.7);border-radius:2mm}}
.lights{{position:absolute;left:3mm;right:3mm;top:1.6mm;width:calc(100% - 6mm)}}
.hi{{font-family:'Great Vibes',cursive;color:#b8232f;line-height:1;align-self:flex-start}}
.txt{{font-family:'Playfair Display',serif;font-style:italic;font-weight:500;color:#4a2a3e;line-height:1.42}}
.txt b{{font-weight:700;color:#2f5d3a}}
.rule{{display:flex;align-items:center;gap:2mm}}
.rule i{{display:block;height:.35mm;background:#c9a24a}}
.hrt{{display:block}}
.sign{{font-family:'Great Vibes',cursive;color:#b8232f;line-height:1.1}}

/* Grande: 170 x 112 mm */
.L .lab{{width:170mm;height:112mm}}
.L .lights{{height:9mm}}
.L .in{{padding:10mm 14mm 4mm}}
.L .hi{{font-size:34pt;margin-bottom:2mm}}
.L .txt{{font-size:14.5pt}}
.L .rule{{margin:4mm 0 2.5mm}} .L .rule i{{width:26mm}} .L .hrt{{width:4.6mm}}
.L .sign{{font-size:26pt}}

/* Mediana: 112 x 78 mm */
.M .lab{{width:112mm;height:78mm}}
.M .lights{{height:6.5mm}}
.M .in{{padding:7mm 8mm 3mm}}
.M .hi{{font-size:22pt;margin-bottom:1mm}}
.M .txt{{font-size:9.4pt}}
.M .rule{{margin:2.4mm 0 1.6mm}} .M .rule i{{width:16mm}} .M .hrt{{width:3.2mm}}
.M .sign{{font-size:16pt}}

/* Pequeña: 64 x 44 mm (frase corta) */
.S .lab{{width:64mm;height:44mm}}
.S .in{{inset:2mm;padding:5mm 4mm 2mm}}
.S .lights{{height:4.5mm}}
.S .txt{{font-size:9.5pt;line-height:1.35}}
.S .rule{{margin:2mm 0 0}} .S .rule i{{width:9mm}} .S .hrt{{width:2.6mm}}
</style></head><body>
<div class="hint">✂ Recorta por la línea punteada · pégala por dentro de la tapa</div>
{letter("L")}
<div class="row">{letter("M")}<div style="display:flex;flex-direction:column;gap:6mm">{mini()}{mini()}</div></div>
</body></html>"""

with tempfile.TemporaryDirectory() as tmp:
    src = os.path.join(tmp, "tapa.html")
    with open(src, "w", encoding="utf-8") as f:
        f.write(PAGE)
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                    "--virtual-time-budget=8000", f"--print-to-pdf={OUT}",
                    "file:///" + src.replace("\\", "/")], check=True, capture_output=True)
print("ok ->", OUT)
