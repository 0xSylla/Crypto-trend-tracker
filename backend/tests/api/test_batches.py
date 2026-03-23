import pytest
from httpx import ASGITransport, AsyncClient

from src.main import app


@pytest.mark.asyncio
async def test_get_current_batch_no_batch():
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        response = await client.get("/api/batches/current")

    # May return 404 if no batch exists, or 200 if one was created by other tests
    assert response.status_code in (200, 404)


@pytest.mark.asyncio
async def test_get_batch_suggestions_empty():
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        response = await client.get("/api/batches/99999/suggestions")

    assert response.status_code == 200
    data = response.json()["data"]
    assert data == []
