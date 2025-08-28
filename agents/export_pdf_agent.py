import os
import markdown2
import pdfkit
from docx import Document

EXPORT_MD = "notebooks/exports/formatted_gdd.md"
EXPORT_PDF = "notebooks/exports/formatted_gdd.pdf"
EXPORT_DOCX = "notebooks/exports/formatted_gdd.docx"

# ✅ Add this for explicit wkhtmltopdf config
WKHTMLTOPDF_PATH = r"C:\Program Files\wkhtmltopdf\bin\wkhtmltopdf.exe"
CONFIG = pdfkit.configuration(wkhtmltopdf=WKHTMLTOPDF_PATH)

def export_pdf_and_word():
    if not os.path.exists(EXPORT_MD):
        return "❌ Markdown file not found. Please generate and export GDD first."

    # Load markdown
    with open(EXPORT_MD, "r", encoding="utf-8") as f:
        md_content = f.read()

    # Convert to PDF
    html = markdown2.markdown(md_content)
    pdfkit.from_string(html, EXPORT_PDF, configuration=CONFIG)

    # Convert to Word
    doc = Document()
    for line in md_content.split("\n"):
        doc.add_paragraph(line)
    doc.save(EXPORT_DOCX)

    return {
        "pdf": EXPORT_PDF,
        "docx": EXPORT_DOCX
    }
