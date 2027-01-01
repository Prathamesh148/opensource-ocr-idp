# Open Source OCR using IDP

Reads a bill image and saves the bill number, date, GST number and total to a
CSV file that opens in Excel. It runs on your own computer, so bills are not
uploaded anywhere.

**Status:** early version, tested only on made-up sample bills.

## Install

    pip install -r requirements.txt

## Use

    python image_to_text.py sample_bill.png
    python extract_bill.py sample_bill_ocr.txt

The result is saved in `output.csv`.

## Limits
- Reads one image at a time, and not PDFs yet
- Blurry photos and unusual bill layouts may give wrong results
- Always check the values before using them

## Credits
OCR by [RapidOCR](https://github.com/RapidAI/RapidOCR) (Apache 2.0).
