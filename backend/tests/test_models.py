import pytest
from sqlalchemy import select

from src.db.models import (
    Base,
    Batch,
    BatchPeriod,
    ContentType,
    Kol,
    Review,
    ReviewAction,
    ScrapedPost,
    ScrapeLog,
    Suggestion,
)


@pytest.mark.asyncio
async def test_kol_creation(db_session):
    kol = Kol(handle="@HsakaTrades", name="Hsaka", is_pinned=True)
    db_session.add(kol)
    await db_session.commit()

    result = await db_session.execute(select(Kol).where(Kol.handle == "@HsakaTrades"))
    fetched = result.scalar_one()
    assert fetched.handle == "@HsakaTrades"
    assert fetched.name == "Hsaka"
    assert fetched.is_pinned is True
    assert fetched.id is not None


@pytest.mark.asyncio
async def test_kol_handle_unique(db_session):
    kol1 = Kol(handle="@unique_handle")
    db_session.add(kol1)
    await db_session.commit()

    kol2 = Kol(handle="@unique_handle")
    db_session.add(kol2)
    with pytest.raises(Exception):
        await db_session.commit()


@pytest.mark.asyncio
async def test_scraped_post_creation(db_session):
    post = ScrapedPost(
        author_handle="@test",
        content="Test post content",
        source_method="community",
    )
    db_session.add(post)
    await db_session.commit()

    result = await db_session.execute(select(ScrapedPost))
    fetched = result.scalar_one()
    assert fetched.content == "Test post content"
    assert fetched.scraped_at is not None


@pytest.mark.asyncio
async def test_batch_suggestion_relationship(db_session):
    batch = Batch(period=BatchPeriod.morning, status="ready", suggestion_count=1)
    db_session.add(batch)
    await db_session.commit()

    post = ScrapedPost(author_handle="@kol", content="Original post")
    db_session.add(post)
    await db_session.commit()

    suggestion = Suggestion(
        batch_id=batch.id,
        type=ContentType.comment,
        content="Great take!",
        context_summary="@kol posted about DeFi",
        scraped_post_id=post.id,
        tone="informative",
    )
    db_session.add(suggestion)
    await db_session.commit()

    result = await db_session.execute(select(Suggestion).where(Suggestion.batch_id == batch.id))
    fetched = result.scalar_one()
    assert fetched.type == ContentType.comment
    assert fetched.batch_id == batch.id
    assert fetched.scraped_post_id == post.id


@pytest.mark.asyncio
async def test_review_creation(db_session):
    batch = Batch(period=BatchPeriod.afternoon, status="ready", suggestion_count=1)
    db_session.add(batch)
    await db_session.commit()

    suggestion = Suggestion(
        batch_id=batch.id,
        type=ContentType.qt,
        content="Hot take on trending topic",
    )
    db_session.add(suggestion)
    await db_session.commit()

    review = Review(
        suggestion_id=suggestion.id,
        action=ReviewAction.approved,
    )
    db_session.add(review)
    await db_session.commit()

    result = await db_session.execute(select(Review).where(Review.suggestion_id == suggestion.id))
    fetched = result.scalar_one()
    assert fetched.action == ReviewAction.approved
    assert fetched.edited_content is None


@pytest.mark.asyncio
async def test_scrape_log_creation(db_session):
    log = ScrapeLog(status="success", method_used="community", posts_scraped=42)
    db_session.add(log)
    await db_session.commit()

    result = await db_session.execute(select(ScrapeLog))
    fetched = result.scalar_one()
    assert fetched.posts_scraped == 42
    assert fetched.error_message is None


@pytest.mark.asyncio
async def test_all_tables_exist(async_engine):
    async with async_engine.connect() as conn:
        tables = await conn.run_sync(
            lambda sync_conn: sync_conn.execute(
                Base.metadata.tables["kols"].select().limit(0)
            )
        )
    expected_tables = {"kols", "scraped_posts", "suggestions", "batches", "reviews", "scrape_logs"}
    actual_tables = set(Base.metadata.tables.keys())
    assert expected_tables.issubset(actual_tables)
