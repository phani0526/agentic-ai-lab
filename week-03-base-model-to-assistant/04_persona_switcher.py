"""
Program 04: Persona switcher
Lecture 4: base model to assistant  |  Priority: Must

PROBLEM
Change behaviour with the system prompt alone.

Tasks:
  1. Use one model and one user question: "Why did my code crash?"
  2. Run it with several system prompts: tutor, terse engineer,
     JSON-only, pirate.
  3. For the JSON persona, validate the output with a Pydantic model
     with fields {cause, fix}.
  4. Print all outputs side by side.

CHECK AGAINST
- Clearly different behaviours, and valid {cause, fix} JSON (slide 37)
"""

# Write your code here.
