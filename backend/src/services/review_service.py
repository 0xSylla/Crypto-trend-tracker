import logging

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from src.db.models import Review, ReviewAction, Suggestion

logger = logging.getLogger("twitter_bot.review")


class SuggestionNotFoundError(Exception):
    pass


class AlreadyReviewedError(Exception):
    pass


async def review_suggestion(
    db: AsyncSession,
    suggestion_id: int,
    action: ReviewAction,
    edited_content: str | None = None,
) -> Review:
    # Verify suggestion exists
    result = await db.execute(select(Suggestion).where(Suggestion.id == suggestion_id))
    suggestion = result.scalar_one_or_none()
    if suggestion is None:
        raise SuggestionNotFoundError(suggestion_id)

    # Check not already reviewed
    existing = await db.execute(select(Review).where(Review.suggestion_id == suggestion_id))
    if existing.scalar_one_or_none():
        raise AlreadyReviewedError(suggestion_id)

    review = Review(
        suggestion_id=suggestion_id,
        action=action,
        edited_content=edited_content,
    )
    db.add(review)
    await db.commit()
    await db.refresh(review)
    return review


async def undo_review(db: AsyncSession, suggestion_id: int) -> None:
    result = await db.execute(select(Review).where(Review.suggestion_id == suggestion_id))
    review = result.scalar_one_or_none()
    if review is None:
        raise SuggestionNotFoundError(suggestion_id)
    await db.delete(review)
    await db.commit()


async def get_approved_suggestions(db: AsyncSession, batch_id: int) -> list[dict]:
    result = await db.execute(
        select(Suggestion, Review)
        .join(Review, Review.suggestion_id == Suggestion.id)
        .where(
            Suggestion.batch_id == batch_id,
            Review.action.in_([ReviewAction.approved, ReviewAction.edited]),
        )
        .order_by(Review.reviewed_at)
    )
    rows = result.all()
    return [
        {
            "suggestion": row[0],
            "review": row[1],
        }
        for row in rows
    ]
