# AstraOS Lite Backend

FastAPI backend for the AstraOS Lite hackathon MVP.

## Setup

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
uvicorn app.main:app --reload --port 8000
```

## Ollama

```bash
ollama pull qwen3:8b
# If laptop RAM is tight:
ollama pull qwen3:4b
```

Change `OLLAMA_MODEL` in `.env` if using `qwen3:4b`.

## DroidRun Demo

Set `DROIDRUN_ENABLED=true` and keep an Android device/emulator connected. The adapter is intentionally small so the team can map exact DroidRun commands during setup.
