"""
Program 08: Query strategies
Week 4: Retrieval-Augmented Generation  |  Priority: Should
(Phase 2 · plan §8)

PROBLEM
Rewrite the question before retrieval, behind one interface.

Tasks:
  1. Define strategy(question) -> list[str] of search queries.
  2. Implement rewrite, multi-query, decomposition, step-back and HyDE (LLM calls).
  3. Retrieve with each and merge results with RRF from 06.
  4. Log the extra LLM calls, latency and cost per strategy.

CHECK AGAINST
- HyDE's hypothetical answer is used only for searching, never as evidence
- Decomposition helps multi-part questions; it adds calls
"""

# Write your code here.
