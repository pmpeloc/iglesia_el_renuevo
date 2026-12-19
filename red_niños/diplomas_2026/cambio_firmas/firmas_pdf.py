import re, shutil
import pymupdf
from fontTools.ttLib import TTFont

D = r"C:\Users\pmpel\projects\iglesia_el_renuevo\red_niños\diplomas_2026"
S = __import__("tempfile").gettempdir()
FONT = str(__import__("pathlib").Path(__file__).with_name("FirmaSig-Bold.ttf"))
VIEJOS = [rb"\(Miguel Peloc \\005 Pastor\)", rb"\(Miriam Cisnero \\005 Pastora\)", rb"\(Ruth \\006vila \\005 Maestra\)"]
NUEVOS = ["Pr. Miguel Peloc", "Pra. Miriam Cisnero", "Maestra Ana Cardozo"]

cmap = TTFont(FONT).getBestCmap()
glyph_id = TTFont(FONT).getReverseGlyphMap()
fnt = pymupdf.Font(fontfile=FONT)

doc = pymupdf.open(D + r"\v2_firmas_viejas\Semillitas-Diplomas-A4.pdf")
for page in doc:
    page.insert_font(fontname="FirmaSig", fontfile=FONT)
    xref = page.get_contents()[0]
    c = doc.xref_stream(xref)
    for viejo, txt in zip(VIEJOS, NUEVOS):
        pat = rb"BT 1 0 0 1 -[\d.]+ 0 Tm 2 Tr /F2\+0 29 Tf 34\.8 TL " + viejo + rb" Tj ET"
        assert len(re.findall(pat, c)) == 1, viejo
        hexs = "".join("%04X" % glyph_id[cmap[ord(ch)]] for ch in txt)
        w = fnt.text_length(txt, fontsize=29)
        nuevo = ("BT 1 0 0 1 %.3f 0 Tm 2 Tr /FirmaSig 29 Tf 34.8 TL <%s> Tj ET" % (-w / 2, hexs)).encode()
        c = re.sub(pat, nuevo, c)
    # mismo angostamiento horizontal en las tres firmas (el original variaba entre .90 y .94)
    doc.update_stream(xref, c)
tmp = S + r"\tmp.pdf"
doc.subset_fonts()
doc.save(tmp, garbage=3, deflate=True)
doc.close()
shutil.copy(tmp, D + r"\Semillitas-Diplomas-A4.pdf")

doc = pymupdf.open(D + r"\Semillitas-Diplomas-A4.pdf")
for i, page in enumerate(doc):
    page.get_pixmap(dpi=200, clip=pymupdf.Rect(150, 490, 750, 575)).save(S + f"\\pdf_p{i+1}.png")
    print(i + 1, [t for t in page.get_text().split("\n") if "Pr" in t or "Maestra" in t or "Domingo" in t])
    print(page.get_fonts())
