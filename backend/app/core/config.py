from functools import lru_cache
from pydantic import Field
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    ollama_base_url: str = Field(default="http://127.0.0.1:11434", alias="OLLAMA_BASE_URL")
    ollama_model: str = Field(default="qwen3:4b", alias="OLLAMA_MODEL")
    enable_llm: bool = Field(default=False, alias="ENABLE_LLM")
    embedding_model: str = Field(default="all-MiniLM-L6-v2", alias="EMBEDDING_MODEL")
    chroma_path: str = Field(default="./data/chroma", alias="CHROMA_PATH")
    memory_fallback_path: str = Field(default="./data/memory.json", alias="MEMORY_FALLBACK_PATH")
    enable_chroma: bool = Field(default=False, alias="ENABLE_CHROMA")
    droidrun_enabled: bool = Field(default=False, alias="DROIDRUN_ENABLED")
    droidrun_command: str = Field(default="droidrun", alias="DROIDRUN_COMMAND")

    class Config:
        env_file = ".env"
        populate_by_name = True


@lru_cache
def get_settings() -> Settings:
    return Settings()
