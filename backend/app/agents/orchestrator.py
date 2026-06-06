from app.agents.android import AndroidAgent
from app.agents.memory import MemoryAgent
from app.agents.planner import PlannerAgent
from app.agents.research import ResearchAgent


class Orchestrator:
    def __init__(self) -> None:
        self.memory = MemoryAgent()
        self.research = ResearchAgent()
        self.planner = PlannerAgent()
        self.android = AndroidAgent()

    async def route(self, intent: str) -> dict:
        text = intent.lower()
        if any(word in text for word in ["pdf", "document", "memory", "uploaded", "notes"]):
            result = await self.memory.answer(intent)
            return {"agent": "memory", "result": result}
        if any(word in text for word in ["research", "search", "latest", "sources", "summarize web"]):
            result = await self.research.run(intent)
            return {"agent": "research", "result": result}
        if any(word in text for word in ["open calculator", "open settings", "android", "phone", "app"]):
            result = await self.android.run(intent)
            return {"agent": "android", "result": result}
        result = await self.planner.run(intent)
        return {"agent": "planner", "result": result}
