"""
Program 06: Hybrid search with RRF
Week 4: Retrieval-Augmented Generation  |  Priority: Must
(Phase 2 · plan §7)

PROBLEM
Combine BM25 and dense rankings without mixing incomparable scores.

Tasks:
  1. Get top-20 from BM25 (03) and from embeddings (04) for the same query.
  2. Fuse with Reciprocal Rank Fusion: score = sum 1 / (60 + rank).
  3. Print each chunk's rank in both lists and in the fused list.
  4. Use a query that has both an exact product code and paraphrased meaning.

CHECK AGAINST
- A chunk ranked well by both lists rises to the top
- Raw BM25 and cosine scores are never added together
"""

# Write your code here.
"""Combine BM25 and embedding search rankings with RRF."""
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

from sentence_transformers import SentenceTransformer


def load_module(module_name: str, filename: str):
    path = Path(__file__).with_name(filename)
    spec = spec_from_file_location(module_name, path)

    if spec is None or spec.loader is None:
        raise ImportError(f"Cannot load module from {path}")

    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


bm25_module = load_module("bm25_module", "03_bm25_search.py")
embeddings_module = load_module(
    "embeddings_module",
    "04_embeddings_search.py",
)

bm25_search = bm25_module.bm25_search
search_chunks = embeddings_module.search_chunks


def reciprocal_rank_fusion(
    ranked_lists: list[list[str]],
    rank_constant: int = 60,
) -> list[tuple[str, float]]:
    """Fuse ranked chunk texts; rank 1 is the top result in each list."""
    scores: dict[str, float] = {}

    for ranked_list in ranked_lists:
        for rank, chunk_text in enumerate(ranked_list, start=1):
            scores[chunk_text] = scores.get(chunk_text, 0.0) + (
                1 / (rank_constant + rank)
            )

    return sorted(scores.items(), key=lambda item: item[1], reverse=True)


def hybrid_search(
    query: str,
    chunks: list[str],
    model: SentenceTransformer,
    candidate_k: int = 3,
    final_k: int = 3,
) -> list[tuple[str, float]]:
    """Run lexical and dense retrieval, then fuse their rankings."""
    bm25_results = bm25_search(query, chunks)
    bm25_ranked = [
        text for _, text in bm25_results[:candidate_k]
    ]

    dense_results = search_chunks(
        query=query,
        chunks=chunks,
        model=model,
        top_k=candidate_k,
    )
    dense_ranked = [
        str(result["text"]) for result in dense_results
    ]

    fused = reciprocal_rank_fusion([bm25_ranked, dense_ranked])
    return fused[:final_k]


if __name__ == "__main__":
    chunks = [
        "Refunds for damaged items are processed within five business days.",
        "Customers can reset a forgotten password from the sign-in page.",
        "International shipping times vary by destination.",
        "To request a refund, contact support with your order number.",
    ]

    query = "How long does a refund for a damaged item take?"
    model = SentenceTransformer(
        "sentence-transformers/all-MiniLM-L6-v2"
    )

    results = hybrid_search(
        query=query,
        chunks=chunks,
        model=model,
        candidate_k=3,
        final_k=3,
    )

    print(f"Question: {query}\n")
    print("Hybrid results:")
    for chunk_text, rrf_score in results:
        print(f"{rrf_score:.4f}  {chunk_text}")
