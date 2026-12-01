"""
Program 16: The next-token distribution via logprobs
Week 2: Foundations of LLMs (Lecture 3)  |  Priority: Must
SOURCE: COURSE · L2_llm_architecture_handson.ipynb §3 + Your turn 3

PROBLEM
Read the model's top-15 next-token probabilities over the wire.

Tasks:
  1. next_token_distribution(prompt): max_tokens=1, logprobs=True, top_logprobs=15 (a model that returns logprobs).
  2. Compare 'The capital of France is' with 'My favourite hobby is'.
  3. Find a flatter prompt; then prepend 'I am terrified of water.' and show the shift.

CHECK AGAINST
- The capital prompt is peaked, the hobby prompt is flat
- Adding context visibly moves probability mass
"""

# Write your code here.
