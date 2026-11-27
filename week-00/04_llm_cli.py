"""
Program 04: llm-cli (tool)
Launch weeks A + B: set-up and Python for agents  |  Priority: Should

PROBLEM
A command-line tool for calling local or hosted models.

Tasks:
  1. Usage: python 04_llm_cli.py "prompt" --model ollama/<name>
            python 04_llm_cli.py "prompt" --model openrouter/<name>
  2. Route to Ollama or OpenRouter based on the model prefix.
  3. Stream the answer to the terminal as it arrives.
  4. At the end, print time to first token, total time and token counts.

CHECK AGAINST
- Works with both an Ollama model and an OpenRouter model
- The API key never appears in output
"""

# Write your code here.
