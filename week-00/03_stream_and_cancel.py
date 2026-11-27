"""
Program 03: Stream and cancel
Launch weeks A + B: set-up and Python for agents  |  Priority: Should

PROBLEM
Prove that cleanup runs when a streaming consumer is cancelled.

Tasks:
  1. Write an async generator that yields words with a small delay.
  2. Consume it in a task.
  3. Cancel the consumer after 2 seconds.
  4. Log a cleanup line from the generator (try/finally).

CHECK AGAINST
- The cleanup log line appears every time you run it
"""

# Write your code here.
