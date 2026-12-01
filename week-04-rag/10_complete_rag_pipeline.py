"""
Program 10: Complete RAG pipeline
Week 4: Retrieval-Augmented Generation  |  Priority: Must
(Phase 5 · plan Phase 5 · uses 01-09)

PROBLEM
One small, inspectable end-to-end RAG system.

Tasks:
  1. Ingest the corpus -> chunk -> index (BM25 + embeddings) with metadata.
  2. Retrieve -> filter by user/tenant -> rerank -> build a compact, deduplicated, cited context.
  3. Generate an answer that cites chunk ids and says 'I don't know' when evidence is missing.
  4. Log every stage (query, candidates, scores, context, answer) so a wrong answer can be traced.
  5. Run the golden set from 09 and print the report.

CHECK AGAINST
- Every claim in an answer has a citation that exists in the context
- A question outside the corpus gets an honest 'I don't know'
- A user never receives another tenant's chunks
"""

# Write your code here.
