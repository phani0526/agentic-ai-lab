"""
Program 08: Query strategies
Week 4: Retrieval-Augmented Generation  |  Priority: Should
(Phase 2 · plan §8)

PROBLEM
Rewrite the question before retrieval, behind one interface.

Tasks:
  1. Define strategy(question) -> list[str] of search queries.
  2. Implement rewrite, multi-query, decomposition, step-back and HyDE (LLM calls).
  3. Retrieve with each and merge results with RRF from 06.
  4. Log the extra LLM calls, latency and cost per strategy.

CHECK AGAINST
- HyDE's hypothetical answer is used only for searching, never as evidence
- Decomposition helps multi-part questions; it adds calls
"""

# Write your code here.
"""Query strategies for a RAG system.

LLM generation and document retrieval are supplied through callbacks, so this
module can work with different model providers and vector stores.
"""

from collections.abc import Callable
from typing import Any


TextGenerator = Callable[[str], str]
TextListGenerator = Callable[[str], list[str]]
Retriever = Callable[[str], list[dict[str, Any]]]


def _unique_nonempty(items: list[str]) -> list[str]:
    """Remove blank and duplicate strings while preserving order."""
    result = []
    seen = set()

    for item in items:
        cleaned = item.strip()
        if cleaned and cleaned not in seen:
            result.append(cleaned)
            seen.add(cleaned)

    return result


def make_rewritten_queries(
    query: str,
    rewrite_fn: TextListGenerator,
) -> list[str]:
    """Return the original query plus alternative phrasings."""
    return _unique_nonempty([query, *rewrite_fn(query)])


def make_decomposed_queries(
    query: str,
    decompose_fn: TextListGenerator,
) -> list[str]:
    """Split a multi-part question into focused sub-questions."""
    subqueries = _unique_nonempty(decompose_fn(query))
    return subqueries or [query]


def make_step_back_queries(
    query: str,
    step_back_fn: TextGenerator,
) -> list[str]:
    """Return the specific query and a broader supporting query."""
    broader_query = step_back_fn(query)
    return _unique_nonempty([query, broader_query])


def make_hypothetical_passage(
    query: str,
    hypothetical_answer_fn: TextGenerator,
) -> str:
    """Create text used as a retrieval query, not as factual evidence."""
    return hypothetical_answer_fn(query).strip()


def retrieve_for_queries(
    queries: list[str],
    retrieve_fn: Retriever,
) -> list[dict[str, Any]]:
    """Retrieve for each query and deduplicate results by ID.

    Each result should contain at least:
        {"id": "chunk-123", "text": "The passage text"}

    The function records which queries found each result. It does not combine
    relevance scores from different searches because those scores may not be
    comparable.
    """
    results_by_id: dict[str, dict[str, Any]] = {}

    for query in _unique_nonempty(queries):
        for hit in retrieve_fn(query):
            if "id" not in hit or "text" not in hit:
                raise ValueError("Each retrieval result needs 'id' and 'text'")

            hit_id = str(hit["id"])

            if hit_id not in results_by_id:
                results_by_id[hit_id] = {
                    **hit,
                    "matched_queries": [query],
                }
            elif query not in results_by_id[hit_id]["matched_queries"]:
                results_by_id[hit_id]["matched_queries"].append(query)

    return list(results_by_id.values())


def multi_query_search(
    query: str,
    rewrite_fn: TextListGenerator,
    retrieve_fn: Retriever,
) -> list[dict[str, Any]]:
    """Search the original query and generated alternative phrasings."""
    queries = make_rewritten_queries(query, rewrite_fn)
    return retrieve_for_queries(queries, retrieve_fn)


def decomposition_search(
    query: str,
    decompose_fn: TextListGenerator,
    retrieve_fn: Retriever,
) -> list[dict[str, Any]]:
    """Search for each sub-question and combine the retrieved evidence."""
    subqueries = make_decomposed_queries(query, decompose_fn)
    return retrieve_for_queries(subqueries, retrieve_fn)


def step_back_search(
    query: str,
    step_back_fn: TextGenerator,
    retrieve_fn: Retriever,
) -> list[dict[str, Any]]:
    """Search both the specific question and its broader version."""
    queries = make_step_back_queries(query, step_back_fn)
    return retrieve_for_queries(queries, retrieve_fn)


def hyde_search(
    query: str,
    hypothetical_answer_fn: TextGenerator,
    retrieve_fn: Retriever,
) -> tuple[str, list[dict[str, Any]]]:
    """Search using a hypothetical passage, then return real retrieved chunks.

    The hypothetical passage is only a retrieval aid. It must not be used as
    evidence for the final answer.
    """
    hypothetical_passage = make_hypothetical_passage(
        query,
        hypothetical_answer_fn,
    )
    retrieved_chunks = retrieve_fn(hypothetical_passage)

    return hypothetical_passage, retrieved_chunks


if __name__ == "__main__":
    # Replace these demo callbacks with calls to your LLM and retriever.
    question = (
        "Can I return a damaged item, and how long does the refund take?"
    )

    def demo_decompose(query: str) -> list[str]:
        return [
            "What is the return policy for a damaged item?",
            "How long does a refund take?",
        ]

    def demo_retrieve(search_query: str) -> list[dict[str, Any]]:
        # Demonstration only: replace with BM25, vector, or hybrid retrieval.
        if "return" in search_query.lower() or "damaged" in search_query.lower():
            return [{
                "id": "policy-return-1",
                "text": "Damaged items may be returned within 30 days.",
            }]

        if "refund" in search_query.lower():
            return [{
                "id": "policy-refund-1",
                "text": "Refunds are processed within five business days.",
            }]

        return []

    evidence = decomposition_search(
        query=question,
        decompose_fn=demo_decompose,
        retrieve_fn=demo_retrieve,
    )

    print(f"Original question: {question}\n")
    print("Retrieved evidence:")
    for item in evidence:
        print(f'- [{item["id"]}] {item["text"]}')
        print(f'  Found by: {item["matched_queries"]}')
