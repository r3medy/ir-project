import math
import re

from reader import natural_key

OPERATOR = re.compile(r"(?<!\S)(AND\s+NOT|AND|OR)(?!\S)")

def tokenize(text):
    return re.findall(r"\w+", text.lower())

def phrase_match(index, phrase):
    terms = tokenize(phrase)
    if not terms or any(term not in index for term in terms):
        return {}

    matches = {}
    for doc, first_positions in index[terms[0]].items():
        starts = [
            start
            for start in first_positions
            if all(start + i in index[term].get(doc, []) for i, term in enumerate(terms))
        ]
        if starts:
            matches[doc] = starts
    return matches


def biword_phrases(index):
    term_at = {}
    for term, postings in index.items():
        for doc, positions in postings.items():
            for position in positions:
                term_at[(doc, position)] = term

    phrases = set()
    for (doc, position), term in term_at.items():
        following = term_at.get((doc, position + 1))
        if following is not None:
            phrases.add(f"{term} {following}")
    return sorted(phrases)


def search(index, query):
    if not query.strip():
        raise ValueError("Empty query")
    if "(" in query or ")" in query:
        raise ValueError("Brackets are not supported")

    parts = OPERATOR.split(query)
    phrases = [part.strip() for part in parts[0::2]]
    operators = [" ".join(op.split()) for op in parts[1::2]]
    if not all(phrases):
        raise ValueError("Empty side of operator")

    phrase_matches = {phrase: phrase_match(index, phrase) for phrase in phrases}

    matched = set()
    group = set(phrase_matches[phrases[0]])
    terms = tokenize(phrases[0])
    for operator, phrase in zip(operators, phrases[1:]):
        docs = set(phrase_matches[phrase])
        if operator == "OR":
            matched |= group
            group = docs
            terms += tokenize(phrase)
        elif operator == "AND":
            group &= docs
            terms += tokenize(phrase)
        else:  # AND NOT
            group -= docs
    matched |= group

    return phrase_matches, sorted(matched, key=natural_key), list(dict.fromkeys(terms))


def query_weights(query_terms, idf):
    counts = {}
    for term in query_terms:
        counts[term.lower()] = counts.get(term.lower(), 0) + 1

    tfidf = {}
    for term, count in counts.items():
        if term in idf:
            weighted_tf = 1 + math.log10(count)
            tfidf[term] = (weighted_tf, weighted_tf * idf[term])
        else:
            tfidf[term] = (0.0, 0.0)  # word appears in no document

    query_length = math.sqrt(sum(value * value for _, value in tfidf.values()))

    weights = {}
    for term, (weighted_tf, value) in tfidf.items():
        normalized = value / query_length if query_length else 0.0
        weights[term] = (weighted_tf, value, normalized)
    return weights, query_length


def rank(weights, normalized, docs):
    results = []
    for doc in docs:
        products = {
            term: query_weight * normalized.get(term, {}).get(doc, 0.0)
            for term, (_, _, query_weight) in weights.items()
        }
        results.append((doc, sum(products.values()), products))

    results.sort(key=lambda result: (-result[1], natural_key(result[0])))
    return results