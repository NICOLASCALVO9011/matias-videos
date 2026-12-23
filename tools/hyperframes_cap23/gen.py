import json, re, math
TL=json.load(open('/home/claude/matias_video23/tmp/timeline.json'))
SC={int(k):v for k,v in TL['scenes'].items()}
L=TL['lines']
ST={i:SC[i]['start'] for i in SC}; DU={i:SC[i]['dur'] for i in SC}
TOTAL=TL["total"]
html=[]; js=[]
def clip(id_,start,dur,inner,cls='',track=2,extra=''):
    html.append(f'<div id="{id_}" class="clip {cls}" data-start="{start:.2f}" data-duration="{dur:.2f}" data-track-index="{track}" {extra}>{inner}</div>')
def row(id_,top,start,dur,inner,cls='',track=2):
    clip(id_,start,dur,inner,'row '+cls,track,f'style="top:{top}px"')
# ---------- subtitles
HL={'S':'#FF8F8F','R':'#7FD1FF','N':'#FFD400','M':'#FFD400','L':'#FF8FB1','P':'#7FD1FF','H':'#FFB36B','A':'#C9A6FF'}
CAPTOP={1:655,2:655,3:655,4:655}
groups=[]
for k,ln in L.items():
    sc=ln['scene']
    if k=='s4_q': continue
    ws=ln['screen'].split(); w=[len(x)+2 for x in ws]; tot=sum(w)
    t0=ST[sc]+ln['t0']; t1=ST[sc]+ln['t1']; t=t0; words=[]
    for x,ww in zip(ws,w):
        d=(t1-t0)*ww/tot; words.append((x,t,t+d)); t+=d
    cur=[]; 
    for x in words:
        cur.append(x)
        if len(cur)==3 or re.search(r'[.!?]$',x[0]): groups.append((sc,ln['voice'],cur)); cur=[]
    if cur: groups.append((sc,ln['voice'],cur))
for gi,(sc,vc,g) in enumerate(groups):
    gs=max(ST[sc]+0.05,g[0][1]-0.05); ge=g[-1][2]+0.12
    if gi+1<len(groups): ge=min(ge,groups[gi+1][2][0][1]-0.07)
    ge=min(ge,ST[sc]+DU[sc]-0.02)
    sp=' '.join(f'<span class="w" id="g{gi}w{wi}">{w[0]}</span>' for wi,w in enumerate(g))
    clip(f'g{gi}',gs,ge-gs,sp,'cap',3,f'style="top:{CAPTOP[sc]}px"')
    js.append(f'tl.fromTo("#g{gi}",{{opacity:0,y:16,scale:0.94}},{{opacity:1,y:0,scale:1,duration:0.13,ease:"back.out(2)"}},{gs:.2f});')
    for wi,w in enumerate(g):
        js.append(f'tl.to("#g{gi}w{wi}",{{color:"{HL[vc]}",scale:1.12,duration:0.08,ease:"power2.out"}},{w[1]:.2f});')
        js.append(f'tl.to("#g{gi}w{wi}",{{color:"#FFFFFF",scale:1,duration:0.1,ease:"power2.in"}},{max(w[1]+0.09,w[2]-0.02):.2f});')
    js.append(f'tl.to("#g{gi}",{{opacity:0,duration:0.08,ease:"power2.in"}},{ge-0.08:.2f});')
# ---------- camera per scene + cuts
for i in range(1,5):
    s=ST[i]; d=DU[i]
    js.append(f'tl.fromTo("#vwrap",{{scale:{1.08 if i>1 else 1.0}}},{{scale:1.0,duration:0.3,ease:"power3.out"}},{s:.2f});')
    js.append(f'tl.to("#vwrap",{{scale:1.035,duration:{min(d,TOTAL-s)-0.3:.2f},ease:"none"}},{s+0.3:.2f});')
    if i>1: js.append(f'tl.fromTo("#flash",{{opacity:0.55}},{{opacity:0,duration:0.18,ease:"power2.out"}},{s:.2f});')
# ---------- scene 1
row('chip',300,0,4.0,'<span class="chip">MATÍAS · TÚ DECIDES</span>')
row('hook',345,0,DU[1],'<div class="hook">RECHAZÓ EL DINERO<br>¿SE VA IGUAL?</div>')
js.append('tl.fromTo("#hook div",{scale:0.9},{scale:1,duration:0.35,ease:"back.out(2.4)"},0);')
row('q1',545,1.3,DU[1]-1.3,'<div class="red">¿CUMPLIRÁ SU PALABRA?</div>')
js.append('tl.fromTo("#q1 div",{scale:0,rotation:-5},{scale:1,rotation:0,duration:0.35,ease:"back.out(3)"},1.3);')
for j,xx in enumerate([10,-10,8,-8,0]):
    js.append(f'tl.to("#vwrap",{{x:{xx},duration:0.035}},{1.3+j*0.045:.2f});')
row('mauro',300,4.0,DU[1]-4.0,'<span class="tag sky">MEDELLÍN · EN FAMILIA</span>')
js.append('tl.fromTo("#mauro span",{opacity:0,y:-14},{opacity:1,y:0,duration:0.3},4.0);')
t=L['s1b_m']['t0']
row('fir',790,t,DU[1]-t,'<div class="stamp" style="font-size:90px">¡YO CUMPLO!</div>')
js.append(f'tl.fromTo("#fir div",{{scale:0.2,rotation:-8,opacity:0}},{{scale:1,rotation:-3,opacity:1,duration:0.35,ease:"back.out(3)"}},{t+0.2:.2f});')
# ---------- scene 2
s2=ST[2]
row('tagF',365,s2,DU[2],'<span class="tag navy">LA DESPEDIDA</span>')
js.append(f'tl.fromTo("#tagF span",{{x:-60,opacity:0}},{{x:0,opacity:1,duration:0.3,ease:"power3.out"}},{s2:.2f});')
t=s2+L['s2_a']['t0']+0.3
row('tagL',455,t,DU[2]-(t-s2),'<span class="tag redtag">LA SILLA GUARDADA</span>')
js.append(f'tl.fromTo("#tagL span",{{scale:0.6,opacity:0}},{{scale:1,opacity:1,duration:0.35,ease:"back.out(3)"}},{t:.2f});')
js.append(f'tl.fromTo("#flash",{{opacity:0.45}},{{opacity:0,duration:0.25}},{t:.2f});')
tg=s2+L['s2b_m']['t0']
row('gol',790,tg,DU[2]-(tg-s2),'<div class="stamp" style="font-size:104px">¡PROMESA!</div>')
js.append(f'tl.fromTo("#gol div",{{scale:0.2,rotation:-8,opacity:0}},{{scale:1,rotation:-3,opacity:1,duration:0.3,ease:"back.out(3)"}},{tg:.2f});')
js.append(f'tl.fromTo("#flash",{{opacity:0.6}},{{opacity:0,duration:0.3}},{tg:.2f});')
for j,(xx,yy) in enumerate([(12,-8),(-10,8),(8,-6),(-6,4),(0,0)]):
    js.append(f'tl.to("#vwrap",{{x:{xx},y:{yy},duration:0.04}},{tg+j*0.05:.2f});')
row('inv',1590,s2+1.0,3.5,'<div class="cta">AL FINAL: COMENTA A o B</div>')
js.append(f'tl.fromTo("#inv div",{{scale:0.6,opacity:0}},{{scale:1,opacity:1,duration:0.3,ease:"back.out(3)"}},{s2+1.0:.2f});')
# ---------- scene 3
s3=ST[3]
row('tagH',365,s3,DU[3],'<span class="tag navy">ARGENTINA · DE VUELTA</span>')
js.append(f'tl.fromTo("#tagH span",{{scale:0.6,opacity:0}},{{scale:1,opacity:1,duration:0.35,ease:"back.out(3)"}},{s3:.2f});')
t=s3+L['s3c_r']['t0']
row('dias',455,t,DU[3]-(t-s3),'<span class="tag sky">EL REAL ANDINO TE ESPERA</span>')
js.append(f'tl.fromTo("#dias span",{{scale:0.6,opacity:0}},{{scale:1,opacity:1,duration:0.35,ease:"back.out(3)"}},{t:.2f});')
js.append(f'tl.fromTo("#flash",{{opacity:0.4}},{{opacity:0,duration:0.25}},{t:.2f});')
# ---------- scene 4 decision
s7=ST[4]; d7=TOTAL-s7
tq=L['s4_q']['t0']-0.3
row('q7',1330,s7+tq,d7-tq,'<div class="q7">¿CUMPLE 3 AÑOS O PIDE VOLVER ANTES?</div>')
js.append(f'tl.fromTo("#q7 div",{{scale:0.5,opacity:0}},{{scale:1,opacity:1,duration:0.35,ease:"back.out(2.6)"}},{s7+tq:.2f});')
row('mon',300,s7,L['s4_q']['t0'],'<span class="tag sky">ARGENTINA · ANTES DEL DEBUT</span>')
js.append(f'tl.fromTo("#mon span",{{x:-60,opacity:0}},{{x:0,opacity:1,duration:0.3,ease:"power3.out"}},{s7:.2f});')
row('cA',300,s7+tq+0.3,d7-tq-0.3,'<div class="card a"><b>A</b> CUMPLE LOS 3 AÑOS</div>')
js.append(f'tl.fromTo("#cA div",{{x:-700,opacity:0}},{{x:0,opacity:1,duration:0.4,ease:"power3.out"}},{s7+tq+0.3:.2f});')
row('cB',1470,s7+tq+0.6,d7-tq-0.6,'<div class="card b"><b>B</b> PIDE VOLVER ANTES</div>')
js.append(f'tl.fromTo("#cB div",{{x:700,opacity:0}},{{x:0,opacity:1,duration:0.4,ease:"power3.out"}},{s7+tq+0.6:.2f});')
row('cta',1590,s7+tq+1.4,d7-tq-1.4,'<div class="cta">COMENTA A o B · MAÑANA, CAP. 24</div>')
js.append(f'tl.fromTo("#cta div",{{scale:0,rotation:-4}},{{scale:1,rotation:0,duration:0.4,ease:"back.out(3)"}},{s7+tq+1.4:.2f});')
js.append(f'tl.to("#cta div",{{scale:1.05,duration:0.35,yoyo:true,repeat:{max(1,int((d7-tq-1.9)/0.35)-1)},ease:"sine.inOut"}},{s7+tq+1.9:.2f});')
CSS='''
:root{--yellow:#FFD400;--red:#D81E2C;--navy:#14286a;--sky:#7FD1FF;--font-display:"Montserrat",sans-serif;}
*{margin:0;padding:0;box-sizing:border-box;}
html,body{margin:0;width:1080px;height:1920px;overflow:hidden;background:#0b1d12;}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:var(--font-display);}
#vwrap{position:absolute;inset:0;transform-origin:50% 60%;}
#vid{position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover;}
#flash{position:absolute;inset:0;background:#fff;opacity:0;}
.row{position:absolute;left:-36px;width:1080px;display:flex;justify-content:center;}
.chip{background:rgba(0,0,0,.55);color:#fff;font-weight:700;font-size:32px;letter-spacing:.06em;padding:10px 28px;border-radius:40px;}
.hook{background:var(--yellow);color:#141414;font-weight:900;font-size:52px;line-height:1.05;text-align:center;padding:14px 32px;border-radius:34px;box-shadow:0 12px 0 #b38f00,0 22px 36px rgba(0,0,0,.35);}
.red{background:var(--red);color:#fff;font-weight:900;font-size:40px;padding:10px 28px;border-radius:28px;box-shadow:0 9px 0 #8d1019,0 18px 30px rgba(0,0,0,.3);}
.status{background:rgba(0,0,0,.62);color:#fff;font-weight:800;font-size:32px;letter-spacing:.05em;padding:10px 26px;border-radius:40px;display:inline-flex;align-items:center;gap:14px;}
.status i{display:inline-block;width:20px;height:20px;border-radius:50%;background:#ff3b4a;}
.tag{font-weight:900;font-size:36px;padding:10px 28px;border-radius:30px;box-shadow:0 9px 0 rgba(0,0,0,.35),0 18px 30px rgba(0,0,0,.3);display:inline-block;}
.navy{background:var(--navy);color:#fff;}
.sky{background:var(--sky);color:#0c2a44;}
.redtag{background:var(--red);color:#fff;}
.hud{display:flex;align-items:center;gap:22px;background:rgba(14,18,40,.92);color:#fff;font-weight:900;font-size:48px;padding:12px 38px;border-radius:30px;box-shadow:0 10px 0 rgba(0,0,0,.4);position:relative;}
.hud span{font-size:34px;letter-spacing:.04em;}
.hud b{display:inline-block;min-width:44px;text-align:center;font-size:64px;color:var(--yellow);}
.hud em{font-style:normal;font-size:56px;}
.hud .n2{position:absolute;right:calc(38px + 44px + 22px + 40px);opacity:0;}
.stamp{font-weight:900;font-size:104px;color:#fff;background:linear-gradient(#ff4d5a,#c3121f);-webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent;-webkit-text-stroke:8px #fff;paint-order:stroke fill;filter:drop-shadow(0 14px 0 rgba(0,0,0,.45));white-space:nowrap;}
.confetti{position:relative;width:0;height:0;}
.confetti i{position:absolute;left:0;top:0;width:22px;height:22px;border-radius:5px;}
.cap{position:absolute;left:-36px;width:1080px;text-align:center;font-weight:900;font-size:54px;color:#fff;text-shadow:0 4px 0 rgba(0,0,0,.6),0 0 22px rgba(0,0,0,.6);overflow:visible;}
.cap .w{display:inline-block;margin:0 12px;}
.q7{background:var(--yellow);color:#1e1808;font-weight:900;font-size:34px;padding:12px 22px;border-radius:30px;box-shadow:0 10px 0 #b38f00,0 20px 34px rgba(0,0,0,.35);}
.card{font-weight:900;font-size:32px;padding:10px 26px 10px 12px;border-radius:30px;display:inline-flex;align-items:center;gap:18px;box-shadow:0 9px 0 rgba(0,0,0,.35),0 18px 30px rgba(0,0,0,.3);color:#fff;}
.card b{background:var(--yellow);color:#141414;border-radius:20px;width:60px;height:60px;display:inline-flex;align-items:center;justify-content:center;font-size:42px;}
.card.a{background:#1f6fb8;}.card.b{background:#7a3a2e;}
.cta{background:#fff;color:#141414;font-weight:900;font-size:27px;padding:12px 26px;border-radius:30px;box-shadow:0 9px 0 rgba(0,0,0,.35),0 18px 30px rgba(0,0,0,.3);}
'''
import re # IRFIX
js=[re.sub(r'(tl\.fromTo\("#(?:flash|vwrap)",\{[^}]*\},\{)',r'\1immediateRender:false,',x) for x in js]
def _fl(x):  # FLASHFIX
    m=re.match(r'tl\.fromTo\("#flash",\{opacity:([\d.]+)\},\{immediateRender:false,(opacity:0,duration:[\d.]+(?:,ease:"[^"]+")?)\},([\d.]+)\);',x)
    return f'tl.set("#flash",{{opacity:{m.group(1)}}},{m.group(3)});tl.to("#flash",{{{m.group(2)}}},{m.group(3)});' if m else x
js=[_fl(x) for x in js]  # FLASHCLIPS
_fls=[]
_nj=[]
for x in js:
    ms=re.findall(r'tl\.set\("#flash",\{opacity:([\d.]+)\},([\d.]+)\);tl\.to\("#flash",\{opacity:0,duration:([\d.]+)(?:,ease:"[^"]+")?\},[\d.]+\);',x)
    if ms:
        _fls+=ms
    else:
        _nj.append(x)
js=_nj
for _i,(_o,_t,_d) in enumerate(_fls):
    html.append(f'<div id="fl{_i}" class="clip" data-start="{_t}" data-duration="{float(_d)+0.05:.2f}" data-track-index="5" style="position:absolute;inset:0;background:#fff;opacity:{_o}"></div>')
    js.append(f'tl.to("#fl{_i}",{{opacity:0,duration:{_d},ease:"power2.out"}},{_t});')
js.append('tl.set("#vwrap",{x:0,y:0},0);')
doc='''<!doctype html><html lang="es"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>'''+CSS+'''</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="'''+str(TOTAL)+'''" data-width="1080" data-height="1920">
<div id="vwrap"><video id="vid" class="clip" data-start="0" data-duration="'''+str(TOTAL)+'''" data-track-index="0" src="assets/cap23.mp4" muted playsinline></video></div>
<audio id="aud" class="clip" data-start="0" data-duration="'''+str(TOTAL)+'''" data-track-index="1" src="assets/audio.m4a"></audio>
<div id="flash" class="clip" data-start="0" data-duration="'''+str(TOTAL)+'''" data-track-index="5"></div>
'''+'\n'.join(html)+'''
</div>
<script>
const tl=gsap.timeline({paused:true});
'''+'\n'.join(js)+'''
window.__timelines["main"]=tl;
tl.seek(0);
</script></body></html>'''
open('/home/claude/hf23/index.html','w').write(doc)
print(len(html),'elements',len(groups),'caption groups')
