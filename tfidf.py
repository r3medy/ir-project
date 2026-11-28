import json
import math

Matrix = dict[str, dict[str, float]]


def load_index(path):
    with open(path, "r", encoding="utf-8") as file:
        index = json.load(file)

    return index


def raw_tf(index):
    tf = {}

    for term, docs in index.items():
        inner = {}

        for doc, positions in docs.items():
            inner[doc] = len(positions)

        tf[term] = inner

    return tf


def weighted_tf(tf):
    wtf = {}

    for term, docs in tf.items():
        inner = {}

        for doc, count in docs.items():
            if count > 0:
                weight = 1 + math.log10(count)
            else:
                weight = 0

            inner[doc] = weight

        wtf[term] = inner

    return wtf


def df_idf(index):
    all_docs = {
        doc
        for docs in index.values()
        for doc in docs.keys()
    }

    n = len(all_docs)
    idf = {}

    for term, docs in index.items():
        df = len(docs)

        if n > 0 and df > 0:
            idf_value = math.log10(n / df)
        else:
            idf_value = 0.0

        idf[term] = (df, idf_value)

    return idf


def tf_idf(wtf, idf):
    tfidf = {}

    for term, docs in wtf.items():
        inner = {}

        for doc, weight in docs.items():
            idf_value = idf[term][1]
            inner[doc] = weight * idf_value

        tfidf[term] = inner

    return tfidf


def doc_lengths(tfidf):
    sums = {}

    for docs in tfidf.values():
        for doc, weight in docs.items():
            sums[doc] = sums.get(doc, 0.0) + weight * weight

    lengths = {}

    for doc, total in sums.items():
        lengths[doc] = math.sqrt(total)

    return lengths


def normalize(tfidf, lengths):
    normalized = {}

    for term, docs in tfidf.items():
        inner = {}

        for doc, weight in docs.items():
            if lengths.get(doc, 0) != 0:
                inner[doc] = weight / lengths[doc]
            else:
                inner[doc] = 0.0

        normalized[term] = inner

    return normalized


def compute(index):
    raw = raw_tf(index)
    wtf = weighted_tf(raw)
    idf = df_idf(index)
    tfidf = tf_idf(wtf, idf)
    lengths = doc_lengths(tfidf)

    df_values = {}
    idf_values = {}

    for term, (df, idf_value) in idf.items():
        df_values[term] = df
        idf_values[term] = idf_value

    return {
        "raw_tf": raw,
        "weighted_tf": wtf,
        "df": df_values,
        "idf": idf_values,
        "tfidf": tfidf,
        "lengths": lengths,
        "normalized": normalize(tfidf, lengths),
    }