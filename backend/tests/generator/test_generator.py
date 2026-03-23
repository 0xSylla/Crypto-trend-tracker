import pytest
from sqlalchemy import select

from src.db.models import Batch, BatchPeriod, ContentType, ScrapedPost, Suggestion
from src.generator.base import BaseLLMProvider
from src.generator.manager import LLMManager
from src.generator.prompts import (
    build_comment_prompt,
    build_context_summary,
    build_original_prompt,
    build_qt_prompt,
)


class MockLLMProvider(BaseLLMProvider):
    def __init__(self, response: str = "This is a sharp take on the topic.", should_fail: bool = False):
        self._response = response
        self._should_fail = should_fail
        self.call_count = 0

    async def generate(self, system_prompt: str, user_prompt: str) -> str:
        self.call_count += 1
        if self._should_fail:
            raise Exception("LLM provider failed")
        return self._response


def test_base_llm_provider_cannot_instantiate():
    with pytest.raises(TypeError):
        BaseLLMProvider()


def test_build_comment_prompt():
    prompt = build_comment_prompt("BTC hit 100K!", "@CryptoKOL", "analytical")
    assert "@CryptoKOL" in prompt
    assert "BTC hit 100K!" in prompt
    assert "analytical" in prompt


def test_build_qt_prompt():
    prompt = build_qt_prompt("Plasma is back", "@VitalikButerin", "L2 scaling", "funny")
    assert "Plasma is back" in prompt
    assert "L2 scaling" in prompt
    assert "funny" in prompt


def test_build_original_prompt():
    prompt = build_original_prompt(["bitcoin", "ethereum", "defi"], "contrarian")
    assert "bitcoin" in prompt
    assert "contrarian" in prompt


def test_build_context_summary():
    summary = build_context_summary("This is a long post about DeFi protocols", "@DefiIgnas")
    assert "@DefiIgnas" in summary
    assert "DeFi protocols" in summary


def test_context_summary_truncates_long_posts():
    long_post = "A" * 200
    summary = build_context_summary(long_post, "@KOL")
    assert "..." in summary
    assert len(summary) < 200


@pytest.mark.asyncio
async def test_llm_manager_generate_comments(db_session):
    post = ScrapedPost(author_handle="@TestKOL", content="BTC just hit 100K!")
    db_session.add(post)
    await db_session.commit()

    mock = MockLLMProvider(response="The real story isn't the price — it's the adoption curve behind it.")
    manager = LLMManager(primary=mock)

    comments = await manager.generate_comments(db_session, [post])
    assert len(comments) == 1
    assert comments[0]["type"] == ContentType.comment
    assert comments[0]["scraped_post_id"] == post.id
    assert comments[0]["context_summary"] is not None
    assert mock.call_count == 1


@pytest.mark.asyncio
async def test_llm_manager_generate_qts(db_session):
    post = ScrapedPost(
        author_handle="@CryptoKOL",
        content="Plasma chain hits 1M txns day one",
        trend_topic="plasma",
    )
    db_session.add(post)
    await db_session.commit()

    mock = MockLLMProvider(response="1M txns on day one is impressive but show me day 30.")
    manager = LLMManager(primary=mock)

    qts = await manager.generate_qts(db_session, [post])
    assert len(qts) == 1
    assert qts[0]["type"] == ContentType.qt


@pytest.mark.asyncio
async def test_llm_manager_generate_originals(db_session):
    mock = MockLLMProvider(response="Three things the Plasma launch tells us about L2s in 2026.")
    manager = LLMManager(primary=mock)

    originals = await manager.generate_originals(db_session, ["plasma", "bitcoin", "defi"])
    assert len(originals) == 3
    assert all(s["type"] == ContentType.original for s in originals)
    assert all(s["scraped_post_id"] is None for s in originals)


@pytest.mark.asyncio
async def test_llm_manager_fallback_on_failure(db_session):
    post = ScrapedPost(author_handle="@KOL", content="Test post")
    db_session.add(post)
    await db_session.commit()

    primary = MockLLMProvider(should_fail=True)
    fallback = MockLLMProvider(response="Fallback response works!")
    manager = LLMManager(primary=primary, fallback=fallback)

    comments = await manager.generate_comments(db_session, [post])
    assert len(comments) == 1
    assert comments[0]["content"] == "Fallback response works!"
    assert primary.call_count == 1
    assert fallback.call_count == 1


@pytest.mark.asyncio
async def test_llm_manager_generate_batch(db_session):
    # Create KOL posts
    for i in range(3):
        db_session.add(ScrapedPost(author_handle=f"@KOL{i}", content=f"KOL post {i}"))
    # Create trending posts
    for i in range(2):
        db_session.add(ScrapedPost(
            author_handle=f"@Trend{i}",
            content=f"Trending post {i}",
            trend_topic="crypto",
        ))
    await db_session.commit()

    mock = MockLLMProvider(response="Generated response for this tweet.")
    manager = LLMManager(primary=mock)

    batch = await manager.generate_batch(db_session, BatchPeriod.morning)

    assert batch.id is not None
    assert batch.period == BatchPeriod.morning
    assert batch.status == "ready"
    assert batch.suggestion_count > 0

    # Verify suggestions stored in DB
    result = await db_session.execute(select(Suggestion).where(Suggestion.batch_id == batch.id))
    suggestions = list(result.scalars().all())
    assert len(suggestions) == batch.suggestion_count
