# API Design

Base URL: `http://localhost:8000`

## Health

`GET /health`

Returns service status and project vision.

## Universal Intent

`POST /intent`

```json
{
  "intent": "Open Calculator on my Android phone"
}
```

Response:

```json
{
  "agent": "android",
  "result": {}
}
```

## Memory Agent

`POST /memory/upload`

Form-data:

- `file`: PDF

`POST /memory/query`

```json
{
  "query": "What are the key points from my uploaded PDF?"
}
```

## Research Agent

`POST /research`

```json
{
  "query": "Open-source intent based computing projects"
}
```

## Planner Agent

`POST /planner`

```json
{
  "goal": "Build AstraOS Lite in 24 hours"
}
```

## Android Agent

`POST /android`

```json
{
  "action": "open",
  "target": "calculator"
}
```

## Integration Notes

- Keep `/intent` as the main demo endpoint.
- Use direct endpoints for debugging and judge backup.
- If DroidRun setup is unstable, demo the Android endpoint in simulation mode first, then show the real device action as a separate controlled moment.
