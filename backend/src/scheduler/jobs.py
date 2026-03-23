import logging

from apscheduler.schedulers.asyncio import AsyncIOScheduler

from src.config import settings
from src.db.database import get_session_factory
from src.services.batch_service import run_scrape

logger = logging.getLogger("twitter_bot.scheduler")

scheduler = AsyncIOScheduler()


async def scheduled_scrape():
    """Run a full scrape cycle as a scheduled job."""
    logger.info("Scheduled scrape triggered")
    session_factory = get_session_factory()
    async with session_factory() as db:
        try:
            result = await run_scrape(db)
            logger.info("Scheduled scrape complete: %d total posts", result["total"])
        except Exception as e:
            logger.error("Scheduled scrape failed: %s", e)


def setup_scheduler():
    """Configure and start the APScheduler with morning and afternoon jobs."""
    morning_h, morning_m = settings.morning_schedule.split(":")
    afternoon_h, afternoon_m = settings.afternoon_schedule.split(":")

    scheduler.add_job(
        scheduled_scrape,
        "cron",
        hour=int(morning_h),
        minute=int(morning_m),
        id="morning_scrape",
        replace_existing=True,
    )

    scheduler.add_job(
        scheduled_scrape,
        "cron",
        hour=int(afternoon_h),
        minute=int(afternoon_m),
        id="afternoon_scrape",
        replace_existing=True,
    )

    scheduler.start()
    logger.info(
        "Scheduler started: morning=%s, afternoon=%s",
        settings.morning_schedule,
        settings.afternoon_schedule,
    )


def shutdown_scheduler():
    """Gracefully shut down the scheduler."""
    if scheduler.running:
        scheduler.shutdown()
        logger.info("Scheduler shut down")
