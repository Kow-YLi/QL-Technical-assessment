import os
import re
import sys
import pytesseract
from PIL import Image, ImageOps

WINDOWS_PATH = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
if os.path.exists(WINDOWS_PATH):
    pytesseract.pytesseract.tesseract_cmd = WINDOWS_PATH

def prepare(path, scale):
    img = Image.open(path).convert("L")
    img = img.resize((img.width * scale, img.height * scale), Image.LANCZOS) #greyscale
    return ImageOps.autocontrast(img) #enlarge

def find_amount(text):
    match = re.search(r"RM\s*(\d[\d,]*\.\s?\d{2})", text, re.IGNORECASE)
    if match:
        return float(match.group(1).replace(",", "").replace(" ", ""))
    return None

def main():
    for path in sys.argv[1:]:
        result = []
        for scale in [2, 3, 4]:
            img = prepare(path, scale)
            text = pytesseract.image_to_string(img, config="--psm 6")
            found = find_amount(text)
            if found is not None:
                result.append(found)
        amount = max(set(result), key=result.count) if result else None
        if amount is None:
            print(f"{path}: No amount found")
        else:
            print(f"{path}: RM {amount:.2f}")

if __name__ == "__main__":
    main()
