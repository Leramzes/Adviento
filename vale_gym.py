"""Vale para un día de gym juntos antes de Navidad.
Uso:  python vale_gym.py      -> genera vale-gym.png (3200 x 1600)
"""
import os, subprocess, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "vale-gym.png")
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

PAGE = """<!DOCTYPE html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Bungee&family=Kalam:wght@400;700&family=Courier+Prime:wght@700&family=Playfair+Display:wght@700;900&display=block" rel="stylesheet">
<style>
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1600px;height:800px;overflow:hidden}
body{background:repeating-linear-gradient(45deg,#1c2a24 0 34px,#22332b 34px 68px);position:relative;font-family:Kalam,cursive}
body::after{content:'';position:absolute;inset:0;background:radial-gradient(ellipse at 50% 50%,rgba(214,40,57,.18),rgba(5,10,8,.7))}
.deco{position:absolute;z-index:1}
.t{position:absolute;left:80px;top:95px;width:1440px;height:610px;z-index:2;display:flex;filter:drop-shadow(0 22px 30px rgba(0,0,0,.55))}
.main{position:relative;width:1070px;height:100%;background:#fbf3e4;border-radius:20px 0 0 20px;overflow:hidden;
  -webkit-mask:radial-gradient(circle 26px at 100% 0,#0000 98%,#000) top right/100% 51% no-repeat,radial-gradient(circle 26px at 100% 100%,#0000 98%,#000) bottom right/100% 51% no-repeat}
.band{position:absolute;left:0;right:0;height:26px;background:repeating-linear-gradient(90deg,#d62839 0 40px,#fbf3e4 40px 52px,#1f7a4d 52px 92px,#fbf3e4 92px 104px)}
.band.top{top:0}.band.bot{bottom:0}
.in{position:absolute;inset:44px 22px;border:3px solid #1f7a4d;border-radius:10px}
.in::after{content:'';position:absolute;inset:6px;border:1.5px solid rgba(31,122,77,.45);border-radius:6px}
.stub{position:relative;width:370px;height:100%;background:linear-gradient(160deg,#ff7aa8,#d62839);border-radius:0 20px 20px 0;
  border-left:3px dashed rgba(255,255,255,.8);
  -webkit-mask:radial-gradient(circle 26px at 0 0,#0000 98%,#000) top left/100% 51% no-repeat,radial-gradient(circle 26px at 0 100%,#0000 98%,#000) bottom left/100% 51% no-repeat;
  color:#fff;text-align:center;padding:50px 34px 30px}
.art{position:absolute;left:40px;top:150px;width:330px}
.center{position:absolute;left:360px;right:40px;top:78px;text-align:center}
.pill{display:inline-block;background:#1f7a4d;color:#fbf3e4;font-family:'Playfair Display',serif;letter-spacing:10px;font-size:30px;padding:6px 24px 8px 34px;border-radius:4px}
.sub{font-family:'Playfair Display',serif;font-weight:900;font-size:42px;color:#1c2a24;margin-top:12px;line-height:1}
.big{font-family:Bungee,sans-serif;font-size:86px;line-height:1;color:#d62839;margin-top:10px;text-shadow:4px 4px 0 #8fd6a8}
.place{font-family:Bungee,sans-serif;font-size:28px;color:#1c2a24;margin-top:8px;letter-spacing:1px}
.place i{font-style:normal;color:#1f7a4d}
.line{font-size:27px;color:#7d1d27;margin-top:12px} .line span{color:#d62839;font-weight:700}
.chips{display:flex;gap:10px;justify-content:center;margin-top:20px}
.chips div{white-space:nowrap;font-size:19px;color:#3a2618;background:#fff;border:2px dashed #8fd6a8;border-radius:99px;padding:6px 18px}
.foot{font-size:20px;color:#5a6a5a;margin-top:20px}
.stub h3{font-family:Bungee,sans-serif;font-size:34px;color:#fff;line-height:1}
.stub .k{font-family:'Playfair Display',serif;letter-spacing:6px;font-size:22px;margin-top:6px}
.stub hr{border:0;border-top:2px dashed rgba(255,255,255,.6);margin:16px 0}
.row{font-size:22px;margin:6px 0} .row b{color:#fff3b0}
.para{font-size:24px} .para b{display:block;font-family:'Playfair Display',serif;font-size:38px;color:#fff}
.bar{height:62px;margin:14px auto 4px;width:250px;background:repeating-linear-gradient(90deg,#fff 0 3px,transparent 3px 5px,#fff 5px 6px,transparent 6px 10px,#fff 10px 14px,transparent 14px 16px)}
.no{font-family:'Courier Prime',monospace;font-size:16px;letter-spacing:3px}
</style></head><body>
<div id="decos"></div>
<div class="t">
 <div class="main"><div class="band top"></div><div class="band bot"></div><div class="in"></div>
  <svg class="art" viewBox="0 0 330 300">
    <!-- sombrerito navideño sobre la pesa -->
    <g transform="translate(118 18) rotate(-12)">
      <path d="M0 70 Q30 -10 90 10 Q60 30 70 70 Z" fill="#d62839"/>
      <rect x="-8" y="62" width="88" height="20" rx="10" fill="#fff"/>
      <circle cx="94" cy="10" r="12" fill="#fff"/>
    </g>
    <!-- mancuerna -->
    <g transform="rotate(-8 165 150)">
      <rect x="70" y="138" width="190" height="24" rx="8" fill="#9aa3a8"/>
      <rect x="70" y="144" width="190" height="6" fill="#c9d0d4"/>
      <rect x="36" y="96" width="38" height="108" rx="10" fill="#1c2a24"/>
      <rect x="10" y="112" width="30" height="76" rx="9" fill="#1f7a4d"/>
      <rect x="256" y="96" width="38" height="108" rx="10" fill="#1c2a24"/>
      <rect x="290" y="112" width="30" height="76" rx="9" fill="#1f7a4d"/>
      <path d="M165 168 C148 156 152 142 165 150 C178 142 182 156 165 168Z" fill="#ff6fa8"/>
    </g>
    <!-- gotitas de sudor y brillitos -->
    <path d="M60 240 q8 14 0 20 q-8 -6 0 -20z" fill="#7cc6ff"/>
    <path d="M90 262 q6 10 0 15 q-6 -5 0 -15z" fill="#7cc6ff"/>
    <path d="M270 236 l6 14 14 6 -14 6 -6 14 -6 -14 -14 -6 14 -6z" fill="#ffd23f"/>
    <path d="M40 40 l4 9 9 4 -9 4 -4 9 -4 -9 -9 -4 9 -4z" fill="#ffd23f"/>
    <!-- corazones -->
    <path d="M220 280 c-10 -8 -6 -18 2 -14 c8 -4 12 6 2 14z" fill="#ff6fa8"/>
    <path d="M300 60 c-7 -6 -4 -13 2 -10 c6 -3 8 4 2 10z" fill="#ff9ec8"/>
  </svg>
  <div class="center">
    <div class="pill">VALE POR</div>
    <div class="sub">un día de entreno juntos en el</div>
    <div class="big">GYM</div>
    <div class="place">🎄 Antes de <i>Navidad</i> 🎄</div>
    <div class="line">Sudamos juntitos, <span>mi amor</span>… y en Navidad comemos sin culpa 😏</div>
    <div class="chips"><div>💪 Rutina en pareja</div><div>🥤 Batido post-gym</div><div>🍗 Para el pavo navideño</div></div>
    <div class="foot">Válido: cualquier día antes del 24 de diciembre · Prohibido quejarse 😜</div>
  </div>
 </div>
 <div class="stub">
  <h3>PASE DE</h3><div class="k">E N T R E N O</div>
  <hr>
  <div class="row">Lugar: <b>el gym</b></div>
  <div class="row">Fecha: <b>antes del 24/12</b></div>
  <div class="row">Atletas: <b>2</b> · Ritmo: <b>Juntitos</b></div>
  <hr>
  <div class="para">Mi compañera<b>Mi amor ♥</b></div>
  <div class="bar"></div><div class="no">Nº 006-GYM</div>
 </div>
</div>
<script>
const D=document.getElementById('decos');
[[40,30,'💪',36],[1500,24,'♥',30],[1540,740,'🎄',34],[30,720,'♥',30],[760,30,'✦',26],[1210,752,'♥',22],[420,750,'✦',22],[1556,380,'✦',26],[16,380,'♥',24]]
 .forEach(([x,y,c,s],i)=>{const d=document.createElement('div');d.className='deco';d.textContent=c;
  Object.assign(d.style,{left:x+'px',top:y+'px',fontSize:s+'px',color:['#ff6fa8','#8fd6a8','#fff'][i%3]});D.append(d)});
</script></body></html>"""

tmp = os.path.join(tempfile.gettempdir(), "vale_gym_tmp.html")
open(tmp, "w", encoding="utf-8").write(PAGE)
subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=2",
                "--window-size=1600,800", "--virtual-time-budget=8000", f"--screenshot={OUT}", "file:///" + tmp.replace("\\", "/")],
               stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
os.remove(tmp)
print("ok", OUT)
