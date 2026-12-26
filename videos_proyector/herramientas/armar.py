"""Arma los index.html de los dos videos. Los horarios se cambian acá abajo."""
import re,os,sys
V=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); I=os.path.join(os.path.dirname(V),'identidad_redes','final')
def simb(n): return re.search(r' d="([^"]+)"',open(f'{I}/{n}/{n}_simbolo.svg',encoding='utf8').read())[1]
def planta(n,c,ojo):  # la planta del logo, sin el arco
    s=re.findall(r'M[^M]+',simb(n))[1:]
    if n in('semillitas','vastagos'): return f'<path d="{s[0]}" fill="{c}"/>'+''.join(f'<path d="{x}" fill="{ojo}"/>' for x in s[1:])
    return f'<path fill-rule="evenodd" d="{"".join(s)}" fill="{c}"/>'
VB=dict(semillitas='244 192 714 1026',vastagos='59 88 1060 1178',raices='22 53 1160 1273',cedros='32 292 1140 1053',lirios='24 140 1152 1205')
AS=dict(semillitas=714/1026,vastagos=1060/1178,raices=1160/1273,cedros=1140/1053,lirios=1152/1205)
def pl(id,n,c,ojo,x,w,b,z=5): return f'<svg id="{id}" class="planta" viewBox="{VB[n]}" style="left:{x}px;width:{w}px;height:{w/AS[n]:.0f}px;bottom:{b}px;z-index:{z}">{planta(n,c,ojo)}</svg>'
CSS='''
@font-face{font-family:Fr;src:url(assets/fraunces-400.woff2)}@font-face{font-family:Fr;font-style:italic;src:url(assets/fraunces-400-italic.woff2)}
@font-face{font-family:Dm;src:url(assets/dm-sans-400.woff2);font-weight:400}@font-face{font-family:Dm;src:url(assets/dm-sans-700.woff2);font-weight:700}
*{margin:0;padding:0;box-sizing:border-box}html,body{width:1920px;height:1080px;overflow:hidden;background:#112f23}
#root{position:relative;width:1920px;height:1080px;overflow:hidden;font-family:Dm;color:#112f23}
.esc{position:absolute;inset:0}.mundo{position:absolute;inset:0;overflow:hidden}
h1,h2,.num{font-family:Fr;font-weight:400;letter-spacing:-.045em;line-height:.98}em{font-style:italic}
.abs{position:absolute}.arco{position:absolute;overflow:hidden;border-radius:999px 999px 0 0}.arco img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.planta{position:absolute;overflow:visible}.txt{font-size:44px;line-height:1.3}.verde{color:#23610f}.claro{color:#fff}.claro em{color:#8edb5e}
.pant{position:absolute;overflow:hidden;border-radius:28px;background:#fff;border:3px solid #112f2322}.pant img{position:absolute;left:0;top:0;width:100%}
.cel{position:absolute;overflow:hidden;border-radius:52px;background:#fff;border:12px solid #112f23}.cel img{width:100%;display:block}
.qrc{position:absolute;background:#fff;border-radius:22px;padding:22px}.qrc img{display:block;width:100%}
.pill{display:inline-block;background:#e6f7d8;color:#1f5a0c;font-weight:700;border-radius:99px;padding:6px 30px}
'''
class Peli:
    def __init__(s,D,compases,titulo): s.D,s.b,s.tit,s.h,s.j,s.z=D,D/compases,titulo,[],[],1
    def esc(s,id,c0,c1,fondo,cuerpo,entra,js):
        """entra: cómo se abre este mundo sobre el anterior. Cada escena sigue debajo hasta que la siguiente la tapa."""
        t0=round(c0*s.b,3); t1=min(s.D,round(c1*s.b+1.1,3)); s.z+=1
        t=f' data-start="{t0}" data-duration="{t1-t0:.3f}" data-track-index="{s.z%2+1}" data-track-kind="graphics"' if s.h else ''  # la primera lleva un video adentro: sin tiempo propio, las demás la tapan
        s.h.append(f'<div id="{id}" class="esc{" clip" if t else ""}"{t} style="z-index:{s.z}"><div class="mundo" id="{id}-m" style="background:{fondo}">{cuerpo}</div></div>')
        a,b,d=entra; 
        if a: s.j.append(f'tl.fromTo("#{id}-m",{{clipPath:"{a}"}},{{clipPath:"{b}",duration:{d},ease:"power2.inOut"}},{t0});')
        s.j.append(f'{{const T={t0},F={round(c1*s.b,3)};{js}}}')
    def guardar(s,dir):
        js='''const tl=gsap.timeline({paused:true});
const sube=(q,t,d=.9)=>tl.fromTo(q,{y:70,opacity:0},{y:0,opacity:1,duration:d,ease:"power4.out",stagger:.12},t);
const foco=(q,t)=>tl.fromTo(q,{opacity:0,filter:"blur(14px)"},{opacity:1,filter:"blur(0px)",duration:.6,ease:"power2.out",stagger:.12},t);
const lado=(q,t,x=-90)=>tl.fromTo(q,{x,opacity:0},{x:0,opacity:1,duration:.9,ease:"expo.out",stagger:.12},t);
const brota=(q,t)=>tl.fromTo(q,{scale:0,transformOrigin:"50% 100%"},{scale:1,duration:1.1,ease:"back.out(1.5)",stagger:.14},t);
const abre=(q,t)=>tl.fromTo(q,{clipPath:"inset(100% 0% 0% 0% round 400px 400px 0px 0px)"},{clipPath:"inset(0% 0% 0% 0% round 400px 400px 0px 0px)",duration:1.1,ease:"expo.out",stagger:.16},t);
const foto=(q,t,d)=>tl.fromTo(q,{scale:1.16},{scale:1.01,duration:d,ease:"power1.out"},t);
const mece=(q,t,f,g=2.5,p=2.2)=>{const n=Math.max(1,Math.floor((f-t)/p));tl.fromTo(q,{rotation:0,transformOrigin:"50% 100%"},{rotation:g,duration:p,ease:"sine.inOut",repeat:n,yoyo:true},t)};
'''
        open(f'{V}/{dir}/index.html','w',encoding='utf8').write(f'''<!doctype html>
<html lang="es"><head><meta charset="UTF-8"><title>{s.tit}</title><meta name="viewport" content="width=1920, height=1080"><script src="assets/gsap.min.js"></script><style>{CSS}</style></head>
<body><div id="root" data-composition-id="main" data-start="0" data-duration="{s.D:.4f}" data-width="1920" data-height="1080">
{chr(10).join(s.h)}
<audio id="musica" class="clip" src="assets/musica.wav" data-start="0" data-duration="{s.D:.4f}" data-track-index="9" data-volume="1"></audio>
</div><script>
{js}{chr(10).join(s.j)}
window.__timelines=window.__timelines||{{}};window.__timelines["main"]=tl;
</script></body></html>''')
ARCO=('inset(100% 38% 0% 38% round 400px 400px 0px 0px)','inset(0% 0% 0% 0% round 0px 0px 0px 0px)',1.0)
BAJA=('inset(0% 0% 100% 0%)','inset(0% 0% 0% 0%)',1.0)
SUBE=('inset(100% 0% 0% 0%)','inset(0% 0% 0% 0%)',1.0)
TREPA=('polygon(0% 100%, 0% 100%, 0% 100%)','polygon(0% 100%, 0% -110%, 210% 100%)',1.0)
iris=lambda x,y:(f'circle(0% at {x}% {y}%)',f'circle(125% at {x}% {y}%)',1.0)
def brote(): return '<div class="abs" id="brote-c" style="left:620px;top:0;width:1620px;height:1080px;-webkit-mask-image:linear-gradient(90deg,transparent 2%,#000 22%)"><video id="brote" class="clip" muted playsinline src="assets/brote.mp4" data-start="0" data-duration="11.5" data-track-index="5" style="width:1620px;height:1080px;display:block"></video></div>'

# ---------------------------------------------------------------- BIENVENIDA
B=Peli(82.3,24,'Bienvenida · Iglesia El Renuevo')
B.esc('hola',0,2,'#fff',brote()+'''<img id="hola-logo" class="abs" src="assets/logo-horizontal.svg" alt="" style="left:120px;top:110px;width:560px">
<h1 id="hola-t" class="abs" style="left:112px;top:380px;font-size:168px">¡Qué bueno<br><em class="verde">que viniste!</em></h1><p id="hola-p" class="abs txt" style="left:120px;top:770px;width:900px;font-size:112px;font-weight:700;letter-spacing:-.04em;line-height:1">Esta es tu casa.</p>''',iris(62,80),
 'foco("#hola-logo",T+.8);foco("#hola-t",T+1.3);sube("#hola-p",T+2.2);tl.set("#hola-m",{opacity:0},F+1.15);')
B.esc('fam',2,3.5,'#112f23','''<h2 id="fam-t" class="abs claro" style="left:120px;top:96px;font-size:112px;width:1700px">Un lugar donde se unen<br><em>amigos, familia y fe</em></h2>
<div class="arco fam-a" style="left:120px;bottom:0;width:520px;height:640px"><img class="fam-f" src="assets/musicos-307.webp" style="object-position:50% 40%"></div>
<div class="arco fam-a" style="left:700px;bottom:0;width:520px;height:700px"><img class="fam-f" src="assets/adoracion-343.webp" style="object-position:72% 50%"></div>
<div class="arco fam-a" style="left:1280px;bottom:0;width:520px;height:640px"><img class="fam-f" src="assets/sonrisa-263.jpg" style="object-position:50% 45%"></div>''',ARCO,
 'foco("#fam-t",T+.7);abre(".fam-a",T+.8);foto(".fam-f",T+.8,5.5);')
def dia(x,d,n,f,pos): return f'''<div class="sem-c abs" style="left:{x}px;top:56px;width:600px;text-align:center"><h2 style="font-size:132px">{d}</h2><p style="font-size:54px;font-weight:700;margin:16px 0 22px;white-space:nowrap">{n}</p><span class="pill" style="font-size:92px;line-height:1.1;background:#fff;padding:6px 50px">20:30</span></div>
<div class="arco sem-a" style="left:{x+40}px;bottom:0;width:520px;height:600px"><img class="sem-f" src="assets/{f}" style="object-position:{pos}"></div>'''
B.esc('sem',3.5,5.75,'#c9efaf',dia(50,'Martes','Reunión de Oración','congregacion-360.webp','14% 50%')+dia(660,'Miércoles','Casa de Oración','grupo-401.webp','45% 50%')+dia(1270,'Jueves','Reunión de Enseñanza','pulpito-385.webp','24% 50%'),SUBE,
 'sube(".sem-c",T+.6);abre(".sem-a",T+.7);foto(".sem-f",T+.7,7);')
def red(id,c0,c1,col,tit,cuando,hora,nota,f1,p1,f2,p2,entra,claro,gesto,wlogo=None,lema=''):
    suelo=280 if id=='raices' else 0; w=dict(semillitas=210,vastagos=290,raices=390,cedros=290,lirios=290)[id]; h=w/AS[id]
    x=1470-w/2; y=0 if id!='raices' else 280-h*.426
    cuerpo=f'''<img id="{id}-l" class="abs" src="assets/{id}_blanco.svg" alt="" style="left:120px;top:84px;height:330px">
<div class="{id}-t abs claro" style="left:120px;top:462px;width:740px"><h2 style="font-size:{82 if id=="vastagos" else 92}px;white-space:nowrap;color:#fff">{tit}</h2>{f'<p style="font-size:42px;margin-top:14px;color:#fff">{lema}</p>' if lema else ''}</div>
<div class="{id}-t abs claro" style="left:120px;top:{660 if lema else 588}px;width:760px"><p style="font-size:60px;font-weight:700;white-space:nowrap">{cuando}</p><p class="num" style="font-size:190px;margin-top:4px">{hora}</p><p style="font-size:66px;margin-top:6px;line-height:1.08;white-space:nowrap">{nota}</p></div>
<div class="arco {id}-a" style="left:870px;bottom:{suelo}px;width:470px;height:{760 if not suelo else 700}px;background:{claro}"><img class="{id}-f" src="assets/{f1}" style="object-position:{p1}"></div>
<div class="arco {id}-a" style="left:1600px;bottom:{suelo}px;width:280px;height:{470 if not suelo else 440}px;background:{claro}"><img class="{id}-f" src="assets/{f2}" style="object-position:{p2}"></div>'''
    if suelo: cuerpo+=f'<div class="abs" style="left:840px;right:0;bottom:277px;height:5px;background:{claro}" id="raices-s"></div>'
    cuerpo+=pl(id+'-p',id,claro,col,x,w,y)
    if id=='semillitas': cuerpo+=pl(id+'-p2',id,claro,col,684,76,0,6)+pl(id+'-p3',id,claro,col,765,130,0,6)
    if id=='lirios': cuerpo+=''.join(f'<svg class="abs petalo" viewBox="0 0 100 40" style="left:{a}px;top:-60px;width:64px;z-index:7"><path d="M0 22C22 -4 66 -6 100 12C78 34 34 52 0 22Z" fill="{claro}"/></svg>' for a in (900,1240,1500,1780))
    B.esc(id,c0,c1,col,cuerpo,entra,f'brota("#{id}-l",T+.5);lado(".{id}-t",T+.8);abre(".{id}-a",T+.6);foto(".{id}-f",T+.6,F-T);'+gesto)
red('semillitas',5.75,7.25,'#DB5218','Red de <em style="color:#fff">Niños</em>','Domingos, clase bíblica','10:00','De vacaciones<br>por ahora','chicos-1.jpg','50% 50%','chicos-2.jpg','62% 50%',iris(75,92),'#FBD9C6',
 '''for(const [i,q] of ["#semillitas-p","#semillitas-p2","#semillitas-p3"].entries()){tl.fromTo(q,{y:-1000,rotation:-40},{y:0,rotation:0,duration:.9,ease:"bounce.out"},T+.9+i*.25);for(let k=0;k<2;k++)tl.to(q,{y:-46,rotation:k%2?-7:7,duration:.28,ease:"power2.out",yoyo:true,repeat:1},T+2.3+i*.3+k*1.05)}''')
red('vastagos',7.25,8.75,'#3E2180','Red de <em style="color:#fff">Adolescentes</em>','Sábados','20:30','Menos el tercer<br>sábado del mes','vastagos-1.webp','60% 35%','vastagos-2.webp','45% 60%',TREPA,'#DDD3F2',
 'tl.fromTo("#vastagos-p",{clipPath:"polygon(0% 100%, 0% 100%, 0% 100%)"},{clipPath:"polygon(-10% 110%, -10% -120%, 230% 110%)",duration:1.4,ease:"power2.inOut"},T+.8);mece("#vastagos-p",T+1.2,F);')
red('raices',8.75,10.25,'#8A5E00','Red de <em style="color:#fff">Jóvenes</em>','Sábados','20:30','Menos el tercer<br>sábado del mes','raices-1.webp','38% 50%','raices-2.webp','40% 50%',BAJA,'#F3E0B5',
 'tl.fromTo("#raices-p",{clipPath:"inset(0% 0% 43% 0%)"},{clipPath:"inset(0% 0% 0% 0%)",duration:2.4,ease:"power2.inOut"},T+1);foco("#raices-p",T+.5);tl.fromTo("#raices-s",{scaleX:0,transformOrigin:"0% 50%"},{scaleX:1,duration:1.1,ease:"power3.inOut"},T+.4);')
red('cedros',10.25,11.75,'#0B5A34','Red de <em style="color:#fff">Varones</em>','Tercer sábado del mes','20:30','Una vez por mes','varones-1.webp','62% 50%','varones-2.webp','50% 50%',SUBE,'#CFE3D3',
 'tl.fromTo("#cedros-p",{y:420},{y:0,duration:1.2,ease:"power4.out"},T+.8);')
red('lirios',11.75,13.25,'#B0246A','Red de <em style="color:#fff">Mujeres</em>','Tercer sábado del mes','20:30','Una vez por mes','mujeres-1.webp','72% 50%','mujeres-3.webp','50% 72%',iris(82,75),'#F5D0E0',
 'tl.fromTo("#lirios-p",{scale:.2,rotation:-24,transformOrigin:"45% 100%"},{scale:1,rotation:0,duration:1.3,ease:"back.out(1.3)"},T+.8);gsap.utils.toArray(".petalo").forEach((e,i)=>tl.fromTo(e,{x:0,y:0,rotation:0},{x:i%2?-120:140,y:1240,rotation:300,duration:4.2+i*.3,ease:"none"},T+.6+i*.35));')
B.esc('mas',13.25,14.5,'transparent','''<div class="mas-c abs" style="left:0;top:0;width:960px;height:1080px;background:#0B7394;text-align:center;color:#fff"><img src="assets/huerto_blanco.svg" alt="" style="height:560px;margin-top:150px"><h2 style="font-size:84px;margin-top:50px">Red de <em>Matrimonios</em></h2></div>
<div class="mas-c abs" style="left:960px;top:0;width:960px;height:1080px;background:#7D1C12;text-align:center;color:#fff"><img src="assets/pampanos_blanco.svg" alt="" style="height:560px;margin-top:150px"><h2 style="font-size:84px;margin-top:50px">Red de <em>Crecimiento</em></h2></div>''',(None,None,0),
 'tl.fromTo(".mas-c",{y:i=>i?-1080:1080},{y:0,duration:1.05,ease:"power3.inOut"},T);brota(".mas-c img",T+.8);tl.to(".mas-c img",{scale:1.05,duration:F-T-2,ease:"sine.inOut"},T+2.1);')
B.esc('dom',14.5,15.75,'#112f23','''<img id="dom-f" class="abs" src="assets/adoracion-376.webp" alt="" style="left:0;top:0;width:1920px;height:1080px;object-fit:cover;object-position:60% 50%"><div class="abs" style="left:0;top:0;bottom:0;width:900px;background:#112f23;border-radius:0 999px 0 0" id="dom-p"></div>
<div class="abs claro" style="left:120px;top:330px;width:760px"><h2 class="dom-t" style="font-size:118px">Reunión<br><em>General</em></h2><p class="dom-t" style="font-size:52px;font-weight:700;margin-top:46px">Domingos</p><p class="num dom-t" style="font-size:190px">20:30</p></div>''',ARCO,
 'foto("#dom-f",T,F-T+1);tl.fromTo("#dom-p",{x:-900},{x:0,duration:1,ease:"expo.out"},T+.5);lado(".dom-t",T+.8);')
FILAS=[('Martes','20:30','Reunión de Oración','','#2f7a12'),('Miércoles','20:30','Casa de Oración','','#2f7a12'),('Jueves','20:30','Reunión de Enseñanza','','#2f7a12'),('Sábado','20:30','Adolescentes y Jóvenes','Menos el tercer sábado','#3E2180'),('Sábado','20:30','Varones y Mujeres','Tercer sábado del mes','#B0246A'),('Domingo','10:00','Niños, clase bíblica','De vacaciones por ahora','#C04410'),('Domingo','20:30','Reunión General','','#2f7a12')]
B.esc('casa',15.75,17.25,'#2f7a12','''<h2 id="casa-t" class="abs claro" style="left:120px;top:84px;font-size:124px;width:1700px">Vení como estás,<br><em style="color:#d5f2bf">con toda tu familia</em></h2>
<div class="arco casa-a" style="left:120px;bottom:0;width:520px;height:660px"><img class="casa-f" src="assets/familia-1.jpg" style="object-position:50% 43%"></div>
<div class="arco casa-a" style="left:700px;bottom:0;width:520px;height:700px"><img class="casa-f" src="assets/familia-2.jpg" style="object-position:50% 40%"></div>
<div class="arco casa-a" style="left:1280px;bottom:0;width:520px;height:660px"><img class="casa-f" src="assets/familia-3.jpg" style="object-position:50% 42%"></div>''',iris(50,100),
 'foco("#casa-t",T+.6);abre(".casa-a",T+.7);foto(".casa-f",T+.7,5);')
def semana(id,c0,c1,filas,entra):
    alto=804//len(filas); dw=540 if id=='tab' else 490  # «Miércoles» es más largo
    B.esc(id,c0,c1,'#fff',f'<h2 id="{id}-t" class="abs" style="left:120px;top:60px;font-size:150px">Nuestra <em class="verde">semana</em></h2>'+''.join(f'<div class="{id}-f abs" style="left:120px;top:{246+i*alto}px;width:1700px;height:{alto}px;border-top:3px solid #dde5dc;display:flex;align-items:center"><span style="width:{dw}px;font:400 104px Fr;letter-spacing:-.04em">{d}</span><span class="num" style="width:350px;font-size:132px;color:{c}">{h}</span><span style="flex:1;line-height:1.1;white-space:nowrap"><b style="display:block;font-size:70px">{n}</b><span style="font-size:62px;color:#33483e">{o}</span></span></div>' for i,(d,h,n,o,c) in enumerate(filas)),entra,
     f'foco("#{id}-t",T+.5);tl.fromTo(".{id}-f",{{x:120,opacity:0}},{{x:0,opacity:1,duration:.8,ease:"expo.out",stagger:.13}},T+.6);')
semana('tab',17.25,18.75,FILAS[:3],TREPA); semana('tab2',18.75,20.25,FILAS[3:5],SUBE); semana('tab3',20.25,21.75,FILAS[5:],SUBE)
FIN='tl.to("#{0}-c",{{opacity:0,duration:.7,ease:"power2.in"}},F-.85);'
B.esc('fin',21.75,24,'#112f23','''<div id="fin-c" class="abs" style="inset:0"><img id="fin-l" class="abs" src="assets/logo-apilado-blanco.svg" alt="" style="left:120px;top:110px;width:430px">
<h1 id="fin-t" class="abs claro" style="left:112px;top:480px;font-size:176px">Te <em>esperamos</em></h1><p class="fin-p abs claro txt" style="left:120px;top:710px;font-size:50px">República de Siria 255, Perico, Jujuy</p><p class="fin-p abs txt" style="left:120px;top:796px;font-size:76px;font-weight:700;color:#8edb5e">elrenuevo.ar</p>
<div id="fin-q" class="abs" style="left:1230px;bottom:0;width:570px;height:860px;background:#fff;border-radius:999px 999px 0 0"><img src="assets/qr.svg" alt="" style="position:absolute;left:105px;top:250px;width:360px"><p style="position:absolute;left:0;right:0;top:660px;text-align:center;font-size:44px;font-weight:700">Conocé la web</p></div></div>''',ARCO,
 'brota("#fin-l",T+.6);foco("#fin-t",T+.9);sube(".fin-p",T+1.3);tl.fromTo("#fin-q",{y:900},{y:0,duration:1.1,ease:"expo.out"},T+.8);'+FIN.format('fin'))
B.guardar('bienvenida')

# ---------------------------------------------------------------- NUEVA WEB: celular + la misma vista dibujada en grande
W=Peli(73.866667,30,'Nueva web · Iglesia El Renuevo')
W.esc('w0',0,3,'#fff',brote()+'''<img id="w0-l" class="abs" src="assets/logo-horizontal.svg" alt="" style="left:120px;top:90px;width:600px">
<h1 id="w0-t" class="abs" style="left:112px;top:350px;font-size:154px">Estrenamos<br><em class="verde">página web</em></h1><p id="w0-p" class="abs" style="left:120px;top:760px;font-size:120px;font-weight:700;letter-spacing:-.04em">elrenuevo.ar</p>''',iris(62,80),
 'foco("#w0-l",T+.7);foco("#w0-t",T+1.1);sube("#w0-p",T+1.9);tl.set("#w0-m",{opacity:0},F+1.15);')
def fon(id,img): return f'<div class="cel" id="{id}-c" style="left:110px;top:46px;width:424px;height:894px;z-index:9"><img src="assets/{img}" alt=""></div>'
def sec(id,c0,c1,fondo,img,cuerpo,entra,js,osc=False):
    k='claro' if osc else ''
    W.esc(id,c0,c1,fondo,(fon(id,img).replace('z-index:9','z-index:9;outline:3px solid #8edb5e') if osc else fon(id,img))+f'<p class="abs {k}" id="{id}-u" style="left:60px;top:962px;width:524px;text-align:center;font-size:56px;font-weight:700;z-index:9">elrenuevo.ar</p><div class="abs {k}" style="left:660px;top:0;width:1170px;height:1080px">{cuerpo}</div>',entra,
     f'tl.fromTo("#{id}-c",{{y:1000}},{{y:0,duration:1,ease:"expo.out"}},T+.35);foco("#{id}-u",T+.9);'+js)
# lo grande sale del celular
SALE=lambda q,t,s=.12: f'tl.fromTo("{q}",{{x:-560,scale:.25,opacity:0,transformOrigin:"0% 50%"}},{{x:0,scale:1,opacity:1,duration:.95,ease:"expo.out",stagger:{s}}},{t});'
sec('w1',3,5.5,'#d5f2bf','cel-inicio.png','''<h1 class="w1-g abs" style="left:0;top:150px;font-size:196px;white-space:nowrap">Renovados<br>para <em class="verde">renovar</em></h1><p class="w1-g abs" style="left:6px;top:590px;font-size:70px;line-height:1.2;width:1100px">Un lugar donde se unen amigos, familia y fe.</p><div class="w1-g abs" style="left:0;top:820px;background:#5dbe2c;border-radius:99px;padding:26px 70px;font-size:76px;font-weight:700">Cómo llegar</div>''',ARCO,SALE('.w1-g','T+.9'))
REU=[[('Martes','Reunión de Oración'),('Miércoles','Casa de Oración'),('Jueves','Reunión de Enseñanza')],[('Sábado','Encuentro de las redes'),('Domingo','Reunión General')]]
sec('w2',5.5,10.5,'#112f23','cel-reuniones.png','<h2 class="w2-g abs" style="left:0;top:64px;font-size:140px;white-space:nowrap">Días y <em>horarios</em></h2>'+''.join(f'<div class="w2-{"gb"[k]} abs" style="left:0;top:{256+i*786//len(g)}px;width:1190px;height:{786//len(g)-24}px;background:#fff;color:#112f23;border-radius:38px;display:flex;align-items:center;padding:0 40px"><span style="font:400 88px Fr;letter-spacing:-.04em;width:420px">{d}</span><span class="num" style="font-size:116px;color:#2f7a12;width:314px">20:30</span><span style="font-size:60px;font-weight:700;line-height:1.1;flex:1">{n}</span></div>' for k,g in enumerate(REU) for i,(d,n) in enumerate(g)),TREPA,
 SALE('.w2-g','T+.8')+'{const M=T+(F-T)/2;tl.to("div.w2-g",{x:1300,opacity:0,duration:.5,ease:"power3.in",stagger:.06},M-.35);'+SALE('.w2-b','M+.25')+'}',True)
IC=['M12 21C5 15 2 12 2 8a5 5 0 0 1 10-2 5 5 0 0 1 10 2c0 4-3 7-10 13Z','M12 6C9 4 6 4 2 4v15c4 0 7 0 10 2 3-2 6-2 10-2V4c-4 0-7 0-10 2Zm0 0v15','M12 2a10 10 0 1 0 0 20 10 10 0 0 0 0-20Zm0 5v5l4 2','M12 2a10 10 0 1 0 0 20 10 10 0 0 0 0-20ZM8 14c2 3 6 3 8 0M9 9v.5M15 9v.5']
PV=['Venís como estás. Te recibimos en la puerta.','Hay alabanza y una enseñanza de la Biblia.','La reunión dura cerca de 1 h 30.','Podés venir con tus chicos.']
sec('w3',10.5,13.5,'#fff','cel-primera.png','<h2 class="w3-g abs" style="left:0;top:64px;font-size:150px;white-space:nowrap">Tu <em class="verde">primera vez</em></h2>'+''.join(f'<div class="w3-g abs" style="left:0;top:{270+i*192}px;width:1170px;height:176px;display:flex;align-items:center;gap:44px"><svg viewBox="0 0 24 24" style="width:120px;height:120px;flex:none" fill="none" stroke="#48a21d" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="{IC[i]}"/></svg><span style="font-size:68px;line-height:1.12">{t}</span></div>' for i,t in enumerate(PV)),iris(17,50),SALE('.w3-g','T+.7',.2))
COL=[('semillitas','#DB5218','Niños'),('vastagos','#3E2180','Adolescentes'),('raices','#8A5E00','Jóvenes'),('cedros','#0B5A34','Varones'),('lirios','#B0246A','Mujeres'),('huerto','#0B7394','Matrimonios'),('pampanos','#7D1C12','Crecimiento')]
W.esc('w4',13.5,18.5,'#DB5218',fon('w4','cel-redes.png')+'<p class="abs claro" style="left:60px;top:962px;width:524px;text-align:center;font-size:56px;font-weight:700;z-index:9">elrenuevo.ar</p>'
 +''.join(f'<div class="w4-r abs" style="inset:0;background:{c};color:#fff"><div class="w4-n abs" style="left:640px;top:0;width:1220px;height:1080px;text-align:center"><img src="assets/{n}_blanco.svg" alt="" style="height:640px;margin-top:100px"><h2 style="font-size:150px;margin-top:40px">{a}</h2></div></div>' for n,c,a in COL)
 +'<div id="w4-o" class="abs" style="inset:0;background:#fff;z-index:12"><h2 id="w4-t" class="abs" style="left:0;right:0;top:70px;text-align:center;font-size:176px">Nuestras <em class="verde">redes</em></h2>'+''.join(f'<div class="w4-c abs" style="left:{22+i*269}px;bottom:-60px;width:262px;height:{820 if i%2 else 760}px;background:{c};border-radius:999px 999px 0 0;color:#fff;text-align:center"><img src="assets/{n}_blanco.svg" alt="" style="position:absolute;left:12px;width:238px;height:300px;object-fit:contain;top:150px"><p style="position:absolute;left:0;right:0;bottom:170px;font-size:{40 if len(a)<11 else 37}px;font-weight:700">{a}</p></div>' for i,(n,c,a) in enumerate(COL))+'</div>',SUBE,
 '''const P=60/97.473*2;tl.fromTo("#w4-c",{y:1000},{y:0,duration:1,ease:"expo.out"},T+.35);
gsap.utils.toArray(".w4-r").forEach((e,i)=>{const t=T+(i?.6+i*P:0);if(i)tl.fromTo(e,{clipPath:"circle(0% at 17% 48%)"},{clipPath:"circle(110% at 17% 48%)",duration:.6,ease:"power2.inOut"},t);tl.fromTo(e.firstChild,{scale:.5,x:-300,transformOrigin:"20% 50%"},{scale:1,x:0,duration:.7,ease:"back.out(1.2)"},t+.12);if(i)tl.set(gsap.utils.toArray(".w4-n")[i-1],{opacity:0},t+.62)});
const O=T+.6+7*P;tl.fromTo("#w4-o",{clipPath:"inset(100% 0% 0% 0%)"},{clipPath:"inset(0% 0% 0% 0%)",duration:.7,ease:"power2.inOut"},O);tl.set(".w4-n",{opacity:0},O+.72);foco("#w4-t",O+.4);tl.fromTo(".w4-c",{y:900},{y:0,duration:.8,ease:"back.out(1.1)",stagger:.07},O+.3);''')
VAL=['La Biblia primero','Oración','Servicio','Familia','Gracia y verdad','Misión']
sec('w5',18.5,21,'#8edb5e','cel-quienes.png','<h2 class="w5-g abs" style="left:0;top:80px;font-size:150px;white-space:nowrap">Quiénes <em>somos</em></h2><p class="w5-g abs" style="left:4px;top:264px;font-size:72px">Nuestros valores</p>'+''.join(f'<div class="w5-g abs" style="left:{i%2*590}px;top:{400+i//2*206}px;width:570px;height:186px;border-radius:40px;background:#112f23;color:#fff;font-size:62px;font-weight:700;display:flex;align-items:center;justify-content:center">{t}</div>' for i,t in enumerate(VAL)),BAJA,SALE('.w5-g','T+.6',.09))
def par(k,a,b): return f'<div class="w6-{k} abs" style="left:0;top:250px;width:1170px;height:400px;border-radius:36px;overflow:hidden"><img class="w6-f" src="assets/{a}.webp" alt="" style="width:100%;height:100%;object-fit:cover;object-position:50% 60%"></div><div class="w6-{k} abs" style="left:0;top:674px;width:1170px;height:400px;border-radius:36px;overflow:hidden"><img class="w6-f" src="assets/{b}.webp" alt="" style="width:100%;height:100%;object-fit:cover;object-position:50% 55%"></div>'
sec('w6',21,23.5,'#112f23','cel-fotos.png','<h2 class="w6-t abs" style="left:0;top:64px;font-size:150px;white-space:nowrap">Nuestras <em>fotos</em></h2>'+par('a','adoracion-343','adoracion-376')+par('b','congregacion-360','grupo-401'),ARCO,
 SALE('.w6-t','T+.6')+SALE('.w6-a','T+.7',.15)+'tl.fromTo(".w6-b",{clipPath:"inset(0% 100% 0% 0% round 36px)"},{clipPath:"inset(0% 0% 0% 0% round 36px)",duration:.9,ease:"power3.inOut",stagger:.15},T+3.4);',True)
sec('w7',23.5,26.5,'#d5f2bf','cel-pie.png','<h2 class="w7-g abs" style="left:0;top:56px;font-size:150px;white-space:nowrap">A un <em class="verde">toque</em></h2>'+''.join(f'<div class="w7-g abs" style="left:0;top:{246+i*170}px;width:1170px;height:150px;border-radius:99px;background:{b};color:{c};font-size:80px;font-weight:700;display:flex;align-items:center;justify-content:center">{t}</div>' for i,(t,b,c) in enumerate([('Cómo llegar','#5dbe2c','#112f23'),('WhatsApp','#112f23','#fff'),('Pedir oración','#fff','#112f23'),('Invitar a alguien','#fff','#112f23')]))+'<p class="w7-g abs" style="left:0;top:940px;width:1170px;text-align:center;font-size:60px"><b>Muy pronto:</b> apuntes y eventos</p>',iris(17,50),SALE('.w7-g','T+.6'))
W.esc('w8',26.5,30,'#112f23','''<div id="w8-c" class="abs" style="inset:0"><img id="w8-l" class="abs" src="assets/logo-apilado-blanco.svg" alt="" style="left:120px;top:90px;width:420px"><h1 id="w8-t" class="abs claro" style="left:112px;top:430px;font-size:190px">Escaneá<br><em>y entrá</em></h1><p id="w8-p" class="abs" style="left:120px;top:860px;font-size:124px;font-weight:700;letter-spacing:-.04em;color:#fff">elrenuevo.ar</p>
<div id="w8-q" class="abs" style="left:1010px;bottom:0;width:790px;height:1010px;background:#fff;border-radius:999px 999px 0 0"><img src="assets/qr.svg" alt="" style="position:absolute;left:125px;top:290px;width:540px"></div></div>''',ARCO,
 'brota("#w8-l",T+.5);foco("#w8-t",T+.8);sube("#w8-p",T+1.1);tl.fromTo("#w8-q",{y:1050},{y:0,duration:1.1,ease:"expo.out"},T+.6);'+FIN.format('w8'))
W.guardar('nueva_web'); print('listo')
