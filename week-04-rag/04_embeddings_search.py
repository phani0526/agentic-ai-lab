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
