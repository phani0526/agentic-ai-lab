"""
Program 17: Temperature on real logprobs
Week 2: Foundations of LLMs (Lecture 3)  |  Priority: Must
SOURCE: COURSE · L2_llm_architecture_handson.ipynb §4 + Your turn 4

PROBLEM
Apply softmax(z/T) to the probabilities from program 16.

Tasks:
  1. Re-normalise the top-15 at T = 0.5, 1.0, 2.0.
  2. Compare the least likely token's probability at T=2.0 vs T=1.0.
  3. One sentence: why high temperature produces occasional gibberish.

CHECK AGAINST
- Low T sharpens, high T flattens; the ranking never changes
"""

# Write your code here.
