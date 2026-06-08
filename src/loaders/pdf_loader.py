import sys
from pypdf import PdfReader

sys.stdout.reconfigure(encoding="utf-8")


def load_pdf(pdf_path):

    reader = PdfReader(pdf_path)

    text = ""

    for page in reader.pages[15:100]:

        page_text = page.extract_text()

        if page_text:
            text += page_text + "\n"

    return text