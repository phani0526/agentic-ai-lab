"""
Program 02: TF-IDF search
Week 4: Retrieval-Augmented Generation  |  Priority: Must
(Phase 1 · plan §3 · Week 4 PDF §7)

PROBLEM
Build lexical search from scratch and see where it fails.

Tasks:
  1. Tokenize, build the vocabulary and document frequencies.
  2. Compute a TF-IDF vector per chunk (sparse dict is fine).
  3. Score a query by cosine similarity and return the top-k chunks.
  4. Run one exact-term query (an error code or product name) and one paraphrased query.

CHECK AGAINST
- A word present in every chunk gets idf 0 (plain idf)
- The paraphrased query ('forgot my login' vs 'reset password') scores 0
"""

# Write your code here.
"""A small TF-IDF search program using only Python's standard library."""
import math
import re
from collections import Counter


def tokens(text: str) -> list[str]:
    """Lowercase text and keep sequences of letters and digits."""
    return re.findall(r"[a-z0-9]+", text.lower())


def build_idf(documents: list[str]) -> dict[str, float]:
    """Calculate IDF using ln(number of documents / document frequency)."""
    document_frequency: Counter[str] = Counter()

    for document in documents:
        # Count a word once per document, even if it repeats in that document.
        document_frequency.update(set(tokens(document)))

    num_documents = len(documents)
    if num_documents == 0:
        return {}

    return {
        word: math.log(num_documents / df)
        for word, df in document_frequency.items()
    }


def tfidf_vector(text: str, idf: dict[str, float]) -> dict[str, float]:
    """Create a sparse TF-IDF vector represented as a dictionary."""
    term_frequency = Counter(tokens(text))

    return {
        word: count * idf[word]
        for word, count in term_frequency.items()
        if word in idf
    }


def cosine_similarity(
    vector_a: dict[str, float],
    vector_b: dict[str, float],
) -> float:
    """Calculate cosine similarity between two sparse vectors."""
    dot_product = sum(
        weight * vector_b.get(word, 0.0)
        for word, weight in vector_a.items()
    )

    norm_a = math.sqrt(sum(weight**2 for weight in vector_a.values()))
    norm_b = math.sqrt(sum(weight**2 for weight in vector_b.values()))

    if norm_a == 0 or norm_b == 0:
        return 0.0

    return dot_product / (norm_a * norm_b)


def search(
    query: str,
    documents: list[str],
    idf: dict[str, float],
) -> list[tuple[float, str]]:
    """Return documents ordered by descending TF-IDF cosine similarity."""
    query_vector = tfidf_vector(query, idf)
    results = []

    for document in documents:
        document_vector = tfidf_vector(document, idf)
        score = cosine_similarity(query_vector, document_vector)
        results.append((score, document))

    return sorted(results, key=lambda result: result[0], reverse=True)


if __name__ == "__main__":
    chunks = [
        "refund policy for damaged items",
        "how to reset your password",
        "refund takes five business days",
        "shipping times for international orders",
    ]

    idf = build_idf(chunks)

    query = "refund policy"
    results = search(query, chunks, idf)

    print(f"Query: {query!r}")
    print("Results:")
    for score, chunk in results:
        print(f"{score:.3f}  {chunk}")
