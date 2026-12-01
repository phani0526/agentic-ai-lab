"""
Program 02: Message union (Pydantic)
Launch weeks A + B: set-up and Python for agents  |  Priority: Must

PROBLEM
Model an LLM message that is EITHER text OR a tool call.

Tasks:
  1. Write a TextMessage model and a ToolCallMessage model.
  2. Combine them into a discriminated union (a "type" field decides which).
  3. Write 10 tests in tests/test_w00_message_union.py:
     5 valid payloads and 5 that must FAIL validation for a specific reason.

CHECK AGAINST
- All 10 tests pass
- You can explain why each of the 5 invalid payloads fails
"""

# Write your code here.
