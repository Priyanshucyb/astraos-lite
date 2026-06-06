# Development Roadmap

## 24-Hour Execution Plan

### Hour 0-2: Setup

- Create GitHub repo.
- Install Ollama and pull Qwen 3.
- Start FastAPI and Next.js.
- Verify `/health` and frontend load.

### Hour 2-5: Memory Agent

- Test PDF upload with a small PDF.
- Verify ChromaDB persistence.
- Prepare one strong demo PDF related to hackathon or IIT Patna.
- Create 3 reliable questions for the demo.

### Hour 5-8: Planner Agent

- Tune prompt for clean timelines.
- Add example: "Plan my final exam prep schedule."
- Ensure output is short enough for judges to scan.

### Hour 8-11: Research Agent

- Validate DuckDuckGo Search works on event network.
- Prepare fallback screenshots or cached result if Wi-Fi fails.
- Make source URLs visible in output.

### Hour 11-15: Android Agent

- Install and test DroidRun.
- Connect Android phone or emulator.
- Make one action flawless: open Calculator.
- Add Settings as backup.

### Hour 15-18: UI Polish

- Tighten spacing and copy.
- Add quick intent buttons.
- Keep demo output readable.
- Test on projector-sized screen.

### Hour 18-21: Pitch + Demo Practice

- Rehearse 3-minute demo.
- Prepare failure recovery lines.
- Record a short backup video of Android action.

### Hour 21-24: Buffer

- Fix only demo-breaking bugs.
- Freeze features.
- Practice handoff between speaker and operator.

## Feature Freeze Rule

After hour 18, do not add new agents. Improve stability, speed, and storytelling only.

## Future Startup Roadmap

### Phase 1: Personal Intent Layer

- Desktop and Android automation.
- Persistent memory.
- Secure local-first architecture.

### Phase 2: Agent Marketplace

- Pluggable agents for Gmail, Calendar, Notion, GitHub, and local files.
- Permission-controlled actions.
- Audit logs for every action.

### Phase 3: Enterprise Intent OS

- Team workflows.
- Policy-aware automation.
- Private deployment with open-source models.
- Compliance-focused memory and access controls.
