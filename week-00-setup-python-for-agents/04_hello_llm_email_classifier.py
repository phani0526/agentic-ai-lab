"""
Program 04: Hello, LLM: email classifier
Week 0: Pre-work  |  Priority: Must
SOURCE: COURSE · Pre-Work Guide, hands-on exercise 'Hello, LLM'

PROBLEM
Classify an email into a typed, validated object with one LLM call.

Tasks:
  1. Pydantic model EmailClassification: category (spam/promo/personal/work), urgency (low/medium/high), one_line_summary.
  2. classify_email(text) using the provider's structured-output mode (response_format=EmailClassification).
  3. Run it on 5 emails you write (one of each category + one ambiguous).
  4. Fallback path: JSON mode + validation + one repair retry when structured output is unavailable.

CHECK AGAINST
- Every result is an EmailClassification object, never a raw string
- An invalid model reply triggers exactly one repair attempt
"""

# Write your code here.
