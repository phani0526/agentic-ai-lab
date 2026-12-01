"""
Program 05: Mini vector store
Week 4: Retrieval-Augmented Generation  |  Priority: Must
(Phase 1 · plan §5 · Week 4 PDF §9)

PROBLEM
Build a tiny vector database to see what Chroma, Qdrant and pgvector do underneath.

Tasks:
  1. Store vectors + metadata; add, update and delete by id.
  2. Exact kNN search with metadata pre-filtering (where={'dept': 'hr'}).
  3. Compare with an HNSW index (hnswlib): recall@10 and latency at ef_search 10, 50, 200.
  4. Show post-filtering returning fewer than k results when the filter is selective.

CHECK AGAINST
- Pre-filtering never returns a chunk outside the filter
- Raising ef_search raises recall and latency
"""

# Write your code here.
"""A tiny in-memory vector store with exact cosine search."""

import math
from typing import Any


class MiniVectorStore:
    def __init__(self) -> None:
        self.records: dict[str, dict[str, Any]] = {}
        self.vector_dimension: int | None = None

    def upsert(
        self,
        record_id: str,
        text: str,
        vector: list[float],
        metadata: dict[str, Any] | None = None,
    ) -> None:
        """Add a record or replace the record with the same ID."""
        if not vector:
            raise ValueError("vector cannot be empty")

        if self.vector_dimension is None:
            self.vector_dimension = len(vector)
        elif len(vector) != self.vector_dimension:
            raise ValueError(
                f"expected vector dimension {self.vector_dimension}, "
                f"got {len(vector)}"
            )

        self.records[record_id] = {
            "id": record_id,
            "text": text,
            "vector": vector,
            "metadata": metadata or {},
        }

    def delete(self, record_id: str) -> bool:
        """Delete a record. Return True if it existed."""
        return self.records.pop(record_id, None) is not None

    @staticmethod
    def _cosine_similarity(a: list[float], b: list[float]) -> float:
        dot_product = sum(x * y for x, y in zip(a, b))
        norm_a = math.sqrt(sum(x * x for x in a))
        norm_b = math.sqrt(sum(y * y for y in b))

        if norm_a == 0 or norm_b == 0:
            return 0.0

        return dot_product / (norm_a * norm_b)

    def search(
        self,
        query_vector: list[float],
        k: int = 3,
        filters: dict[str, Any] | None = None,
    ) -> list[dict[str, Any]]:
        """
        Return up to k nearest records.

        Filters use exact metadata matches, for example:
        filters={"tenant": "A"}
        """
        if k <= 0:
            return []
        if not query_vector:
            raise ValueError("query_vector cannot be empty")
        if (
            self.vector_dimension is not None
            and len(query_vector) != self.vector_dimension
        ):
            raise ValueError(
                f"expected query dimension {self.vector_dimension}, "
                f"got {len(query_vector)}"
            )

        filters = filters or {}
        results = []

        for record in self.records.values():
            metadata = record["metadata"]

            # Apply metadata filters before scoring.
            matches_filters = all(
                metadata.get(key) == value
                for key, value in filters.items()
            )
            if not matches_filters:
                continue

            score = self._cosine_similarity(
                query_vector,
                record["vector"],
            )
            results.append(
                {
                    "id": record["id"],
                    "text": record["text"],
                    "metadata": metadata,
                    "score": score,
                }
            )

        return sorted(
            results,
            key=lambda result: result["score"],
            reverse=True,
        )[:k]


if __name__ == "__main__":
    store = MiniVectorStore()

    store.upsert(
        record_id="chunk-1",
        text="Refund policy",
        vector=[0.8, 0.2],
        metadata={"tenant": "A", "source": "refunds.md"},
    )
    store.upsert(
        record_id="chunk-2",
        text="Shipping schedule",
        vector=[0.1, 0.9],
        metadata={"tenant": "A", "source": "shipping.md"},
    )
    store.upsert(
        record_id="chunk-3",
        text="Refund details",
        vector=[0.9, 0.1],
        metadata={"tenant": "B", "source": "refunds.md"},
    )

    query_vector = [0.9, 0.1]

    print("Search only tenant A:")
    for result in store.search(
        query_vector,
        k=2,
        filters={"tenant": "A"},
    ):
        print(
            f'{result["score"]:.3f}  '
            f'{result["text"]}  '
            f'{result["metadata"]}'
        )

    print("\nUpdate chunk-1:")
    store.upsert(
        record_id="chunk-1",
        text="Updated refund policy",
        vector=[0.85, 0.15],
        metadata={"tenant": "A", "source": "refunds-v2.md"},
    )

    print("\nDelete chunk-2:")
    store.delete("chunk-2")
    print(f"Remaining records: {len(store.records)}")
