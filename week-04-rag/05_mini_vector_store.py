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
