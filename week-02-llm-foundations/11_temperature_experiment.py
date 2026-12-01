"""
Program 11: Temperature API experiment
Week 2: Foundations of LLMs (Lecture 3)  |  Priority: Must

PROBLEM
Send the same prompt to a real model at different temperatures.

Tasks:
  1. Send one prompt at T = 0, twice.
  2. Send the same prompt at T = 1, twice.
  3. Log the prompt, model, settings and all 4 outputs to a JSON file.
  4. Compare the outputs.

CHECK AGAINST
- The T = 0 runs are mostly identical, but this is not guaranteed (slide 35)
"""

import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY"),
)

print("API key loaded:", bool(os.getenv("OPENROUTER_API_KEY")))
# print("Model:", model)


def generate_response(temperature: float) -> str:
    prompt = """
A developer finds that their production API is returning HTTP 500 errors.
Explain three possible causes in a concise response.
"""
    model = os.getenv("OPENROUTER_MODEL")
    if model is not None:
        response = client.chat.completions.create(
            model=model,
            messages=[
                {
                    "role": "user",
                    "content": prompt,
                }
            ],
            temperature=temperature,
            max_tokens=250,
        )
        if response.choices and response.choices[0].message.content:
            return response.choices[0].message.content
    return ""  # or None, or raise an error — pick what your caller expects


print(generate_response(1))

###
# Here are three possible causes for HTTP 500 Internal Server Errors:
#
# 1.  **Unhandled Code Exceptions:** A bug in the application logic (e.g., a null pointer reference, division by zero, or an uncaught promise rejection) causing the process to crash or throw an exception that isn't caught by a try-catch block.
# 2.  **Database Connectivity Issues:** The API cannot communicate with the database due to incorrect credentials, a network timeout, a crashed database instance, or the database reaching its maximum connection limit.
# 3.  **Resource Exhaustion or Infrastructure Failure:** The server has run out of critical resources (such as RAM or disk space), or a dependent downstream service/third-party API is failing and the application is not handling that failure gracefully.
####
#


# Here are three possible causes for HTTP 500 Internal Server Errors:
#
# 1.  **Unhandled Code Exceptions:** A bug in the application logic (e.g., a null pointer exception, dividing by zero, or a type error) that was not caught by a try-catch block, causing the process to crash.
# 2.  **Database Failures:** The API cannot communicate with the database due to incorrect credentials, a timed-out connection, a locked table, or the database server being offline.
# 3.  **Infrastructure/Resource Exhaustion:** The server has run out of critical resources, such as memory (Out of Memory error), disk space, or available CPU, preventing the application from processing the request.
#
