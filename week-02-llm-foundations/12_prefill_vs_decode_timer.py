"""
Program 12: Prefill vs decode timer
Week 2: Foundations of LLMs (Lecture 3)  |  Priority: Must

PROBLEM
Measure the two phases of inference with streaming.

Tasks:
  1. Stream a response to a ~10-token prompt.
  2. Stream a response to a ~10,000-token prompt.
  3. For each, measure time to first token (TTFT) and tokens per second
     after the first token.
  4. Print a small comparison table.

CHECK AGAINST
- TTFT is much higher for the long prompt (prefill cost)
- Tokens per second stay about the same (decode cost) (slide 41)
"""

# Write your code here.
