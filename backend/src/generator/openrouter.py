import logging

import httpx

from src.config import settings
from src.generator.base import BaseLLMProvider

logger = logging.getLogger("twitter_bot.generator")

OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"


class OpenRouterProvider(BaseLLMProvider):
    """LLM provider using OpenRouter API (routes to cheapest available model)."""

    def __init__(self, model: str = "meta-llama/llama-3.1-8b-instruct:free"):
        self._model = model

    async def generate(self, system_prompt: str, user_prompt: str) -> str:
        try:
            async with httpx.AsyncClient(timeout=30.0) as client:
                response = await client.post(
                    OPENROUTER_URL,
                    headers={
                        "Authorization": f"Bearer {settings.openrouter_api_key}",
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
            logger.error("OpenRouter generation failed: %s", e)
            raise
