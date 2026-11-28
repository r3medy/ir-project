"""Part B queries: phrase matching, Boolean search, query weights and ranking."""

import math
import re

from reader import natural_key


def phrase_match(index, phrase):
    """
    Find every place where the whole phrase occurs in the positional index.

    Args:
        index (dict): term -> {doc -> [positions]}, e.g. {"cat": {"d1": [1, 5]}, "sat": {"d1": [2]}}
        phrase (str): the phrase to look for, e.g. "cat sat"

    Returns:
        dict: doc -> sorted list of start positions where the phrase begins, e.g. {"d1": [1]};
              {} if no document contains the phrase
    """
    # Step 1: lowercase `phrase` and find all word tokens with re.findall(r"\w+", ...)
    #         -> the list `terms`, e.g. "Cat sat!" -> ["cat", "sat"]
    # Step 2: if `terms` is empty OR any term in `terms` is not a key of `index`: return {}
    # Step 3: create an empty dict `matches` (doc -> list of starts)
    # Step 4: loop over every `doc` in index[terms[0]] (the docs containing the first word)
    #   Step 4a: starts = every `start` in index[terms[0]][doc] for which, for every
    #            (offset, term) in enumerate(terms), `doc` is in index[term] AND
    #            (start + offset) is in index[term][doc]
    #   Step 4b: if `starts` is not empty: matches[doc] = sorted(starts)
    # Step 5: return `matches`
    raise NotImplementedError("TODO: implement phrase_match")


def biword_phrases(index):
    """
    List every pair of words that appear right next to each other in the index.

    Args:
        index (dict): term -> {doc -> [positions]}, e.g. {"cat": {"d1": [1]}, "sat": {"d1": [2]}}

    Returns:
        list: sorted, unique two-word strings, e.g. ["cat sat"]
    """
    # Step 1: build a dict `at` mapping (doc, position) -> term, by looping over every
    #         term, every (doc, positions) of index[term], and every position
    # Step 2: create an empty set `phrases`
    # Step 3: loop over every ((doc, position), term) in `at`:
    #         following = at.get((doc, position + 1)); if it is not None,
    #         add "term following" (one space between) to `phrases`
    # Step 4: return sorted(phrases)
    raise NotImplementedError("TODO: implement biword_phrases")


def search(index, query):
    """
    Run a Boolean phrase query against the index.

    Phrases are joined with AND, AND NOT, OR and parentheses. AND / AND NOT bind
    tighter than OR. Operators are uppercase only; a lowercase 'and' or 'or'
    stays part of the phrase.

    Args:
        index (dict): term -> {doc -> [positions]}
        query (str): e.g. "cat AND dog", "cat OR (fish AND NOT bird)", or a plain phrase "cat sat"

    Returns:
        tuple: (phrase_matches, matched_docs, query_terms) where
               phrase_matches is dict phrase -> {doc: starts}, e.g. {"cat": {"d1": [1]}};
               matched_docs is a list of doc ids in natural order, e.g. ["d1", "d2"];
               query_terms is a list of unique words in order of first appearance, e.g. ["cat", "dog"]
        Raises ValueError on a bad query.
    """
    # The query is read left to right by three nested helpers, one per precedence
    # level. Each one returns (set of matching docs, list of query terms) for the
    # part of the query it read, so the result is computed while parsing.
    #
    # Step 1: split `query` into tokens with a regex that matches "(" or ")" on its own,
    #         or any run of characters that are not whitespace and not parentheses
    #         -> the list `tokens`, e.g. "cat AND (dog)" -> ["cat", "AND", "(", "dog", ")"]
    # Step 2: if `tokens` is empty: raise ValueError("Empty query")
    # Step 3: create an empty dict `phrase_matches`
    # Step 4: define the nested helpers. They consume tokens from the front with
    #         tokens.pop(0); "the next token" means tokens[0] if tokens is not empty, else None.
    #   Step 4a: read_operand() reads one phrase or one bracketed group:
    #     Step 4a-i: if the next token is "(": pop it, docs, terms = read_or();
    #                if the next token is not ")": raise ValueError("Unbalanced parentheses in query");
    #                pop the ")" and return (docs, terms)
    #     Step 4a-ii: otherwise pop tokens into a list `words` while the next token is
    #                 not None and not one of "(", ")", "AND", "OR"
    #     Step 4a-iii: if `words` is empty: raise ValueError("Empty side of operator")
    #     Step 4a-iv: phrase = " ".join(words); matches = phrase_match(index, phrase);
    #                 phrase_matches[phrase] = matches
    #     Step 4a-v: return (set(matches), re.findall(r"\w+", phrase.lower()))
    #   Step 4b: read_and() reads operands joined by AND / AND NOT:
    #     Step 4b-i: docs, terms = read_operand()
    #     Step 4b-ii: while the next token is "AND":
    #                 pop it; negate = True if the next token is "NOT" (then pop it too), else False;
    #                 right_docs, right_terms = read_operand();
    #                 if negate: docs = docs - right_docs (right terms are NOT added)
    #                 else: docs = docs & right_docs and terms = terms + right_terms
    #     Step 4b-iii: return (docs, terms)
    #   Step 4c: read_or() reads read_and() groups joined by OR:
    #     Step 4c-i: docs, terms = read_and()
    #     Step 4c-ii: while the next token is "OR": pop it; right_docs, right_terms = read_and();
    #                 docs = docs | right_docs and terms = terms + right_terms
    #     Step 4c-iii: return (docs, terms)
    # Step 5: docs, terms = read_or()
    # Step 6: if `tokens` is not empty: raise ValueError("Unexpected token in query: " + tokens[0])
    # Step 7: return (phrase_matches, sorted(docs, key=natural_key), list(dict.fromkeys(terms)))
    raise NotImplementedError("TODO: implement search")


def query_weights(query_terms, idf):
    """
    Compute the TF-IDF weights of the query terms and the length of the query vector.

    Args:
        query_terms (list[str]): words of the query, e.g. ["Cat", "cat"]
        idf (dict): term -> idf value (tfidf.compute(index)["idf"]), e.g. {"cat": 0.52}

    Returns:
        tuple: (weights, query_length) where
               weights is dict term -> (weighted_tf, tfidf, normalized), e.g. {"cat": (1.30, 0.68, 1.0)};
               query_length is a float (0 if no query term is in idf)
    """
    # Step 1: build `counts` (term -> how many times it appears), lowercasing each term first
    # Step 2: build `raw` (term -> (weighted_tf, tfidf)) by looping over (term, count) in counts:
    #         if term is in `idf`: weighted_tf = 1 + math.log10(count), tfidf = weighted_tf * idf[term]
    #         otherwise (term not in any document): weighted_tf = 0, tfidf = 0
    # Step 3: query_length = math.sqrt(sum of tfidf * tfidf over the values of `raw`)
    # Step 4: build `weights` (term -> (weighted_tf, tfidf, normalized)), where
    #         normalized = tfidf / query_length, or 0 if query_length is 0
    # Step 5: return (weights, query_length)
    raise NotImplementedError("TODO: implement query_weights")


def rank(weights, normalized, docs):
    """
    Score every document against the query with a cosine dot product and sort them.

    Args:
        weights (dict): term -> (weighted_tf, tfidf, normalized_query_weight), from query_weights
        normalized (dict): term -> {doc -> normalized document weight}, e.g. {"cat": {"d1": 0.6}}
        docs (list[str]): candidate doc ids, e.g. ["d1", "d2"]

    Returns:
        list: tuples (doc, similarity, products), highest similarity first and ties
              in natural doc order, e.g. [("d1", 0.6, {"cat": 0.6})]
              where products is dict term -> query weight * document weight
    """
    # Step 1: create an empty list `results`
    # Step 2: loop over every `doc` in docs
    #   Step 2a: products = {term: value[2] * normalized.get(term, {}).get(doc, 0)
    #                        for every (term, value) in weights.items()}
    #   Step 2b: append (doc, sum(products.values()), products) to `results`
    # Step 3: sort `results` by the key (-similarity, natural_key(doc))
    # Step 4: return the sorted list
    raise NotImplementedError("TODO: implement rank")
