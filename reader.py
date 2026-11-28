"""Import: read a folder of .txt, .docx, .xlsx and .pdf files into document texts."""

import os
import re

SUPPORTED = {".txt", ".docx", ".xlsx", ".pdf"}


def natural_key(text):
    """Sort key so that "d2" sorts before "d10": "d10" -> ["d", 10, ""]."""
    return [int(part) if part.isdigit() else part.lower() for part in re.split(r"(\d+)", text)]


def extract_text(path):
    """
    Return the text of one file, chosen by extension.

    Args:
        path (str): path to one file, e.g. "data/notes.txt"

    Returns:
        str: all text of the file as one string, e.g. "Hello world"
    """
    # Step 1: (no code here) the library imports are NOT at the top of this file.
    #   Each one is written inside its own branch below, so a missing library only
    #   breaks that file type:
    #     `from docx import Document` inside the ".docx" branch (Step 4)
    #     `from openpyxl import load_workbook` inside the ".xlsx" branch (Step 5)
    #     `from pypdf import PdfReader` inside the ".pdf" branch (Step 6)
    # Step 2: get the extension: split `path` into name and extension with os.path.splitext,
    #   take index [1] (the extension), and lowercase it -> `ext` (str, e.g. ".pdf")
    # Step 3: if ext is ".txt":
    #   Step 3a: open `path` with encoding "utf-8" (use a with-block)
    #   Step 3b: read the whole file and return it as a str
    # Step 4: if ext is ".docx":
    #   Step 4a: first write `from docx import Document` here (inside this branch), then open the document with Document(path)
    #   Step 4b: loop over its `paragraphs`; take each paragraph's `.text`
    #   Step 4c: join all paragraph texts with a single space " " and return the string
    # Step 5: if ext is ".xlsx":
    #   Step 5a: first write `from openpyxl import load_workbook` here (inside this branch), then open the workbook with load_workbook(path, read_only=True, data_only=True)
    #   Step 5b: create an empty list `parts` (list of str)
    #   Step 5c: loop over every worksheet in `wb.worksheets`
    #     Step 5c-i: loop over each row from ws.iter_rows(values_only=True)
    #       Step 5c-i-1: loop over each cell in the row
    #         Step 5c-i-1a: if the cell is not None AND str(cell).strip() is not empty,
    #           append str(cell) to `parts`; otherwise skip it
    #   Step 5d: close the workbook with wb.close()
    #   Step 5e: join `parts` with a single space " " and return the string
    # Step 6: if ext is ".pdf":
    #   Step 6a: first write `from pypdf import PdfReader` here (inside this branch), then create a PdfReader(path) and loop over its `.pages`
    #   Step 6b: for each page call page.extract_text(); if it returns None, use "" instead
    #   Step 6c: join all page texts with a single space " " and return the string
    # Step 7: otherwise (unknown extension) raise ValueError with the message
    #   "Unsupported extension: " followed by `ext`
    # Step 8: return the joined text string (returned in the branches above)
    raise NotImplementedError("TODO: implement extract_text")


def read_documents(data_dir):
    """
    Read every supported file in a folder into (docs, file_names, skipped).

    Args:
        data_dir (str): folder to scan, e.g. "data"

    Returns:
        tuple[dict, dict, list]: (docs, file_names, skipped)
            docs: doc_id -> text, e.g. {"notes": "Hello world"}
            file_names: doc_id -> real file name, e.g. {"notes": "notes.txt"}
            skipped: list of (file_name, reason) pairs, e.g. [("img.png", "unsupported extension")]
    """
    # Step 1: create an empty dict `docs` (doc_id -> text str)
    #         and an empty dict `file_names` (doc_id -> file name str)
    # Step 2: create an empty list `skipped` (list of (file_name, reason) tuples)
    # Step 3: create an empty set `seen_ids` (to detect duplicate document IDs)
    # Step 4: list the entries in `data_dir` with os.listdir, sort them, and loop over each name `file_name`
    #   Step 4a: build `path` by joining data_dir and file_name with os.path.join
    #   Step 4b: if `path` is NOT a regular file (os.path.isfile is False), skip to the next name
    #   Step 4c: split file_name with os.path.splitext into `doc_id` (name part) and `ext` (extension part)
    #   Step 4d: if ext lowercased is NOT in SUPPORTED:
    #     Step 4d-i: append (file_name, "unsupported extension") to `skipped`
    #     Step 4d-ii: go to the next file name
    #   Step 4e: if doc_id is already in `seen_ids`, raise ValueError with the message
    #     "Duplicate document ID: " followed by doc_id
    #   Step 4f: add doc_id to `seen_ids`
    #   Step 4g: try the following:
    #     Step 4g-i: call extract_text(path) (defined in this file) and store the result in `text`
    #   Step 4h: if extraction raised any Exception `exc`:
    #     Step 4h-i: append (file_name, "unreadable or corrupt file: " + str(exc)) to `skipped`
    #     Step 4h-ii: go to the next file name
    #   Step 4i: if `text` has no content after .strip() (empty string):
    #     Step 4i-i: append (file_name, "file with no text") to `skipped`
    #     Step 4i-ii: go to the next file name
    #   Step 4j: otherwise store docs[doc_id] = text and file_names[doc_id] = file_name
    # Step 5: after the loop, if `docs` is empty:
    #   Step 5a: raise ValueError with the message "No document could be read from the folder"
    # Step 6: return the tuple (docs, file_names, skipped)
    raise NotImplementedError("TODO: implement read_documents")
