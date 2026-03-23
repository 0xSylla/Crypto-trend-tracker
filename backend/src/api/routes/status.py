from fastapi import APIRouter, Depends
from sqlalchemy import func, select, text
from sqlalchemy.ext.asyncio import AsyncSession

from src.db.database import get_db
from src.db.models import Batch, Review, ReviewAction, ScrapeLog

router = APIRouter(prefix="/api", tags=["status"])


@router.get("/status")
async def get_status(db: AsyncSession = Depends(get_db)):
    db_ok = False
    try:
        await db.execute(text("SELECT 1"))
        db_ok = True
    except Exception:
        db_ok = False

    # Last scrape info
    last_scrape_result = await db.execute(
        select(ScrapeLog).order_by(ScrapeLog.timestamp.desc()).limit(1)
    )
    last_scrape = last_scrape_result.scalar_one_or_none()

    # Scrape history (last 7 entries)
    history_result = await db.execute(
        select(ScrapeLog).order_by(ScrapeLog.timestamp.desc()).limit(7)
    )
    scrape_history = [
        {
            "timestamp": log.timestamp.isoformat() if log.timestamp else None,
            "status": log.status,
            "method": log.method_used,
            "posts": log.posts_scraped,
            "error": log.error_message,
        }
        for log in history_result.scalars().all()
    ]

    # Latest batch
    batch_result = await db.execute(
        select(Batch).order_by(Batch.created_at.desc()).limit(1)
    )
    latest_batch = batch_result.scalar_one_or_none()

    # Approval stats
    total_reviewed = await db.execute(select(func.count()).select_from(Review))
    total_approved = await db.execute(
        select(func.count()).select_from(Review).where(
            Review.action.in_([ReviewAction.approved, ReviewAction.edited])
        )
    )
    reviewed_count = total_reviewed.scalar() or 0
    approved_count = total_approved.scalar() or 0
    approval_rate = round(approved_count / reviewed_count * 100, 1) if reviewed_count > 0 else 0

    return {
        "data": {
            "status": "ok",
            "database": db_ok,
            "lastScrape": {
                "timestamp": last_scrape.timestamp.isoformat() if last_scrape and last_scrape.timestamp else None,
                "status": last_scrape.status if last_scrape else None,
                "postsScraped": last_scrape.posts_scraped if last_scrape else 0,
                "error": last_scrape.error_message if last_scrape else None,
            } if last_scrape else None,
            "scrapeHistory": scrape_history,
            "latestBatch": {
                "id": latest_batch.id,
                "period": latest_batch.period.value,
                "suggestionCount": latest_batch.suggestion_count,
                "createdAt": latest_batch.created_at.isoformat() if latest_batch.created_at else None,
            } if latest_batch else None,
            "approvalStats": {
                "totalReviewed": reviewed_count,
                "totalApproved": approved_count,
                "approvalRate": approval_rate,
            },
        }
    }
