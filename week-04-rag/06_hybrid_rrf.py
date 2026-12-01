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
