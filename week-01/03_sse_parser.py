"""
Program 03: SSE parser
Week 1: AsyncIO and API calls  |  Priority: Must

PROBLEM
Parse a Server-Sent Events stream that arrives in arbitrary byte chunks.

Tasks:
  1. Write a parser that accepts bytes chunk by chunk and yields
     complete events (data lines, blank-line separators).
  2. Handle events split across chunks, and chunks holding several events.
  3. Handle the "data: [DONE]" end marker.
  4. Write tests in tests/test_w01_sse_parser.py with chunk boundaries
     in awkward places (mid-line, mid-"data:", mid-UTF-8 character).

CHECK AGAINST
- All tests with awkward chunk boundaries pass
"""

# Write your code here.
