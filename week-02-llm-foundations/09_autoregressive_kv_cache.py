"""
Program 09: Autoregressive loop + KV-cache counter
Week 2: Foundations of LLMs (Lecture 3)  |  Priority: Should

PROBLEM
Simulate generation and count the work with and without a KV cache.

Tasks:
  1. Build a toy next-token model (for example a bigram table).
  2. Run the loop: predict -> sample -> append -> repeat.
  3. Count tokens processed per step WITHOUT a cache (whole sequence each step).
  4. Count tokens processed per step WITH a cache (only the new token).
  5. Print both counts per step and the totals.

CHECK AGAINST
- Without a cache, work per step grows 6, 7, 8, ...
- With a cache, each step processes 1 token (slide 39)
"""

# Write your code here.
