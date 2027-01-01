"""Find the important fields in a bill's text and save them to a CSV file."""
import csv
import re
import sys
from pathlib import Path

PATTERNS = {
    "bill_number": r"(?:invoice|bill)\s*(?:no|number)\.?\s*[:#-]?\s*([A-Z0-9/-]+)",
    "date": r"\b(\d{1,2}[/-]\d{1,2}[/-]\d{2,4})\b",
    "gst_number": r"\b(\d{2}[A-Z]{5}\d{4}[A-Z][A-Z0-9]Z[A-Z0-9])\b",
    "total": r"(?:grand total|total amount|amount payable)\D*([\d,]+\.?\d*)",
}


def extract(text):
    fields = {}
    for name, pattern in PATTERNS.items():
        match = re.search(pattern, text, re.IGNORECASE)
        fields[name] = match.group(1) if match else ""
    return fields


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage: python extract_bill.py sample_bill.txt")
    fields = extract(Path(sys.argv[1]).read_text(encoding="utf-8"))
    for name, value in fields.items():
        print(f"{name}: {value or 'NOT FOUND'}")
    with open("output.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerow(fields)
    print("Saved to output.csv")
