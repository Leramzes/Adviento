"""Vale para los carritos de carrera (karts) en el Real Plaza Chiclayo.
Uso:  python vale_karts.py      -> genera vale-karts.png (3200 x 1600)
"""
import os, subprocess, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "vale-karts.png")
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

PAGE = """<!DOCTYPE html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Bungee&family=Kalam:wght@400;700&family=Courier+Prime:wght@700&family=Playfair+Display:wght@700;900&display=block" rel="stylesheet">
<style>
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1600px;height:800px;overflow:hidden}
body{background:conic-gradient(#1b1b22 25%,#26262f 0 50%,#1b1b22 0 75%,#26262f 0) 0 0/68px 68px;position:relative;font-family:Kalam,cursive}
body::after{content:'';position:absolute;inset:0;background:radial-gradient(ellipse at 50% 50%,rgba(120,10,20,.25),rgba(5,5,10,.7))}
.deco{position:absolute;z-index:1}
.t{position:absolute;left:80px;top:95px;width:1440px;height:610px;z-index:2;display:flex;filter:drop-shadow(0 22px 30px rgba(0,0,0,.55))}
.main{position:relative;width:1070px;height:100%;background:#fbf3e4;border-radius:20px 0 0 20px;overflow:hidden;
  -webkit-mask:radial-gradient(circle 26px at 100% 0,#0000 98%,#000) top right/100% 51% no-repeat,radial-gradient(circle 26px at 100% 100%,#0000 98%,#000) bottom right/100% 51% no-repeat}
.flag{position:absolute;left:0;right:0;height:26px;background:conic-gradient(#1b1b22 25%,#fff 0 50%,#1b1b22 0 75%,#fff 0) 0 0/26px 26px}
.flag.top{top:0}.flag.bot{bottom:0}
.in{position:absolute;inset:44px 22px;border:3px solid #d62839;border-radius:10px}
.in::after{content:'';position:absolute;inset:6px;border:1.5px solid rgba(214,40,57,.45);border-radius:6px}
.stub{position:relative;width:370px;height:100%;background:linear-gradient(160deg,#ffd23f,#f7a81b);border-radius:0 20px 20px 0;
  border-left:3px dashed rgba(255,255,255,.8);
  -webkit-mask:radial-gradient(circle 26px at 0 0,#0000 98%,#000) top left/100% 51% no-repeat,radial-gradient(circle 26px at 0 100%,#0000 98%,#000) bottom left/100% 51% no-repeat;
  color:#3b1d0a;text-align:center;padding:50px 34px 30px}
.art{position:absolute;left:40px;top:150px;width:340px}
.center{position:absolute;left:360px;right:40px;top:78px;text-align:center}
.pill{display:inline-block;background:#1b1b22;color:#fbf3e4;font-family:'Playfair Display',serif;letter-spacing:10px;font-size:30px;padding:6px 24px 8px 34px;border-radius:4px}
.sub{font-family:'Playfair Display',serif;font-weight:900;font-size:42px;color:#1b1b22;margin-top:12px;line-height:1}
.big{font-family:Bungee,sans-serif;font-size:76px;line-height:1;color:#d62839;margin-top:10px;text-shadow:4px 4px 0 #ffd23f;font-style:italic;transform:skewX(-6deg)}
.place{font-family:Bungee,sans-serif;font-size:30px;color:#1b1b22;margin-top:8px;letter-spacing:1px}
.place i{font-style:normal;color:#d62839}
.line{font-size:30px;color:#7d1d27;margin-top:12px} .line span{color:#d62839;font-weight:700}
.chips{display:flex;gap:10px;justify-content:center;margin-top:20px}
.chips div{white-space:nowrap;font-size:20px;color:#3a2618;background:#fff;border:2px dashed #f0a3ab;border-radius:99px;padding:6px 18px}
.foot{font-size:20px;color:#7a5a5a;margin-top:20px}
.stub h3{font-family:Bungee,sans-serif;font-size:34px;color:#1b1b22;line-height:1}
.stub .k{font-family:'Playfair Display',serif;letter-spacing:6px;font-size:22px;margin-top:6px}
.stub hr{border:0;border-top:2px dashed rgba(59,29,10,.45);margin:16px 0}
.row{font-size:22px;margin:6px 0} .row b{color:#b21e2e}
.para{font-size:24px} .para b{display:block;font-family:'Playfair Display',serif;font-size:38px;color:#1b1b22}
.bar{height:62px;margin:14px auto 4px;width:250px;background:repeating-linear-gradient(90deg,#1b1b22 0 3px,transparent 3px 5px,#1b1b22 5px 6px,transparent 6px 10px,#1b1b22 10px 14px,transparent 14px 16px)}
.no{font-family:'Courier Prime',monospace;font-size:16px;letter-spacing:3px}
</style></head><body>
<div id="decos"></div>
<div class="t">
 <div class="main"><div class="flag top"></div><div class="flag bot"></div><div class="in"></div>
  <svg class="art" viewBox="0 0 340 300">
    <!-- líneas de velocidad -->
    <g stroke="#f0a3ab" stroke-width="8" stroke-linecap="round"><path d="M10 150 H70"/><path d="M0 185 H55"/><path d="M20 220 H75"/></g>
    <!-- kart -->
    <path d="M70 215 L95 165 H230 L300 190 Q318 196 315 215 Z" fill="#d62839"/>
    <path d="M95 165 L118 140 H190 L210 165Z" fill="#b21e2e"/>
    <rect x="292" y="176" width="34" height="10" rx="4" fill="#1b1b22"/>
    <rect x="60" y="150" width="14" height="60" rx="4" fill="#1b1b22"/>
    <rect x="48" y="144" width="40" height="12" rx="4" fill="#1b1b22"/>
    <circle cx="205" cy="190" r="16" fill="#fbf3e4"/><text x="205" y="197" text-anchor="middle" font-family="Bungee" font-size="18" fill="#1b1b22">1</text>
    <!-- piloto (casco) -->
    <circle cx="150" cy="112" r="38" fill="#ffd23f" stroke="#1b1b22" stroke-width="5"/>
    <path d="M132 102 H186 Q190 122 170 124 H140 Z" fill="#1b1b22"/>
    <path d="M150 74 V150" stroke="#d62839" stroke-width="8"/>
    <path d="M140 210 L172 152" stroke="#1b1b22" stroke-width="10" stroke-linecap="round"/>
    <!-- ruedas -->
    <g><circle cx="105" cy="228" r="34" fill="#1b1b22"/><circle cx="105" cy="228" r="13" fill="#bfbfc8"/></g>
    <g><circle cx="270" cy="228" r="34" fill="#1b1b22"/><circle cx="270" cy="228" r="13" fill="#bfbfc8"/></g>
    <!-- corazones de escape -->
    <path d="M30 255 c-10 -8 -6 -18 2 -14 c8 -4 12 6 2 14z" fill="#ff6fa8"/>
    <path d="M10 225 c-7 -6 -4 -13 2 -10 c6 -3 8 4 2 10z" fill="#ff9ec8"/>
    <!-- bandera -->
    <path d="M300 30 V130" stroke="#1b1b22" stroke-width="6" stroke-linecap="round"/>
    <g transform="translate(303 32)"><rect width="56" height="40" fill="#fff" stroke="#1b1b22" stroke-width="3"/>
      <g fill="#1b1b22"><rect width="14" height="10"/><rect x="28" width="14" height="10"/><rect x="14" y="10" width="14" height="10"/><rect x="42" y="10" width="14" height="10"/>
      <rect y="20" width="14" height="10"/><rect x="28" y="20" width="14" height="10"/><rect x="14" y="30" width="14" height="10"/><rect x="42" y="30" width="14" height="10"/></g></g>
  </svg>
  <div class="center">
    <div class="pill">VALE POR</div>
    <div class="sub">una carrera juntos en los</div>
    <div class="big">KARTS</div>
    <div class="place">📍 Real Plaza <i>Chiclayo</i></div>
    <div class="line">Acelera sin miedo, <span>mi amor</span>… a ver si me ganas 😏</div>
    <div class="chips"><div>🏁 Vueltas a la pista</div><div>🏆 Premio para quien gane</div><div>💞 Revancha incluida</div></div>
    <div class="foot">Válido: el día que tú elijas · No caduca · Prohibido llorar si pierdes 😜</div>
  </div>
 </div>
 <div class="stub">
  <h3>PASE DE</h3><div class="k">P I S T A</div>
  <hr>
  <div class="row">Pista: <b>Real Plaza</b></div>
  <div class="row">Fecha: <b>la que tú elijas</b></div>
  <div class="row">Pilotos: <b>2</b> · Carril: <b>Juntitos</b></div>
  <hr>
  <div class="para">Piloto<b>Mi amor ♥</b></div>
  <div class="bar"></div><div class="no">Nº 005-KART</div>
 </div>
</div>
<script>
const D=document.getElementById('decos');
[[40,30,'🏁',38],[1500,24,'♥',30],[1540,740,'🏁',34],[30,720,'♥',30],[760,30,'✦',26],[1210,752,'♥',22],[420,750,'✦',22],[1556,380,'✦',26],[16,380,'♥',24]]
 .forEach(([x,y,c,s],i)=>{const d=document.createElement('div');d.className='deco';d.textContent=c;
  Object.assign(d.style,{left:x+'px',top:y+'px',fontSize:s+'px',color:['#ff6fa8','#ffd23f','#fff'][i%3]});D.append(d)});
</script></body></html>"""

tmp = os.path.join(tempfile.gettempdir(), "vale_karts_tmp.html")
open(tmp, "w", encoding="utf-8").write(PAGE)
subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=2",
                "--window-size=1600,800", "--virtual-time-budget=8000", f"--screenshot={OUT}", "file:///" + tmp.replace("\\", "/")],
               stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
os.remove(tmp)
print("ok", OUT)
