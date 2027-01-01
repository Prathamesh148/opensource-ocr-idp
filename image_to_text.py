"""Read the text in a bill image with OCR and save it to a .txt file."""
import sys
from pathlib import Path

from rapidocr import RapidOCR


def read_lines(image_path):
    result = RapidOCR()(image_path)
    if not result.txts:
        return []
    words = []
    for box, text in zip(result.boxes, result.txts):
        top, bottom = box[:, 1].min(), box[:, 1].max()
        words.append((float(top + bottom) / 2, float(box[:, 0].min()), float(bottom - top), text))
    words.sort()

    # Words at about the same height belong to the same line of the bill.
    rows = []
    for middle, left, height, text in words:
        if rows and middle - rows[-1][0] < height / 2:
            rows[-1][1].append((left, text))
        else:
            rows.append((middle, [(left, text)]))
    return ["  ".join(text for _, text in sorted(row)) for _, row in rows]


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage: python image_to_text.py sample_bill.png")
    image = Path(sys.argv[1])
    if not image.exists():
        sys.exit(f"File not found: {image}")
    output = image.with_name(image.stem + "_ocr.txt")
    output.write_text("\n".join(read_lines(str(image))), encoding="utf-8")
    print(f"Saved {output}")
