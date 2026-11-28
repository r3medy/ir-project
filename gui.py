import json
import os
import re
import tkinter as tk
from tkinter import filedialog, messagebox, ttk

import positional_index
import query
import reader
import tfidf
from reader import natural_key

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
OUTPUT_DIR = os.path.join(BASE_DIR, "output")
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "positional_index.json")

MATRIX_TABS = [
    ("Documents", "documents", ""),
    ("Positional Index", "index", "Positions count from 1"),
    ("Raw TF", "raw_tf", "Number of occurrences"),
    ("Weighted TF", "weighted_tf", "1 + log10(TF)"),
    ("DF / IDF", "idf", "IDF = log10(N / DF)"),
    ("TF-IDF", "tfidf", "weighted TF x IDF"),
    ("Vector Lengths", "lengths", "sqrt(sum of squared TF-IDF)"),
    ("Normalised TF-IDF", "normalized", "TF-IDF / vector length"),
]

QUERY_SECTIONS = [
    ("phrase", "Phrase matches: Document, start positions, token ranges",
     ["Document", "Start positions", "Token ranges"]),
    ("boolean", "Boolean result", ["Set operation"]),
    ("qvector", "Query vector: term, weighted TF, TF-IDF, normalised weight",
     ["Term", "weighted TF", "TF-IDF", "normalised weight"]),
    ("ranking", "Similarity and ranking", ["Rank", "Document", "Similarity"]),
]


class App:
    def __init__(self, root):
        self.root = root
        self.root.title("IR Search Engine")

        self.skipped = []
        self.docs    = None
        self.index   = None
        self.model   = None
        self.file_names = {}

        self.status_var = tk.StringVar(value="No folder imported")
        self.query_var  = tk.StringVar(value="")
        self.query_msg  = tk.StringVar(value="")
        self.query_len_var = tk.StringVar(value="")

        self.trees = {}

        self._build_ui()

    def _build_ui(self):
        top = ttk.Frame(self.root, padding=8)
        top.pack(side=tk.TOP, fill=tk.X)
        ttk.Button(top, text="Import folder...", command=self.import_folder).pack(side=tk.LEFT)
        ttk.Label(top, textvariable=self.status_var).pack(side=tk.LEFT, padx=12)
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(side=tk.TOP, fill=tk.BOTH, expand=True)
        
        for name,key,caption in MATRIX_TABS:
            page = ttk.Frame(self.notebook)
            self.notebook.add(page, text=name)
            if caption:
                label = ttk.Label(page, text=caption)
                label.pack(side=tk.TOP, fill=tk.X, padx=6, pady=(6, 0))
                if key == "idf":
                    self.idf_caption = label
            frame, self.trees[key] = self._make_table(page, height=12)
            frame.pack(side=tk.TOP, fill=tk.BOTH, expand=True, padx=6, pady=6)

        page = ttk.Frame(self.notebook)
        self.notebook.add(page, text="Query")
        controls = ttk.Frame(page, padding=(8, 8, 8, 0))
        controls.pack(side=tk.TOP, fill=tk.X)
        ttk.Label(controls, text="Query:").pack(side=tk.LEFT, padx=4)
        ttk.Entry(controls, textvariable=self.query_var, width=40).pack(side=tk.LEFT, padx=4)
        self.combo = ttk.Combobox(controls, state="readonly", width=40)
        self.combo.bind("<<ComboboxSelected>>", lambda _e: self.query_var.set(self.combo.get()))
        self.combo.pack(side=tk.LEFT, padx=4)
        self.search_button = ttk.Button(controls, text="Search", command=self.search_query, state=tk.DISABLED)
        self.search_button.pack(side=tk.LEFT, padx=4)
        ttk.Button(controls, text="Clear", command=lambda: self._reset_query(clear_input=True)).pack(side=tk.LEFT, padx=4)
        ttk.Label(page, textvariable=self.query_msg).pack(side=tk.TOP, fill=tk.X, padx=6)

        for key, caption, _columns in QUERY_SECTIONS:
            section = ttk.Frame(page, padding=(6, 3, 6, 3))
            section.pack(side=tk.TOP, fill=tk.BOTH, expand=True)
            ttk.Label(section, text=caption).pack(side=tk.TOP, fill=tk.X)
            frame, self.trees[key] = self._make_table(section, height=5)
            frame.pack(side=tk.TOP, fill=tk.BOTH, expand=True)
        ttk.Label(page, textvariable=self.query_len_var).pack(side=tk.TOP, fill=tk.X, padx=6, pady=(0, 6))
        self._reset_query()

    @staticmethod
    def _make_table(parent, height):
        frame = ttk.Frame(parent)
        tree = ttk.Treeview(frame, show="headings", height=height)
        vsb = ttk.Scrollbar(frame, orient=tk.VERTICAL, command=tree.yview)
        hsb = ttk.Scrollbar(frame, orient=tk.HORIZONTAL, command=tree.xview)

        tree.configure(yscrollcommand=vsb.set, xscrollcommand=hsb.set)
        tree.grid(row=0, column=0, sticky="nsew")
        vsb.grid(row=0, column=1, sticky="ns")
        hsb.grid(row=1, column=0, sticky="ew")
        frame.grid_columnconfigure(0, weight=1)
        frame.grid_rowconfigure(0, weight=1)

        return frame, tree

    def _show(self, key, columns, rows):
        tree = self.trees[key]
        tree.delete(*tree.get_children())
        tree["columns"] = tuple(columns)
        
        for i, col in enumerate(columns):
            width = 620 if col == "Set operation" or col == "Extracted text" else 180 if i == 0 else 110
            tree.heading(col, text=col)
            tree.column(col, width=width, anchor=tk.W, stretch=True)
        
        for row in rows:
            tree.insert("", tk.END, values=tuple(row))

    def import_folder(self):
        folder = filedialog.askdirectory(parent=self.root, title="Select documents folder")
        if not folder:
            return
        try:
            docs, file_names, skipped = reader.read_documents(folder)
            index = positional_index.build_index(docs)
            model = tfidf.compute(index)
            os.makedirs(OUTPUT_DIR, exist_ok=True)
            outputs = {
                OUTPUT_PATH: index,
                os.path.join(OUTPUT_DIR, "raw_tf.json"): model["raw_tf"],
                os.path.join(OUTPUT_DIR, "weighted_tf.json"): model["weighted_tf"],
                os.path.join(OUTPUT_DIR, "df.json"): model["df"],
                os.path.join(OUTPUT_DIR, "idf.json"): model["idf"],
                os.path.join(OUTPUT_DIR, "tfidf.json"): model["tfidf"],
                os.path.join(OUTPUT_DIR, "lengths.json"): model["lengths"],
                os.path.join(OUTPUT_DIR, "normalized.json"): model["normalized"],
            }
            for path, payload in outputs.items():
                with open(path, "w", encoding="utf-8") as handle:
                    json.dump(payload, handle, indent=2, ensure_ascii=False)

            self.docs = docs
            self.file_names = file_names
            self.skipped = skipped
            self.index = index
            self.model = model
            self.combo.config(values=query.biword_phrases(index))
            self._fill_tabs()
            self._reset_query(clear_input=True)
            self.search_button.config(state=tk.NORMAL)
            self.status_var.set(f"Folder: {os.path.basename(os.path.normpath(folder))} | "
                                f"Documents indexed: {len(docs)} | Files skipped: {len(skipped)}")
        except Exception as exc:
            messagebox.showerror("Import failed", str(exc), parent=self.root)
            return

    def _fill_tabs(self):
        doc_ids = sorted(self.docs, key=natural_key)
        rows = []
        for doc in doc_ids:
            word_count = sum(len(postings.get(doc, [])) for postings in self.index.values())
            rows.append((doc, self.file_names.get(doc, doc), self.docs[doc], str(word_count)))
        rows.append(("", "Skipped files", "", ""))
        for file_name, reason in self.skipped:
            rows.append(("", file_name, reason, ""))
        self._show("documents", ["Doc ID", "File name", "Extracted text", "Word count"], rows)

        rows = []
        for term, postings in self.index.items():
            postings_str = "; ".join(f"{doc}: {', '.join(map(str, positions))}" for doc, positions in postings.items())
            rows.append((term, postings_str))
        self._show("index", ["Term", "Postings"], rows)

        for key in ("raw_tf", "weighted_tf", "tfidf", "normalized"):
            rows = []
            for term, weights in self.model[key].items():
                rows.append((term, *[f"{weights.get(doc, 0.0):.4f}" for doc in doc_ids]))
            self._show(key, ["Term"] + doc_ids, rows)

        rows = []
        for term, idf in self.model["idf"].items():
            rows.append((term, str(self.model["df"][term]), f"{idf:.4f}"))
        self._show("idf", ["Term", "DF", "IDF"], rows)
        self.idf_caption.config(text=f"IDF = log10(N / DF), N = {len(self.model['lengths'])}")

        rows = []
        for doc, length in self.model["lengths"].items():
            rows.append((doc, f"{length:.4f}"))
        self._show("lengths", ["Document", "Length"], rows)

    def _reset_query(self, message="", clear_input=False):
        if clear_input:
            self.query_var.set("")
            self.combo.set("")
        self.query_msg.set(message)
        self.query_len_var.set("")
        for key, _caption, columns in QUERY_SECTIONS:
            self._show(key, columns, [])

    def search_query(self):
        if self.index is None:
            return
        query_text = self.query_var.get().strip()
        try:
            phrase_matches, matched_docs, query_terms = query.search(self.index, query_text)
        except ValueError as exc:
            self._reset_query(str(exc))
            return
        if not matched_docs:
            self._reset_query("No matching documents")
            return
        query_text = self.query_var.get().strip()
        try:
            phrase_matches, matched_docs, query_terms = query.search(self.index, query_text)
        except ValueError as exc:
            self._reset_query(str(exc))
            return
        if not matched_docs:
            self._reset_query("No matching documents")
            return
        self.query_msg.set("")
        rows = []
        for phrase, matches in phrase_matches.items():
            rows.append(("Phrase: " + phrase, "", ""))
            span = len(phrase.split())
            for doc in sorted(matches, key=natural_key):
                starts = matches[doc]
                rows.append((doc, ", ".join(map(str, starts)),
                             ", ".join(f"{p}-{p + span - 1}" for p in starts)))
        self._show("phrase", ["Document", "Start positions", "Token ranges"], rows)
        doc_set = lambda docs: "{" + ", ".join(sorted(docs, key=natural_key)) + "}"
        operators = re.findall(r"\b(?:AND NOT|AND|OR)\b", query_text)
        parts = [doc_set(m) for m in phrase_matches.values()]
        expression = parts[0]
        
        for op, part in zip(operators, parts[1:]):
            expression += f" {op} {part}"
        self._show("boolean", ["Set operation"], [(f"{expression} = {doc_set(matched_docs)}",)])
        weights, query_length = query.query_weights(query_terms, self.model["idf"])
        rows = []
        for term in sorted(query_terms, key=natural_key):
            wtf, tfidf, norm = weights[term]
            rows.append((term, f"{wtf:.4f}", f"{tfidf:.4f}", f"{norm:.4f}"))
        self._show("qvector", ["Term", "weighted TF", "TF-IDF", "normalised weight"], rows)
        self.query_len_var.set(f"Query vector length: {query_length:.4f}")
        ranked = query.rank(weights, self.model["normalized"], matched_docs)
        rows = []
        for place, (doc, similarity, products) in enumerate(ranked, start=1):
            rows.append((str(place), doc, *[f"{products.get(term, 0.0):.4f}" for term in query_terms], f"{similarity:.4f}"))
        self._show("ranking", ["Rank", "Document"] + query_terms + ["Similarity"], rows)


if __name__ == "__main__":
    root = tk.Tk()
    App(root)
    root.mainloop()
