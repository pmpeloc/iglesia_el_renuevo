import subprocess
R = 'C:/Users/pmpel/projects/iglesia_el_renuevo/predicas/SERIE_CASAS_DE_ORACION/'
grupos = [
 ('1', 'Abba, Padre', 'Oramos como hijos para hablarle a Dios con confianza y sin miedo.',
  [('Sin temor', 'Pues no habéis recibido el espíritu de esclavitud para estar otra vez en temor, sino que habéis recibido el espíritu de adopción, por el cual clamamos: ¡Abba, Padre!', 'Romanos 8:15'),
   ('Con confianza', 'Acerquémonos, pues, confiadamente al trono de la gracia, para alcanzar misericordia y hallar gracia para el oportuno socorro.', 'Hebreos 4:16')],
  ['“Abba, Padre, ya no tenemos miedo: somos tus hijos.”', 'Líder: “Nos acercamos confiadamente…” · Todos: “…al trono de tu gracia.”', '“Padre, aquí estamos: queremos hablarte sin miedo.”']),
 ('2', 'Con nombre', 'Oramos como Iglesia por las personas: los que gobiernan y los que están en problemas.',
  [('Los que gobiernan', 'por los reyes y por todos los que están en eminencia, para que vivamos quieta y reposadamente en toda piedad y honestidad.', '1 Timoteo 2:2'),
   ('Los que están en problemas', 'Así que Pedro estaba custodiado en la cárcel; pero la iglesia hacía sin cesar oración a Dios por él.', 'Hechos 12:5')],
  ['“Te pedimos sanidad sobre lo imposible.”', '“Abre las cárceles, rompe las cadenas.”', 'Líder: “Por los enfermos…”, “Por los que gobiernan…” · Todos: “Señor, escúchanos.”']),
 ('3', 'De acuerdo', 'Oramos como Iglesia, de acuerdo, por los que todavía no conocen a Jesús.',
  [('Que sean salvos', 'Porque esto es bueno y agradable delante de Dios nuestro Salvador, el cual quiere que todos los hombres sean salvos y vengan al conocimiento de la verdad.', '1 Timoteo 2:3-4'),
   ('Un nombre en común', 'Otra vez os digo, que si dos de vosotros se pusieren de acuerdo en la tierra acerca de cualquiera cosa que pidieren, les será hecho por mi Padre que está en los cielos.', 'Mateo 18:19')],
  ['“Que sean salvos, que vengan a ti.”', '“Nos ponemos de acuerdo por Perico.”', 'Líder: “Por nuestros vecinos…”, “Por nuestros compañeros…” · Todos: “Que sean salvos, Señor.”']),
]
pages = []
for n, tit, proc, vv, ideas in grupos:
    v = ''.join(f'<div class="v"><b>{chr(97+i)}. {t}</b><q>{q}</q><cite>{c}</cite></div>' for i, (t, q, c) in enumerate(vv))
    ide = ''.join(f'<li>{x}</li>' for x in ideas)
    pages.append(f'''<section>
<div class="bar"><div>Grupo {n} · {tit}<small>Cantar la oración · Taller 4 · Casas de Oración</small></div><img src="../sitio/img/renuevo_blanco.png"></div>
<p class="proc">{proc}</p>
{v}
<h2>Pasos · 12 minutos</h2>
<ol class="pasos"><li><b>3'</b> Leemos los dos versículos en voz alta. Cada uno dice qué frase le llegó.</li>
<li><b>6'</b> Elegimos UNA frase de oración para todos (no un nombre propio) y le ponemos melodía con el líder.</li>
<li><b>3'</b> La ensayamos. Elegimos quién lee los versículos y quién explica en una frase de qué se trata.</li></ol>
<h2>Tres formas sencillas</h2>
<ol class="formas"><li><b>Cantar el versículo tal cual:</b> una parte corta, sobre 2 acordes, repetida.</li>
<li><b>Una frase que se repite</b>, como el coro del Salmo 42.</li>
<li><b>Pregunta y respuesta</b>, como el Salmo 136: el líder canta una línea distinta y todos responden siempre lo mismo.</li></ol>
<p class="tip">También sirve la melodía de un coro que ya conocemos con la letra cambiada. Le cantamos a Dios en “tú”. Tono: Re.</p>
<h2>Ideas</h2><ul class="ideas">{ide}</ul>
<div class="linea">Nuestra frase: ____________________________________________</div>
<p class="tip">En la puesta en común (5 minutos): leemos los versículos → explicamos en una frase → cantamos → todos se suman → oraciones cortas sobre esa frase.</p>
</section>''')
css = '''@page{size:A4;margin:14mm}*{box-sizing:border-box}body{margin:0;font:13pt/1.3 Arial,sans-serif;color:#111}
section{break-after:page}section:last-child{break-after:auto}
.bar{display:flex;justify-content:space-between;align-items:center;background:#000;color:#fff;padding:9pt 12pt;font:600 20pt/1.1 Montserrat,sans-serif;text-transform:uppercase}
.bar small{display:block;font:400 10pt Montserrat,sans-serif;text-transform:none;color:#ccc;margin-top:3pt}.bar img{height:34pt}
.proc{color:#1a5fb4;font-weight:bold;margin:8pt 0}
.v{border:1.3pt solid #000;padding:6pt 10pt;margin:6pt 0}.v q{display:block;font:400 12.5pt/1.3 Montserrat,sans-serif;margin-top:3pt}.v q:before{content:"“"}.v q:after{content:"”"}
.v cite{display:block;text-align:right;font:600 11pt Montserrat,sans-serif;font-style:normal}
h2{font:600 12pt Montserrat,sans-serif;text-transform:uppercase;background:#000;color:#fff;display:inline-block;padding:1pt 6pt;margin:10pt 0 3pt}
ol,ul{margin:2pt 0;padding-left:18pt}li{margin:2pt 0}.tip{font-size:11pt;color:#444;margin:4pt 0}
.ideas li{font-style:italic}.linea{margin:12pt 0 6pt;font-weight:bold;font-size:14pt}'''
html = f'<!DOCTYPE html><html lang="es"><head><meta charset="UTF-8"><title>Hojas de grupo · Taller 4</title><link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@400;600&display=swap" rel="stylesheet"><style>{css}</style></head><body>{"".join(pages)}</body></html>'
f = R + '4_Cantar_la_oracion/hojas_de_grupo.html'
open(f, 'w', encoding='utf-8').write(html)
pdf = R + 'sitio/t4/hojas_de_grupo_A4.pdf'
subprocess.run(['C:/Program Files/Google/Chrome/Application/chrome.exe', '--headless=new', '--disable-gpu', '--no-pdf-header-footer', '--virtual-time-budget=8000', f'--print-to-pdf={pdf}', 'file:///' + f], check=True, capture_output=True)
print('ok', pdf)
