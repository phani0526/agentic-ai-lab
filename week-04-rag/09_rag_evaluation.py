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
