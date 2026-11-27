"""
Program 10: Prompt-cache order test
Lecture 3: LLM internals  |  Priority: Should

PROBLEM
Show that prompt caching works on prefixes.

Tasks:
  Send a long, fixed system prompt several times:
    (a) unchanged
    (b) with the LAST word changed
    (c) with the FIRST word changed
  Read the cached-token fields from the response's usage data each time.

CHECK AGAINST
- (a) and (b) hit the cache; (c) misses
  (slide 41, and the "Think" question on Lecture 4 slide 40)
- Not every provider reports cached tokens, so pick one that does
"""

# Write your code here.
