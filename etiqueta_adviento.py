"""Etiqueta con la frase del calendario de adviento para pegar en la cajita.
Uso:  python etiqueta_adviento.py   -> genera etiqueta-adviento.pdf (A4, listo para imprimir)
Una sola etiqueta grande que ocupa toda la hoja (A4 horizontal).
"""
import os, html, subprocess, tempfile

PARA = "Yajayra"
TITULO = "Calendario de Adviento"
FRASE = "24 bolsitas, 24 sorpresas…<br>y un solo corazón que late por ti."
PIE = "Ábrelas una a una, cada día de diciembre"
ANIO = "2026"

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "etiqueta-adviento-grande.pdf")
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
e = html.escape

# Ramita de pino con bayas (SVG original)
SPRIG = """<svg viewBox="0 0 120 40" class="sprig"><g fill="none" stroke-linecap="round">
<path d="M8,22 C40,18 80,18 112,22" stroke="#2f5d3a" stroke-width="2.4"/>
<g stroke="#3d7a4a" stroke-width="2">""" + "".join(
    f'<path d="M{x},{20 + (x - 60) ** 2 / 1800:.1f} l-6,-8 M{x},{20 + (x - 60) ** 2 / 1800:.1f} l-6,8"/>'
    for x in range(18, 110, 8)) + """</g></g>
<circle cx="56" cy="22" r="4.6" fill="#c0263a"/><circle cx="64" cy="19" r="4.2" fill="#d63447"/>
<circle cx="63" cy="27" r="3.8" fill="#a81f31"/><circle cx="55" cy="21" r="1.3" fill="#fff" opacity=".7"/></svg>"""

HEART = '<svg viewBox="0 0 20 18" class="hrt"><path d="M10,17 C-4,8 2,-3 10,4 C18,-3 24,8 10,17Z" fill="#c0263a"/></svg>'


def label(cls):
    return f"""<div class="cut {cls}"><div class="lab">
  <div class="in">
    <span class="cn tl">✦</span><span class="cn tr">✦</span><span class="cn bl">✦</span><span class="cn br">✦</span>
    {SPRIG}
    <div class="ttl">{e(TITULO)}</div>
    <div class="para">de <b>{e(PARA)}</b></div>
    <div class="rule"><i></i>{HEART}<i></i></div>
    <div class="frase">{FRASE}</div>
    <div class="pie">{e(PIE)} · {e(ANIO)}</div>
  </div></div></div>"""


PAGE = f"""<!DOCTYPE html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Great+Vibes&family=Playfair+Display:ital,wght@0,700;1,500&family=Kalam:wght@400;700&display=block" rel="stylesheet">
<style>
@page{{size:A4 landscape;margin:0}}
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:297mm;height:210mm;overflow:hidden}}
body{{font-family:Kalam,cursive;color:#3a2030;-webkit-print-color-adjust:exact;print-color-adjust:exact;
  display:flex;flex-direction:column;align-items:center;justify-content:center}}
.hint{{font-size:9pt;color:#9a7a8a;margin-bottom:5mm}}
.row{{display:flex;gap:6mm;margin-top:8mm;align-items:flex-start}}
.cut{{border:1px dashed #b9a6b4;padding:2.5mm;border-radius:6mm}}
.lab{{border-radius:4.5mm;background:linear-gradient(165deg,#fffaf1,#f7e8d4);position:relative;overflow:hidden;
  background-image:radial-gradient(circle at 15% 20%,rgba(192,38,58,.06) 0 2mm,transparent 2.2mm),
  radial-gradient(circle at 85% 75%,rgba(47,93,58,.06) 0 3mm,transparent 3.2mm),linear-gradient(165deg,#fffaf1,#f7e8d4)}}
.in{{position:absolute;inset:3.2mm;border:.6mm solid #c9a24a;border-radius:3mm;display:flex;flex-direction:column;
  align-items:center;justify-content:center;text-align:center}}
.in::after{{content:'';position:absolute;inset:1.4mm;border:.25mm dashed rgba(201,162,74,.7);border-radius:2mm}}
.cn{{position:absolute;color:#c9a24a}}
.tl{{left:2.6mm;top:1.6mm}}.tr{{right:2.6mm;top:1.6mm}}.bl{{left:2.6mm;bottom:1.6mm}}.br{{right:2.6mm;bottom:1.6mm}}
.sprig{{display:block}}
.ttl{{font-family:'Playfair Display',serif;font-weight:700;color:#2f5d3a;letter-spacing:.06em;text-transform:uppercase}}
.para{{font-family:'Great Vibes',cursive;color:#b8232f;line-height:1}}
.para b{{font-weight:400}}
.rule{{display:flex;align-items:center;gap:2mm}}
.rule i{{display:block;height:.35mm;background:#c9a24a}}
.hrt{{display:block}}
.frase{{font-family:'Playfair Display',serif;font-style:italic;font-weight:500;color:#4a2a3e;line-height:1.3}}
.pie{{color:#8a6a7a}}

/* Grande: 170 x 112 mm */
.L .lab{{width:170mm;height:112mm}}
.L .cn{{font-size:13pt}}
.L .sprig{{width:52mm;margin-bottom:1mm}}
.L .ttl{{font-size:19pt}}
.L .para{{font-size:46pt;margin:3mm 0 0}}
.L .rule{{margin:2mm 0 3.5mm}} .L .rule i{{width:30mm}} .L .hrt{{width:5mm}}
.L .frase{{font-size:19pt;padding:0 12mm}}
.L .pie{{font-size:11pt;margin-top:4mm}}

/* Página completa: 279 x 192 mm */
.XL .lab{{width:279mm;height:192mm}}
.XL .in{{inset:5mm;border-width:.9mm}} .XL .in::after{{inset:2.2mm}}
.XL .cn{{font-size:20pt}} .XL .tl{{left:4.5mm;top:3mm}} .XL .tr{{right:4.5mm;top:3mm}} .XL .bl{{left:4.5mm;bottom:3mm}} .XL .br{{right:4.5mm;bottom:3mm}}
.XL .sprig{{width:90mm;margin-bottom:2mm}}
.XL .ttl{{font-size:32pt}}
.XL .para{{font-size:80pt;margin:5mm 0 0}}
.XL .rule{{margin:4mm 0 7mm}} .XL .rule i{{width:52mm}} .XL .hrt{{width:8mm}}
.XL .frase{{font-size:32pt;padding:0 18mm}}
.XL .pie{{font-size:17pt;margin-top:7mm}}

/* Mediana: 120 x 80 mm */
.M .lab{{width:112mm;height:78mm}}
.M .cn{{font-size:10pt}}
.M .sprig{{width:34mm;margin-bottom:1mm}}
.M .ttl{{font-size:13pt}}
.M .para{{font-size:30pt;margin-top:1.5mm}}
.M .rule{{margin:1.2mm 0 2.2mm}} .M .rule i{{width:20mm}} .M .hrt{{width:3.6mm}}
.M .frase{{font-size:12.5pt;padding:0 7mm}}
.M .pie{{font-size:8pt;margin-top:2.6mm}}

/* Pequeña: 64 x 44 mm */
.S .lab{{width:64mm;height:44mm}}
.S .in{{inset:2mm}}
.S .cn{{font-size:6pt;left:auto;right:auto}} .S .cn{{display:none}}
.S .sprig{{width:18mm;margin-bottom:.5mm}}
.S .ttl{{font-size:7pt}}
.S .para{{font-size:16pt;margin-top:1mm}}
.S .rule{{margin:.6mm 0 1.2mm}} .S .rule i{{width:10mm}} .S .hrt{{width:2.2mm}}
.S .frase{{font-size:7.2pt;padding:0 4mm}}
.S .pie{{display:none}}
</style></head><body>
{label("XL")}
</body></html>"""

with tempfile.TemporaryDirectory() as tmp:
    src = os.path.join(tmp, "etiqueta.html")
    with open(src, "w", encoding="utf-8") as f:
        f.write(PAGE)
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                    "--virtual-time-budget=8000", f"--print-to-pdf={OUT}",
                    "file:///" + src.replace("\\", "/")], check=True, capture_output=True)
print("ok ->", OUT)
