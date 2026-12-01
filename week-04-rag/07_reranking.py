"""
Program 07: Cross-encoder reranking
Week 4: Retrieval-Augmented Generation  |  Priority: Should
(Phase 2 · plan §9)

PROBLEM
Retrieve broadly, then reorder precisely.

Tasks:
  1. Retrieve 30 candidates with 06 (or 04).
  2. Rerank them with a cross-encoder (cross-encoder/ms-marco-MiniLM-L-6-v2).
  3. Compare the top-5 before and after, and the added latency.
  4. Find a query where the right chunk is missing from the 30 candidates.

CHECK AGAINST
- Reranking improves order but cannot recover a chunk that was never retrieved
"""

# Write your code here.
"""Retrieve candidate chunks, then rerank them with a CrossEncoder."""

from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

from sentence_transformers import CrossEncoder, SentenceTransformer


def load_module(module_name: str, filename: str):
    """Load a Python file whose name starts with a number."""
    path = Path(__file__).with_name(filename)
    spec = spec_from_file_location(module_name, path)

    if spec is None or spec.loader is None:
        raise ImportError(f"Cannot load module from {path}")

    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


embeddings_module = load_module(
    "embeddings_module",
    "04_embeddings_search.py",
)
search_chunks = embeddings_module.search_chunks


def retrieve_and_rerank(
    query: str,
    chunks: list[str],
    retriever: SentenceTransformer,
    reranker: CrossEncoder,
    candidate_k: int = 4,
    final_k: int = 3,
) -> list[dict[str, float | int | str]]:
    """Retrieve a shortlist, then sort it by CrossEncoder score."""
    candidates = search_chunks(
        query=query,
        chunks=chunks,
        model=retriever,
        top_k=candidate_k,
    )

    if not candidates:
        return []

    pairs = [
        (query, str(candidate["text"]))
        for candidate in candidates
    ]
    reranker_scores = reranker.predict(
        pairs,
        show_progress_bar=False,
    )

    reranked = []
    for candidate, score in zip(candidates, reranker_scores):
        reranked.append(
            {
                "chunk_id": int(candidate["chunk_id"]),
                "text": str(candidate["text"]),
                "retriever_score": float(candidate["score"]),
                "reranker_score": float(score),
            }
        )

    reranked.sort(
        key=lambda result: result["reranker_score"],
        reverse=True,
    )
    return reranked[:final_k]


if __name__ == "__main__":
    chunks = [
        "Refunds for damaged items are processed within five business days.",
        "Customers can reset a forgotten password from the sign-in page.",
        "International shipping times vary by destination.",
        "To request a refund, contact support with your order number.",
        "Damaged goods must be reported within 30 days of delivery.",
    ]

    query = "How long does a refund for a damaged item take?"

    # First-stage model: fast retrieval of a broader candidate set.
    retriever = SentenceTransformer(
        "sentence-transformers/all-MiniLM-L6-v2"
    )

    # Second-stage model: more detailed query-passage scoring.
    reranker = CrossEncoder(
        "cross-encoder/ms-marco-MiniLM-L6-v2"
    )

    results = retrieve_and_rerank(
        query=query,
        chunks=chunks,
        retriever=retriever,
        reranker=reranker,
        candidate_k=4,
        final_k=3,
    )

    print(f"Question: {query}\n")
    print("Reranked results:")
    for result in results:
        print(
            f'rerank={result["reranker_score"]:.3f}  '
            f'retrieval={result["retriever_score"]:.3f}  '
            f'{result["text"]}'
        )
