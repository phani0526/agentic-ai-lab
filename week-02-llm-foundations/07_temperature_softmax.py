"""
Program 07: Temperature softmax
Week 2: Foundations of LLMs (Lecture 3)  |  Priority: Must

PROBLEM
Apply softmax(z / T) for any temperature T.

Tasks:
  1. Write softmax_with_temperature(logits, T).
  2. Recover logits from the slide's probabilities using z = ln(p).
  3. Re-apply softmax at T = 1 (should give the original back) and at T = 2.
  4. Try T -> 0 and large T and describe what happens.

CHECK AGAINST
- T = 2 gives 0.32 / 0.23 / 0.19 / 0.14 / 0.11 (slide 31)
"""

# Write your code here.
