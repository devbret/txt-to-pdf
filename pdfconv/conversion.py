from reportlab.lib.pagesizes import LETTER
from reportlab.pdfbase.pdfmetrics import getFont
from reportlab.pdfgen import canvas

from .config import FONT_NAME, FONT_SIZE, LINE_HEIGHT, MARGIN, PAGE_HEIGHT
from .wrapping import wrap_line


def convert_txt_to_pdf(txt_path, pdf_path):
    with open(txt_path, "r", encoding="utf-8") as f:
        lines = f.readlines()

    c = canvas.Canvas(
        str(pdf_path),
        pagesize=LETTER,
        initialFontName=FONT_NAME,
        initialFontSize=FONT_SIZE,
    )
    y_position = PAGE_HEIGHT - MARGIN
    char_to_glyph = getFont(FONT_NAME).face.charToGlyph
    missing = set()

    for line in lines:
        indent_width, fragments = wrap_line(line)
        for fragment in fragments:
            missing.update(ch for ch in fragment if ord(ch) not in char_to_glyph)
            if y_position < MARGIN:
                c.showPage()
                y_position = PAGE_HEIGHT - MARGIN
            c.drawString(MARGIN + indent_width, y_position, fragment)
            y_position -= LINE_HEIGHT

    c.save()
    return sorted(missing)