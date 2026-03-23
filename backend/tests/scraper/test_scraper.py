import pytest
from sqlalchemy import select

from src.db.models import Kol, ScrapedPost, ScrapeLog
from src.scraper.base import BaseScraper
from src.scraper.manager import ScraperManager


class MockScraper(BaseScraper):
    """Mock scraper for testing."""

    def __init__(self, kol_results=None, trending_results=None, should_fail=False):
        self._kol_results = kol_results or []
        self._trending_results = trending_results or []
        self._should_fail = should_fail

    async def scrape_kol(self, handle: str) -> list[dict]:
        if self._should_fail:
            return []
        return self._kol_results

    async def scrape_trending(self) -> list[dict]:
        if self._should_fail:
            return []
        return self._trending_results


def test_base_scraper_cannot_instantiate():
    with pytest.raises(TypeError):
        BaseScraper()


@pytest.mark.asyncio
async def test_scraper_manager_scrapes_kols(db_session):
    # Add a KOL to scrape
    kol = Kol(handle="@TestKOL")
    db_session.add(kol)
    await db_session.commit()

    mock = MockScraper(kol_results=[
        {
            "author_handle": "@TestKOL",
            "content": "This is a test tweet about DeFi",
            "engagement_metrics": {"likes": 100, "retweets": 50},
        },
        {
            "author_handle": "@TestKOL",
            "content": "Another tweet about crypto",
            "engagement_metrics": {"likes": 200, "retweets": 75},
        },
    ])

    manager = ScraperManager(primary=mock)
    total = await manager.scrape_all_kols(db_session)

    assert total == 2

    # Verify posts stored in DB
    result = await db_session.execute(select(ScrapedPost))
    posts = list(result.scalars().all())
    assert len(posts) == 2
    assert posts[0].author_handle == "@TestKOL"
    assert posts[0].source_method == "community"


@pytest.mark.asyncio
async def test_scraper_manager_logs_results(db_session):
    kol = Kol(handle="@LogTest")
    db_session.add(kol)
    await db_session.commit()

    mock = MockScraper(kol_results=[
        {"author_handle": "@LogTest", "content": "Test", "engagement_metrics": {}},
    ])

    manager = ScraperManager(primary=mock)
    await manager.scrape_all_kols(db_session)

    result = await db_session.execute(select(ScrapeLog))
    logs = list(result.scalars().all())
    assert len(logs) == 1
    assert logs[0].status == "success"
    assert logs[0].posts_scraped == 1


@pytest.mark.asyncio
async def test_scraper_manager_fallback_on_failure(db_session):
    kol = Kol(handle="@FallbackTest")
    db_session.add(kol)
    await db_session.commit()

    primary = MockScraper(should_fail=True)
    fallback = MockScraper(kol_results=[
        {"author_handle": "@FallbackTest", "content": "Fallback tweet", "engagement_metrics": {}},
    ])

    manager = ScraperManager(primary=primary, fallback=fallback)
    total = await manager.scrape_all_kols(db_session)

    assert total == 1
    result = await db_session.execute(select(ScrapedPost))
    posts = list(result.scalars().all())
    assert posts[0].source_method == "fallback"


@pytest.mark.asyncio
async def test_scraper_manager_no_kols(db_session):
    mock = MockScraper()
    manager = ScraperManager(primary=mock)
    total = await manager.scrape_all_kols(db_session)

    assert total == 0

    result = await db_session.execute(select(ScrapeLog))
    logs = list(result.scalars().all())
    assert logs[0].status == "skipped"


def test_rank_posts_by_engagement():
    posts = [
        {"content": "low", "engagement_metrics": {"likes": 10, "retweets": 5, "replies": 2}},
        {"content": "high", "engagement_metrics": {"likes": 1000, "retweets": 500, "replies": 200}},
        {"content": "mid", "engagement_metrics": {"likes": 100, "retweets": 50, "replies": 20}},
    ]
    ranked = ScraperManager.rank_posts(posts, max_results=2)
    assert len(ranked) == 2
    assert ranked[0]["content"] == "high"
    assert ranked[1]["content"] == "mid"


def test_rank_posts_empty_metrics():
    posts = [
        {"content": "no metrics"},
        {"content": "has metrics", "engagement_metrics": {"likes": 5, "retweets": 0, "replies": 0}},
    ]
    ranked = ScraperManager.rank_posts(posts)
    assert ranked[0]["content"] == "has metrics"


@pytest.mark.asyncio
async def test_scraper_manager_trending(db_session):
    mock = MockScraper(trending_results=[
        {
            "author_handle": "@CryptoKOL",
            "content": "BTC to the moon",
            "engagement_metrics": {"likes": 5000},
            "trend_topic": "bitcoin",
        },
    ])

    manager = ScraperManager(primary=mock)
    total = await manager.scrape_trending(db_session)

    assert total == 1
    result = await db_session.execute(select(ScrapedPost))
    posts = list(result.scalars().all())
    assert posts[0].trend_topic == "bitcoin"
