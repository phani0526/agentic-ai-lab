"""
Program 18: Decoding from scratch with your own loop
Week 2: Foundations of LLMs (Lecture 3)  |  Priority: Must
SOURCE: COURSE · L2_llm_architecture_handson.ipynb §5 + Your turn 5

PROBLEM
Write my_generate: call the model for one token at a time and choose it yourself.

Tasks:
  1. Greedy, top-k and top-p choosers over the returned logprobs.
  2. my_generate(prompt, n_tokens, chooser): append the chosen token and call again.
  3. Run greedy twice and sampled twice; then server-side temperature=0 twice; compare.
  4. Pick settings for a JSON tool call and for brainstorming 20 slogans.

CHECK AGAINST
- Greedy repeats, sampling varies
- T=0 server-side is usually but not always identical
"""

# Write your code here.
