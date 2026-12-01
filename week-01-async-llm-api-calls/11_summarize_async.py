"""
Program 11: summarize.py: three summaries concurrently
Week 1: AsyncIO and API calls  |  Priority: Must
SOURCE: COURSE · ext-AAI-1.2 slides 'summarize.py' (annotated)

PROBLEM
Rebuild the deck's 20-line program and measure the async speed-up.

Tasks:
  1. AsyncOpenAI client; get_summary(document) coroutine.
  2. Summarise 3 documents sequentially, then with asyncio.gather; time both.
  3. Then do 10 documents with a Semaphore(3).

CHECK AGAINST
- gather is close to the slowest single call, not the sum
- Results come back in input order
"""

# Write your code here.
