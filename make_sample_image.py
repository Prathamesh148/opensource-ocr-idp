"""Draw sample_bill.txt as an image, so there is a safe bill to test OCR on."""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

lines = Path("sample_bill.txt").read_text(encoding="utf-8").splitlines()
image = Image.new("RGB", (900, 60 + 50 * len(lines)), "white")
draw = ImageDraw.Draw(image)
font = ImageFont.load_default(size=30)
for number, line in enumerate(lines):
    draw.text((40, 30 + 50 * number), line, fill="black", font=font)
image.save("sample_bill.png")
print("Saved sample_bill.png")
