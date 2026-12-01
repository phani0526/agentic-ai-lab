"""
Program 09: Pairwise judge (reward-model idea)
Lecture 4: base model to assistant  |  Priority: Stretch

PROBLEM
Imitate preference data with an LLM judge.

Tasks:
  1. Generate two answers to the exam message ("I aced my exam!...").
  2. Ask an LLM judge to pick the better one (A or B) and give a reason.
  3. Run it over 10 prompts and save the results.
  4. Bonus: swap the A/B order and check if the judge changes its mind.

CHECK AGAINST
- Mirrors the "B > A" slide (slide 30)
- Note: this is an LLM judge, not a trained reward model
"""

# Write your code here.
