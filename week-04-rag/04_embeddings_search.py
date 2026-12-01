"""
Program 04: Embedding search
Week 4: Retrieval-Augmented Generation  |  Priority: Must
(Phase 1 · plan §4 · Week 4 PDF §8)

PROBLEM
Dense retrieval with one embedding model for chunks and queries.

Tasks:
  1. Embed all chunks with sentence-transformers (all-MiniLM-L6-v2), normalize_embeddings=True.
  2. Embed queries with the same model; rank by dot product (= cosine).
  3. Print the top-5 scores for a good, a vague and an off-topic query and compare the score ranges.
  4. Re-run the paraphrased query that failed in 02 and 03.

CHECK AGAINST
- The paraphrase now finds the right chunk
- Scores are relative: an off-topic query still gets non-zero scores
- Vectors from a different model are not comparable (try it once)
"""

# Write your code here.
"""Semantic search over text chunks using sentence embeddings."""

from sentence_transformers import SentenceTransformer
from sentence_transformers.util import semantic_search


MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"


def search_chunks(
    query: str,
    chunks: list[str],
    model: SentenceTransformer,
    top_k: int = 3,
) -> list[dict[str, float | int | str]]:
    """Return the top matching chunks with their cosine similarity scores."""
    if not chunks:
        return []
    if top_k <= 0:
        return []

    # Normally calculated when the corpus is indexed, not for every query.
    chunk_embeddings = model.encode_document(
        chunks,
        convert_to_tensor=True,
        normalize_embeddings=True,
        show_progress_bar=False,
    )

    # Calculated each time a new question comes in.
    query_embedding = model.encode_query(
        query,
        convert_to_tensor=True,
        normalize_embeddings=True,
    )

    hits = semantic_search(
        query_embedding,
        chunk_embeddings,
        top_k=min(top_k, len(chunks)),
    )[0]

    return [
        {
            "chunk_id": hit["corpus_id"],
            "text": chunks[hit["corpus_id"]],
            "score": float(hit["score"]),
        }
        for hit in hits
    ]


if __name__ == "__main__":
    chunks = [
        "Refunds for damaged items are processed within five business days.",
        "Customers can reset a forgotten password from the sign-in page.",
        "International shipping times vary by destination.",
        "To request a refund, contact support with your order number.",
    ]

    question = "How long does a refund for a damaged item take?"

    print(f"Question: {question}\n")

    # The first run downloads the model; later runs reuse the local copy.
    model = SentenceTransformer(MODEL_NAME)

    results = search_chunks(
        query=question,
        chunks=chunks,
        model=model,
        top_k=3,
    )

    print("Closest chunks:")
    for result in results:
        print(
            f'{result["score"]:.3f}  '
            f'{result["text"]}'
        )
