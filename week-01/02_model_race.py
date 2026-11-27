"""
Program 02: Model race
Week 1: AsyncIO and API calls  |  Priority: Must

PROBLEM
Send one prompt to several models at the same time.

Tasks:
  1. Pick 3 models on OpenRouter.
  2. Call them concurrently with asyncio.TaskGroup.
  3. Give each call its own timeout.
  4. Stream each response and record TTFT and total time.
  5. Record input/output tokens and cost for each.

CHECK AGAINST
- A table of TTFT, total time, tokens and cost per model
- You can explain what TaskGroup does when one call fails
"""

# Write your code here.
