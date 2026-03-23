import pytest
from httpx import ASGITransport, AsyncClient

from src.main import app


@pytest.mark.asyncio
async def test_scrape_trigger_returns_200():
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        response = await client.post("/api/scrape/trigger")

    assert response.status_code == 200
    data = response.json()["data"]
    assert "total" in data
    assert "kol_posts" in data
    assert "trending_posts" in data
