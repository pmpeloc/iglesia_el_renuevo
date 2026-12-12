from pptx import Presentation
from pptx.util import Emu
D = 'C:/Users/pmpel/projects/iglesia_el_renuevo/predicas/SERIE_CASAS_DE_ORACION/'
P = D + '4_Cantar_la_oracion/placas/'
slides = [
 ('01_portada', 'Taller 4 · Cantar la oración. Santiago 5:13: "¿Está alguno entre vosotros afligido? Haga oración. ¿Está alguno alegre? Cante alabanzas." Muchas de las canciones que cantamos son oraciones. En la Biblia cantar y orar van juntos. El QR lleva al apunte.'),
 ('02_punto_1', 'Los Salmos son oraciones que se cantaban: usamos las palabras de Dios para cantarle a Dios.'),
 ('03_punto_1a', 'El libro más largo de la Biblia es un libro de canciones; muchos salmos dicen "Al músico principal".\nSalmo 72:20: "Aquí terminan las oraciones de David, hijo de Isaí." Setenta y dos canciones, y la Biblia las llama oraciones.\nMateo 26:30: Jesús cantó el himno con sus discípulos antes de ir a la cruz (se cree que eran los Salmos 113-118: es inferencia).'),
 ('04_punto_1b', 'Colosenses 3:16: "La palabra de Cristo more en abundancia en vosotros… cantando con gracia en vuestros corazones al Señor".\n"More" = vivir adentro de una casa. La Palabra no viene de visita: se queda a vivir. Lo que cantamos se nos queda pegado.\nAplicación: cantar con la Biblia abierta. Forma 1: cantar un versículo.'),
 ('05_punto_2', 'Cantarle a Dios en el peor momento es una oración de fe.'),
 ('06_punto_2a', 'Azotados, en el calabozo de más adentro, con los pies en el cepo (Hch 16:23-24).\nHechos 16:25: "Pero a medianoche, orando Pablo y Silas, cantaban himnos a Dios; y los presos los oían."\n"Orando… cantaban": su oración era una canción. Y los presos los oían: es testimonio.'),
 ('07_punto_2b', 'Salmo 42:8: "de noche su cántico estará conmigo, Y mi oración al Dios de mi vida." Triste y lejos del templo: cántico y oración juntos.\nRepite como un coro: "Espera en Dios; porque aún he de alabarle" (42:5, 42:11, 43:5).\n¿Nos callamos o le cantamos a Dios? Forma 2: una frase que se repite.'),
 ('08_punto_3', 'Cuando cantamos juntos la misma oración, la iglesia se vuelve una sola voz delante de Dios.'),
 ('09_punto_3a', '2 Crónicas 5:13: "cantaban todos a una… Porque él es bueno, porque su misericordia es para siempre; entonces la casa se llenó de una nube".\nNo cantaba cada uno lo suyo: la misma frase.\nRomanos 15:6: "unánimes, a una voz".'),
 ('10_punto_3b', 'Tres ejércitos contra Judá. Josafat ora y pone a los cantores adelante.\n2 Crónicas 20:21: "Glorificad a Jehová, porque su misericordia es para siempre." V. 22: cuando comenzaron a cantar, Jehová peleó por ellos.\nCantar juntos también es pelear en oración por nuestra ciudad.\n¿Cantamos solo para escuchar a los músicos o sumamos nuestra voz? Forma 3: todos a una voz. Esta noche: 3 grupos.'),
 ('11_guia', 'Entrada: Salmo 136 a dos voces, todos responden "porque para siempre es su misericordia". Después nos dividimos en 3 grupos iguales, cada uno con un líder de alabanza y un bloque de "Alzamos la voz": 12 minutos para leer los versículos y armar un canto sencillo; luego cada grupo lee los versículos, explica en una frase y canta, y todos se suman.'),
 ('12_bloque_1', 'Grupo 1 · Abba, Padre (Ro 8:15 · He 4:16). Ideas: "Abba, Padre, ya no tenemos miedo: somos tus hijos" · líder "Nos acercamos confiadamente…" todos "…al trono de tu gracia".'),
 ('13_bloque_2', 'Grupo 2 · Con nombre (1 Ti 2:2 · Hch 12:5). Ideas: "Te pedimos sanidad sobre lo imposible" · "Abre las cárceles, rompe las cadenas" · líder "Por los enfermos…" todos "Señor, escúchanos".'),
 ('14_bloque_3', 'Grupo 3 · De acuerdo (1 Ti 2:3-4 · Mt 18:19). Ideas: "Que sean salvos, que vengan a ti" · "Nos ponemos de acuerdo por Perico" · líder "Por nuestros vecinos…" todos "Que sean salvos, Señor".'),
]
pr = Presentation()
pr.slide_width, pr.slide_height = Emu(12192000), Emu(6858000)
for img, note in slides:
    s = pr.slides.add_slide(pr.slide_layouts[6])
    s.shapes.add_picture(P + img + '.png', 0, 0, pr.slide_width, pr.slide_height)
    s.notes_slide.notes_text_frame.text = note
out = D + 'sitio/taller-4/casas_de_oracion_taller_4_placas.pptx'
pr.save(out)
print('ok', len(slides), out)
