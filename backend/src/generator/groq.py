import logging

import httpx

from src.config import settings
from src.generator.base import BaseLLMProvider

logger = logging.getLogger("twitter_bot.generator")

GROQ_URL = "https://api.groq.com/openai/v1/chat/completions"


class GroqProvider(BaseLLMProvider):
    """Fallback LLM provider using Groq API (fast inference)."""

    def __init__(self, model: str = "llama-3.1-8b-instant"):
        self._model = model

    async def generate(self, system_prompt: str, user_prompt: str) -> str:
        try:
            async with httpx.AsyncClient(timeout=30.0) as client:
                response = await client.post(
                    GROQ_URL,
                    headers={
                        "Authorization": f"Bearer {settings.groq_api_key}",
                        "Content-Type": "application/json",
                    },
                    json={
                        "model": self._model,
                        "messages": [
                            {"role": "system", "content": system_prompt},
                            {"role": "user", "content": user_prompt},
                        ],
                        "max_tokens": 280,
                        "temperature": 0.8,
                    },
                )
                response.raise_for_status()
                data = response.json()
                return data["choices"][0]["message"]["content"].strip()

        except Exception as e:
            logger.error("Groq generation failed: %s", e)
            raise
