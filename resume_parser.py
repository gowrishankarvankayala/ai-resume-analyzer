import pdfplumber
import docx


def extract_text_from_pdf(file):
    """Read every page of a PDF and join the text."""
    text = ""
    with pdfplumber.open(file) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
    return text


def extract_text_from_docx(file):
    """Read every paragraph of a Word file."""
    document = docx.Document(file)
    return "\n".join(p.text for p in document.paragraphs)


def extract_text(uploaded_file):
    """Pick the right reader based on the file extension."""
    name = uploaded_file.name.lower()
    if name.endswith(".pdf"):
        return extract_text_from_pdf(uploaded_file)
    elif name.endswith(".docx"):
        return extract_text_from_docx(uploaded_file)
    else:
        return ""