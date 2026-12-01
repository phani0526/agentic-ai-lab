"""
Program 01: Next-token loss calculator
Lecture 4: base model to assistant  |  Priority: Should

PROBLEM
Compute the pre-training loss by hand.

Tasks:
  1. For each token in a sentence, take the probability the model gave
     the true next token.
  2. Compute the loss -ln P(true token) for each.
  3. Compute the average loss over the sentence (and perplexity as a bonus).

CHECK AGAINST
- "mat" at P = 0.41 gives a loss of about 0.89 (slide 16)
"""

# Write your code here.
