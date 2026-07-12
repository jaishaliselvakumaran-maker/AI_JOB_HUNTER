from pathlib import Path
from docx import Document


class PDFExport:

    def save_resume(self, document: Document, filename: str):

        output_dir = Path("output/resumes")
        output_dir.mkdir(parents=True, exist_ok=True)

        docx_path = output_dir / f"{filename}.docx"

        document.save(docx_path)

        print(f"Resume saved: {docx_path}")

        return docx_path