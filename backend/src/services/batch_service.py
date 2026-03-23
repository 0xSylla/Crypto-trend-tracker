import logging
from datetime import datetime, timezone

from sqlalchemy.ext.asyncio import AsyncSession

from src.db.models import Batch, BatchPeriod
from src.generator.groq import GroqProvider
from src.generator.manager import LLMManager
from src.generator.openrouter import OpenRouterProvider
from src.scraper.community import CommunityScraper
from src.scraper.manager import ScraperManager
from src.scraper.playwright_ import PlaywrightScraper

logger = logging.getLogger("twitter_bot.batch")

_scraper_manager: ScraperManager | None = None
_llm_manager: LLMManager | None = None


def get_scraper_manager() -> ScraperManager:
    global _scraper_manager
    if _scraper_manager is None:
        primary = CommunityScraper()
        fallback = PlaywrightScraper()
        _scraper_manager = ScraperManager(primary=primary, fallback=fallback)
    return _scraper_manager


def get_llm_manager() -> LLMManager:
    global _llm_manager
    if _llm_manager is None:
        primary = OpenRouterProvider()
        fallback = GroqProvider()
        _llm_manager = LLMManager(primary=primary, fallback=fallback)
    return _llm_manager


async def run_scrape(db: AsyncSession) -> dict:
    """Run a full scrape cycle (KOLs + trending). Returns summary."""
    manager = get_scraper_manager()

    kol_posts = await manager.scrape_all_kols(db)
    trending_posts = await manager.scrape_trending(db)

    total = kol_posts + trending_posts
    logger.info("Full scrape complete: %d KOL posts + %d trending = %d total", kol_posts, trending_posts, total)

    return {
        "kol_posts": kol_posts,
        "trending_posts": trending_posts,
        "total": total,
    }


def _current_period() -> BatchPeriod:
    """Determine if it's morning or afternoon based on current time."""
    hour = datetime.now(timezone.utc).hour
    return BatchPeriod.morning if hour < 12 else BatchPeriod.afternoon


async def run_generate(db: AsyncSession) -> dict:
    """Generate a batch of suggestions from scraped content. Returns summary."""
    llm = get_llm_manager()
    period = _current_period()

    batch = await llm.generate_batch(db, period)

    logger.info("Generation complete: batch %d with %d suggestions", batch.id, batch.suggestion_count)

    return {
        "batch_id": batch.id,
        "period": batch.period.value,
        "suggestion_count": batch.suggestion_count,
    }


async def run_full_pipeline(db: AsyncSession) -> dict:
    """Run the full pipeline: scrape then generate. Returns combined summary."""
    scrape_result = await run_scrape(db)
    generate_result = await run_generate(db)

    return {
        "scrape": scrape_result,
        "generate": generate_result,
    }
