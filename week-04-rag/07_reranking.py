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
