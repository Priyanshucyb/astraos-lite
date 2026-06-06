# AstraOS Lite

**Human -> Intent -> Task**

Tagline: **Stop using apps. Start expressing intent.**

AstraOS Lite is a free and open-source hackathon MVP for intent-based computing. Instead of forcing users to manually jump between apps, AstraOS understands a user goal and routes it to the right specialized agent.

## MVP Agents

- **Memory Agent:** Upload PDFs, store chunks in ChromaDB, answer questions from documents.
- **Research Agent:** Search the web with DuckDuckGo Search, summarize findings, return sources.
- **Planner Agent:** Convert complex goals into timelines, checklists, and workflows.
- **Android Agent:** DroidRun-ready adapter for opening Android apps such as Calculator and Settings.

## Tech Stack

- Frontend: Next.js + Tailwind CSS
- Backend: FastAPI
- LLM: Ollama
- Model: Qwen 3 8B preferred, Qwen 3 4B fallback
- Vector DB: ChromaDB
- PDF Processing: PyMuPDF
- Orchestration: Simple Python agent router

## Run Locally

### Backend

```bash
cd backend
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
uvicorn app.main:app --reload --port 8000
```

### Ollama

```bash
ollama pull qwen3:8b
ollama serve
```

If memory is limited:

```bash
ollama pull qwen3:4b
```

Then set `OLLAMA_MODEL=qwen3:4b` in `backend/.env`.

For the live hackathon demo, `ENABLE_LLM=false` by default so the app responds instantly. After the demo path is stable, set this to use Ollama responses:

```env
ENABLE_LLM=true
```

For hackathon reliability, memory starts in instant JSON fallback mode by default. To use ChromaDB embeddings after downloading the embedding model, set:

```env
ENABLE_CHROMA=true
```

### Frontend

```bash
cd frontend
npm install
npm run dev
```

Open `http://localhost:3000`.

## Demo Flow

1. Show the problem: current flow is Human -> App -> Task.
2. Open AstraOS Lite and type: `Open Calculator on my Android phone`.
3. Trigger Android Agent. If DroidRun is connected, Calculator opens. If not, show simulation mode.
4. Upload a PDF and ask a question from it.
5. Run a research query and show sources.
6. Ask Planner Agent to generate a 24-hour execution plan.
7. Close with: future flow is Human -> AstraOS -> Task.

## Folder Structure

```text
astraos-lite/
  backend/
    app/
      agents/
      core/
      storage/
    uploads/
    data/
  frontend/
    app/
    components/
  docs/
```

## Hackathon Positioning

AstraOS Lite is not "another chatbot." It is a thin operating layer that coordinates tools. The Android Agent makes the idea tangible because judges can see intent becoming action on a real device.
