"""Part B matrices: TF, DF/IDF, TF-IDF, vector lengths, normalisation."""

import json
import math

Matrix = dict[str, dict[str, float]]


def load_index(path):
    """
    Load an inverted index from a JSON file.

    Args:
        path (str): path to the JSON file, e.g. "index.json"

    Returns:
        dict: term -> {doc_id: list of positions}, e.g. {"cat": {"d1": [0, 4]}}
    """
    # Step 1: open the file at `path` for reading, using UTF-8 encoding (call it `file`)
    # Step 2: parse the whole file as JSON with `json.load(file)`
    # Step 3: return the parsed object (a dict of term -> {doc: positions})
    raise NotImplementedError("TODO: implement load_index")


def raw_tf(index):
    """
    Compute the raw term frequency of every term in every document.

    Args:
        index (dict): term -> {doc_id: list of positions}, e.g. {"cat": {"d1": [0, 4]}}

    Returns:
        dict: term -> {doc_id: int count}, e.g. {"cat": {"d1": 2}}
    """
    # Step 1: create an empty dict `tf` (term -> dict of doc -> count)
    # Step 2: loop over every (term, docs) pair in `index`
    #   Step 2a: create an empty inner dict for this term
    #   Step 2b: loop over every (doc, positions) pair in `docs`
    #     Step 2b-i: set inner[doc] = length of the `positions` list (the number of occurrences)
    #   Step 2c: store the inner dict as tf[term]
    # Step 3: return `tf`
    raise NotImplementedError("TODO: implement raw_tf")


def weighted_tf(tf):
    """
    Convert raw term counts into log-scaled weighted term frequencies.

    Args:
        tf (dict): term -> {doc_id: raw count}, e.g. {"cat": {"d1": 2}}

    Returns:
        dict: term -> {doc_id: float weight}, e.g. {"cat": {"d1": 1.30}}
    """
    # Step 1: create an empty dict `wtf` (same nested shape as `tf`)
    # Step 2: loop over every (term, docs) pair in `tf`
    #   Step 2a: create an empty inner dict for this term
    #   Step 2b: loop over every (doc, count) pair in `docs`
    #     Step 2b-i: if count > 0, the weight = 1 + log10(count)
    #     Step 2b-ii: otherwise (count is 0 or less), the weight = the integer 0
    #     Step 2b-iii: store the weight as inner[doc]
    #   Step 2c: store the inner dict as wtf[term]
    # Step 3: return `wtf`
    raise NotImplementedError("TODO: implement weighted_tf")


def df_idf(index):
    """
    Compute the document frequency and IDF of every term.

    Args:
        index (dict): term -> {doc_id: list of positions}, e.g. {"cat": {"d1": [0]}}

    Returns:
        dict: term -> (df, idf) tuple, e.g. {"cat": (1, 0.0)} for a term in 1 of 1 documents
    """
    # Step 1: build the set of all distinct document ids by looping over every term's docs in `index`
    #   (use a set comprehension over index.values() and each docs dict's keys)
    # Step 2: n = number of distinct document ids (the size of that set)
    # Step 3: create an empty dict `idf` (term -> (df, idf) tuple)
    # Step 4: loop over every (term, docs) pair in `index`
    #   Step 4a: df = number of documents containing the term = len(docs)
    #   Step 4b: idf = log10(n / df)  (df is never 0 here, because the term appears in at least one doc)
    #   Step 4c: store idf[term] = (df, idf)
    # Step 5: return `idf`
    raise NotImplementedError("TODO: implement df_idf")


def tf_idf(wtf, idf):
    """
    Multiply each weighted TF by the term's IDF to get TF-IDF weights.

    Args:
        wtf (dict): term -> {doc_id: weighted tf float}, e.g. {"cat": {"d1": 1.30}}
        idf (dict): term -> (df, idf) tuple, e.g. {"cat": (1, 0.48)}

    Returns:
        dict: term -> {doc_id: tf-idf float}, e.g. {"cat": {"d1": 0.62}}
    """
    # Step 1: create an empty dict `tfidf` (same nested shape as `wtf`)
    # Step 2: loop over every (term, docs) pair in `wtf`
    #   Step 2a: create an empty inner dict for this term
    #   Step 2b: loop over every (doc, weight) pair in `docs`
    #     Step 2b-i: take the IDF value from idf[term][1] (index 1 of the tuple; index 0 is df)
    #     Step 2b-ii: store inner[doc] = weight * idf value
    #   Step 2c: store the inner dict as tfidf[term]
    # Step 3: return `tfidf`
    raise NotImplementedError("TODO: implement tf_idf")


def doc_lengths(tfidf):
    """
    Compute the Euclidean length of each document vector over all its TF-IDF weights.

    Args:
        tfidf (dict): term -> {doc_id: tf-idf float}, e.g. {"cat": {"d1": 0.62}}

    Returns:
        dict: doc_id -> length float, e.g. {"d1": 0.62}
    """
    # Step 1: create an empty dict `sums` (doc_id -> running sum of squares, starts at 0.0)
    # Step 2: loop over every `docs` dict (the value) in `tfidf`
    #   Step 2a: loop over every (doc, weight) pair in `docs`
    #     Step 2a-i: add weight * weight to sums[doc]; if doc is not yet a key, start from 0.0
    # Step 3: create an empty dict `lengths` (doc_id -> float)
    # Step 4: loop over every (doc, total) pair in `sums`
    #   Step 4a: lengths[doc] = square root of total (use math.sqrt)
    # Step 5: return `lengths`
    raise NotImplementedError("TODO: implement doc_lengths")


def normalize(tfidf, lengths):
    """
    Divide every TF-IDF weight by the length of its document, producing unit-length vectors.

    Args:
        tfidf (dict): term -> {doc_id: tf-idf float}, e.g. {"cat": {"d1": 0.62}}
        lengths (dict): doc_id -> length float, e.g. {"d1": 0.62}

    Returns:
        dict: term -> {doc_id: normalised float}, e.g. {"cat": {"d1": 1.0}}
    """
    # Step 1: create an empty dict `normalized` (same nested shape as `tfidf`)
    # Step 2: loop over every (term, docs) pair in `tfidf`
    #   Step 2a: create an empty inner dict for this term
    #   Step 2b: loop over every (doc, weight) pair in `docs`
    #     Step 2b-i: inner[doc] = weight / lengths[doc]  (look up the document's length by its doc id)
    #   Step 2c: store the inner dict as normalized[term]
    # Step 3: return `normalized`
    raise NotImplementedError("TODO: implement normalize")
