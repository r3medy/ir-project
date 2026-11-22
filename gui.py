"""Tkinter GUI for the healthcare IR project.

This module owns no ranking logic: it calls the functions in
``reader.py``, ``positional_index.py``, ``tfidf.py`` and ``query.py`` and only
formats their results for display.  Numbers are rounded to 4 decimals here,
at display time only.
"""

import json
import os
import re
import tkinter as tk
from tkinter import filedialog, messagebox, ttk

import positional_index
import query
import reader
import tfidf

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
OUTPUT_DIR = os.path.join(BASE_DIR, "output")
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "positional_index.json")

def natural_key(text):
    """
    Build a sort key so that "d2" sorts before "d10" (display ordering only).

    Args:
        text (str): a term or document ID, e.g. "d10"

    Returns:
        list: alternating text and int parts, e.g. ["d", 10, ""]
    """
    # Step 1: split `text` on every run of digits, keeping the digits
    #         (use re.split with the pattern r"(\d+)"), e.g. "d10" -> ["d", "10", ""]
    # Step 2: loop over each `part` in that split result, in order
    #   Step 2a: if part consists only of digits (part.isdigit()), convert it to int
    #   Step 2b: otherwise, convert it to lowercase text (part.lower())
    #   Step 2c: collect the converted value into a list
    # Step 3: return the list
    raise NotImplementedError("TODO: implement natural_key")


def fmt(value):
    """
    Format a number as a string with exactly 4 decimals (display only).

    Args:
        value (float): any number, e.g. 0.52345

    Returns:
        str: the number with 4 decimals, e.g. "0.5235"
    """
    # Step 1: format `value` with the pattern "{:.4f}" (4 digits after the point)
    # Step 2: return the formatted string
    raise NotImplementedError("TODO: implement fmt")


def count_text(value):
    """
    Show an occurrence count without a spurious ".0" ending.

    Args:
        value (int or float): a count, e.g. 3 or 3.0

    Returns:
        str: the count as plain text, e.g. "3"
    """
    # Step 1: check if `value` is a float AND it is a whole number (value.is_integer())
    #   Step 1a: if yes, convert it to int first, then to str, e.g. 3.0 -> "3"
    # Step 2: otherwise, convert `value` to str unchanged, e.g. 2.5 -> "2.5"
    # Step 3: return the string
    raise NotImplementedError("TODO: implement count_text")


class App:
    def __init__(self, root):
        """
        Create the application state and build the window.

        Args:
            root (tk.Tk): the main Tk window, e.g. tk.Tk()

        Returns:
            None (sets attributes on self and builds the UI)
        """
        # Step 1: store `root` as self.root
        # Step 2: set the window title of self.root to
        #         "IR Healthcare - Positional Index and TF-IDF Ranking"
        # Step 3: create the dataset state, all set to empty (no import yet):
        #   Step 3a: self.docs = None (dict doc_id -> text, filled after import)
        #   Step 3b: self.skipped = [] (list of (file_name, reason) tuples)
        #   Step 3c: self.file_names = {} (dict doc_id -> real file name)
        #   Step 3d: self.index = None (positional index dict: term -> {doc: [positions]})
        #   Step 3e: self.raw_tf = None
        #   Step 3f: self.weighted_tf = None
        #   Step 3g: self.dfidf = None (dict term -> (df, idf))
        #   Step 3h: self.tfidf = None
        #   Step 3i: self.lengths = None (dict doc_id -> vector length)
        #   Step 3j: self.normalized = None
        #   Step 3k: self.last_result = None (tuple of last query result)
        # Step 4: create Tk string variables (tk.StringVar):
        #   Step 4a: self.status_var = StringVar with initial value "No folder imported"
        #   Step 4b: self.query_var = StringVar with initial value ""
        #   Step 4c: self.query_msg = StringVar with initial value ""
        #   Step 4d: self.query_len_var = StringVar with initial value ""
        # Step 5: create empty dicts for the Treeview tables:
        #   Step 5a: self.matrix_trees = {} (table key -> ttk.Treeview)
        #   Step 5b: self.query_trees = {} (query section key -> ttk.Treeview)
        # Step 6: call self._build_ui() to create all widgets
        raise NotImplementedError("TODO: implement App.__init__")

    # ------------------------------------------------------------------ UI

    def _build_ui(self):
        """
        Create the top toolbar, the notebook with all tabs, and the query tab.

        Args:
            None (uses self.root and the App attributes)

        Returns:
            None (widgets are created and packed into self.root)
        """
        # Step 1: create a ttk.Frame called `top` inside self.root with padding=6
        # Step 2: pack `top` at the TOP side, filling horizontally (fill X)
        # Step 3: create a ttk.Button in `top`:
        #   text "Import folder...", command = self.import_folder
        #   pack it on the LEFT side
        # Step 4: create a ttk.Label in `top` with textvariable = self.status_var
        #   pack it on the LEFT side with horizontal padding padx=12
        # Step 5: create a ttk.Notebook called self.notebook inside self.root
        #   pack it TOP, fill BOTH, expand=True
        # Step 6: define the list `matrix_tabs` of tuples (tab title, key, caption):
        #   ("Documents", None, "")
        #   ("Positional Index", None, "Positions count from 1")
        #   ("Raw TF", "raw_tf", "Number of occurrences")
        #   ("Weighted TF", "weighted_tf", "1 + log10(TF)")
        #   ("DF / IDF", "dfidf", "IDF = log10(N / DF)")
        #   ("TF-IDF", "tfidf", "weighted TF x IDF")
        #   ("Vector Lengths", "lengths", "sqrt(sum of squared TF-IDF)")
        #   ("Normalised TF-IDF", "normalized", "TF-IDF / vector length")
        # Step 7: loop over each (name, key, caption) in `matrix_tabs`
        #   Step 7a: create a ttk.Frame called `page` (parent = self.notebook)
        #   Step 7b: add `page` to self.notebook with tab text = name
        #   Step 7c: if caption is not empty:
        #     Step 7c-i: create a ttk.Label `caption_label` in `page` with text = caption
        #     Step 7c-ii: pack it TOP, fill X, padx=6, pady=(6, 0)
        #     Step 7c-iii: if key == "dfidf", save the label as self.dfidf_caption
        #   Step 7d: call self._make_table(page, height=12) -> returns (table_frame, tree)
        #   Step 7e: pack table_frame TOP, fill BOTH, expand=True, padx=6, pady=6
        #   Step 7f: store the tree:
        #     if key is not empty -> self.matrix_trees[key] = tree
        #     else              -> self.matrix_trees[name] = tree
        # Step 8: call self._build_query_tab() to build the Query tab
        raise NotImplementedError("TODO: implement App._build_ui")

    def _make_table(self, parent, height=8):
        """
        Create a Treeview with a vertical and a horizontal scrollbar.

        Args:
            parent (tk widget): the widget to put the table into, e.g. a ttk.Frame
            height (int): number of visible rows, e.g. 12 (default 8)

        Returns:
            tuple: (frame, tree) where frame is a ttk.Frame holding everything,
                   and tree is the ttk.Treeview, e.g. (<Frame>, <Treeview>)
        """
        # Step 1: create a ttk.Frame called `frame` inside `parent`
        # Step 2: create a ttk.Treeview `tree` inside `frame`:
        #   show="headings" (no tree column on the left), height = height
        # Step 3: create a vertical ttk.Scrollbar `vsb` in `frame`:
        #   orient = VERTICAL, command = tree.yview
        # Step 4: create a horizontal ttk.Scrollbar `hsb` in `frame`:
        #   orient = HORIZONTAL, command = tree.xview
        # Step 5: connect the scrollbars to the tree:
        #   tree's yscrollcommand = vsb.set, xscrollcommand = hsb.set
        # Step 6: place the widgets in a grid inside `frame`:
        #   tree at row 0, column 0, sticky "nsew"
        #   vsb at row 0, column 1, sticky "ns"
        #   hsb at row 1, column 0, sticky "ew"
        # Step 7: make column 0 and row 0 of `frame` grow with weight=1
        # Step 8: return (frame, tree)
        raise NotImplementedError("TODO: implement App._make_table")

    def _build_query_tab(self):
        """
        Build the Query tab: input row, search/clear buttons, four result tables.

        Args:
            None (uses self.notebook, self.query_var, self.query_msg, self.query_len_var)

        Returns:
            None (widgets are created; query tables are stored in self.query_trees)
        """
        # Step 1: create a ttk.Frame `page` (parent = self.notebook)
        # Step 2: add `page` to self.notebook with tab text "Query"
        # Step 3: create a ttk.Frame `controls` in `page` with padding=(6, 6, 6, 0)
        # Step 4: pack `controls` TOP, fill X
        # Step 5: create a ttk.Label "Query:" in `controls`, pack LEFT
        # Step 6: create a ttk.Entry in `controls`:
        #   textvariable = self.query_var, width = 40
        #   pack LEFT with padx=4
        # Step 7: create a readonly ttk.Combobox self.combo in `controls`:
        #   state "readonly", width 40; pack LEFT with padx=4
        # Step 8: bind the Combobox event "<<ComboboxSelected>>" to self._on_combo
        # Step 9: create a ttk.Button self.search_button in `controls`:
        #   text "Search", command = self.search_query, state = DISABLED
        #   (disabled until a folder is imported); pack LEFT with padx=4
        # Step 10: create a ttk.Button "Clear" in `controls`:
        #   command = self._clear_query; pack LEFT with padx=4
        # Step 11: create a ttk.Label in `page` with textvariable = self.query_msg
        #   pack TOP, fill X, padx=6 (error / "no match" messages go here)
        # Step 12: define the list `sections` of (key, caption) tuples:
        #   ("phrase", "Phrase matches: Document, start positions, token ranges")
        #   ("boolean", "Boolean result")
        #   ("qvector", "Query vector: term, weighted TF, TF-IDF, normalised weight")
        #   ("ranking", "Similarity and ranking")
        # Step 13: create a ttk.Frame `holder` in `page`, pack TOP, fill BOTH, expand=True
        # Step 14: loop over each (key, caption) in `sections`:
        #   Step 14a: create a ttk.Frame `section` in `holder`, pack TOP, fill BOTH,
        #             expand=True, padx=6, pady=3
        #   Step 14b: create a ttk.Label with text = caption in `section`, pack TOP, fill X
        #   Step 14c: call self._make_table(section, height=5) -> (table_frame, tree)
        #   Step 14d: pack table_frame TOP, fill BOTH, expand=True
        #   Step 14e: store self.query_trees[key] = tree
        # Step 15: create a ttk.Label in `page` with textvariable = self.query_len_var
        #   pack TOP, fill X, padx=6, pady=(0, 6) (shows "Query vector length: ...")
        # Step 16: call self._reset_query_tables() to clear all query tables
        raise NotImplementedError("TODO: implement App._build_query_tab")

    def _on_combo(self, _event=None):
        """
        Copy the phrase picked in the Combobox into the query text box.

        Args:
            _event (tk.Event or None): the Tk event; not used, e.g. None

        Returns:
            None (sets self.query_var)
        """
        # Step 1: read the current text of self.combo (combo.get())
        # Step 2: set self.query_var to that text
        raise NotImplementedError("TODO: implement App._on_combo")

    @staticmethod
    def _set_columns(tree, columns):
        """
        Reset a Treeview to the given column headings and widths.

        Args:
            tree (ttk.Treeview): the table to change, e.g. self.matrix_trees["raw_tf"]
            columns (list of str): column titles, e.g. ["Term", "d1", "d2"]

        Returns:
            None (the table is cleared and its columns are replaced)
        """
        # Step 1: delete all existing rows of `tree` (pass tree.get_children() to tree.delete)
        # Step 2: set tree["columns"] to a tuple made from `columns`
        # Step 3: loop over (index, col) pairs of `columns` using enumerate
        #   Step 3a: choose the column width:
        #     if col is "Set operation" or "Extracted text" -> width 620
        #     else if index == 0 (first column)            -> width 180
        #     else                                          -> width 110
        #   Step 3b: set the heading text of `col` to `col` (tree.heading)
        #   Step 3c: set the column `col` with width=width, anchor = LEFT (tk.W), stretch=True
        raise NotImplementedError("TODO: implement App._set_columns")

    @staticmethod
    def _fill_rows(tree, rows):
        """
        Replace all rows of a Treeview with new rows.

        Args:
            tree (ttk.Treeview): the table to fill
            rows (list of tuples): one tuple per row, e.g. [("cat", "3")]

        Returns:
            None (the table shows the new rows)
        """
        # Step 1: delete all existing rows of `tree`
        # Step 2: loop over each `row` in `rows`
        #   Step 2a: insert it at the end: tree.insert("", tk.END, values=tuple(row))
        raise NotImplementedError("TODO: implement App._fill_rows")

    # -------------------------------------------------------------- import

    def import_folder(self):
        """
        Ask for a folder, read and index all documents, and fill every tab.

        Nothing is stored unless the whole import succeeds, so an error keeps
        the previous dataset.

        Args:
            None (the folder is chosen by the user in a dialog)

        Returns:
            None (updates self.* state, the tables, and self.status_var)
        """
        # Step 1: open a folder picker with filedialog.askdirectory
        #         (parent = self.root, title "Select documents folder"); store as `folder`
        # Step 2: if the user cancelled (folder is empty), stop and return
        # Step 3: start a try block (everything here may fail):
        #   Step 3a: call reader.read_documents(folder) from reader.py
        #            -> returns (docs, skipped); docs = dict doc_id -> text,
        #               skipped = list of (file_name, reason)
        #   Step 3b: call positional_index.build_index(docs) from positional_index.py
        #            -> store as `index` (dict term -> {doc: [positions]})
        #   Step 3c: create the output folder OUTPUT_DIR if missing (os.makedirs, exist_ok=True)
        #   Step 3d: open OUTPUT_PATH for writing with encoding utf-8, as `handle`
        #            and write `index` to it as JSON (json.dump, indent=2, ensure_ascii=False)
        #   Step 3e: call tfidf.load_index(OUTPUT_PATH) from tfidf.py -> store as `loaded`
        #   Step 3f: call tfidf.raw_tf(loaded) -> store as `raw_tf`
        #   Step 3g: call tfidf.weighted_tf(raw_tf) -> store as `weighted_tf`
        #   Step 3h: call tfidf.df_idf(loaded) -> store as `dfidf`
        #   Step 3i: call tfidf.tf_idf(weighted_tf, dfidf) -> store as `tfidf_matrix`
        #   Step 3j: call tfidf.doc_lengths(tfidf_matrix) -> store as `lengths`
        #   Step 3k: call tfidf.normalize(tfidf_matrix, lengths) -> store as `normalized`
        # Step 4: except ValueError as exc:
        #   show an error box: messagebox.showerror("Import failed", str(exc), parent=self.root)
        #   then return (keep previous dataset)
        # Step 5: except any other Exception as exc:
        #   do the same error box and return (keep the previous dataset)
        # Step 6: (only reached on success) store everything on self:
        #   self.docs = docs, self.skipped = skipped
        #   self.file_names = self._map_file_names(folder, docs)
        #   self.index = loaded, self.raw_tf, self.weighted_tf, self.dfidf
        #   self.tfidf = tfidf_matrix, self.lengths, self.normalized
        #   self.last_result = None
        # Step 7: set the phrase list of the Combobox:
        #   self.combo.config(values=query.biword_phrases(loaded)) (from query.py)
        # Step 8: call self._fill_all_tabs() to fill every table
        # Step 9: call self._clear_query() to empty the query inputs
        # Step 10: enable the Search button: self.search_button.config(state=NORMAL)
        # Step 11: get the folder's short name: os.path.basename(os.path.normpath(folder))
        # Step 12: set self.status_var to the text:
        #   "Folder: <folder name> | Documents indexed: <len(docs)> | Files skipped: <len(skipped)>"
        raise NotImplementedError("TODO: implement App.import_folder")

    @staticmethod
    def _map_file_names(folder, docs):
        """
        Map each document ID to its real file name (display only).

        Args:
            folder (str): path of the imported folder, e.g. "C:/data/docs"
            docs (dict): doc_id -> text, e.g. {"d1": "some text"}

        Returns:
            dict: doc_id -> file name, e.g. {"d1": "d1.txt"}
        """
        # Step 1: create an empty dict `names` (doc_id -> file name)
        # Step 2: try to list the entries of `folder` (os.listdir) into `entries`
        #   Step 2a: if an OSError happens (folder unreadable), set entries = empty list
        # Step 3: loop over each `name` in `entries`
        #   Step 3a: build the full path os.path.join(folder, name)
        #   Step 3b: if that path is a file (os.path.isfile):
        #     Step 3b-i: stem = file name without extension (os.path.splitext(name)[0])
        #     Step 3b-ii: if stem is a key in `docs`, set names[stem] = name
        # Step 4: return `names`
        raise NotImplementedError("TODO: implement App._map_file_names")

    # --------------------------------------------------------------- tables

    def _fill_all_tabs(self):
        """
        Fill all matrix tabs in order, using the data stored on self.

        Args:
            None (uses self.docs, self.index, self.raw_tf, etc.)

        Returns:
            None (every matrix table is refreshed)
        """
        # Step 1: call self._fill_documents()
        # Step 2: call self._fill_positional_index()
        # Step 3: call self._fill_matrix("raw_tf", self.raw_tf)
        # Step 4: call self._fill_matrix("weighted_tf", self.weighted_tf)
        # Step 5: call self._fill_dfidf()
        # Step 6: call self._fill_matrix("tfidf", self.tfidf)
        # Step 7: call self._fill_lengths()
        # Step 8: call self._fill_matrix("normalized", self.normalized)
        raise NotImplementedError("TODO: implement App._fill_all_tabs")

    def _fill_documents(self):
        """
        Fill the Documents tab with one row per document, then the skipped files.

        Args:
            None (uses self.docs, self.index, self.file_names, self.skipped)

        Returns:
            None (the "Documents" table is filled)
        """
        # Step 1: get the tree self.matrix_trees["Documents"] into `tree`
        # Step 2: set its columns to ["Doc ID", "File name", "Extracted text", "Word count"]
        # Step 3: create an empty list `rows`
        # Step 4: loop over each `doc` in sorted(self.docs) using natural_key as sort key
        #   Step 4a: word count = total number of token positions of this doc:
        #     loop over each `term` in self.index, get self.index[term].get(doc, [])
        #     (empty list if the doc is missing), take len() of each, and add all up
        #     (a token gives one posting position, so this equals the word count)
        #   Step 4b: file name = self.file_names.get(doc, doc) (fall back to the doc ID)
        #   Step 4c: text = self.docs[doc]
        #   Step 4d: append the tuple (doc, file name, text, count_text(word count)) to `rows`
        # Step 5: append a separator row ("", "Skipped files", "", "") to `rows`
        # Step 6: loop over each (file_name, reason) in self.skipped
        #   Step 6a: append the tuple ("", file_name, reason, "") to `rows`
        # Step 7: call self._fill_rows(tree, rows)
        raise NotImplementedError("TODO: implement App._fill_documents")

    def _fill_positional_index(self):
        """
        Fill the Positional Index tab: one row per term with its postings.

        Args:
            None (uses self.index)

        Returns:
            None (the "Positional Index" table is filled)
        """
        # Step 1: get the tree self.matrix_trees["Positional Index"] into `tree`
        # Step 2: set its columns to ["Term", "Postings"]
        # Step 3: create an empty list `rows`
        # Step 4: loop over each `term` in sorted(self.index) using natural_key
        #   Step 4a: create an empty list `parts`
        #   Step 4b: loop over each `doc` in sorted(self.index[term]) using natural_key
        #     Step 4b-i: build `positions` = the positions as text joined with ", "
        #                (str(p) for each p in self.index[term][doc])
        #     Step 4b-ii: append the text "<doc>: <positions>" to `parts`
        #   Step 4c: join `parts` with "; " and append (term, that text) to `rows`
        # Step 5: call self._fill_rows(tree, rows)
        raise NotImplementedError("TODO: implement App._fill_positional_index")

    def _fill_matrix(self, key, matrix):
        """
        Fill one term-by-document matrix table (Raw TF, TF-IDF, ...).

        Args:
            key (str): tab key, e.g. "raw_tf" (used to find the tree)
            matrix (dict): term -> {doc_id: float}, e.g. {"cat": {"d1": 2.0}}

        Returns:
            None (the table for `key` is filled)
        """
        # Step 1: get the tree self.matrix_trees[key] into `tree`
        # Step 2: make `docs` = sorted list of doc IDs from self.lengths (natural_key)
        # Step 3: set tree columns to ["Term"] + docs
        # Step 4: create an empty list `rows`
        # Step 5: loop over each `term` in sorted(matrix) using natural_key
        #   Step 5a: build a tuple starting with `term`, then for each `doc` in docs:
        #     the value matrix[term].get(doc, 0.0), formatted with fmt() (0.0 if missing)
        #   Step 5b: append that tuple to `rows`
        # Step 6: call self._fill_rows(tree, rows)
        raise NotImplementedError("TODO: implement App._fill_matrix")

    def _fill_dfidf(self):
        """
        Fill the DF / IDF tab and update its caption with N (number of documents).

        Args:
            None (uses self.dfidf and self.lengths)

        Returns:
            None (table filled, self.dfidf_caption text updated)
        """
        # Step 1: get the tree self.matrix_trees["dfidf"] into `tree`
        # Step 2: set its columns to ["Term", "DF", "IDF"]
        # Step 3: create an empty list `rows`
        # Step 4: loop over each `term` in sorted(self.dfidf) using natural_key
        #   Step 4a: unpack self.dfidf[term] into `df` and `idf`
        #   Step 4b: append (term, count_text(df), fmt(idf)) to `rows`
        # Step 5: call self._fill_rows(tree, rows)
        # Step 6: set the text of self.dfidf_caption to
        #         "IDF = log10(N / DF), N = <number of documents>"
        #         (N = len(self.lengths))
        raise NotImplementedError("TODO: implement App._fill_dfidf")

    def _fill_lengths(self):
        """
        Fill the Vector Lengths tab: one row per document.

        Args:
            None (uses self.lengths)

        Returns:
            None (the "lengths" table is filled)
        """
        # Step 1: get the tree self.matrix_trees["lengths"] into `tree`
        # Step 2: set its columns to ["Document", "Length"]
        # Step 3: loop over each `doc` in sorted(self.lengths) using natural_key,
        #         and build rows of (doc, fmt(self.lengths[doc]))
        # Step 4: call self._fill_rows(tree, rows)
        raise NotImplementedError("TODO: implement App._fill_lengths")

    # ---------------------------------------------------------------- query

    def _reset_query_tables(self):
        """
        Empty all four query tables and set their empty column headings.

        Args:
            None (uses self.query_trees)

        Returns:
            None (tables reset, self.query_len_var cleared)
        """
        # Step 1: call self._set_columns on self.query_trees["phrase"]
        #         with ["Document", "Start positions", "Token ranges"]
        # Step 2: call self._set_columns on self.query_trees["boolean"]
        #         with ["Set operation"]
        # Step 3: call self._set_columns on self.query_trees["qvector"]
        #         with ["Term", "weighted TF", "TF-IDF", "normalised weight"]
        # Step 4: call self._set_columns on self.query_trees["ranking"]
        #         with ["Rank", "Document", "Similarity"]
        # Step 5: set self.query_len_var to ""
        raise NotImplementedError("TODO: implement App._reset_query_tables")

    def _clear_query(self):
        """
        Clear the query input, the phrase picker, the message and the results.

        Args:
            None

        Returns:
            None (all query widgets and state are reset)
        """
        # Step 1: set self.query_var to ""
        # Step 2: set the Combobox self.combo to ""
        # Step 3: set self.query_msg to ""
        # Step 4: set self.last_result to None
        # Step 5: call self._reset_query_tables()
        raise NotImplementedError("TODO: implement App._clear_query")

    def search_query(self):
        """
        Run the query typed by the user and show the results in the Query tab.

        Args:
            None (reads the text from self.query_var)

        Returns:
            None (results or a message are shown in the Query tab)
        """
        # Step 1: if self.index is None (no folder imported yet), return
        # Step 2: read self.query_var, strip spaces at both ends -> `query_text`
        # Step 3: start a try block:
        #   Step 3a: call query.search(self.index, query_text) from query.py
        #            -> returns (phrase_matches, matched_docs, query_terms)
        # Step 4: except ValueError as exc (bad query text):
        #   Step 4a: set self.query_msg to str(exc)
        #   Step 4b: set self.last_result to None
        #   Step 4c: call self._reset_query_tables()
        #   Step 4d: return
        # Step 5: if matched_docs is empty:
        #   Step 5a: set self.query_msg to "No matching documents"
        #   Step 5b: set self.last_result to None
        #   Step 5c: call self._reset_query_tables()
        #   Step 5d: return
        # Step 6: set self.query_msg to "" (clear old message)
        # Step 7: store self.last_result = (phrase_matches, matched_docs, query_terms)
        # Step 8: call self._fill_query(phrase_matches, matched_docs, query_terms, query_text)
        raise NotImplementedError("TODO: implement App.search_query")

    def _fill_query(self, phrase_matches, matched_docs, query_terms,
                    query_text):
        """
        Fill the four query tables: phrases, boolean set, query vector, ranking.

        Args:
            phrase_matches (dict): phrase -> {doc_id: [start positions]},
                e.g. {"heart attack": {"d1": [4, 12]}}
            matched_docs (set or list): IDs of matching docs, e.g. {"d1", "d3"}
            query_terms (list of str): the query's terms, e.g. ["heart", "attack"]
            query_text (str): the text the user typed, e.g. "heart attack AND fever"

        Returns:
            None (the four query tables and self.query_len_var are filled)
        """
        # --- Phrase matches table: one labelled block per phrase of the query
        # Step 1: create an empty list `phrase_rows`
        # Step 2: loop over each (phrase, matches) pair in phrase_matches
        #   Step 2a: append the header row ("Phrase: " + phrase, "", "")
        #   Step 2b: span = number of words in phrase (len(phrase.split()))
        #   Step 2c: loop over each `doc` in sorted(matches) using natural_key
        #     Step 2c-i: starts = matches[doc] (list of start positions)
        #     Step 2c-ii: ranges = for each start p, the text "p-(p + span - 1)",
        #                 joined with ", "
        #     Step 2c-iii: append (doc, starts as text joined with ", ", ranges)
        # Step 3: set columns of self.query_trees["phrase"] to
        #         ["Document", "Start positions", "Token ranges"]
        # Step 4: call self._fill_rows on self.query_trees["phrase"] with phrase_rows
        #
        # --- Boolean result: the set operation written out
        # Step 5: define a small helper `doc_set(docs)` (describe only, not code):
        #         it returns the text "{" + doc IDs sorted with natural_key,
        #         joined with ", " + "}", e.g. "{d1, d3}"
        # Step 6: find the operators in query_text, in order, with the regex
        #         r"\b(?:AND NOT|AND|OR)\b" (re.findall) -> `operators` list
        # Step 7: make `parts` = doc_set(matches) for each matches in phrase_matches.values()
        # Step 8: start `expression` with parts[0]
        # Step 9: loop over (operator, part) pairs from zip(operators, parts[1:]):
        #   Step 9a: expression = expression + " " + operator + " " + part
        # Step 10: build `line` = "<expression> = <doc_set(matched_docs)>"
        # Step 11: set columns of self.query_trees["boolean"] to ["Set operation"]
        # Step 12: call self._fill_rows on self.query_trees["boolean"] with [(line,)]
        #
        # --- Query vector, plus its length under the table
        # Step 13: call query.query_weights(query_terms, self.dfidf) from query.py
        #          -> returns (weights, query_length)
        #          weights: term -> (weighted_tf, tfidf, normalised weight)
        # Step 14: set columns of self.query_trees["qvector"] to
        #          ["Term", "weighted TF", "TF-IDF", "normalised weight"]
        # Step 15: create an empty list `qrows`
        # Step 16: loop over each `term` in sorted(query_terms) using natural_key
        #   Step 16a: unpack weights[term] into wtf, tfidf, norm
        #   Step 16b: append (term, fmt(wtf), fmt(tfidf), fmt(norm)) to `qrows`
        # Step 17: call self._fill_rows on self.query_trees["qvector"] with qrows
        # Step 18: set self.query_len_var to "Query vector length: <fmt(query_length)>"
        #
        # --- Similarity and ranking: one column of products per query term
        # Step 19: call query.rank(weights, self.normalized, matched_docs) from query.py
        #          -> returns `ranked`, a list of (doc, similarity, products) tuples
        #          products: term -> product value for that doc
        # Step 20: build `columns` = ["Rank", "Document"] + the query terms + ["Similarity"]
        # Step 21: set columns of self.query_trees["ranking"] to `columns`
        # Step 22: create an empty list `rrows`
        # Step 23: loop over (place, (doc, similarity, products)) pairs in ranked,
        #          with place counting from 1 (enumerate start=1)
        #   Step 23a: build a row tuple:
        #     (count_text(place), doc)
        #     + for each term in query_terms: fmt(products.get(term, 0.0))
        #     + (fmt(similarity),)
        #   Step 23b: append that row to `rrows`
        # Step 24: call self._fill_rows on self.query_trees["ranking"] with rrows
        raise NotImplementedError("TODO: implement App._fill_query")


def main():
    """
    Start the application: create the Tk window, the App, and the event loop.

    Args:
        None

    Returns:
        None (blocks until the window is closed)
    """
    # Step 1: create the main window: root = tk.Tk()
    # Step 2: create the application: App(root)
    # Step 3: start the Tk event loop: root.mainloop()
    raise NotImplementedError("TODO: implement main")


if __name__ == "__main__":
    # Step 1: call main() to start the application
    pass
