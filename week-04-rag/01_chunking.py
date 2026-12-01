"""
Program 01: Chunking
Week 4: Retrieval-Augmented Generation  |  Priority: Must
(Phase 1 · plan §2 · Week 4 PDF §5)

PROBLEM
Split documents into chunks and see what each method does at the boundaries.

Tasks:
  1. Load 2-3 files from ../corpus into Document(text, metadata) objects.
  2. Implement fixed-size chunking (in tokens, with tiktoken) with and without overlap.
  3. Implement recursive chunking with separators \n\n, \n, '. ', ' '.
  4. Carry source, section and chunk index into every chunk's metadata.
  5. Print the chunk boundaries for one document with each method and mark where sentences are cut.

CHECK AGAINST
- 5,000 tokens at size 500 / overlap 100 gives 13 chunks
- Recursive chunks never cut mid-sentence unless a sentence is longer than the size
- Every chunk still knows its source and section
"""

# Write your code here.
