from pathlib import Path

import fitz

from app.core.llm import generate
from app.storage.memory_store import MemoryStore


def chunk_text(text: str, size: int = 900, overlap: int = 120) -> list[str]:
    words = text.split()
    chunks = []
    start = 0
    while start < len(words):
        end = start + size
        chunks.append(" ".join(words[start:end]))
        start = max(end - overlap, start + 1)
    return chunks


class MemoryAgent:
    def __init__(self) -> None:
        self.store = MemoryStore()

    def ingest_pdf(self, file_path: Path, filename: str) -> dict:
        doc = fitz.open(file_path)
        pages = []
        for page_number, page in enumerate(doc, start=1):
            text = page.get_text("text").strip()
            if text:
                pages.append(f"[Page {page_number}]\n{text}")
        full_text = "\n\n".join(pages)
        chunks = chunk_text(full_text)
        count = self.store.add_chunks(chunks, {"source": filename, "type": "pdf"})
        return {"filename": filename, "pages": len(doc), "chunks": count}

    async def answer(self, question: str) -> dict:
        contexts = self.store.search(question, limit=5)
        context_text = "\n\n".join(
            f"Source: {item['metadata'].get('source', 'memory')}\n{item['text']}" for item in contexts
        )
        prompt = (
            "Answer using the uploaded memory context. If context is weak, say what is missing.\n\n"
            f"Question: {question}\n\nContext:\n{context_text}"
        )
        answer = await generate(prompt, system="You are the AstraOS Memory Agent. Cite document names when useful.")
        return {"answer": answer, "sources": [item["metadata"] for item in contexts], "matches": contexts}
