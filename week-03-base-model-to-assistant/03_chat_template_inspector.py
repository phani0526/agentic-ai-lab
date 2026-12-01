"""
Program 03: Chat-template inspector
Lecture 4: base model to assistant  |  Priority: Must

PROBLEM
See the raw string a chat model actually receives.

Tasks:
  1. Load the tokenizer of a small instruct model with transformers
     (tokenizer only, no GPU needed).
  2. Build a messages list (system, user, assistant).
  3. Print tokenizer.apply_chat_template(messages, tokenize=False).
  4. Rebuild the same string by hand and assert the two match.

CHECK AGAINST
- You can see the role tokens; "chat is one stream" (slide 24)
"""

# Write your code here.
