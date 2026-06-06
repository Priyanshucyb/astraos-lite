from app.core.llm import generate


class PlannerAgent:
    async def run(self, goal: str) -> dict:
        prompt = (
            "Break this goal into an actionable plan. Include phases, checklist, timeline, owner hints, "
            "demo risks, and the smallest impressive MVP.\n\n"
            f"Goal: {goal}"
        )
        plan = await generate(prompt, system="You are the AstraOS Planner Agent. Optimize for execution speed and clarity.")
        return {"plan": plan}
