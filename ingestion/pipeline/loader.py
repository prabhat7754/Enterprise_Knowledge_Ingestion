import os
from pathlib import Path

import docx
import pandas as pd
from PyPDF2 import PdfReader


class DocumentLoader:

    def load(self, file_path):

        extension = Path(file_path).suffix.lower()

        if extension == ".pdf":
            return self._load_pdf(file_path)

        elif extension == ".txt":
            return self._load_txt(file_path)

        elif extension == ".docx":
            return self._load_docx(file_path)

        elif extension == ".csv":
            return self._load_csv(file_path)

        else:
            raise Exception(f"Unsupported file type : {extension}")

    def _load_pdf(self, file_path):

        text = ""

        reader = PdfReader(file_path)

        for page in reader.pages:

            page_text = page.extract_text()

            if page_text:
                text += page_text + "\n"

        return text

    def _load_txt(self, file_path):

        with open(file_path, "r", encoding="utf-8") as file:
            return file.read()

    def _load_docx(self, file_path):

        document = docx.Document(file_path)

        text = ""

        for paragraph in document.paragraphs:
            text += paragraph.text + "\n"

        return text

    def _load_csv(self, file_path):

        dataframe = pd.read_csv(file_path)

        return dataframe.to_string(index=False)