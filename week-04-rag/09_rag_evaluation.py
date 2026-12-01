"""
Program 09: Retrieval evaluation
Week 4: Retrieval-Augmented Generation  |  Priority: Must
(Phase 3 · plan §12)

PROBLEM
Measure retrieval instead of guessing.

Tasks:
  1. Write a golden set of ~20 questions with the ids of the chunks that answer them (JSONL in ../corpus).
  2. Compute Recall@k, Precision@k and MRR for k = 1, 4, 10.
  3. Compare chunking settings, k, BM25 vs dense vs hybrid, with and without reranking.
  4. Add fields for answer correctness, groundedness and citation checks (reviewed separately).

CHECK AGAINST
- You can say with numbers whether k=4 beats k=1
- Each failure is labelled retrieval miss or generation failure
"""

# Write your code here.
"""Evaluate RAG retrieval with a small golden set."""

from typing import Any


# For each question, record which chunk IDs contain relevant evidence.
GOLDEN_SET: list[dict[str, Any]] = [
    {
        "query_id": "refund_timing",
        "question": "How long does a refund take?",
        "relevant_chunk_ids": {"refund-policy-1", "refund-policy-2"},
        # These fields support a separate manual answer/citation review.
        "expected_answer": "Refunds are processed within five business days.",
        "expected_citation_ids": {"refund-policy-1"},
    },
    {
        "query_id": "password_reset",
        "question": "How do I reset my password?",
        "relevant_chunk_ids": {"password-help-1"},
        "expected_answer": "Use the password reset link on the sign-in page.",
        "expected_citation_ids": {"password-help-1"},
    },
]

# Example results from a retriever. Each list is ranked best to worst.
RETRIEVED_RESULTS: dict[str, list[str]] = {
    "refund_timing": [
        "shipping-policy-1",
        "refund-policy-1",
        "refund-policy-2",
    ],
    "password_reset": [
        "password-help-1",
        "account-security-2",
        "login-help-1",
    ],
}


def recall_at_k(
    relevant_ids: set[str],
    ranked_ids: list[str],
    k: int,
) -> float:
    """Fraction of all relevant chunks found in the top k results."""
    if k <= 0 or not relevant_ids:
        return 0.0

    found = relevant_ids.intersection(ranked_ids[:k])
    return len(found) / len(relevant_ids)


def precision_at_k(
    relevant_ids: set[str],
    ranked_ids: list[str],
    k: int,
) -> float:
    """Fraction of the top k results that are relevant.

    The denominator is k. If fewer than k results are returned, missing
    result positions count as non-relevant.
    """
    if k <= 0:
        return 0.0

    found = relevant_ids.intersection(ranked_ids[:k])
    return len(found) / k


def reciprocal_rank(
    relevant_ids: set[str],
    ranked_ids: list[str],
) -> float:
    """Reciprocal rank of the first relevant result; 0 if none is found."""
    for rank, chunk_id in enumerate(ranked_ids, start=1):
        if chunk_id in relevant_ids:
            return 1 / rank

    return 0.0


def evaluate_query(
    relevant_ids: set[str],
    ranked_ids: list[str],
    k: int,
) -> dict[str, float]:
    """Calculate retrieval metrics for one question."""
    return {
        f"recall@{k}": recall_at_k(relevant_ids, ranked_ids, k),
        f"precision@{k}": precision_at_k(relevant_ids, ranked_ids, k),
        "reciprocal_rank": reciprocal_rank(relevant_ids, ranked_ids),
    }


def evaluate_dataset(
    golden_set: list[dict[str, Any]],
    retrieved_by_query: dict[str, list[str]],
    k: int = 3,
) -> dict[str, Any]:
    """Calculate per-question metrics and their averages."""
    per_query = []

    for example in golden_set:
        query_id = example["query_id"]
        relevant_ids = set(example["relevant_chunk_ids"])
        ranked_ids = retrieved_by_query.get(query_id, [])

        metrics = evaluate_query(relevant_ids, ranked_ids, k)
        per_query.append({
            "query_id": query_id,
            "question": example["question"],
            **metrics,
        })

    if not per_query:
        return {"per_query": [], "averages": {}}

    metric_names = [
        f"recall@{k}",
        f"precision@{k}",
        "reciprocal_rank",
    ]

    averages = {
        name: sum(row[name] for row in per_query) / len(per_query)
        for name in metric_names
    }

    return {
        "per_query": per_query,
        "averages": averages,
    }


def print_report(report: dict[str, Any]) -> None:
    """Print a readable retrieval evaluation report."""
    print("Per-question results:")

    for row in report["per_query"]:
        print(f'\n{row["query_id"]}: {row["question"]}')
        print(f'  Recall@k:     {row["recall@3"]:.3f}')
        print(f'  Precision@k:  {row["precision@3"]:.3f}')
        print(f'  Reciprocal rank: {row["reciprocal_rank"]:.3f}')

    print("\nAverages:")
    for metric, value in report["averages"].items():
        print(f"  {metric}: {value:.3f}")


if __name__ == "__main__":
    report = evaluate_dataset(
        golden_set=GOLDEN_SET,
        retrieved_by_query=RETRIEVED_RESULTS,
        k=3,
    )
    print_report(report)

    # Review generated answers separately from retrieval metrics.
    # For each question, inspect:
    # - Is the answer correct and supported by the retrieved evidence?
    # - Does each citation support the claim it is attached to?
    # - Does the system abstain when the evidence is insufficient?
