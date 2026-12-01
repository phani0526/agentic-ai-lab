"""
Program 12: sentiment.py: structured output with Pydantic
Week 1: AsyncIO and API calls  |  Priority: Must
SOURCE: COURSE · ext-AAI-1.2 slides 'sentiment.py'

PROBLEM
Get a typed Sentiment object from the model instead of a string.

Tasks:
  1. Sentiment(label: Literal['positive','neutral','negative'], confidence: float 0..1, reason: str).
  2. Use client.beta.chat.completions.parse(..., response_format=Sentiment) on 5 reviews.
  3. Branch on result.label in code (e.g. route negatives to 'support').

CHECK AGAINST
- parsed is a Sentiment object
- No string matching anywhere in your branching
"""

# Write your code here.
