import asyncio
from app.core.config import get_settings


APP_ALIASES = {
    "calculator": "calculator",
    "calc": "calculator",
    "settings": "settings",
    "camera": "camera",
}


class AndroidAgent:
    async def run(self, action: str, target: str | None = None) -> dict:
        settings = get_settings()
        normalized = (target or action).lower()
        app_name = next((value for key, value in APP_ALIASES.items() if key in normalized), target or action)

        if not settings.droidrun_enabled:
            return {
                "status": "demo",
                "message": f"DroidRun disabled. Simulated Android action: open {app_name}.",
                "command": f"{settings.droidrun_command} open {app_name}",
            }

        command = [settings.droidrun_command, "open", app_name]
        process = await asyncio.create_subprocess_exec(
            *command,
            stdout=asyncio.subprocess.PIPE,
            stderr=asyncio.subprocess.PIPE,
        )
        stdout, stderr = await process.communicate()
        return {
            "status": "ok" if process.returncode == 0 else "error",
            "command": " ".join(command),
            "stdout": stdout.decode(errors="ignore"),
            "stderr": stderr.decode(errors="ignore"),
        }
