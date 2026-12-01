# agentic-ai-lab

My build-in-public lab for a five-month agentic AI journey.

## Structure
- `week-NN-topic/`: exercises for that course week (folder number = course week)
- `notes/`: concept summaries and tool cards
- `tests/`: tests run in CI

| Folder | Course week | Topic |
|---|---|---|
| `week-00-setup-python-for-agents` | Week 0, 1 Nov (pre-work) | Environment check, asyncio basics, Pydantic, Python properties |
| `week-01-async-llm-api-calls` | Week 1, 14 Nov | First LLM API calls, retries, model race, SSE parsing, fallbacks, structured output |
| `week-02-llm-foundations` | Week 2, 21 Nov | Tokenizers, BPE, embeddings, attention, sampling, KV cache, prefill/decode, prompt caching |
| `week-03-base-model-to-assistant` | Week 3, 30 Nov | Next-token loss, base vs instruct, chat templates, system prompts, prompt injection, ICL, pairwise judge |
| `week-04-rag` | Week 4, 5 Dec | 00 warm-up + 10 programs from the Week 4 RAG Study Plan: chunking, TF-IDF, BM25, embeddings, vector store, hybrid RRF, reranking, query strategies, evaluation, full pipeline |
| `week-05` … `week-16` | later weeks | Renamed to `week-NN-topic` when the week starts |

## Setup
uv sync
cp .env.example .env   # add your keys

## Rules
- **Course first.** Everything in the course material comes first: concepts, tools, the slides' demo programs and every exercise in the course notebooks. Notebooks are reference only; every exercise is redone by hand here. Then the PLAN programs, then EXTRA. Each week folder's README lists programs in that order (Source: COURSE / PLAN / EXTRA).
- No graded assignments or course materials in this repo.
- No secrets: `.env` is git-ignored.
