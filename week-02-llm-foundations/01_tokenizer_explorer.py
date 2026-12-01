"""
Program 01: Tokenizer explorer
Week 2: Foundations of LLMs (Lecture 3)  |  Priority: Must

PROBLEM
Use tiktoken (cl100k_base) to print the tokens and token IDs for any text.

Tasks:
  1. Load the cl100k_base encoding.
  2. Accept text as input and encode it into token IDs.
  3. Print each token next to its ID, and the total token count.
  4. Decode the IDs back to text and verify it matches the original.
  5. Run it on: "The cat sat on the", "strawberry", "unhappiness", "1234567890".
  6. Report the token ratio for the same sentence in Hindi vs English.

CHECK AGAINST
- "The cat sat on the" -> [791, 8415, 7731, 389, 279]
- Hindi uses about 2-3x the tokens of English (slides 9-10)
"""

import tiktoken
