"""
Program 11: RAG_Basics notebook redone, then the course stack vs your pipeline
Week 4: Retrieval-Augmented Generation  |  Priority: Must
SOURCE: COURSE · RAG_Basics.ipynb Parts 1-4 + overall pipeline (do this FIRST, before 01-10)

PROBLEM
Rebuild program 10 with real tools, then compare it with your hand-built version.

Tasks:
  0. Reproduce the notebook yourself: Part 1 imports/env, Part 2 indexing (WebBaseLoader on the
     blog post, 300/50 splitter, all-mpnet-base-v2, Chroma), Part 3 retrieval, Part 4 generation
     (Gemma 3 4B / Phi-3), then the overall pipeline on the two arXiv papers.
  1. Load real sources: one web page (WebBaseLoader) and one PDF (PyPDFLoader); keep metadata.
  2. Split with RecursiveCharacterTextSplitter.from_tiktoken_encoder (300 / 50).
  3. Embed with HuggingFaceEmbeddings (all-MiniLM-L6-v2, normalize_embeddings=True).
  4. Store in a persistent Chroma collection (persist_directory); reload it in a new run;
     update one document and delete one, and confirm stale chunks are gone.
  5. Retrieve with MMR, k=4; format context with sources (fix 3 from the PDF).
  6. Generate with a real LLM: OpenRouter, or Gemma 3 4B / Phi-3 via a Hugging Face
     pipeline in Colab (GPU runtime).
  7. Run the golden set from 09 against this pipeline AND program 10; print both reports.

CHECK AGAINST
- Reloading the persisted store needs no re-embedding
- Answers cite real source URLs/files
- You can name one thing the framework did for you and one thing it hid
- Recall@4 and MRR are reported side by side for the hand-built and LangChain versions
"""

# Write your code here.
