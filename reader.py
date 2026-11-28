import os
import re

SUPPORTED = {".txt", ".docx", ".xlsx", ".pdf"}


def natural_key(text):
    return [int(part) if part.isdigit() else part.lower() for part in re.split(r"(\d+)", text)]


def extract_text(path):
    ext = os.path.splitext(path)[1].lower()

    match ext:
        case ".txt":
            with open(path, encoding="utf-8") as f:
                return f.read()

        case ".docx":
            from docx import Document
            doc = Document(path)
            return " ".join(p.text for p in doc.paragraphs)

        case ".xlsx":
            from openpyxl import load_workbook
            wb = load_workbook(path, read_only=True, data_only=True)
            parts = []
            for ws in wb.worksheets:
                for row in ws.iter_rows(values_only=True):
                    for cell in row:
                        if cell is not None and str(cell).strip():
                            parts.append(str(cell))
            wb.close()
            return " ".join(parts)

        case ".pdf":
            from pypdf import PdfReader
            reader = PdfReader(path)
            return " ".join(page.extract_text() or "" for page in reader.pages)

        case _:
            raise ValueError(f"Unsupported extension: {ext}")

def read_documents(data_dir):
    docs = {}
    file_names = {}
    skipped = []
    seen_ids = set()

    entries = os.listdir(data_dir)
    for entry in sorted(entries):
        path = os.path.join(data_dir, entry)
        if not os.path.isfile(path):
            continue

        doc_id, ext = os.path.splitext(entry)
        if ext.lower() not in SUPPORTED:
            skipped.append((entry, "Unsupported extension"))
            continue

        if doc_id in seen_ids:
            raise ValueError(f"Duplicate document ID: {doc_id}")
        seen_ids.add(doc_id)

        try:
            text = extract_text(path)
        except Exception as exc:
            skipped.append((entry, f"Unreadable or corrupt file: {exc}"))
            continue

        if not text.strip():
            skipped.append((entry, "File with no text"))
            continue

        docs[doc_id] = text
        file_names[doc_id] = entry

    if not docs:
        raise ValueError("No document could be read from the folder")
    return docs, file_names, skipped
