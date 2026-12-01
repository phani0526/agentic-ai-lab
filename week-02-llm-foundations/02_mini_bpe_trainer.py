"""
Program 02: Mini BPE trainer
Week 2: Foundations of LLMs (Lecture 3)  |  Priority: Stretch

PROBLEM
Learn byte-pair-encoding merges from a small text, then tokenize new words with them.

Tasks:
  1. Split a small corpus into words, and each word into characters.
  2. Repeatedly count adjacent pairs and merge the most frequent pair.
  3. Record each merge in order.
  4. Tokenize unseen words by applying the merges in the same order.
  5. Print how words get split into subwords.

CHECK AGAINST
- "unhappiness" -> pieces like un / happi / ness (slide 8)
- You can trace each merge by hand
"""

# Write your code here.
