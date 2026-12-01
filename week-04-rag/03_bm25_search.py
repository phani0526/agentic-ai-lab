"""
Program 03: BM25 search
Week 4: Retrieval-Augmented Generation  |  Priority: Must
(Phase 1 · plan §3 · Week 4 PDF §7)

PROBLEM
Implement BM25 and understand k1 and b.

Tasks:
  1. Implement BM25 scoring with k1 = 1.5, b = 0.75.
  2. Show term-frequency saturation: a chunk repeating a word 10 times vs once.
  3. Show length normalisation: the same match in a short vs a long chunk.
  4. Compare rankings with 02_tfidf_search on the same queries; optionally check against the rank_bm25 package.

CHECK AGAINST
- The 10th repetition of a word adds far less than the 2nd
- With b = 0 length no longer matters
"""

# Write your code here.
"""A small BM25 search program using only Python's standard library."""

import math
import re
from collections import Counter


def tokens(text: str) -> list[str]:
    """Lowercase text and keep sequences of letters and digits."""
    return re.findall(r"[a-z0-9]+", text.lower())


def bm25_search(
    query: str,
    documents: list[str],
    k1: float = 1.5,
    b: float = 0.75,
) -> list[tuple[float, str]]:
    """Return documents ranked by BM25 score."""
    if k1 < 0:
        raise ValueError("k1 must be non-negative")
    if not 0 <= b <= 1:
        raise ValueError("b must be between 0 and 1")

    tokenized_documents = [tokens(document) for document in documents]
    num_documents = len(tokenized_documents)

    if num_documents == 0:
        return []

    document_lengths = [len(document) for document in tokenized_documents]
    average_length = sum(document_lengths) / num_documents

    # Count how many documents contain each word.
    document_frequency: Counter[str] = Counter()
    for document in tokenized_documents:
        document_frequency.update(set(document))

    query_terms = set(tokens(query))
    results = []

    for original_text, document, doc_length in zip(
        documents, tokenized_documents, document_lengths
    ):
        term_frequency = Counter(document)
        score = 0.0

        for term in query_terms:
            frequency = term_frequency[term]
            if frequency == 0:
                continue

            df = document_frequency[term]

            # Smoothed IDF keeps the term weight positive.
            idf = math.log(
                1 + (num_documents - df + 0.5) / (df + 0.5)
            )

            if average_length == 0:
                length_adjustment = 1.0
            else:
                length_adjustment = k1 * (
                    1 - b + b * doc_length / average_length
                )

            term_score = (
                idf
                * frequency
                * (k1 + 1)
                / (frequency + length_adjustment)
            )
            score += term_score

        results.append((score, original_text))

    return sorted(results, key=lambda result: result[0], reverse=True)


if __name__ == "__main__":
    chunks = [
        "refund policy for damaged items",
        "how to reset your password",
        "refund takes five business days",
        "shipping times for international orders",
    ]

    query = "refund delay"
    results = bm25_search(query, chunks)

    print(f"Query: {query!r}")
    print("Results:")
    for score, chunk in results:
        print(f"{score:.3f}  {chunk}")
