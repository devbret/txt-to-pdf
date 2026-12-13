import logging

from reportlab.pdfbase.pdfmetrics import registerFont
from reportlab.pdfbase.ttfonts import TTFont

from .config import FONT_FILE, FONT_NAME, INPUT_DIR, OUTPUT_DIR
from .conversion import convert_txt_to_pdf


def main():
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(message)s",
        handlers=[
            logging.FileHandler("conversion.log", encoding="utf-8"),
            logging.StreamHandler()
        ]
    )

    try:
        registerFont(TTFont(FONT_NAME, str(FONT_FILE)))
    except Exception as e:
        logging.critical(f"Failed to load font {FONT_FILE}: {e}")
        return 1

    try:
        OUTPUT_DIR.mkdir(exist_ok=True)
        logging.info(f"Output directory ready: {OUTPUT_DIR}")
    except Exception as e:
        logging.error(f"Failed to create output directory: {e}")
        return 1

    try:
        txt_files = sorted(
            p for p in INPUT_DIR.iterdir()
            if p.is_file() and p.suffix.lower() == ".txt"
        )
    except FileNotFoundError:
        logging.critical(f"Input directory not found: {INPUT_DIR}")
        return 1

    if not txt_files:
        logging.warning(f"No .txt files found in {INPUT_DIR}")
        return 0

    converted = 0
    failed = 0
    for txt_path in txt_files:
        pdf_path = OUTPUT_DIR / txt_path.with_suffix(".pdf").name
        logging.info(f"Processing file: {txt_path.name}")
        try:
            missing = convert_txt_to_pdf(txt_path, pdf_path)
        except Exception as e:
            logging.error(f"Failed to convert {txt_path.name}: {e}")
            failed += 1
            continue
        logging.info(f"Converted: {txt_path.name} -> {pdf_path.name}")
        if missing:
            examples = ", ".join(f"U+{ord(ch):04X} {ch}" for ch in missing[:10])
            if len(missing) > 10:
                examples += ", ..."
            logging.warning(
                f"{txt_path.name}: {len(missing)} character(s) not in {FONT_NAME} "
                f"were drawn as empty boxes ({examples})"
            )
        converted += 1

    if failed:
        logging.warning(f"Finished with errors: {converted} converted, {failed} failed")
        return 1

    logging.info(f"Finished: {converted} .txt file(s) converted to .pdf")
    return 0