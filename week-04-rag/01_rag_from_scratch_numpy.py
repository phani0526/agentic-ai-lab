"""RAG stages 1-4 from scratch: chunking, TF-IDF, cosine, brute-force kNN.
No downloads needed: runs with numpy only."""
import math
import re
from collections import Counter

import numpy as np


# --- Stage 2: fixed-size chunking with overlap ----------------------------
def chunk_fixed(text: str, size: int, overlap: int) -> list[str]:
    if not 0 <= overlap < size:
        raise ValueError("need 0 <= overlap < size")
    step = size - overlap
    return [text[i:i + size] for i in range(0, max(len(text) - overlap, 1), step)]


def chunk_recursive(text: str, size: int, seps=("\n\n", "\n", ". ", " ")) -> list[str]:
    """Split on the biggest separator that keeps pieces under `size`."""
    if len(text) <= size:
        return [text]
    for sep in seps:
        parts = text.split(sep)
        if len(parts) > 1:
            chunks, cur = [], ""
            for j, p in enumerate(parts):
                piece = p + (sep if j < len(parts) - 1 else "")
                if len(cur) + len(piece) <= size:
                    cur += piece
                else:
                    if cur:
                        chunks.append(cur.strip())
                    cur = piece if len(piece) <= size else ""
                    if len(piece) > size:                 # still too big: go finer
                        chunks += chunk_recursive(p, size, seps[seps.index(sep) + 1:])
            if cur.strip():
                chunks.append(cur.strip())
            return chunks
    return chunk_fixed(text, size, 0)


# --- Stage 3a: lexical search with TF-IDF ---------------------------------
def tokens(s: str) -> list[str]:
    return re.findall(r"[a-z0-9]+", s.lower())


def tfidf_matrix(docs: list[str]):
    vocab = sorted({w for d in docs for w in tokens(d)})
    n = len(docs)
    df = Counter(w for d in docs for w in set(tokens(d)))
    idf = {w: math.log((1 + n) / (1 + df[w])) + 1 for w in vocab}   # smoothed idf
    def vec(text):
        tf = Counter(tokens(text))
        return np.array([tf[w] * idf[w] for w in vocab], dtype=float)
    return vocab, idf, vec


# --- Stage 3b: cosine similarity ------------------------------------------
def cosine(a: np.ndarray, b: np.ndarray) -> float:
    na, nb = np.linalg.norm(a), np.linalg.norm(b)
    return 0.0 if na == 0 or nb == 0 else float(a @ b / (na * nb))


# --- Stage 4: brute-force kNN (what HNSW approximates) --------------------
def knn(query: np.ndarray, matrix: np.ndarray, k: int) -> list[tuple[int, float]]:
    q = query / np.linalg.norm(query)
    m = matrix / np.linalg.norm(matrix, axis=1, keepdims=True)
    scores = m @ q                                   # cosine = dot of unit vectors
    top = np.argsort(-scores)[:k]
    return [(int(i), round(float(scores[i]), 3)) for i in top]


if __name__ == "__main__":
    text = "RAG retrieves evidence. The model answers from it. This reduces hallucination."
    print(chunk_fixed(text, 30, 10))
    print(chunk_recursive(text, 40))

    docs = ["refund policy for damaged items",
            "how to reset your password",
            "refund takes five business days",
            "shipping times for international orders"]
    vocab, idf, vec = tfidf_matrix(docs)
    print({w: round(idf[w], 2) for w in ("refund", "password", "for")})
    M = np.stack([vec(d) for d in docs])
    print(knn(vec("when will my refund arrive"), M, k=2))
    print(cosine(vec("reset password"), vec("forgot my login")))   # 0.0: no shared words

    rng = np.random.default_rng(0)
    E = rng.normal(size=(10_000, 384))
    print(knn(E[42] + 0.01 * rng.normal(size=384), E, k=3)[0])    # finds item 42
