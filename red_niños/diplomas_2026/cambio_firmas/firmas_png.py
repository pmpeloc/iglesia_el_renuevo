"""Cambia las firmas de los diplomas Semillitas 2026 (PNG + PDF)."""
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import pymupdf

D = r"C:\Users\pmpel\projects\iglesia_el_renuevo\red_niños\diplomas_2026"
S = __import__("tempfile").gettempdir()
FONT = str(__import__("pathlib").Path(__file__).with_name("FirmaSig-Bold.ttf"))
NUEVOS = ["Pr. Miguel Peloc", "Pra. Miriam Cisnero", "Maestra Ana Cardozo"]
PNGS = ['Semillitas-01-Asistencia.png', 'Semillitas-02-Textos-Biblicos.png', 'Semillitas-03-Companerismo.png']


def es_marron(a):
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    return (r < 170) & (r > g + 20) & (g > b) & (r - b > 40)


def segmentos(mask_row, min_len=300):
    xs = np.where(mask_row)[0]
    segs, start, prev = [], None, None
    for x in xs:
        if start is None:
            start = prev = x
        elif x - prev > 15:
            segs.append((start, prev)); start = x
        prev = x
    if start is not None:
        segs.append((start, prev))
    return [s for s in segs if s[1] - s[0] >= min_len]


def png(f):
    im = Image.open(D + "\\" + f).convert('RGB')
    a = np.asarray(im).astype(int)
    m = es_marron(a)
    # fila de las líneas de firma: la de más píxeles marrones entre 2080 y 2180
    yline = 2080 + int(np.argmax(m[2080:2180].sum(axis=1)))
    segs = segmentos(m[yline])
    assert len(segs) == 3, (f, yline, segs)
    y0, y1 = yline + 12, yline + 125
    color = tuple(int(c) for c in np.median(a[y0:y1][m[y0:y1]], axis=0))
    # caja del texto viejo bajo cada línea (en el hueco entre segmentos)
    cajas = []
    for i, (sx, ex) in enumerate(segs):
        lo = (segs[i - 1][1] + sx) // 2 if i else sx - 60
        hi = (ex + segs[i + 1][0]) // 2 if i < 2 else ex + 60
        sub = m[y0:y1, lo:hi]
        ys, xs = np.where(sub)
        cajas.append((lo + xs.min(), y0 + ys.min(), lo + xs.max(), y0 + ys.max()))
    # altura de mayúscula y línea base desde la firma del medio (sin acentos ni descendentes)
    cap_top, base = cajas[1][1], cajas[1][3]
    size = (base - cap_top + 1) / 0.705
    font = ImageFont.truetype(FONT, 70)
    TR = -3
    def ancho(txt):
        return sum(font.getlength(c) for c in txt) + TR * (len(txt) - 1)
    d = ImageDraw.Draw(im)
    for (x0, yy0, x1, yy1) in cajas:
        d.rectangle((x0 - 6, yy0 - 6, x1 + 6, yy1 + 6), fill=(254, 254, 254))
    for (sx, ex), txt in zip(segs, NUEVOS):
        x = (sx + ex) / 2 - ancho(txt) / 2
        for c in txt:
            d.text((x, base), c, font=font, fill=color, anchor='ls')
            x += font.getlength(c) + TR
    im.save(D + "\\" + f, optimize=True)
    print(f, 'linea', yline, segs, 'cajas', cajas, 'size', round(size, 1), 'color', color)
    im.crop((800, yline - 40, 3100, yline + 200)).save(S + "\\nuevo_" + f[11:13] + ".png")


def pdf():
    src = D + r"\Semillitas-Diplomas-A4.pdf"
    doc = pymupdf.open(src)
    for page in doc:
        viejos = []
        for b in page.get_text('dict')['blocks']:
            for l in b.get('lines', []):
                for s in l['spans']:
                    if any(k in s['text'] for k in ('Peloc', 'Cisnero', 'vila')):
                        viejos.append(s)
        viejos.sort(key=lambda s: s['bbox'][0])
        assert len(viejos) == 3, [s['text'] for s in viejos]
        for s in viejos:
            page.add_redact_annot(pymupdf.Rect(s['bbox']), fill=(1, 1, 1))
        page.apply_redactions(images=pymupdf.PDF_REDACT_IMAGE_NONE,
                              graphics=pymupdf.PDF_REDACT_LINE_ART_NONE)
        page.insert_font(fontname="FirmaSig", fontfile=FONT)
        f = pymupdf.Font(fontfile=FONT)
        size = max(s['size'] for s in viejos)
        for s, txt in zip(viejos, NUEVOS):
            c = s['color']
            rgb = ((c >> 16 & 255) / 255, (c >> 8 & 255) / 255, (c & 255) / 255)
            cx = (s['bbox'][0] + s['bbox'][2]) / 2
            w = f.text_length(txt, fontsize=size)
            page.insert_text((cx - w / 2, s['origin'][1]), txt, fontname="FirmaSig", fontsize=size, color=rgb)
    tmp = S + r"\tmp.pdf"
    doc.save(tmp, garbage=3, deflate=True)
    doc.close()
    import shutil; shutil.copy(tmp, src)
    doc = pymupdf.open(src)
    for i, page in enumerate(doc):
        clip = pymupdf.Rect(150, 490, 750, 575)
        page.get_pixmap(dpi=200, clip=clip).save(S + f"\\pdf_p{i+1}.png")
        print('pdf p', i + 1, [t for t in page.get_text().split('\n') if 'Pr' in t or 'Maestra' in t])


for f in PNGS:
    png(f)


