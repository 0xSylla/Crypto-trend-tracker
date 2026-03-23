from abc import ABC, abstractmethod


class BaseScraper(ABC):
    @abstractmethod
    async def scrape_kol(self, handle: str) -> list[dict]:
        """Scrape recent posts from a specific KOL account.

        Returns list of dicts with keys: author_handle, content, engagement_metrics
        """

    @abstractmethod
    async def scrape_trending(self) -> list[dict]:
        """Scrape trending topics and posts from Crypto Twitter.

        Returns list of dicts with keys: author_handle, content, engagement_metrics, trend_topic
        """
