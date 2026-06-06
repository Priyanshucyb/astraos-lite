# Architecture

## Product Principle

Current: **Human -> App -> Task**

Future: **Human -> AstraOS -> Task**

AstraOS Lite accepts a natural-language intent and routes it to specialized agents. The MVP favors reliability, visible progress, and demo clarity over complex autonomous behavior.

## High-Level Flow

```mermaid
flowchart LR
  U["User"] --> UI["Next.js Intent Console"]
  UI --> API["FastAPI API"]
  API --> O["Agent Orchestrator"]
  O --> M["Memory Agent"]
  O --> R["Research Agent"]
  O --> P["Planner Agent"]
  O --> A["Android Agent"]
  M --> C["ChromaDB"]
  M --> PDF["PyMuPDF"]
  R --> WEB["DuckDuckGo Search"]
  P --> LLM["Ollama + Qwen 3"]
  A --> DR["DroidRun"]
  C --> LLM
  WEB --> LLM
```

## Agent Responsibilities

**Orchestrator**

- Classifies intent using simple keyword routing for hackathon reliability.
- Sends the request to one focused agent.
- Returns the selected agent name and result payload.

**Memory Agent**

- Accepts PDF uploads.
- Extracts text using PyMuPDF.
- Splits text into overlapping chunks.
- Stores chunks in ChromaDB with SentenceTransformer embeddings.
- Falls back to JSON keyword search if Chroma or embeddings fail.

**Research Agent**

- Uses DuckDuckGo Search for free web lookup.
- Sends snippets to the local LLM.
- Returns a concise brief and source URLs.

**Planner Agent**

- Converts broad goals into actionable phases.
- Optimized for hackathon execution, schedules, and workflows.

**Android Agent**

- Uses DroidRun when enabled.
- Simulates actions when DroidRun is disabled, so the UI demo does not break.
- Priority demo actions: open Calculator, open Settings, open Camera.

## Database Design

### ChromaDB Collection: `astraos_memory`

Each chunk stores:

- `id`: UUID
- `document`: extracted text chunk
- `metadata.source`: original PDF filename
- `metadata.type`: `pdf`
- `metadata.chunk_index`: chunk number

### Fallback JSON

`backend/data/memory.json`

```json
[
  {
    "id": "uuid",
    "document": "chunk text",
    "metadata": {
      "source": "file.pdf",
      "type": "pdf",
      "chunk_index": 0
    }
  }
]
```

## Why Simple Orchestration Wins Here

For a 24-hour hackathon, deterministic routing is better than a complex agent graph because it is easier to debug live. LangGraph can be added later, but the MVP should keep the WOW factor on Android execution and polished user flow.
