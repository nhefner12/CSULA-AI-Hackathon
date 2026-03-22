from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    database_url: str = "postgresql+asyncpg://postgres:postgres@localhost:5432/campusconnect"
    gemini_api_key: str = ""
    # Gemini model IDs: https://ai.google.dev/gemini-api/docs/models
    embedding_model: str = "models/text-embedding-004"
    llm_model: str = "gemini-2.0-flash"

    class Config:
        env_file = ".env"


settings = Settings()
