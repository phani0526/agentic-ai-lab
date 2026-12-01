"""
Program 19: Attention from outside: minimal pairs
Week 2: Foundations of LLMs (Lecture 3)  |  Priority: Must
SOURCE: COURSE · L2_llm_architecture_handson.ipynb §6 + Your turn 6

PROBLEM
Flip the top next token by changing one context word.

Tasks:
  1. Build pairs like 'river bank' vs 'cash bank' and read the top-5 next tokens.
  2. Move the deciding word 5, 15, 30 tokens away; does the effect survive?

CHECK AGAINST
- A single word changes the prediction
- The effect survives distance (why attention beat RNNs)
"""

# Write your code here.
