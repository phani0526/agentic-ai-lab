"""
Program 09: Raw HTTP call to an LLM
Week 1: AsyncIO and API calls  |  Priority: Must
SOURCE: COURSE · ext-AAI-1.2 slides 'raw_call.py'

PROBLEM
Call a chat endpoint with httpx/requests only: endpoint, method, headers, JSON body.

Tasks:
  1. POST to the OpenRouter chat endpoint with Authorization and JSON body.
  2. Print the full JSON response; extract choices[0].message.content and usage.
  3. Trigger a 401 (bad key) and a 400 (bad model) and print the error bodies.

CHECK AGAINST
- You can point to the four parts of the request
- You know where usage tokens live in the reply
"""

# Write your code here.
