from pathlib import Path

from reportlab.lib.pagesizes import LETTER

INPUT_DIR = Path("input")
OUTPUT_DIR = Path("output")
FONT_NAME = "DejaVuSans"
FONT_FILE = Path(__file__).resolve().parent.parent / "fonts" / "DejaVuSans.ttf"
FONT_SIZE = 12
LINE_HEIGHT = 15
MARGIN = 72
PAGE_WIDTH, PAGE_HEIGHT = LETTER
USABLE_WIDTH = PAGE_WIDTH - 2 * MARGIN