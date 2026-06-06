import json
import os
import uuid
from pathlib import Path
from typing import Any

from app.core.config import get_settings


class MemoryStore:
    def __init__(self) -> None:
        self.settings = get_settings()
        self.collection = None
        self.embedding_fn = None
        self.fallback_path = Path(self.settings.memory_fallback_path)
        self.fallback_path.parent.mkdir(parents=True, exist_ok=True)
        self._init_chroma()

    def _init_chroma(self) -> None:
        if not self.settings.enable_chroma:
            self.collection = None
            return
        try:
            import chromadb
            from chromadb.utils import embedding_functions

            os.makedirs(self.settings.chroma_path, exist_ok=True)
            client = chromadb.PersistentClient(path=self.settings.chroma_path)
            self.embedding_fn = embedding_functions.SentenceTransformerEmbeddingFunction(
                model_name=self.settings.embedding_model
            )
            self.collection = client.get_or_create_collection(
                name="astraos_memory",
                embedding_function=self.embedding_fn,
                metadata={"hnsw:space": "cosine"},
            )
        except Exception:
            self.collection = None

    def add_chunks(self, chunks: list[str], metadata: dict[str, Any]) -> int:
        clean_chunks = [chunk.strip() for chunk in chunks if chunk.strip()]
        if not clean_chunks:
            return 0

        ids = [str(uuid.uuid4()) for _ in clean_chunks]
        metadatas = [{**metadata, "chunk_index": i} for i, _ in enumerate(clean_chunks)]
        if self.collection:
            self.collection.add(ids=ids, documents=clean_chunks, metadatas=metadatas)
        else:
            data = self._read_fallback()
            for item_id, document, meta in zip(ids, clean_chunks, metadatas):
                data.append({"id": item_id, "document": document, "metadata": meta})
            self.fallback_path.write_text(json.dumps(data, indent=2), encoding="utf-8")
        return len(clean_chunks)

    def search(self, query: str, limit: int = 5) -> list[dict[str, Any]]:
        if self.collection:
            result = self.collection.query(query_texts=[query], n_results=limit)
            docs = result.get("documents", [[]])[0]
            metas = result.get("metadatas", [[]])[0]
            distances = result.get("distances", [[]])[0]
            return [
                {"text": doc, "metadata": meta or {}, "score": 1 - float(distance)}
                for doc, meta, distance in zip(docs, metas, distances)
            ]

        data = self._read_fallback()
        terms = {term.lower() for term in query.split() if len(term) > 2}
        scored = []
        for item in data:
            text = item["document"]
            score = sum(1 for term in terms if term in text.lower())
            if score:
                scored.append({"text": text, "metadata": item["metadata"], "score": score / max(len(terms), 1)})
        return sorted(scored, key=lambda item: item["score"], reverse=True)[:limit]

    def _read_fallback(self) -> list[dict[str, Any]]:
        if not self.fallback_path.exists():
            return []
        return json.loads(self.fallback_path.read_text(encoding="utf-8") or "[]")
