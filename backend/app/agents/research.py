from app.core.llm import generate


class ResearchAgent:
    async def run(self, query: str) -> dict:
        sources = []
        snippets = []
        try:
            from duckduckgo_search import DDGS

            with DDGS() as ddgs:
                for result in ddgs.text(query, max_results=5):
                    sources.append({"title": result.get("title"), "url": result.get("href")})
                    snippets.append(f"{result.get('title')}: {result.get('body')}")
        except Exception:
            snippets.append("Live search unavailable in this environment. Use this as demo fallback.")

        prompt = (
            "Create a concise research brief with bullets, risks, and useful next steps.\n\n"
            f"Topic: {query}\n\nSearch snippets:\n" + "\n".join(snippets)
        )
        summary = await generate(prompt, system="You are the AstraOS Research Agent. Be concise and include source-aware wording.")
        return {"summary": summary, "sources": sources}
