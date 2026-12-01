"""
Program 02: TF-IDF search
Week 4: Retrieval-Augmented Generation  |  Priority: Must
(Phase 1 · plan §3 · Week 4 PDF §7)

PROBLEM
Build lexical search from scratch and see where it fails.

Tasks:
  1. Tokenize, build the vocabulary and document frequencies.
  2. Compute a TF-IDF vector per chunk (sparse dict is fine).
  3. Score a query by cosine similarity and return the top-k chunks.
  4. Run one exact-term query (an error code or product name) and one paraphrased query.

CHECK AGAINST
- A word present in every chunk gets idf 0 (plain idf)
- The paraphrased query ('forgot my login' vs 'reset password') scores 0
"""

# Write your code here.
