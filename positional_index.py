"""Part A: build the positional index with Spark."""

import json
import os
import re
import sys

from pyspark.sql import SparkSession

from reader import read_documents


def _natural_key(doc_id):
    """
    Build a sort key for a document id so that "doc2" sorts before "doc10".

    Args:
        doc_id (str): document id, e.g. "doc10"

    Returns:
        list: alternating text and int parts, e.g. ["doc", 10, ""]
    """
    # Step 1: split `doc_id` with the regex r"(\d+)" using re.split, which keeps the digit groups in the result list
    # Step 2: loop over every `part` in that list
    #   Step 2a: if `part` consists only of digits (part.isdigit() is True), convert it to an int
    #   Step 2b: otherwise keep `part` as a str (it is text)
    #   Step 2c: collect the converted value into a new list
    # Step 3: return the new list
    raise NotImplementedError("TODO: implement _natural_key")


def build_index(docs):
    """
    Build a positional inverted index (term -> doc -> sorted positions) using a local Spark job.

    Args:
        docs (dict): doc_id -> document text, e.g. {"doc1": "Cat sat. Cat ran."}

    Returns:
        dict: term -> {doc_id -> [positions]}, terms sorted alphabetically and doc ids sorted naturally,
              e.g. {"cat": {"doc1": [1, 3]}, "ran": {"doc1": [4]}, "sat": {"doc1": [2]}}
              (positions start at 1 and count every token in the document)
    """
    # Step 1: create a local SparkSession with master "local" and app name "PositionalIndex" (use getOrCreate)
    # Step 2: start a try block (so Spark is always stopped at the end)
    #   Step 2a: turn `docs` into a list of (doc_id, text) pairs using docs.items(), then distribute it
    #            with spark.sparkContext.parallelize(...) and call the result `rdd`
    #   Step 2b: apply flatMap to `rdd` with a per-item function `item` where item = (doc_id, text):
    #            - lowercase the text (item[1].lower())
    #            - find every word token with re.findall(r"\w+", text)
    #            - enumerate the tokens with positions starting at 1 (start=1)
    #            - for each (position, term) emit the pair (term, (doc_id, position))
    #            - the result is a flat stream of (term, (doc_id, position)) pairs; call it `pairs`
    #   Step 2c: call groupByKey() on `pairs`, then mapValues(list) so each term maps to a list of
    #            (doc_id, position) tuples, then call collect() to bring the results to the driver as `grouped`
    # Step 3: in the finally block, always call spark.stop()
    # Step 4: create an empty dict called `index` (term -> {doc_id -> [positions]})
    # Step 5: loop over every (term, postings) pair in `grouped`
    #   Step 5a: create an empty dict called `by_doc` (doc_id -> list of positions)
    #   Step 5b: loop over every (doc_id, position) pair in `postings`
    #            - get the list for doc_id from `by_doc`, creating an empty list if it is missing,
    #              then append `position` to that list
    #   Step 5c: build the inner dict for this term: loop over doc_ids of `by_doc`, sorted with
    #            key=_natural_key, and for each doc_id store sorted(by_doc[doc_id]) (positions ascending)
    #   Step 5d: store the inner dict as index[term]
    # Step 6: build the final dict by looping over the terms of `index` sorted alphabetically,
    #         mapping each term to index[term]
    # Step 7: return the final dict
    raise NotImplementedError("TODO: implement build_index")


def format_index(index):
    """
    Turn the index into printable text, one line per term.

    Args:
        index (dict): term -> {doc_id -> [positions]}, e.g. {"cat": {"doc1": [1, 3], "doc2": [5]}}

    Returns:
        str: one line per term, e.g. "cat  doc1: 1, 3; doc2: 5" (terms alphabetical, docs naturally sorted)
    """
    # Step 1: create an empty list called `lines` (will hold one string per term)
    # Step 2: loop over every term in `index`, sorted alphabetically
    #   Step 2a: create the `postings` string:
    #            - loop over every doc_id of index[term], sorted with key=_natural_key
    #            - for each doc_id build the text "<doc_id>: <p1>, <p2>, ..." (positions joined with ", " after converting each to str)
    #            - join all these doc texts with "; " into one string
    #   Step 2b: build the line as "<term>  <postings>" (term, then exactly two spaces, then postings)
    #   Step 2c: append the line to `lines`
    # Step 3: join `lines` with "\n" (newline) and return the resulting string
    raise NotImplementedError("TODO: implement format_index")


def main():
    """
    Command-line entry point: read documents, build the index, save it as JSON, and print it.

    Args:
        None (the data folder comes from the first command-line argument, default "data",
        e.g. `python positional_index.py data`)

    Returns:
        None (writes output/positional_index.json and prints the formatted index)
    """
    # Step 1: read the data folder path: use sys.argv[1] if more than one argument was given, else "data"
    # Step 2: call read_documents(data_dir) from reader.py and unpack the result into `docs` and `_` (ignored)
    # Step 3: call build_index(docs) to get `index`
    # Step 4: create the folder "output" with os.makedirs, and do not fail if it already exists (exist_ok=True)
    # Step 5: open the file os.path.join("output", "positional_index.json") for writing with encoding "utf-8"
    #   Step 5a: write `index` into it as JSON with json.dump, using indent=2
    # Step 6: print the text returned by format_index(index)
    raise NotImplementedError("TODO: implement main")


if __name__ == "__main__":
    # Step 1: call main() when this file is run directly as a script
    raise NotImplementedError("TODO: implement main call")
