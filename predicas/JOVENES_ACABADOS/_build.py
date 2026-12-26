# Genera bosquejo, mazo de 14 placas y apuntes (A4 y celular) de «¿Jóvenes acabados?»
import re, os
NAV='../NAVIDAD_2026_QUE_JESUS_CREZCA/'
rd=lambda p: open(p,encoding='utf-8').read()
def wr(p,s): open(p,'w',encoding='utf-8',newline='\n').write(s)

V={ # RVR1960 literal; <u> = resaltado
'is30':('Los muchachos se fatigan y se cansan, <u>los jóvenes flaquean y caen.</u>','Isaías 40:30'),
'1r4':('Y él se fue por el desierto un día de camino, y vino y se sentó debajo de un enebro; y deseando morirse, dijo: <u>Basta ya, oh Jehová, quítame la vida</u>, pues no soy yo mejor que mis padres.','1 Reyes 19:4'),
'job':('Jehová dio, y Jehová quitó; <u>sea el nombre de Jehová bendito.</u>','Job 1:21'),
'is27':('¿Por qué dices, oh Jacob, y hablas tú, Israel: <u>Mi camino está escondido de Jehová</u>, y de mi Dios pasó mi juicio?','Isaías 40:27'),
'is28':('<u>¿No has sabido, no has oído</u> que el Dios eterno es Jehová, el cual creó los confines de la tierra? <u>No desfallece, ni se fatiga con cansancio</u>, y su entendimiento no hay quien lo alcance. <u>Él da esfuerzo al cansado</u>, y multiplica las fuerzas al que no tiene ningunas.','Isaías 40:28-29'),
'1r7':('Y volviendo el ángel de Jehová la segunda vez, lo tocó, diciendo: Levántate y come, porque <u>largo camino te resta.</u>','1 Reyes 19:7'),
'2co':('…fuimos abrumados sobremanera más allá de nuestras fuerzas, de tal modo que <u>aun perdimos la esperanza de conservar la vida.</u> Pero tuvimos en nosotros mismos sentencia de muerte, <u>para que no confiásemos en nosotros mismos, sino en Dios</u> que resucita a los muertos;…','2 Corintios 1:8-9'),
'2ti':('En mi primera defensa ninguno estuvo a mi lado, sino que todos me desampararon; no les sea tomado en cuenta. <u>Pero el Señor estuvo a mi lado, y me dio fuerzas</u>…','2 Timoteo 4:16-17'),
'jn':('Estas cosas os he hablado para que en mí tengáis paz. <u>En el mundo tendréis aflicción; pero confiad, yo he vencido al mundo.</u>','Juan 16:33'),
'is31':('pero los que esperan a Jehová <u>tendrán nuevas fuerzas</u>; levantarán alas como las águilas; correrán, y no se cansarán; caminarán, y no se fatigarán.','Isaías 40:31'),
}
# Bloques: (tipo, contenido). p=párrafo i=idea v=versículo a=aplicación t=testimonio q=puente l=llamado
INTRO=[
('p','La canción que los chicos van a representar mañana dice dos veces «jóvenes acabados». Habla de jóvenes arruinados por el placer y de otros que pagan errores ajenos. También hay una forma más silenciosa de estar acabado: <strong>seguir viniendo, seguir sonriendo y por dentro no dar más.</strong>'),
('p','En enero arrancamos con ganas: este año estudio, este año cambio, este año busco a Dios. Después llegan una materia que no sale, un problema en casa o una caída en lo mismo de siempre, y para mitad de año no queda nada.'),
('q','<strong>La tensión:</strong> si creemos en Cristo, ¿por qué también nos sentimos así? ¿Y cómo seguimos si el año que viene es más difícil?')]
P1=[
('i','Cansarse no es una rareza ni una vergüenza. La Biblia lo dice de frente.'),
('v','is30'),
('p','Isaías elige a los que más fuerza tienen y dice que tampoco les alcanza. La juventud, las ganas y el talento tienen un límite.'),
('p','Elías lo vivió. Oró y cayó fuego del cielo delante de todo el pueblo. Enseguida la reina Jezabel lo amenazó de muerte, y él escapó al desierto:'),
('v','1r4'),
('p','Pasó de la victoria a no querer vivir. <strong>Se puede servir a Dios, ver milagros y aun así quebrarse.</strong>')]
T1=[
('t','Yo también tuve mi «basta ya». Me había postulado para trabajar en el aeropuerto y me mandaron a Córdoba a entrenar varios meses, junto con otro grupo de compañeros. Estaba muy emocionado, porque era una oportunidad muy importante para mí.'),
('t','<strong>A la semana me dieron la baja.</strong>'),
('t','Sentí que lo había perdido todo. Pensaba que nunca más iba a conseguir un trabajo y no sabía cómo ayudar en mi casa con los gastos. Fue una sensación absoluta de fracaso.'),
('t','Una de esas noches, antes de volver, me acordé de Job:'),
('v','job'),
('t','No entendía qué propósito tenía Dios, pero supe que tenía que agradecerle y confiar en que Él iba a poner su mano. Me costó mucho, y volví a mi casa con mucha vergüenza.'),
('t','Con el tiempo me di cuenta de que <strong>ese día no había muerto nada</strong>. Dios tenía planes mejores. Por más difícil que sea lo que me pase, no me va a terminar destruyendo, porque si estoy en Dios, hay un futuro por delante.'),
('q','<strong>Ese día me sentí acabado, pero no estaba acabado.</strong>')]
A1=[
('a','<strong>Dejemos de fingir.</strong> Si estamos cansados, digámoslo a Dios como Elías y a una persona madura de confianza.'),
('a','Si alguno pensó en no seguir viviendo, <strong>no tiene que cargar eso solo</strong>: hoy nos quedamos para escucharlo.'),
('a','Y si lo que nos desgasta es un pecado escondido, necesitamos llamarlo por su nombre y traerlo a Cristo.')]
Q1=[('q','Nosotros llegamos al límite. <strong>¿Dios también se cansa de nosotros?</strong>')]
P2=[
('i','Cuando estamos en el piso solemos creer que Dios no nos ve. Ahí necesitamos conocerlo de verdad.'),
('v','is27'),
('p','En palabras nuestras, el pueblo decía: «Dios no me ve». Y Dios responde:'),
('v','is28'),
('p','Su pregunta apunta al conocimiento: habían oído de Dios, pero <strong>en la prueba vivían como si no supieran quién era.</strong>'),
('p','Con Elías se ve cómo es Dios. No lo retó: lo dejó dormir y le dio de comer. Después volvió:'),
('v','1r7'),
('p','Elías decía «basta» y Dios decía «todavía hay camino». <strong>Estaba cansado, pero no acabado.</strong>')]
A2=[
('a','Cuando nos va mal, solemos alejarnos justo de quien nos da fuerzas.'),
('a','Esta semana, antes de contarle el problema al celular, <strong>apartemos diez minutos para contárselo a Dios</strong> y leer despacio Isaías 40:27-31.')]
Q2=[('q','Dios levantó a Elías, pero no le sacó el camino. <strong>¿Cómo se camina un año difícil?</strong>')]
P3=[
('i','Conocer a Cristo no evita la prueba, pero cambia cómo la atravesamos.'),
('p','Pablo también llegó al límite:'),
('v','2co'),
('p','Elías y Pablo se quebraron, y Dios sostuvo a los dos. No los comparamos para ver quién fue mejor. En Pablo vemos a alguien que <strong>aprendió, en medio del golpe, a no apoyarse en sí mismo.</strong> Años después, preso y abandonado, escribió:'),
('v','2ti'),
('p','Son las «nuevas fuerzas» que prometía Isaías, y ahora sabemos quién está a nuestro lado: <strong>Cristo.</strong>')]
T2=[
('t','¿Qué cambió entre aquel Misael y el de hoy? Bueno, era bastante flaquito y ahora no. Pero cambió algo más.'),
('t','En estos años también sentí que tocaba fondo y que las cosas no salían como las había planeado. La diferencia es que ya no me desesperé igual, porque entendí que <strong>Cristo estaba en mí y que Él estaba a cargo.</strong>'),
('t','Muchos de mis fracasos vinieron de decidir sin dejar que Él gobernara.')]
A3=[
('a','Nuestras reacciones maduran a medida que conocemos a Cristo.'),
('a','Antes de la próxima decisión importante (una relación, un estudio, una respuesta con bronca), preguntémonos: <strong>«¿Acá está gobernando Cristo o estoy gobernando yo?».</strong>')]
CO=[
('p','Jesús nunca prometió un año fácil:'),
('v','jn'),
('p','No sabemos qué trae el año que viene, pero <strong>sabemos quién va con nosotros.</strong> Cada día más de vida es otra oportunidad de conocerlo.'),
('v','is31')]
LL=[
('l','<strong>Para los que están cansados:</strong> pasar para que oremos por ellos.'),
('l','<strong>Para los que se alejaron o están atrapados en un pecado:</strong> volver a Cristo hoy.'),
('l','<strong>Para todos:</strong> entregarle el gobierno del año que comienza.'),
('q','<strong>Podemos estar cansados, pero en Cristo no estamos acabados.</strong>')]
N1,N2,N3='Los jóvenes también se cansan','Dios no se cansa de nosotros','Seguimos porque Cristo está con nosotros'

# ---------- NOTAS DEL MAZO ----------
C={'i':('#0e1f09','#5DBE2C','#cdf0b8'),'a':('#0e1f09','#5DBE2C','#cdf0b8'),'v':('#2a1212','#e05555','#f5d0d0'),
   'q':('#1e1800','#f0c040','#f5e8a0'),'t':('#10202a','#4aa3d8','#cfe8f7'),'l':('#1e0a2a','#b060e0','#e0c0ff')}
def notas(bl,h=''):
    o=f'<h3>{h}</h3>' if h else ''
    for k,x in bl:
        if k=='p': o+=f'<p>{x}</p>'; continue
        a,b,c=C[k]; st=f'background-color:{a};border-left:5px solid {b};padding:.4em .7em;border-radius:6px;margin:.5em 0;color:{c}'
        if k=='v': t,r=V[x]; o+=f'<div style="{st}"><p>«{t}»</p><p><span style="color:{b};font-weight:800">{r}</span></p></div>'
        else: o+=f'<div style="{st}"><p>{x}</p></div>'
    return o
S=[]
def una(img,text,n): S.append(f'<!-- {len(S)+1} -->\n<section class="slide una">\n  <div class="pic"><img src="img/{img}.jpg" alt=""></div>\n  <div class="text">{text}</div>\n  <aside class="notes">{n}</aside>\n</section>\n')
def solo(text,n,cls=''): S.append(f'<!-- {len(S)+1} -->\n<section class="slide solo {cls}">\n  <div class="text">{text}</div>\n  <aside class="notes">{n}</aside>\n</section>\n')
k=lambda t:f'<div class="kicker">{t}</div>'
b=lambda t:f'<div class="big">{t}</div>'
ti=lambda t:f'<div class="title">{t}</div>'
li=lambda *a:'<div class="lista">'+''.join(f'<div>{x}</div>' for x in a)+'</div>'
una('01_portada',ti('¿Jóvenes <em>acabados</em>?')+'<div class="ref">Isaías 40:27-31</div>',notas([('v','is30'),('v','is31')]))
una('02_intro',k('Introducción')+b('Sonreír… y por dentro <em>no dar más</em>'),notas(INTRO,'Introducción'))
una('03_punto1',k('Punto 1')+ti('Los jóvenes también se <em>cansan</em>'),notas(P1,'1. '+N1))
una('04_testimonio',k('Punto 1 · Testimonio')+b('Me sentí acabado, pero <em>no estaba</em> acabado'),notas(T1,'Testimonio: la baja en Córdoba'))
solo(k('Aplicación')+b('Dejemos de <em>fingir</em>')+li('Decírselo a Dios','Hablar con alguien de confianza','Traer el pecado a Cristo'),notas(A1,'Aplicación'),'app')
solo(b('¿Dios también se <em>cansa</em> de nosotros?'),notas(Q1))
una('07_punto2',k('Punto 2')+ti('Dios <em>no se cansa</em> de nosotros'),notas(P2,'2. '+N2))
solo(k('Aplicación')+b('<em>Diez minutos</em> con Dios')+li('Antes de contárselo al celular','Isaías 40:27-31'),notas(A2,'Aplicación'),'app')
solo(b('¿Cómo se <em>camina</em> un año difícil?'),notas(Q2))
una('10_punto3',k('Punto 3')+ti('Seguimos porque <em>Cristo</em> está con nosotros'),notas(P3,'3. '+N3))
una('11_que_cambio',k('Punto 3 · Testimonio')+b('¿Qué cambió? <em>Cristo</em> está a cargo'),notas(T2,'Testimonio: ¿qué cambió?'))
solo(k('Aplicación')+b('¿Gobierna <em>Cristo</em> o gobierno yo?')+li('Una relación','Un estudio','Una respuesta con bronca'),notas(A3,'Aplicación'),'app')
una('13_conclusion',k('Conclusión')+b('Sabemos <em>quién</em> va con nosotros')+'<div class="ref">Juan 16:33</div>',notas(CO,'Conclusión'))
solo(b('Cansados, pero en Cristo <em>no acabados</em>'),notas(LL,'Llamado final'))
assert len(S)==14
s=rd(NAV+'diapositivas_que_jesus_crezca_en_nosotros.html')
h=s[:s.index('<!-- 1 PORTADA')]; t=s[s.rindex('</section>')+len('</section>'):]
h=re.sub(r'<title>.*?</title>','<title>¿Jóvenes acabados?</title>',h)
h=h.replace('--paper: #FFF8EC','--paper: #FFF6E9').replace('--accent: #1F5FA8;   /* azul noche de Navidad */','--accent: #D2432F;   /* coral */').replace('--app: #2F5D6B;      /* aplicación: azul petróleo */','--app: #27306B;      /* aplicación: índigo */')
h=h.replace('.title { font: 900 120px/1.02','.title { font: 900 112px/1.04')
assert '#D2432F' in h and '#27306B' in h
wr('diapositivas_jovenes_acabados.html',h+'\n'.join(S)+t)

# ---------- BOSQUEJO ----------
s=rd(NAV+'bosquejo_que_jesus_crezca_en_nosotros.html')
css=s[s.index('<style>'):s.index('</style>')]+'''
  .testi{background:#10202a;border-left:5px solid #4aa3d8;border-radius:6px;padding:18px 24px;margin:24px 0;font-size:1.1em;color:#cfe8f7}
  .testi p{margin:10px 0}.testi .apl-label,.puente .apl-label{font-family:Arial,sans-serif;font-size:.7em;font-weight:700;letter-spacing:.2em;text-transform:uppercase;color:#4aa3d8;margin-bottom:8px}
  .testi strong{color:#fff}.puente .apl-label{color:var(--gold)}.puente{font-style:normal}.aplicacion p,.llamado p{margin:8px 0}
  .pregunta strong,.aplicacion strong,.llamado strong,.plain strong{color:#fff}
</style>'''
scr=re.findall(r'<script>.*?</script>',s,re.S)
def ver(x): t,r=V[x]; return f'<div class="verse">«{t}»<span class="ref">{r} — RVR1960</span></div>'
def cuerpo(bl,lab={}):
    o='';i=0
    while i<len(bl):
        kk,x=bl[i]
        if kk=='p': o+=f'<p class="plain">{x}</p>'
        elif kk=='v': o+=ver(x)
        elif kk=='i': o+=f'<div class="idea"><div class="idea-label">La idea</div>{x}</div>'
        elif kk=='q': o+=f'<div class="pregunta puente"><div class="apl-label">{lab.get("q","Para recordar")}</div>{x}</div>'
        else:
            g=[]
            while i<len(bl) and bl[i][0]==kk: g.append(bl[i][1]); i+=1
            c,l={'a':('aplicacion','Aplicación'),'t':('testi','Testimonio'),'l':('llamado','Llamado final')}[kk]
            o+=f'<div class="{c}"><div class="{"ll-label" if kk=="l" else "apl-label"}">{l}</div>'+''.join(f'<p>{y}</p>' for y in g)+'</div>'; continue
        i+=1
    return o
pt=lambda n,t:f'<div class="punto-title"><span class="punto-num">{n}.</span>{t}</div>'
Q={'q':'Puente'}
nav='<nav id="nav"><a href="#intro" class="active">Intro</a><a href="#punto1">1 · Se cansan</a><a href="#testimonio">Testimonio</a><a href="#punto2">2 · Dios no se cansa</a><a href="#punto3">3 · Cristo con nosotros</a><a href="#conclusion">Conclusión</a><a href="#llamado">Llamado</a></nav>'
html=f'''<!DOCTYPE html>
<html lang="es"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>¿Jóvenes acabados? — Isaías 40:27-31</title>
{css}
</head><body>
{nav}
<section id="intro"><div class="header-card"><div class="label">Isaías 40:27-31 — Jóvenes y adolescentes · sábado 26/12/2026 · 30 min</div><h1>¿Jóvenes acabados?</h1><div class="meta">Frontal al inicio, de ánimo al final &nbsp;·&nbsp; RVR1960</div></div>
<div class="idea"><div class="idea-label">Idea central</div>Todos nos cansamos; lo que cambia es cuánto conocemos al Dios que nos sostiene.</div>
<div class="sec-title">Introducción · 4 min</div>{cuerpo(INTRO,{'q':'La tensión'}).replace('<strong>La tensión:</strong> si creemos','Si creemos')}</section>
<section id="punto1"><div class="sec-title">Punto 1 · 9 min con testimonio</div>{pt(1,N1)}{cuerpo(P1)}</section>
<section id="testimonio"><div class="sec-title">Punto 1 · Testimonio</div>{cuerpo(T1)}{cuerpo(A1)}{cuerpo(Q1,Q)}</section>
<section id="punto2"><div class="sec-title">Punto 2 · 6 min</div>{pt(2,N2)}{cuerpo(P2)}{cuerpo(A2)}{cuerpo(Q2,Q)}</section>
<section id="punto3"><div class="sec-title">Punto 3 · 7 min</div>{pt(3,N3)}{cuerpo(P3)}{cuerpo(T2)}{cuerpo(A3)}</section>
<section id="conclusion"><div class="sec-title">Conclusión · 4 min con el llamado</div>{cuerpo(CO)}</section>
<section id="llamado"><div class="sec-title">Llamado final</div>{cuerpo(LL,{'q':'Frase de cierre'})}</section>
{''.join(scr)}
</body></html>'''
wr('bosquejo_jovenes_acabados.html',html)
print('ok',len(scr))
