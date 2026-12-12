"""Vale de regalo de Spotify Premium (mismo estilo que los otros vales).
Uso:  python vale_spotify.py "correo@gmail.com" "contraseña"
Genera: vale-spotify.png (3200 x 1600)
"""
import sys, os, html, subprocess, tempfile

CORREO = sys.argv[1] if len(sys.argv) > 1 else "tu.correo@ejemplo.com"
CLAVE = sys.argv[2] if len(sys.argv) > 2 else "contraseña123"
PARA = "Yajayra"
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[3] if len(sys.argv) > 3 else os.path.join(HERE, "vale-spotify.png")
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

e = html.escape
PAGE = f"""<!DOCTYPE html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Abril+Fatface&family=Kalam:wght@400;700&family=Courier+Prime:wght@700&family=Playfair+Display:wght@700;900&display=block" rel="stylesheet">
<style>
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:1600px;height:800px;overflow:hidden}}
body{{background:repeating-linear-gradient(90deg,#2a1240 0 34px,#321650 34px 68px);position:relative;font-family:Kalam,cursive}}
body::after{{content:'';position:absolute;inset:0;background:radial-gradient(ellipse at 50% 50%,transparent 40%,rgba(10,0,20,.55))}}
.deco{{position:absolute;z-index:1;color:#ff9ec8;opacity:.85}}
.t{{position:absolute;left:80px;top:95px;width:1440px;height:610px;z-index:2;display:flex;filter:drop-shadow(0 22px 30px rgba(0,0,0,.45))}}
.main{{position:relative;width:1070px;height:100%;background:#fbf3e4;border-radius:20px 0 0 20px;
  -webkit-mask:radial-gradient(circle 26px at 100% 0,#0000 98%,#000) top right/100% 51% no-repeat,radial-gradient(circle 26px at 100% 100%,#0000 98%,#000) bottom right/100% 51% no-repeat}}
.main .in{{position:absolute;inset:22px;border:3px solid #c23a6b;border-radius:10px}}
.main .in::after{{content:'';position:absolute;inset:6px;border:1.5px solid rgba(194,58,107,.45);border-radius:6px}}
/* */.eq{{position:absolute;left:44px;right:44px;top:30px;display:flex;justify-content:space-between;align-items:flex-start;height:20px}}
.eq i{{width:9px;border-radius:3px;background:#1db954}}
.eq i:nth-child(3n){{background:#ff6fa8}} .eq i:nth-child(4n){{background:#9b6bd3}}
.stub{{position:relative;width:370px;height:100%;background:linear-gradient(160deg,#2fd673,#1aa94e);border-radius:0 20px 20px 0;
  border-left:3px dashed rgba(255,255,255,.75);
  -webkit-mask:radial-gradient(circle 26px at 0 0,#0000 98%,#000) top left/100% 51% no-repeat,radial-gradient(circle 26px at 0 100%,#0000 98%,#000) bottom left/100% 51% no-repeat;
  color:#123d24;text-align:center;padding:52px 34px 30px}}
.art{{position:absolute;left:62px;top:135px;width:300px}}
.center{{position:absolute;left:350px;right:44px;top:78px;text-align:center}}
.pill{{display:inline-block;background:#3a1a4e;color:#fbf3e4;font-family:'Playfair Display',serif;letter-spacing:10px;font-size:30px;padding:6px 24px 8px 34px;border-radius:4px}}
.sub{{font-family:'Playfair Display',serif;font-weight:900;font-size:42px;color:#3a1a4e;margin-top:12px;line-height:1}}
.big{{font-family:'Abril Fatface',serif;font-size:80px;line-height:.95;color:#c23a6b;margin-top:6px;text-shadow:4px 4px 0 #ffd0e2}}
.big b{{color:#159947;font-weight:400;text-shadow:4px 4px 0 #c9f2d8}}
.line{{font-size:30px;color:#7d1d47;margin-top:10px}} .line span{{color:#c23a6b;font-weight:700}}
.chips{{display:flex;gap:10px;justify-content:center;margin-top:24px}}
.chips div{{white-space:nowrap;font-size:20px;color:#4a2a5a;background:#fff;border:2px dashed #e7a9c4;border-radius:99px;padding:6px 18px}}
.foot{{font-size:20px;color:#7a5a6a;margin-top:24px}}
.stub h3{{font-family:'Playfair Display',serif;font-weight:900;font-size:40px;color:#0e2f1b;line-height:1}}
.stub .k{{font-family:'Playfair Display',serif;letter-spacing:6px;font-size:22px;margin-top:4px}}
.stub hr{{border:0;border-top:2px dashed rgba(14,47,27,.45);margin:18px 0}}
.f{{text-align:left;margin-top:10px}}
.f label{{font-size:19px;font-weight:700;color:#0e2f1b}}
.f .v{{font-family:'Courier Prime',monospace;font-weight:700;background:#f4fff8;border-radius:10px;padding:9px 12px;color:#14141e;white-space:nowrap;overflow:hidden;font-size:24px;margin-top:2px;box-shadow:inset 0 1px 3px rgba(0,0,0,.12)}}
.para{{font-size:24px;margin-top:2px}} .para b{{display:block;font-family:'Playfair Display',serif;font-size:36px;color:#0e2f1b}}
.bar{{height:62px;margin:16px auto 4px;width:250px;background:repeating-linear-gradient(90deg,#0e2f1b 0 3px,transparent 3px 5px,#0e2f1b 5px 6px,transparent 6px 10px,#0e2f1b 10px 14px,transparent 14px 16px)}}
.no{{font-family:'Courier Prime',monospace;font-size:16px;letter-spacing:3px}}
</style></head><body>
<div id="decos"></div>
<div class="t">
 <div class="main"><div class="in"></div>
  <div class="eq" id="eq"></div>
  <svg class="art" viewBox="0 0 300 380">
    <!-- vinilo -->
    <circle cx="150" cy="210" r="140" fill="#1c1424"/>
    <g fill="none" stroke="#3b2f45" stroke-width="2"><circle cx="150" cy="210" r="120"/><circle cx="150" cy="210" r="104"/><circle cx="150" cy="210" r="88"/><circle cx="150" cy="210" r="72"/></g>
    <path d="M70 130 A112 112 0 0 1 150 98" stroke="rgba(255,255,255,.18)" stroke-width="10" fill="none" stroke-linecap="round"/>
    <circle cx="150" cy="210" r="48" fill="#ff6fa8"/><circle cx="150" cy="210" r="48" fill="none" stroke="#fbf3e4" stroke-width="3" stroke-dasharray="4 6"/>
    <path d="M150 232 C120 210 128 186 150 200 C172 186 180 210 150 232Z" fill="#fbf3e4"/>
    <circle cx="150" cy="210" r="5" fill="#1c1424"/>
    <!-- audífonos -->
    <path d="M40 120 C40 20 260 20 260 120" fill="none" stroke="#3a1a4e" stroke-width="18" stroke-linecap="round"/>
    <rect x="18" y="100" width="50" height="86" rx="22" fill="#1db954" stroke="#3a1a4e" stroke-width="5"/>
    <rect x="232" y="100" width="50" height="86" rx="22" fill="#1db954" stroke="#3a1a4e" stroke-width="5"/>
    <!-- notas -->
    
    <g fill="#9b6bd3"><ellipse cx="20" cy="352" rx="11" ry="8"/><rect x="27" y="312" width="4" height="40"/></g>
  </svg>
  <div class="center">
    <div class="pill">VALE POR</div>
    <div class="sub">un mes de música</div>
    <div class="big">SPOTIFY <b>PREMIUM</b></div>
    <div class="line">Tu banda sonora, sin anuncios, <span>{e(PARA)}</span> ♥</div>
    <div class="chips"><div>🎧 Sin anuncios</div><div>⬇️ Música sin internet</div><div>💞 Nuestras canciones</div></div>
    <div class="foot">Válido: por 1 mes · Dale play cuando quieras · Prohibido no cantar 😌</div>
  </div>
 </div>
 <div class="stub">
  <h3>TU CUENTA</h3><div class="k">PREMIUM</div>
  <hr>
  <div class="f"><label>Correo</label><div class="v fit">{e(CORREO)}</div></div>
  <div class="f"><label>Contraseña</label><div class="v fit">{e(CLAVE)}</div></div>
  <hr>
  <div class="para">Para<b>{e(PARA)}</b></div>
  <div class="bar"></div><div class="no">Nº 004-PLAY</div>
 </div>
</div>
<script>
const eq=document.getElementById('eq');
for(let i=0;i<46;i++){{const b=document.createElement('i');b.style.height=(5+Math.abs(Math.sin(i*1.7))*14)+'px';eq.append(b)}}
const D=document.getElementById('decos');
[[40,40,'♥',34],[1500,30,'✦',26],[1540,740,'♥',30],[30,700,'♪',40],[760,30,'♫',30],[1210,758,'✦',22],[420,752,'♥',22],[1560,380,'♪',34],[18,380,'✦',24],[1100,22,'♥',22]]
 .forEach(([x,y,c,s],i)=>{{const d=document.createElement('div');d.className='deco';d.textContent=c;
  Object.assign(d.style,{{left:x+'px',top:y+'px',fontSize:s+'px',color:['#ff9ec8','#ffd166','#b892ff','#7ee0b5'][i%4]}});D.append(d)}});
document.fonts.ready.then(()=>document.querySelectorAll('.fit').forEach(el=>{{let s=24;while(el.scrollWidth>el.clientWidth&&s>12){{s--;el.style.fontSize=s+'px'}}}}));
</script></body></html>"""

tmp = os.path.join(tempfile.gettempdir(), "vale_spotify_tmp.html")
open(tmp, "w", encoding="utf-8").write(PAGE)
subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=2",
                "--window-size=1600,800", "--virtual-time-budget=8000", f"--screenshot={OUT}", "file:///" + tmp.replace("\\", "/")],
               stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
os.remove(tmp)
print("ok", OUT)
