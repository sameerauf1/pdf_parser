#from PyPDF2 import PdfReader
import pytesseract                 
from pdf2image import convert_from_path
import json
import re
from pathlib import Path

#print statements from testing:
# meta data {'/Title': 'soc2_controls_sample', '/CreationDate': 'D:20251027013737Z', '/ModDate': 'D:20251027013737Z'}
# pdf is encrypted?: False
# number of pages: 1
# page {'/Resources': {'/ProcSet': ['/PDF', '/ImageC'], '/XObject': {'/image': IndirectObject(1, 0, 4374154608)}}, '/MediaBox': [0, 0, 1275, 1650], '/Contents': IndirectObject(3, 0, 4374154608), '/Type': '/Page', '/Parent': IndirectObject(5, 0, 4374154608)}
# t
# it is clear that this pdf is image based, so the orginal PyPDF2 library was not sufficient to parse the text, so we need to use some type OCR library. Was going to start testing this.


BASE_DIR = Path(__file__).resolve().parent
DATA_PDF  = BASE_DIR / "data" / "soc2_controls_sample.pdf"
OUTPUT_JSON = Path(__file__).parent / "controls.json"

CONTROL_PATTERN = re.compile(r"""
^(CC\d+\.\d+)\s*[:–-]\s*(.+)$
""", re.IGNORECASE | re.VERBOSE)

def extract_controls(pdf_path=DATA_PDF):
    print("The pdf path: ", pdf_path)
    #reader = PdfReader(str(pdf_path))
    # print("meta data", reader.metadata)
    # print("pdf is encrypted?:", getattr(reader, "is_encrypted", False))
    # print("number of pages:", len(reader.pages))
    images = convert_from_path(str(pdf_path))
        print(f"Number of {len(images)}")
    text = ""
    # for page in reader.pages:
    #     print("page", page)
    #     t = page.extract_text() or ""
    #     print("t", t)
    #     text += t + "\n"
    # print("The text: ", text)
 
    with open(OUTPUT_JSON, "w") as f:
        json.dump([], f, indent=2)

    controls = []
    for line in text.splitlines():
        line = line.strip()
        if not line:
            continue
        m = CONTROL_PATTERN.match(line)
        if m:
            control_id = m.group(1).upper()
            control_text = m.group(2).strip()
            controls.append({ "control_id": control_id, "text": control_text })
        if len(controls) >= 3:
            break
    print("controls", controls)
    with open(OUTPUT_JSON, "w") as f:
        json.dump(controls, f, indent=2)

    return controls

if __name__ == "__main__":
    print("running extract_c")
    result = extract_controls()
    print(json.dumps(result, indent=2))
