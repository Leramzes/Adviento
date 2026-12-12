"""Tarjetita misteriosa del regalo final.
Uso:  python tarjeta_final.py      -> genera tarjeta-final.png (2400 x 3200)
Edita los textos de abajo a tu gusto.
"""
import os, html, subprocess, tempfile

PARA = "Yajayra"
NUMERO = "24"
PISTAS = [
    ("🎁", "Es el más grande de todos"),
    ("🤫", "Nadie más lo sabe"),
    ("💖", "Lo pensé solo para ti"),
]
REVELA = "24 de diciembre"

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "tarjeta-final.png")
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
e = html.escape

pistas = "".join(f'<li><span>{i}</span>{e(t)}</li>' for i, t in PISTAS)
PAGE = f"""<!DOCTYPE html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Abril+Fatface&family=Kalam:wght@400;700&family=Playfair+Display:ital,wght@0,700;0,900;1,700&family=Courier+Prime:wght@700&display=block" rel="stylesheet">
<style>
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:1200px;height:1600px;overflow:hidden}}
body{{background:radial-gradient(ellipse at 50% 35%,#3b1a5a,#1a0b2a 60%,#0d0617);font-family:Kalam,cursive;position:relative}}
.star{{position:absolute;border-radius:50%;background:#fff}}
.sp{{position:absolute;color:#ffd98a}}
.card{{position:absolute;left:110px;top:110px;width:980px;height:1380px;border-radius:26px;
  background:linear-gradient(160deg,#fff8ec,#f6e6cf);box-shadow:0 40px 80px rgba(0,0,0,.6),inset 0 0 60px rgba(180,130,60,.18);text-align:center;color:#3a1a4e}}
.card::before{{content:'';position:absolute;inset:26px;border:3px solid #c9a24a;border-radius:16px}}
.card::after{{content:'';position:absolute;inset:38px;border:1.5px dashed rgba(201,162,74,.6);border-radius:12px}}
.corner{{position:absolute;font-size:44px;color:#c9a24a;z-index:2}}
.top{{position:relative;z-index:2;padding-top:84px}}
.tag{{display:inline-block;font-family:'Courier Prime',monospace;letter-spacing:8px;font-size:26px;color:#fff;background:#b8232f;padding:8px 22px 8px 30px;border-radius:4px;transform:rotate(-2deg)}}
.pre{{font-family:'Playfair Display',serif;font-style:italic;font-size:40px;margin-top:30px;color:#6b3fa8}}
.big{{font-family:'Abril Fatface',serif;font-size:104px;line-height:.95;margin-top:10px;color:#3a1a4e}}
.big em{{font-style:normal;color:#b8232f}}
/* sobre con sello */
.env{{position:relative;width:360px;height:232px;margin:40px auto 0}}
.env svg{{width:100%;height:100%;overflow:visible;filter:drop-shadow(0 16px 20px rgba(60,20,40,.35))}}
.q{{position:absolute;font-family:'Abril Fatface',serif;color:#c9a24a;opacity:.9}}
.lead{{font-size:34px;margin-top:38px;padding:0 120px;line-height:1.25;color:#4a2a5a}}
.lead b{{color:#b8232f}}
ul{{list-style:none;margin:22px auto 0;width:560px;text-align:left}}
li{{font-size:30px;padding:7px 20px;margin:8px 0;border-radius:14px;background:rgba(255,255,255,.65);border:2px dashed #e0b8c8;color:#4a2a5a}}
li span{{display:inline-block;width:56px}}
.when{{margin-top:24px;font-family:'Playfair Display',serif;font-size:28px;color:#6b3fa8}}
.when b{{display:block;font-family:'Abril Fatface',serif;font-weight:400;font-size:54px;color:#b8232f;margin-top:0}}
.sign{{position:absolute;left:0;right:0;bottom:66px;font-size:30px;color:#8a5a7a;z-index:2}}
.stamp{{position:absolute;right:70px;top:90px;z-index:3;width:160px;height:160px;border-radius:50%;border:5px solid rgba(184,35,47,.75);
  color:rgba(184,35,47,.8);display:grid;place-items:center;transform:rotate(14deg);font-family:'Courier Prime',monospace;font-size:21px;line-height:1.2;letter-spacing:2px}}
.stamp::before{{content:'';position:absolute;inset:9px;border-radius:50%;border:2px dashed rgba(184,35,47,.6)}}
</style></head><body>
<div id="sky"></div>
<div class="card">
  <div class="corner" style="left:56px;top:48px">✦</div><div class="corner" style="right:56px;top:48px">✦</div>
  <div class="corner" style="left:56px;bottom:48px">✦</div><div class="corner" style="right:56px;bottom:48px">✦</div>
  <div class="stamp"><div>ALTO<br>SECRETO<br>Nº {e(NUMERO)}</div></div>
  <div class="top">
    <div class="tag">SOLO PARA {e(PARA.upper())}</div>
    <div class="pre">Shhh… todavía no lo abras</div>
    <div class="big">El último<br><em>regalo</em></div>
    <div class="env">
      <span class="q" style="left:-70px;top:20px;font-size:90px;transform:rotate(-14deg)">?</span>
      <span class="q" style="right:-64px;top:-10px;font-size:70px;transform:rotate(12deg)">?</span>
      <span class="q" style="right:-40px;bottom:-30px;font-size:54px;transform:rotate(-8deg)">?</span>
      <svg viewBox="0 0 420 270">
        <rect x="0" y="0" width="420" height="270" rx="14" fill="#3a1a4e"/>
        <path d="M0 270 L170 140 Q210 112 250 140 L420 270Z" fill="#2c1240"/>
        <path d="M0 0 L210 160 L420 0Z" fill="#4c2468" stroke="#2c1240" stroke-width="3"/>
        <circle cx="210" cy="158" r="46" fill="#b8232f"/>
        <circle cx="210" cy="158" r="36" fill="none" stroke="#8e1822" stroke-width="4" stroke-dasharray="5 5"/>
        <path d="M210 182 C176 158 186 128 210 146 C234 128 244 158 210 182Z" fill="#ffd0d6"/>
      </svg>
    </div>
    <p class="lead">Este es el más especial de todos…<br>y <b>no te voy a decir qué es</b> 😌</p>
    <ul>{pistas}</ul>
    <div class="when">Se revela el<b>{e(REVELA)}</b></div>
  </div>
  <div class="sign">Prepárate, mi amor… valdrá la pena la espera ♥</div>
</div>
<script>
const S=document.getElementById('sky');
let seed=11;const r=()=>(seed=(seed*16807)%2147483647)/2147483647;
for(let i=0;i<120;i++){{const d=document.createElement('div');d.className='star';const z=r()*3+1;
  Object.assign(d.style,{{left:r()*1200+'px',top:r()*1600+'px',width:z+'px',height:z+'px',opacity:.3+r()*.7}});S.append(d)}}
[[40,40,40],[1120,60,30],[60,1520,34],[1110,1500,44],[30,800,26],[1150,820,28]].forEach(([x,y,s])=>{{
  const d=document.createElement('div');d.className='sp';d.textContent='✦';Object.assign(d.style,{{left:x+'px',top:y+'px',fontSize:s+'px'}});S.append(d)}});
</script></body></html>"""

tmp = os.path.join(tempfile.gettempdir(), "tarjeta_final_tmp.html")
open(tmp, "w", encoding="utf-8").write(PAGE)
subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=2",
                "--window-size=1200,1600", "--virtual-time-budget=8000", f"--screenshot={OUT}", "file:///" + tmp.replace("\\", "/")],
               stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
os.remove(tmp)
print("ok", OUT)
