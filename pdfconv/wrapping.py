import unicodedata

from reportlab.lib.utils import simpleSplit
from reportlab.pdfbase.pdfmetrics import stringWidth

from .config import FONT_NAME, FONT_SIZE, USABLE_WIDTH


def break_long_word(word, max_width):
    pieces = []
    current = ""
    for char in word:
        if current and stringWidth(current + char, FONT_NAME, FONT_SIZE) > max_width:
            pieces.append(current)
            current = char
        else:
            current += char
    return pieces + [current]


def wrap_line(line):
    line = line.expandtabs()
    line = "".join(ch for ch in line if unicodedata.category(ch) != "Cc").rstrip()
    stripped = line.lstrip(" ")
    if not stripped:
        return 0, [""]

    indent = line[: len(line) - len(stripped)]
    indent_width = min(stringWidth(indent, FONT_NAME, FONT_SIZE), USABLE_WIDTH / 2)
    available = USABLE_WIDTH - indent_width

    fragments = []
    for fragment in simpleSplit(stripped, FONT_NAME, FONT_SIZE, available):
        if stringWidth(fragment, FONT_NAME, FONT_SIZE) > available:
            fragments.extend(break_long_word(fragment, available))
        else:
            fragments.append(fragment)
    return indent_width, fragments