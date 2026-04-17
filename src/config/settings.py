from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    azure_ai_project_endpoint: str
    azure_ai_agent_id: str
    azure_ai_api_version: str = "2024-12-01-preview"

    azure_speech_key: str
    azure_speech_region: str
    azure_speech_voice: str = "en-US-AvaNeural"
    azure_speech_language: str = "en-US"


settings = Settings()
