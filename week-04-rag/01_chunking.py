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
"""Chunk text using fixed-size, overlapping, or recursive strategies."""

from typing import Any


def chunk_fixed(text: str, size: int, overlap: int = 0) -> list[str]:
    """Split text into fixed-size character chunks with optional overlap."""
    if size <= 0:
        raise ValueError("size must be greater than 0")
    if not 0 <= overlap < size:
        raise ValueError("overlap must be between 0 and size - 1")

    chunks = []
    step = size - overlap
    start = 0

    while start < len(text):
        end = start + size
        chunks.append(text[start:end])

        # Stop when this chunk has reached the end. This avoids a
        # redundant final chunk containing only already-seen overlap.
        if end >= len(text):
            break

        start += step

    return chunks


def chunk_recursive(
    text: str,
    size: int,
    separators: tuple[str, ...] = ("\n\n", "\n", ". ", " "),
) -> list[str]:
    """
    Prefer paragraph, line, sentence, then word boundaries.
    Fall back to fixed-size splitting for an unbroken long piece.
    """
    if size <= 0:
        raise ValueError("size must be greater than 0")

    text = text.strip()
    if not text:
        return []
    if len(text) <= size:
        return [text]

    for separator_index, separator in enumerate(separators):
        parts = text.split(separator)
        if len(parts) == 1:
            continue

        # Keep each separator attached to the text before it, so
        # punctuation and line breaks are not lost.
        units = [
            part + separator if index < len(parts) - 1 else part
            for index, part in enumerate(parts)
        ]

        chunks = []
        current = ""

        for unit in units:
            if len(unit) > size:
                if current.strip():
                    chunks.append(current.strip())
                    current = ""

                # Try smaller boundaries inside this oversized piece.
                smaller_separators = separators[separator_index + 1 :]
                if smaller_separators:
                    chunks.extend(
                        chunk_recursive(unit, size, smaller_separators)
                    )
                else:
                    chunks.extend(chunk_fixed(unit, size))
                continue

            if len(current) + len(unit) <= size:
                current += unit
            else:
                if current.strip():
                    chunks.append(current.strip())
                current = unit

        if current.strip():
            chunks.append(current.strip())

        return chunks

    # No natural separator could split the text enough.
    return chunk_fixed(text, size)


def add_metadata(
    chunks: list[str],
    document_id: str,
    source: str,
    extra_metadata: dict[str, Any] | None = None,
) -> list[dict[str, Any]]:
    """Attach source information and a chunk index to each chunk."""
    metadata = extra_metadata or {}

    return [
        {
            "text": chunk,
            "metadata": {
                **metadata,
                "document_id": document_id,
                "source": source,
                "chunk_index": index,
            },
        }
        for index, chunk in enumerate(chunks)
    ]


if __name__ == "__main__":
    text = (
        "RAG finds evidence. The model reads it. Then it answers.\n\n"
        "Chunking helps retrieval find focused passages."
    )

    print("Fixed-size with overlap:")
    print(chunk_fixed(text, size=35, overlap=5))

    print("\nRecursive:")
    recursive_chunks = chunk_recursive(text, size=35)
    print(recursive_chunks)

    print("\nChunks with metadata:")
    for record in add_metadata(
        recursive_chunks,
        document_id="guide-001",
        source="rag-guide.md",
        extra_metadata={"section": "chunking"},
    ):
        print(record)
