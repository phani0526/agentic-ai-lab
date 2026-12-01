"""
Program 08: Sampler: greedy, top-k, top-p
Week 2: Foundations of LLMs (Lecture 3)  |  Priority: Must

PROBLEM
Implement three decoding strategies on a probability distribution.

Tasks:
  1. Greedy: always pick the most likely word.
  2. Top-k: keep the k most likely words, renormalise, sample.
  3. Top-p (nucleus): keep the smallest set whose probability reaches p,
     renormalise, sample.
  4. Draw 1,000 samples with each and plot how often each word comes out.

CHECK AGAINST
- top-k = 3 -> 0.53 / 0.28 / 0.19 (slide 33)
- top-p = 0.6 -> 0.65 / 0.35 (slide 33)
"""

# Write your code here.
