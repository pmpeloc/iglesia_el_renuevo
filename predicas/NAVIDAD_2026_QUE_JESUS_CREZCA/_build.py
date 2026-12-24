R='background-color:#2a1212;border-left:5px solid #e05555;padding:.4em .7em;border-radius:6px;margin:.5em 0;color:#f5d0d0'
G='background-color:#0e1f09;border-left:5px solid #5DBE2C;padding:.4em .7em;border-radius:6px;margin:.5em 0;color:#cdf0b8'
Y='background-color:#1e1800;border-left:5px solid #f0c040;padding:.4em .7em;border-radius:6px;margin:.5em 0;color:#f5e8a0'
B='background-color:#10202a;border-left:5px solid #4aa3d8;padding:.4em .7em;border-radius:6px;margin:.5em 0;color:#cfe8f7'
P='background-color:#1e0a2a;border-left:5px solid #b060e0;padding:.4em .7em;border-radius:6px;margin:.5em 0;color:#e0c0ff'

def v(t, ref):
    return f'<div style="{R}"><p>"{t}"</p><p><span style="color:#e05555;font-weight:800">{ref}</span></p></div>'

def box(st, html):
    return f'<div style="{st}">{html}</div>'

def una(n, img, text, notes):
    return f'<!-- {n} -->\n<section class="slide una">\n  <div class="pic"><img src="img/{img}" alt=""></div>\n  <div class="text">{text}</div>\n  <aside class="notes">{notes}</aside>\n</section>\n'

def solo(n, text, notes, app=False):
    cls = "solo app" if app else "solo"
    return f'<!-- {n} -->\n<section class="slide {cls}">\n  <div class="text">{text}</div>\n  <aside class="notes">{notes}</aside>\n</section>\n'

S = []

S.append(una("1 PORTADA", "01_portada.png",
    '<div class="title">Que Jesús <em>crezca</em> en nosotros</div><div class="ref">Lucas 2:52</div>',
    v('Y Jesús crecía en sabiduría y en estatura, y <u>en gracia para con Dios y los hombres.</u>', 'Lucas 2:52')))

S.append(una("2 INTRODUCCION", "02_intro.png",
    '<div class="kicker">Introducción</div><div class="big">Nació… ¿y <em>creció</em>?</div>',
    box(B, '<p><span style="color:#4aa3d8;font-weight:800">El pesebre de casa (se puede mostrar la figurita).</span> Muchos armamos el pesebre en diciembre: María, José, los pastores y el niñito en el medio. En enero lo envolvemos en papel de diario y lo guardamos en una caja. Al diciembre siguiente lo sacamos y el niñito tiene el mismo tamaño. Diez años después, sigue igual.</p><p><strong>El niño del pesebre de yeso nunca crece.</strong></p>')
    + '<p>En Navidad se escucha mucho: <em>«Que el niñito Jesús nazca en nuestros corazones»</em>. Para quien todavía no lo conoce, es una verdad hermosa: Jesús tiene que nacer en nosotros. Pero si solo nace y no crece, queda como el del pesebre: un momento lindo en diciembre que después se guarda en la caja.</p>'
    + '<p>Muchos tuvimos un día en que Jesús «nació» en nosotros. Pero los años pasan y <strong>Jesús sigue ocupando en nuestra vida el mismo lugarcito del primer día</strong>: el del pesebre.</p>'
    + box(Y, '<p><strong style="color:#f0c040">El deseo de Dios no es solo que Jesús nazca en nosotros, sino que crezca en nosotros.</strong></p>')
    + v('Y dio a luz a su hijo primogénito, y lo envolvió en pañales, y <u>lo acostó en un pesebre</u>, porque no había lugar para ellos en el mesón.', 'Lucas 2:7')
    + '<p>La Biblia empieza con Jesús en el pesebre, pero no lo deja ahí.</p>'))

S.append(una("3 PUNTO 1", "03_punto1.png",
    '<div class="kicker">Punto 1</div><div class="title">El niño <em>creció</em></div><div class="big">Lucas marca las rayitas</div>',
    '<h3>1. El niño creció</h3>'
    + box(G, '<p><em>El mismo Jesús que nació en el pesebre fue creciendo, y la Biblia se ocupa de contarlo.</em></p>')
    + box(B, '<p><span style="color:#4aa3d8;font-weight:800">Las rayitas en el marco de la puerta.</span> En muchas casas hay rayitas de birome en el marco de una puerta, con un nombre y una fecha: «Juani, 4 años», «Juani, 5 años». Cada cumpleaños se lo para al chico contra la pared para ver cuánto creció. Si un año la rayita queda en el mismo lugar, no festejamos: nos preocupamos y lo llevamos al pediatra.</p>')
    + box(Y, '<p><strong style="color:#f0c040">Para los chicos: ¿quién tiene rayitas en su casa?</strong></p>')
    + '<p>Lucas va marcando las «rayitas» de Jesús. Primero, recién nacido en el pesebre (2:7). Después:</p>'
    + v('Y <u>el niño crecía</u> y se fortalecía, y se llenaba de sabiduría; y la gracia de Dios era sobre él.', 'Lucas 2:40')
    + '<p>A los 12 años lo encontramos en el templo (2:42-49), y Lucas vuelve a marcar:</p>'
    + v('Y <u>Jesús crecía</u> en sabiduría y en estatura, y <u>en gracia para con Dios y los hombres.</u>', 'Lucas 2:52')
    + '<p>La palabra que usa Lucas para <strong>crecía</strong> significa «avanzaba abriéndose camino», como quien va cortando monte para avanzar. No es un crecimiento quieto: es ir para adelante.</p>'
    + '<p><strong>«¿Cómo va a crecer Jesús, si es Dios?»</strong> Jesús no se hizo «más Dios» con los años. Siendo Dios de verdad, también fue hombre de verdad, y como hombre pasó por cada etapa: bebé, niño, adolescente, adulto. Por eso entiende nuestro proceso.</p>'))

S.append(una("4 PUNTO 1 SOFIA", "04_sofia.png",
    '<div class="kicker">Punto 1 · La oración de Sofía</div><div class="cita">«Jeju, te doy gracia por eta comida, benicela, <em>amén</em>»</div><div class="firma">Sofía, 4 años</div>',
    box(B, '<p>Mi hija Sofía tiene 4 años. Por ahora su oración es la de la comida, y dice así: <em>«Jeju, te doy gracia por eta comida, benicela, amén»</em>. Es hermosa, y a los 4 años es exactamente la oración que tiene que hacer: es su primera rayita. El problema sería que pasen los años y, a los 15 o a los 30, siga siendo la misma.</p>')
    + '<p>Con nosotros puede pasar lo mismo. Muchas veces medimos nuestra vida con Dios solo por el día en que empezó: «yo me convertí en tal año». Esa fecha es la primera rayita. La pregunta es cuánto creció Jesús en nosotros desde entonces. Si oramos igual que el primer año, sabemos de la Palabra lo mismo que el primer año y reaccionamos en casa igual que antes, la rayita no se movió.</p>'))

S.append(solo("5 APLICACION 1",
    '<div class="kicker">Aplicación</div><div class="big">Hacer nuestra <em>rayita</em></div><div class="lista"><div>Cómo oramos</div><div>Cómo leemos la Biblia</div><div>Cómo tratamos a los de casa</div></div>',
    '<h3>Aplicación</h3>' + box(G, '<p>Necesitamos hacernos nuestra «rayita»: anotar con sinceridad dónde estamos hoy (cómo oramos, cómo leemos la Biblia, cómo tratamos a los de casa), para que en la próxima Navidad podamos ver que Jesús creció en nosotros.</p>'),
    app=True))

S.append(solo("6 PUENTE 1-2",
    '<div class="big">Crecía «en gracia»… ¿Qué es la <em>gracia</em>?</div>',
    box(Y, '<p>Lucas dice que Jesús crecía «en gracia». Pero <strong style="color:#f0c040">¿qué es la gracia?</strong> Juan nos ayuda: nos dice de qué estaba lleno Jesús.</p>')))

S.append(una("7 PUNTO 2", "07_punto2.png",
    '<div class="kicker">Punto 2</div><div class="title">Lleno de <em>gracia</em> y de <em>verdad</em></div><div class="lista" style="font-size:72px"><div><em>Gracia:</em> un regalo</div><div><em>Verdad:</em> sin máscara</div></div>',
    '<h3>2. Lleno de gracia y de verdad</h3>'
    + box(G, '<p><em>Lo que tiene que crecer en nosotros es lo que había en Jesús: gracia y verdad, las dos juntas.</em></p>')
    + v('Y aquel Verbo fue hecho carne, y habitó entre nosotros (y vimos su gloria, gloria como del unigénito del Padre), <u>lleno de gracia y de verdad.</u>', 'Juan 1:14')
    + '<p><strong>Gracia:</strong> un regalo que no se gana; amor que da sin que lo merezcamos. Esta noche se entiende fácil: <strong>un regalo de Navidad no se paga. Si lo pagamos, ya no es un regalo: es una compra.</strong></p>'
    + '<p><strong>Verdad:</strong> literalmente «lo que no está tapado»: lo real, sin máscara y sin engaño.</p>'
    + '<p>Traen ante Jesús a una mujer sorprendida en adulterio para apedrearla. Jesús hace que los acusadores se vayan uno por uno, y después le habla a ella:</p>'
    + v('Enderezándose Jesús, y no viendo a nadie sino a la mujer, le dijo: Mujer, ¿dónde están los que te acusaban? ¿Ninguno te condenó? Ella dijo: Ninguno, Señor. Entonces Jesús le dijo: <u>Ni yo te condeno</u>; vete, <u>y no peques más.</u>', 'Juan 8:10-11')
    + '<p><strong>«Ni yo te condeno»</strong> es la gracia. <strong>«No peques más»</strong> es la verdad. Están las dos en una sola frase.</p>'))

S.append('<!-- 8 PUNTO 2 MEDICOS -->\n<section class="slide tres">\n  <div class="text">\n    <div class="kicker">Punto 2 · Los tres médicos</div>\n    <div class="fila">\n'
    '      <figure><img src="img/08a_medico.png" alt=""><figcaption>Gracia sin verdad</figcaption></figure>\n'
    '      <figure><img src="img/08b_medico.png" alt=""><figcaption>Verdad sin gracia</figcaption></figure>\n'
    '      <figure class="si"><img src="img/08c_medico.png" alt=""><figcaption><em>Gracia y verdad</em></figcaption></figure>\n'
    '    </div>\n  </div>\n  <aside class="notes"><h3>2. Los tres médicos</h3>'
    + box(B, '<p>Imaginemos tres médicos que tienen que darnos un diagnóstico difícil.</p><p><strong style="color:#fff">El primero</strong> nos dice «no tenés nada, andá tranquilo» para no hacernos sentir mal: es amable, pero nos deja morir. <strong>Gracia sin verdad.</strong></p><p><strong style="color:#fff">El segundo</strong> nos tira el diagnóstico de mala manera y se va: dice la verdad, pero nos aplasta. <strong>Verdad sin gracia.</strong></p><p><strong style="color:#fff">El tercero</strong> se sienta al lado, nos dice la verdad completa, nos toma la mano y nos dice: «lo vamos a tratar juntos». <strong>Así es Jesús: lleno de las dos.</strong></p>')
    + '<p>¿Y cómo crece eso en nosotros? No lo fabricamos nosotros: lo recibimos de Él.</p>'
    + v('Porque <u>de su plenitud tomamos todos</u>, y <u>gracia sobre gracia.</u>', 'Juan 1:16')
    + '<p>Jesús está lleno; nosotros vamos tomando de lo que Él tiene, una gracia detrás de otra.</p>'
    + '<p><strong>Qué nos pasa:</strong> casi siempre nos sobra una y nos falta la otra. Algunos somos «todo gracia»: todo se perdona, nada se corrige, en casa nadie pone límites. Otros somos «todo verdad»: decimos las cosas como son, pero dejamos heridos por todos lados. Crecer en Jesús es que las dos vayan creciendo juntas.</p></aside>\n</section>\n')

S.append(solo("9 APLICACION 2",
    '<div class="kicker">Aplicación</div><div class="big">¿Cuál nos <em>falta</em>?</div><div class="lista"><div><em>Gracia:</em> perdonar lo guardado</div><div><em>Verdad:</em> la charla pendiente</div></div>',
    '<h3>Aplicación</h3>'
    + box(G, '<p>Necesitamos preguntarnos cuál de las dos nos falta.</p><p><strong style="color:#fff">Si nos falta gracia:</strong> podemos empezar perdonando algo que venimos guardando.</p><p><strong style="color:#fff">Si nos falta verdad:</strong> podemos animarnos a esa charla pendiente con un hijo o con el cónyuge, pero con la mano tendida, como el tercer médico.</p>')
    + v('Antes bien, <u>creced en la gracia</u> y el conocimiento de nuestro Señor y Salvador Jesucristo. A él sea gloria ahora y hasta el día de la eternidad. Amén.', '2 Pedro 3:18'),
    app=True))

S.append(solo("10 PUENTE 2-3",
    '<div class="big">Si crece, se tiene que <em>notar</em></div>',
    box(Y, '<p>Si la gracia y la verdad crecen de verdad, <strong style="color:#f0c040">se tienen que notar</strong>. Lucas dice dónde se notaban en Jesús: «para con Dios y los hombres».</p>')))

S.append(una("11 PUNTO 3", "11_punto3.png",
    '<div class="kicker">Punto 3</div><div class="title">Ante <em>Dios</em> y ante la <em>gente</em></div><div class="big">Para arriba y para los costados</div>',
    '<h3>3. Ante Dios y ante la gente</h3>'
    + box(G, '<p><em>El crecimiento de verdad se nota en dos direcciones: hacia arriba, con Dios, y hacia los costados, con la gente de todos los días.</em></p>')
    + box(B, '<p><span style="color:#4aa3d8;font-weight:800">El árbol (con las manos: una arriba, otra al costado).</span> Un árbol crece para arriba, buscando el sol, y también crece para los costados: sus ramas dan sombra y fruta a los que pasan. Un árbol que solo crece para arriba, sin ramas, sería un palo. Uno que tiene ramas pero no busca el sol se seca.</p>')
    + '<p><strong>Hacia los costados.</strong> Después del templo, a los 12 años, Lucas cuenta:</p>'
    + v('Y descendió con ellos, y volvió a Nazaret, y <u>estaba sujeto a ellos.</u> Y su madre guardaba todas estas cosas en su corazón.', 'Lucas 2:51')
    + '<p>El Hijo de Dios volvió a su casa y obedecía a sus padres. En su pueblo lo conocían como «el carpintero» (lo cuenta Marcos). La gracia de Jesús se veía primero en la casa y en el trabajo.</p>'
    + box(Y, '<p><strong style="color:#f0c040">Para los chicos: Jesús también obedecía a su mamá y a su papá.</strong></p>')
    + '<p><strong>Hacia arriba.</strong> Pasan unos treinta años casi en silencio. Jesús todavía no había hecho ningún milagro ni había predicado en público, y en su bautismo el Padre dice:</p>'
    + v('y descendió el Espíritu Santo sobre él en forma corporal, como paloma, y vino una voz del cielo que decía: Tú eres mi Hijo amado; <u>en ti tengo complacencia.</u>', 'Lucas 3:22')
    + '<p>Dios se agradó de esos años escondidos en Nazaret, de obediencia y de trabajo, antes de cualquier milagro.</p>'
    + '<p><strong>Qué nos pasa:</strong> a veces queremos crecer solo hacia arriba: mucha reunión, mucha alabanza, pero en casa seguimos igual de impacientes. Y otras veces solo hacia los costados: somos buena gente, pero no buscamos a Dios. Si Jesús crece en nosotros, lo primero que lo nota es la familia.</p>'))

S.append(solo("12 APLICACION 3",
    '<div class="kicker">Aplicación</div><div class="lista"><div><em>Para arriba:</em> un rato fijo con Dios</div><div><em>Para los costados:</em> una persona de casa</div></div>',
    '<h3>Aplicación</h3>'
    + box(G, '<p><strong style="color:#fff">Hacia arriba:</strong> buscar un rato fijo con Dios cada día, aunque sean diez minutos.</p><p><strong style="color:#fff">Hacia los costados:</strong> elegir a una persona de casa y tratarla como la trataría Jesús, con gracia y con verdad.</p><p>Cuando Jesús crece en nosotros, lo tienen que notar Dios y la gente.</p>'),
    app=True))

S.append(una("13 CONCLUSION", "13_conclusion.png",
    '<div class="kicker">Conclusión</div><div class="big">Es necesario que <em>él crezca</em></div><div class="ref">Juan 3:30</div>',
    '<h3>Conclusión</h3><p>Volvemos al pesebre. En enero lo vamos a guardar en la caja, y está bien: es un adorno. <strong>Pero no guardemos a Jesús con él.</strong> Juan el Bautista dijo la frase que buscamos esta noche:</p>'
    + v('<u>Es necesario que él crezca</u>, pero que yo mengüe.', 'Juan 3:30')
    + '<p>Es el mismo verbo «crecer» que Lucas usó para el niño Jesús. Nuestro deseo de Navidad no se queda en «que Jesús nazca», sino que sigue: <strong>«que Jesús crezca en nosotros»</strong>.</p>'))

S.append(solo("14 LLAMADO",
    '<div class="big">Que Jesús <em>nazca</em>… y que <em>crezca</em></div><div class="lista"><div>Recibirlo hoy · Dejarlo crecer</div></div>',
    '<h3>Llamado</h3>'
    + box(P, '<p><strong style="color:#b060e0">Para los que todavía no lo conocen</strong>, incluidas las familias que nos visitan: para ustedes la frase es verdad esta noche. Jesús puede nacer hoy en el corazón.</p>')
    + v('Mas <u>a todos los que le recibieron</u>, a los que creen en su nombre, <u>les dio potestad de ser hechos hijos de Dios;</u>', 'Juan 1:12')
    + box(P, '<p><strong style="color:#b060e0">Para los que ya lo recibimos hace tiempo:</strong> Jesús nació en nosotros, pero tal vez quedó del tamaño del pesebre. Esta noche podemos hacer una nueva rayita en el marco de la puerta y pedirle que crezca en nosotros en gracia y en verdad, ante Dios y ante la gente.</p>')))

h = open("_dh.html", encoding="utf-8").read()
t = open("_dt.html", encoding="utf-8").read()
open("diapositivas_que_jesus_crezca_en_nosotros.html", "w", encoding="utf-8").write(h + "\n".join(S) + t)
print(len(S))
