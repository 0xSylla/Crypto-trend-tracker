from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    openrouter_api_key: str = ""
    groq_api_key: str = ""
    morning_schedule: str = "06:00"
    afternoon_schedule: str = "13:00"
    database_url: str = "sqlite+aiosqlite:///data/twitter_bot.db"

    model_config = {"env_file": ".env", "env_file_encoding": "utf-8"}


settings = Settings()
