"""
Program 03: BM25 search
Week 4: Retrieval-Augmented Generation  |  Priority: Must
(Phase 1 · plan §3 · Week 4 PDF §7)

PROBLEM
Implement BM25 and understand k1 and b.

Tasks:
  1. Implement BM25 scoring with k1 = 1.5, b = 0.75.
  2. Show term-frequency saturation: a chunk repeating a word 10 times vs once.
  3. Show length normalisation: the same match in a short vs a long chunk.
  4. Compare rankings with 02_tfidf_search on the same queries; optionally check against the rank_bm25 package.

CHECK AGAINST
- The 10th repetition of a word adds far less than the 2nd
- With b = 0 length no longer matters
"""

# Write your code here.
