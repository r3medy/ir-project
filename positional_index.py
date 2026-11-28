"""Part A indexing: build a positional index of the documents with Spark."""

import json
import os
import re
import sys

from pyspark.sql import SparkSession

from reader import natural_key, read_documents


def build_index(docs):
    """
    Build a positional index: term -> {doc -> [positions]}, positions counting from 1.

    Terms and documents are in natural order ("d2" before "d10"), positions ascending.
    """
    spark = SparkSession.builder.master("local").appName("PositionalIndex").getOrCreate()
    try:
        def make_pairs(item):
            doc_id, text = item
            tokens = re.findall(r"\w+", text.lower())
            return [(term, (doc_id, position)) for position, term in enumerate(tokens, start=1)]

        rdd = spark.sparkContext.parallelize(list(docs.items()))
        grouped = rdd.flatMap(make_pairs).groupByKey().mapValues(list).collect()
    finally:
        spark.stop()

    index = {}
    for term, postings in sorted(grouped, key=lambda item: natural_key(item[0])):
        by_doc = {}
        for doc_id, position in sorted(postings, key=lambda p: (natural_key(p[0]), p[1])):
            by_doc.setdefault(doc_id, []).append(position)
        index[term] = by_doc
    return index


def main():
    data_dir = sys.argv[1] if len(sys.argv) > 1 else "data"
    docs, _, _ = read_documents(data_dir)
    index = build_index(docs)

    os.makedirs("output", exist_ok=True)
    with open(os.path.join("output", "positional_index.json"), "w", encoding="utf-8") as f:
        json.dump(index, f, indent=2)

    for term, postings in index.items():
        text = "; ".join(f"{doc}: {', '.join(map(str, positions))}" for doc, positions in postings.items())
        print(f"{term}  {text}")


if __name__ == "__main__":
    main()
