import logging

from src.scraper.base import BaseScraper

logger = logging.getLogger("twitter_bot.scraper")


class PlaywrightScraper(BaseScraper):
    """Fallback scraper using Playwright browser automation.

    This scraper loads Twitter/X in a headless browser and extracts content
    from the rendered page. Slower but more resilient to API changes.

    Note: Requires playwright to be installed: `uv add playwright`
    and browsers downloaded: `playwright install chromium`
    """

    async def scrape_kol(self, handle: str) -> list[dict]:
        # Playwright fallback implementation will be added when needed.
        # For now, returns empty list — the manager handles this gracefully.
        logger.warning("Playwright scraper not yet implemented for KOL scraping")
        return []

    async def scrape_trending(self) -> list[dict]:
        logger.warning("Playwright scraper not yet implemented for trending scraping")
        return []
