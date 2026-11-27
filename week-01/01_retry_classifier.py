"""
Program 01: Retry classifier
Week 1: AsyncIO and API calls  |  Priority: Must

PROBLEM
Decide which failures are safe to retry, and how long to wait.

Tasks:
  1. Write is_retryable(exc) -> bool.
  2. Write a backoff policy with jitter: delay(attempt) -> seconds.
  3. BEFORE coding, write down your prediction for each of the 8 cases.
  4. Write 8 unit tests in tests/test_w01_retry_classifier.py:
     429, 503, 400, 401, connect error, read timeout,
     validation error, success.

CHECK AGAINST
- All 8 cases behave as you predicted in writing beforehand
- You can explain why jitter matters when many clients retry at once
"""

# Write your code here.
