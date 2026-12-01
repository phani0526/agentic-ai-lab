"""
Program 20: TTFT vs prompt length
Week 2: Foundations of LLMs (Lecture 3)  |  Priority: Must
SOURCE: COURSE · L2_llm_architecture_handson.ipynb §7 + Your turn 7

PROBLEM
Measure time to first token as the prompt grows.

Tasks:
  1. Stream responses for ~20, ~2k and ~7k token prompts; record TTFT and tokens/s.
  2. Plot TTFT vs prompt length; is it roughly linear?
  3. Answer: with a cached 5,000-token system prompt, what is saved: prefill, decode or both?

CHECK AGAINST
- TTFT grows with prompt length; decode speed stays roughly flat
"""

# Write your code here.
