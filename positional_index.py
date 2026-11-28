import json
import os
import re
import sys

from pyspark.sql import SparkSession

from reader import read_documents


def _natural_key(doc_id):

    parts = re.split(r"(\d+)", doc_id)   # "doc10" -> ["doc", "10", ""]
    key = []
    for part in parts:
        if part.isdigit():
            key.append(int(part))
        else:
            key.append(part)
    return key

def build_index(docs):


    spark = SparkSession.builder.master("local").appName("PositionalIndex").getOrCreate()
    try:
        rdd = spark.sparkContext.parallelize(list(docs.items()))

        def make_pairs(item):
            doc_id = item[0]
            text = item[1].lower()
            tokens = re.findall(r"\w+", text)
            result = []
            for position, term in enumerate(tokens, start=1):
                result.append((term, (doc_id, position)))
            return result

        pairs = rdd.flatMap(make_pairs)
        grouped = pairs.groupByKey().mapValues(list).collect()
    finally:
        spark.stop()

    index = {}
    for term, postings in grouped:
        by_doc = {}
        for doc_id, position in postings:
            if doc_id not in by_doc:
                by_doc[doc_id] = []
            by_doc[doc_id].append(position)

        inner = {}
        for doc_id in sorted(by_doc, key=_natural_key):
            inner[doc_id] = sorted(by_doc[doc_id])
        index[term] = inner

    final = {}
    for term in sorted(index):
        final[term] = index[term]
    return final

def format_index(index):

    lines = []
    for term in sorted(index):
        doc_texts = []
        for doc_id in sorted(index[term], key=_natural_key):
            positions = ", ".join(str(p) for p in index[term][doc_id])
            doc_texts.append(f"{doc_id}: {positions}")
        postings = "; ".join(doc_texts)
        lines.append(f"{term}  {postings}")
    return "\n".join(lines)

def main():

    data_dir = sys.argv[1] if len(sys.argv) > 1 else "data"
    docs, _ = read_documents(data_dir)
    index = build_index(docs)

    os.makedirs("output", exist_ok=True)
    with open(os.path.join("output", "positional_index.json"), "w", encoding="utf-8") as f:
        json.dump(index, f, indent=2)

    print(format_index(index))


if __name__ == "__main__":
    main()
