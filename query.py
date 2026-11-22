"""Part B queries: phrase matching, Boolean search, similarity and ranking."""

import math
import re


def _doc_key(doc):
    """
    Build a natural sort key so that document "d2" sorts before "d10".

    Args:
        doc (str): document id, e.g. "d10"

    Returns:
        tuple: (0, number, "") for ids like "d10", e.g. (0, 10, "");
               (1, 0, doc) for any other id, e.g. (1, 0, "news")
    """
    # Step 1: match `doc` against a regex that means "letter d, then one or more digits, nothing else"
    #         (anchored at start and end); store the result in `match` (a match object or None)
    # Step 2: if `match` is not None (true case):
    #   Step 2a: take group 2 of `match` (the digits), convert it to int
    #   Step 2b: build the tuple (0, that_int, "")
    # Step 3: else (false case): build the tuple (1, 0, doc)
    # Step 4: return the tuple from Step 2b or Step 3
    raise NotImplementedError("TODO: implement _doc_key")


def _idf_value(entry):
    """
    Get the plain idf number from either a (df, idf) tuple or a bare idf float.

    Args:
        entry (tuple | list | float): e.g. (3, 0.52) from df_idf, or 0.52 directly

    Returns:
        float: the idf value, e.g. 0.52
    """
    # Step 1: check whether `entry` is a tuple or a list (isinstance)
    # Step 2: if yes (true case): take the element at index 1 (the idf) of `entry`
    # Step 3: if no (false case): use `entry` unchanged
    # Step 4: return the chosen value
    raise NotImplementedError("TODO: implement _idf_value")


def phrase_match(index, phrase):
    """
    Find every place where the whole phrase occurs in the positional index.

    Args:
        index (dict): term -> {doc -> [positions]}, e.g. {"cat": {"d1": [0, 5]}, "sat": {"d1": [1]}}
        phrase (str): the phrase to look for, e.g. "cat sat"

    Returns:
        dict: doc -> sorted list of start positions where the phrase begins, e.g. {"d1": [0]};
              returns {} if no document contains the phrase
    """
    # Step 1: lowercase `phrase`, then find all word tokens (runs of letters, digits, underscore);
    #         store them as the list `terms`, e.g. "Cat sat!" -> ["cat", "sat"]
    # Step 2: if `terms` is empty OR any term in `terms` is not a key of `index` (true case):
    #         return an empty dict {}
    # Step 3: create an empty dict `matches` (doc -> list of starts)
    # Step 4: loop over every doc in index[terms[0]] (the docs that contain the first word); call it `doc`
    #   Step 4a: create an empty list `starts`
    #   Step 4b: loop over every `start` in index[terms[0]][doc] (positions of the first word in this doc)
    #     Step 4b-i: loop over every (offset, term) pair of `terms`, where offset starts at 0
    #                and goes up by 1 for each word; check ALL of these are true:
    #                  - `term` is a key of `index`
    #                  - `doc` is a key of index[term]
    #                  - the number (start + offset) is in the list index[term][doc]
    #     Step 4b-ii: if ALL pairs passed (true case): append `start` to `starts`
    #                 (if any failed, do nothing and go to the next `start`)
    #   Step 4c: if `starts` is not empty (true case): set matches[doc] = `starts` sorted ascending
    # Step 5: return `matches`
    raise NotImplementedError("TODO: implement phrase_match")


def biword_phrases(index):
    """
    List every pair of words that appear right next to each other in the index.

    Args:
        index (dict): term -> {doc -> [positions]}, e.g. {"cat": {"d1": [0]}, "sat": {"d1": [1]}}

    Returns:
        list: sorted, unique two-word strings, e.g. ["cat sat"]
    """
    # Step 1: build a dict `at` that maps the tuple (doc, position) -> term
    #   Step 1a: loop over every `term` and its `docs` in index.items()
    #   Step 1b: loop over every (doc, positions) pair in docs.items()
    #   Step 1c: loop over every `position` in positions; set at[(doc, position)] = term
    # Step 2: create an empty set `phrases`
    # Step 3: loop over every ((doc, position), term) pair in `at`
    #   Step 3a: look up the key (doc, position + 1) in `at`; store the result in `following`
    #            (the word that comes next, or None if there is none)
    #   Step 3b: if `following` is not None (true case): add the string
    #            "term following" (one space between them) to `phrases`
    # Step 4: return `phrases` converted to a sorted list
    raise NotImplementedError("TODO: implement biword_phrases")


def _parse_query(query):
    """
    Turn a query string with phrases, AND NOT, AND, OR and parentheses into a parse tree.

    Precedence: AND NOT and AND bind tighter than OR. Operators are uppercase
    only; a lowercase 'and' or 'or' stays a term of the phrase.

    Args:
        query (str): e.g. "cat AND NOT dog OR (fish AND bird)"

    Returns:
        tuple: a nested tree. A leaf is ("phrase", "cat"); an inner node is
               (operator, left, right) with operator "AND", "AND NOT" or "OR", e.g.
               ("AND NOT", ("phrase", "cat"), ("phrase", "dog"))
               Raises ValueError on a bad query.
    """
    # Step 1: find all tokens with a regex that matches either "(" or ")" as its own token,
    #         or any run of characters that are not whitespace and not parentheses;
    #         store them in the list `tokens`, e.g. "cat AND (dog)" -> ["cat", "AND", "(", "dog", ")"]
    # Step 2: if `tokens` is empty (true case): raise ValueError("Empty query")
    # Step 3: create an integer `pos` = 0 (index of the next token to read);
    #         the helper functions below share it, so they must be able to change it
    # Step 4: the helper functions (nested inside this function) work like this:
    #   Step 4a: peek(): return tokens[pos] if pos is less than len(tokens), else None.
    #            It does NOT move pos.
    #   Step 4b: take(): read tokens[pos], add 1 to pos, and return the token read.
    #            Callers call peek() first to make sure a token exists.
    #   Step 4c: factor() reads one operand:
    #     Step 4c-i: if peek() == "(" (true case): take it, call expression() to get `node`;
    #                if peek() is not ")" raise ValueError("Unbalanced parentheses in query");
    #                otherwise take the ")" and return `node`
    #     Step 4c-ii: otherwise (false case): create an empty list `words`;
    #                 while peek() is not None AND peek() is not one of "(", ")", "AND", "OR":
    #                 append take() to `words`
    #     Step 4c-iii: if `words` is empty: raise ValueError("Empty side of operator")
    #     Step 4c-iv: return ("phrase", the words joined by single spaces)
    #   Step 4d: term() reads a chain of AND operators:
    #     Step 4d-i: node = factor()
    #     Step 4d-ii: while peek() == "AND": take the "AND" token;
    #                 if peek() == "NOT" (true case) set operator = "AND NOT" and take the "NOT" token;
    #                 otherwise (false case) set operator = "AND";
    #                 then set node = (operator, node, factor())
    #     Step 4d-iii: return node
    #   Step 4e: expression() reads a chain of OR operators:
    #     Step 4e-i: node = term()
    #     Step 4e-ii: while peek() == "OR": take the "OR" token; set node = ("OR", node, term())
    #     Step 4e-iii: return node
    # Step 5: node = expression() (this reads the whole query)
    # Step 6: if pos is not equal to len(tokens) (true case): raise ValueError
    #         with the text "Unexpected token in query: " followed by tokens[pos]
    # Step 7: return `node`
    raise NotImplementedError("TODO: implement _parse_query")


def _evaluate(node, index, phrase_matches):
    """
    Evaluate one node of the parse tree and return the matching docs and the query terms.

    Args:
        node (tuple): a parse tree node, e.g. ("phrase", "cat") or ("OR", left, right)
        index (dict): term -> {doc -> [positions]}, e.g. {"cat": {"d1": [0]}}
        phrase_matches (dict): filled in place with phrase -> {doc: starts}, e.g. {}

    Returns:
        tuple: (set of matching doc ids, list of query terms), e.g. ({"d1"}, ["cat"])
    """
    # Step 1: if node[0] == "phrase" (true case, this is a leaf):
    #   Step 1a: phrase = node[1]
    #   Step 1b: matches = result of phrase_match(index, phrase) (defined in this file)
    #   Step 1c: store phrase_matches[phrase] = matches
    #   Step 1d: return (a set of the keys of `matches`,
    #            the lowercase word tokens of `phrase` found with the regex for word characters)
    # Step 2: otherwise (false case, this is an operator node) unpack node into `operator`, `left`, `right`
    #   Step 2a: call _evaluate on `left` (same index and phrase_matches) -> left_docs, left_terms
    #   Step 2b: call _evaluate on `right` -> right_docs, right_terms
    # Step 3: if operator == "AND": return (left_docs intersected with right_docs,
    #         left_terms followed by right_terms in one list)
    # Step 4: if operator == "AND NOT": return (docs in left_docs that are NOT in right_docs,
    #         left_terms only; the right terms are not added)
    # Step 5: otherwise (operator is "OR"): return (union of left_docs and right_docs,
    #         left_terms followed by right_terms in one list)
    raise NotImplementedError("TODO: implement _evaluate")


def search(index, query):
    """
    Run a Boolean phrase query against the index.

    Args:
        index (dict): term -> {doc -> [positions]}
        query (str): e.g. "cat AND dog", "cat OR (fish AND NOT bird)", or a plain phrase "cat sat"

    Returns:
        tuple: (phrase_matches, matched_docs, query_terms) where
               phrase_matches is dict phrase -> {doc: starts}, e.g. {"cat": {"d1": [0]}};
               matched_docs is a sorted list of doc ids, e.g. ["d1", "d2"];
               query_terms is a list of unique words in order of first appearance, e.g. ["cat", "dog"]
    """
    # Step 1: create an empty dict `phrase_matches`
    # Step 2: parse the query: node = result of _parse_query(query) (defined in this file)
    # Step 3: call _evaluate(node, index, phrase_matches) and unpack the result into `docs` (a set) and `terms` (a list)
    # Step 4: sort `docs` using _doc_key as the sort key (so d2 comes before d10) -> list
    # Step 5: remove duplicate words from `terms` while keeping the first-seen order
    #         (use dict.fromkeys and convert back to a list)
    # Step 6: return the tuple (phrase_matches, sorted docs list, unique terms list)
    raise NotImplementedError("TODO: implement search")


def query_weights(query_terms, idf):
    """
    Compute the TF-IDF weights of the query terms and the length of the query vector.

    Args:
        query_terms (list[str]): words of the query, e.g. ["Cat", "cat"]
        idf (dict): term -> idf value, or term -> (df, idf) tuple, e.g. {"cat": (3, 0.52)}

    Returns:
        tuple: (weights, query_length) where
               weights is dict term -> (weighted_tf, tfidf, normalized), e.g. {"cat": (1.0, 0.52, 1.0)};
               query_length is a float, e.g. 0.52 (0 if no query term is in idf)
    """
    # Step 1: create an empty dict `counts` (term -> how many times it appears in the query)
    # Step 2: loop over every `term` in query_terms
    #   Step 2a: lowercase `term` and store it back in `term`
    #   Step 2b: set counts[term] = (the current counts[term], or 0 if missing) + 1
    # Step 3: create an empty dict `weighted` (term -> weighted tf)
    #   Step 3a: loop over every (term, count) pair in counts
    #   Step 3b: if term is in `idf` AND count > 0 (true case): weighted[term] = 1 + log10(count)
    #            (use math.log10)
    #   Step 3c: otherwise (false case): weighted[term] = 0
    # Step 4: create an empty dict `tfidf` (term -> tf-idf value)
    #   Step 4a: loop over every (term, weight) pair in weighted
    #   Step 4b: if term is in `idf` (true case): tfidf[term] = weight multiplied by
    #            the idf number, obtained by calling _idf_value(idf[term]) (defined in this file)
    #   Step 4c: otherwise (false case): tfidf[term] = 0
    # Step 5: query_length = square root (math.sqrt) of the sum of value * value
    #         for every value in tfidf.values()
    # Step 6: create an empty dict `weights`
    #   Step 6a: loop over every `term` in counts
    #   Step 6b: normalized value = tfidf[term] divided by query_length
    #            if query_length is not zero (true case); otherwise use 0 to avoid dividing by zero
    #   Step 6c: set weights[term] = (weighted[term], tfidf[term], normalized value)
    # Step 7: return the tuple (weights, query_length)
    raise NotImplementedError("TODO: implement query_weights")


def rank(weights, normalized, docs):
    """
    Score every document against the query with a cosine-style dot product and sort them.

    Args:
        weights (dict): term -> (weighted_tf, tfidf, normalized_query_weight),
                        e.g. {"cat": (1.0, 0.52, 1.0)}
        normalized (dict): term -> {doc -> normalized document weight}, e.g. {"cat": {"d1": 0.6}}
        docs (list[str]): candidate doc ids, e.g. ["d1", "d2"]

    Returns:
        list: tuples (doc, similarity, products), sorted with the highest similarity first
              and ties in natural doc order, e.g. [("d1", 0.6, {"cat": 0.6})]
              where products is dict term -> query weight * document weight
    """
    # Step 1: create an empty list `results`
    # Step 2: loop over every `doc` in docs
    #   Step 2a: create an empty dict `products` by looping over every (term, value) pair in weights.items():
    #            from the value tuple take only the third item (the normalized query weight),
    #            call it normalized_weight;
    #            products[term] = normalized_weight multiplied by the document weight, where the document weight is
    #            normalized[term] (use an empty dict if term is missing) then .get(doc, 0)
    #            (use 0 if the doc is missing for that term)
    #   Step 2b: similarity = sum of all values in `products`
    #   Step 2c: append the tuple (doc, similarity, products) to `results`
    # Step 3: sort `results` with a key: for each item use the pair (negative similarity, _doc_key(doc))
    #         so the highest similarity comes first and ties go in natural doc order
    # Step 4: return the sorted list
    raise NotImplementedError("TODO: implement rank")
