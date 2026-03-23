import logging
import random

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from src.db.models import Batch, BatchPeriod, ContentType, ScrapedPost, Suggestion
from src.generator.base import BaseLLMProvider
from src.generator.prompts import (
    SYSTEM_PROMPT,
    TONES,
    build_comment_prompt,
    build_context_summary,
    build_original_prompt,
    build_qt_prompt,
)

logger = logging.getLogger("twitter_bot.generator")


class LLMManager:
    def __init__(self, primary: BaseLLMProvider, fallback: BaseLLMProvider | None = None):
        self._primary = primary
        self._fallback = fallback

    async def _generate_safe(self, system_prompt: str, user_prompt: str) -> str | None:
        """Generate with primary, fall back if needed. Returns None on total failure."""
        try:
            return await self._primary.generate(system_prompt, user_prompt)
        except Exception as e:
            logger.warning("Primary LLM failed: %s", e)
            if self._fallback:
                try:
                    return await self._fallback.generate(system_prompt, user_prompt)
                except Exception as e2:
                    logger.error("Fallback LLM also failed: %s", e2)
            return None

    async def generate_comments(self, db: AsyncSession, posts: list[ScrapedPost]) -> list[dict]:
        """Generate comment suggestions for KOL posts."""
        suggestions = []
        for post in posts:
            if not post.content:
                continue
            tone = random.choice(TONES)
            prompt = build_comment_prompt(post.content, post.author_handle, tone)
            content = await self._generate_safe(SYSTEM_PROMPT, prompt)
            if content:
                suggestions.append({
                    "type": ContentType.comment,
                    "content": content,
                    "context_summary": build_context_summary(post.content, post.author_handle),
                    "scraped_post_id": post.id,
                    "tone": tone,
                })
        return suggestions

    async def generate_qts(self, db: AsyncSession, posts: list[ScrapedPost]) -> list[dict]:
        """Generate QT suggestions for trending posts."""
        suggestions = []
        for post in posts:
            if not post.content or not post.trend_topic:
                continue
            tone = random.choice(TONES)
            prompt = build_qt_prompt(post.content, post.author_handle, post.trend_topic, tone)
            content = await self._generate_safe(SYSTEM_PROMPT, prompt)
            if content:
                suggestions.append({
                    "type": ContentType.qt,
                    "content": content,
                    "context_summary": build_context_summary(post.content, post.author_handle),
                    "scraped_post_id": post.id,
                    "tone": tone,
                })
        return suggestions

    async def generate_originals(self, db: AsyncSession, trending_topics: list[str]) -> list[dict]:
        """Generate original tweet suggestions from trending topics."""
        suggestions = []
        if not trending_topics:
            return suggestions

        for _ in range(min(3, len(trending_topics))):
            tone = random.choice(TONES)
            prompt = build_original_prompt(trending_topics, tone)
            content = await self._generate_safe(SYSTEM_PROMPT, prompt)
            if content:
                suggestions.append({
                    "type": ContentType.original,
                    "content": content,
                    "context_summary": f"Trending: {', '.join(trending_topics[:3])}",
                    "scraped_post_id": None,
                    "tone": tone,
                })
        return suggestions

    async def generate_batch(self, db: AsyncSession, period: BatchPeriod) -> Batch:
        """Generate a full batch of suggestions from recent scraped content."""
        # Get recent KOL posts (no trend_topic = from tracked KOLs)
        kol_result = await db.execute(
            select(ScrapedPost)
            .where(ScrapedPost.trend_topic.is_(None))
            .order_by(ScrapedPost.scraped_at.desc())
            .limit(30)
        )
        kol_posts = list(kol_result.scalars().all())

        # Get recent trending posts
        trend_result = await db.execute(
            select(ScrapedPost)
            .where(ScrapedPost.trend_topic.isnot(None))
            .order_by(ScrapedPost.scraped_at.desc())
            .limit(20)
        )
        trend_posts = list(trend_result.scalars().all())

        # Extract unique trending topics
        trending_topics = list({p.trend_topic for p in trend_posts if p.trend_topic})

        # Generate all suggestion types
        comments = await self.generate_comments(db, kol_posts)
        qts = await self.generate_qts(db, trend_posts)
        originals = await self.generate_originals(db, trending_topics)

        all_suggestions = comments + qts + originals

        # Create batch
        batch = Batch(
            period=period,
            status="ready",
            suggestion_count=len(all_suggestions),
        )
        db.add(batch)
        await db.flush()

        # Create suggestion records
        for s in all_suggestions:
            suggestion = Suggestion(
                batch_id=batch.id,
                type=s["type"],
                content=s["content"],
                context_summary=s["context_summary"],
                scraped_post_id=s["scraped_post_id"],
                tone=s["tone"],
            )
            db.add(suggestion)

        await db.commit()
        await db.refresh(batch)

        logger.info(
            "Batch %d created: %d comments, %d QTs, %d originals",
            batch.id, len(comments), len(qts), len(originals),
        )
        return batch
