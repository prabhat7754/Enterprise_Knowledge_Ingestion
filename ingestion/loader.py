from PyPDF2 import PdfReader
from docx import Document
import os


def extract_text(file_path):
    """
    Extract text from PDF, DOCX and TXT files.
    """

    extension = os.path.splitext(file_path)[1].lower()

    text = ""

    if extension == ".pdf":
        reader = PdfReader(file_path)

        for page in reader.pages:
            page_text = page.extract_text()

            if page_text:
                text += page_text + "\n"

    elif extension == ".docx":
        doc = Document(file_path)

        for para in doc.paragraphs:
            text += para.text + "\n"

    elif extension == ".txt":
        with open(file_path, "r", encoding="utf-8") as file:
            text = file.read()

    return text