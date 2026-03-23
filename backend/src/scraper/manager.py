import logging
from datetime import datetime, timezone

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from src.db.models import Kol, ScrapedPost, ScrapeLog
from src.scraper.base import BaseScraper

logger = logging.getLogger("twitter_bot.scraper")


class ScraperManager:
    def __init__(self, primary: BaseScraper, fallback: BaseScraper | None = None):
        self._primary = primary
        self._fallback = fallback

    async def scrape_all_kols(self, db: AsyncSession) -> int:
        """Scrape all tracked KOLs and store results. Returns total posts scraped."""
        result = await db.execute(select(Kol))
        kols = list(result.scalars().all())

        if not kols:
            logger.warning("No KOLs to scrape")
            await self._log_scrape(db, status="skipped", method="none", posts=0, error="No KOLs tracked")
            return 0

        total_posts = 0
        method_used = "community"
        errors = []

        for kol in kols:
            posts = await self._primary.scrape_kol(kol.handle)

            if not posts and self._fallback:
                logger.info("Primary failed for %s, trying fallback", kol.handle)
                posts = await self._fallback.scrape_kol(kol.handle)
                if posts:
                    method_used = "fallback"

            for post_data in posts:
                scraped_post = ScrapedPost(
                    author_handle=post_data["author_handle"],
                    content=post_data["content"],
                    engagement_metrics=post_data.get("engagement_metrics"),
                    trend_topic=post_data.get("trend_topic"),
                    source_method=method_used,
                )
                db.add(scraped_post)
                total_posts += 1

            if not posts:
                errors.append(f"No posts from {kol.handle}")

        await db.commit()

        status = "success" if total_posts > 0 else "partial" if errors else "failed"
        error_msg = "; ".join(errors) if errors else None
        await self._log_scrape(db, status=status, method=method_used, posts=total_posts, error=error_msg)

        logger.info("Scrape complete: %d posts from %d KOLs", total_posts, len(kols))
        return total_posts

    @staticmethod
    def rank_posts(posts: list[dict], max_results: int = 30) -> list[dict]:
        """Rank posts by engagement score (likes + retweets*2 + replies). Return top N."""
        def engagement_score(post: dict) -> int:
            metrics = post.get("engagement_metrics", {})
            if not metrics:
                return 0
            return (
                metrics.get("likes", 0)
                + metrics.get("retweets", 0) * 2
                + metrics.get("replies", 0)
            )

        sorted_posts = sorted(posts, key=engagement_score, reverse=True)
        return sorted_posts[:max_results]

    async def scrape_trending(self, db: AsyncSession) -> int:
        """Scrape trending CT content, rank by engagement, store top results."""
        posts = await self._primary.scrape_trending()

        if not posts and self._fallback:
            logger.info("Primary trending failed, trying fallback")
            posts = await self._fallback.scrape_trending()

        # Rank by engagement and keep top results
        ranked = self.rank_posts(posts)

        total_posts = 0
        for post_data in ranked:
            scraped_post = ScrapedPost(
                author_handle=post_data["author_handle"],
                content=post_data["content"],
                engagement_metrics=post_data.get("engagement_metrics"),
                trend_topic=post_data.get("trend_topic"),
                source_method="community",
            )
            db.add(scraped_post)
            total_posts += 1

        await db.commit()
        logger.info("Trending scrape complete: %d posts (ranked from %d)", total_posts, len(posts))
        return total_posts

    async def _log_scrape(
        self,
        db: AsyncSession,
        status: str,
        method: str,
        posts: int,
        error: str | None = None,
    ) -> None:
        log = ScrapeLog(
            status=status,
            method_used=method,
            posts_scraped=posts,
            error_message=error,
        )
        db.add(log)
        await db.commit()
