from PyPDF2 import PdfReader

def load_pdf(path):
    reader = PdfReader(path)
    return "\n".join([p.extract_text() or "" for p in reader.pages])

def load_text(path):
    with open(path, "r", encoding="utf-8") as f:
        return f.read()
