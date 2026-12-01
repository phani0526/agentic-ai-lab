"""
Program 06: Attention from scratch (NumPy)
Week 2: Foundations of LLMs (Lecture 3)  |  Priority: Must

PROBLEM
Implement attention step by step in NumPy. No API, no loops over tokens.

Tasks:
  (a) Softmax over the slide's 5 scores: [1.0, 3.2, 2.9, 2.5, 1.4].
  (b) Full scaled dot-product attention:
        Q.K^T / sqrt(d_k) -> causal mask -> softmax -> .V
  (c) Multi-head: split into heads, attend in each, concatenate.

CHECK AGAINST
- (a) -> 0.04 / 0.40 / 0.29 / 0.20 / 0.07 (slide 26)
- (b) every row of weights sums to 1; the upper triangle is exactly 0 (slide 28)
"""

# Write your code here.
