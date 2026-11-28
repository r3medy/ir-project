"""Part A weighting: every TF-IDF table, computed from a positional index."""

import math


def compute(index):
    """
    Compute all TF-IDF tables from a positional index in one pass.

    Args:
        index (dict): term -> {doc -> [positions]}, e.g. {"cat": {"d1": [1, 5]}}

    Returns:
        dict with the keys:
            "raw_tf":      term -> {doc -> count}
            "weighted_tf": term -> {doc -> 1 + log10(count)}
            "df":          term -> number of docs containing the term
            "idf":         term -> log10(N / df)
            "tfidf":       term -> {doc -> weighted_tf * idf}
            "lengths":     doc  -> sqrt(sum of squared tf-idf)
            "normalized":  term -> {doc -> tfidf / length}
        Terms keep the order of `index`.
    """
    n = len({doc for postings in index.values() for doc in postings})

    raw_tf, weighted_tf, df, idf, tfidf = {}, {}, {}, {}, {}
    for term, postings in index.items():
        df[term] = len(postings)
        idf[term] = math.log10(n / df[term])
        raw_tf[term] = {doc: len(positions) for doc, positions in postings.items()}
        weighted_tf[term] = {doc: 1 + math.log10(count) for doc, count in raw_tf[term].items()}
        tfidf[term] = {doc: weight * idf[term] for doc, weight in weighted_tf[term].items()}

    squares = {}
    for weights in tfidf.values():
        for doc, weight in weights.items():
            squares[doc] = squares.get(doc, 0.0) + weight * weight
    lengths = {doc: math.sqrt(total) for doc, total in squares.items()}

    normalized = {}
    for term, weights in tfidf.items():
        normalized[term] = {
            doc: weight / lengths[doc] if lengths[doc] else 0.0
            for doc, weight in weights.items()
        }

    return {
        "raw_tf": raw_tf,
        "weighted_tf": weighted_tf,
        "df": df,
        "idf": idf,
        "tfidf": tfidf,
        "lengths": lengths,
        "normalized": normalized,
    }
