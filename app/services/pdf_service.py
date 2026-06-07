from pathlib import Path

import fitz


class PDFService:

    @staticmethod
    def extract_text(
        file_path: str
    ) -> str:

        pdf_path = Path(file_path)

        if not pdf_path.exists():
            raise FileNotFoundError(
                f"PDF not found: {file_path}"
            )

        document = fitz.open(file_path)

        text = ""

        for page in document:
            text += page.get_text()

        document.close()

        return text.strip()