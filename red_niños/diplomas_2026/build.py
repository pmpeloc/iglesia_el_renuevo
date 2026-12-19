# Arma los 3 diplomas de Semillitas (Clase 1) en A4 horizontal y los imprime a PDF con Chrome headless.
# Uso: python build.py  → diplomas_semillitas_2026.pdf (3 hojas) + preview_<mención>.png
import subprocess
from pathlib import Path

CHROME = r'C:/Program Files/Google/Chrome/Application/chrome.exe'
AQUI = Path(__file__).resolve().parent

MENCIONES = [
    dict(slug='asistencia', titulo='ASISTENCIA', fondo='img/fondo_asistencia.png',
         motivo='por venir con alegría a la casa de Dios durante todo el año 2026, para aprender de Jesús junto a sus compañeros.',
         verso='Me alegré cuando me dijeron: «Vayamos a la casa del Señor».', cita='Salmos 122:1 (NTV)'),
    dict(slug='textos', titulo='TEXTOS BÍBLICOS', fondo='img/fondo_textos.png',
         motivo='por aprender y guardar en su corazón los textos de la Palabra de Dios durante el año 2026.',
         verso='He guardado tus palabras en mi corazón, para no pecar contra ti.', cita='Salmos 119:11 (NTV)'),
    dict(slug='companerismo', titulo='COMPAÑERISMO', fondo='img/fondo_companerismo.png',
         motivo='por compartir, ayudar y cuidar a sus compañeros, mostrando el amor de Jesús en la clase durante el año 2026.',
         verso='Queridos amigos, sigamos amándonos unos a otros, porque el amor viene de Dios.', cita='1 Juan 4:7a (NTV)'),
]
FIRMAS = [('Miguel Peloc', 'Pastor'), ('Miriam Cisnero', 'Pastora'), ('Ruth Ávila', 'Maestra · Clase 1')]


def pagina(m):
    firmas = ''.join(f'<div><i></i><b>{n}</b><small>{r}</small></div>' for n, r in FIRMAS)
    return f'''
<section class="hoja" style="background-image:url('{m['fondo']}')">
  <div class="contenido">
    <img class="semillitas" src="img/semillitas.png" alt="">
    <h1>DIPLOMA</h1>
    <p class="clase"><img src="img/logo_renuevo.png" alt="">Clase 1 · Iglesia El Renuevo</p>
    <p class="otorga">Se otorga el presente diploma a</p>
    <div class="nombre"></div>
    <p class="mencion"><span>Mención especial</span>{m['titulo']}</p>
    <p class="motivo">{m['motivo']}</p>
    <blockquote>{m['verso']}<cite>{m['cita']}</cite></blockquote>
    <div class="firmas">{firmas}</div>
    <p class="fecha">Perico, Jujuy · Domingo 20 de diciembre de 2026</p>
  </div>
</section>'''


def html(lista):
    css = (AQUI / 'estilo.css').read_text(encoding='utf-8')
    return ('<!doctype html><html lang="es"><head><meta charset="utf-8">'
            '<link href="https://fonts.googleapis.com/css2?family=Fredoka:wght@500;600;700'
            '&family=Nunito:ital,wght@0,600;0,700;0,800;1,600&display=swap" rel="stylesheet">'
            f'<style>{css}</style></head><body>{"".join(pagina(m) for m in lista)}</body></html>')


FLAGS = ['--headless=new', '--disable-gpu', '--no-pdf-header-footer', '--virtual-time-budget=8000']


def main():
    lista = [m for m in MENCIONES if (AQUI / m['fondo']).exists()]
    (AQUI / 'diplomas.html').write_text(html(lista), encoding='utf-8')
    subprocess.run([CHROME, *FLAGS, f'--print-to-pdf={AQUI / "diplomas_semillitas_2026.pdf"}',
                    (AQUI / 'diplomas.html').as_uri()], check=True, capture_output=True)
    for m in lista:
        p = AQUI / f'_preview_{m["slug"]}.html'
        p.write_text(html([m]), encoding='utf-8')
        subprocess.run([CHROME, *FLAGS, '--hide-scrollbars', '--window-size=1123,794',
                        f'--screenshot={AQUI / ("preview_" + m["slug"] + ".png")}', p.as_uri()],
                       check=True, capture_output=True)
    print('hojas:', [m['slug'] for m in lista])


if __name__ == '__main__':
    main()
