import pdfplumber
from fastapi import HTTPException

def extract_text(file):
    text = ""

    with pdfplumber.open(file) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text(
                x_tolerance=1.0,
                y_tolerance=3
            ) or ""
            text += page_text + "\n"

    if not text.strip():
        raise HTTPException(status_code=400, detail="Could not extract text from pdf")

    return text
