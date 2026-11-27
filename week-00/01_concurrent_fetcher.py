"""
Program 01: Concurrent fetcher
Launch weeks A + B: set-up and Python for agents  |  Priority: Must

PROBLEM
Fetch many URLs concurrently with bounded concurrency, timeouts and retries.

Tasks:
  1. Fetch 50 URLs using ONE httpx.AsyncClient.
  2. Allow at most 5 requests in flight at a time (asyncio.Semaphore).
  3. Use a 10-second timeout per request.
  4. Retry on 429 and 5xx responses (with backoff).
  5. Time a sequential version and the concurrent version.

CHECK AGAINST
- Report sequential vs concurrent time
- Explain in a few lines why the concurrent version is faster
- Tip: use a test endpoint such as https://httpbin.org/delay/1
"""

# Write your code here.
