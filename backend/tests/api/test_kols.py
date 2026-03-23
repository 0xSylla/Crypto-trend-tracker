import uuid

import pytest
from httpx import ASGITransport, AsyncClient

from src.main import app


def unique_handle():
    return f"@test_{uuid.uuid4().hex[:8]}"


@pytest.mark.asyncio
async def test_create_kol():
    handle = unique_handle()
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        response = await client.post("/api/kols", json={"handle": handle, "name": "Test KOL"})

    assert response.status_code == 201
    data = response.json()["data"]
    assert data["handle"] == handle
    assert data["name"] == "Test KOL"
    assert data["isPinned"] is True
    assert "id" in data
    assert "addedAt" in data


@pytest.mark.asyncio
async def test_create_kol_camel_case_response():
    handle = unique_handle()
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        response = await client.post("/api/kols", json={"handle": handle})

    assert response.status_code == 201
    data = response.json()["data"]
    assert "isPinned" in data
    assert "addedAt" in data
    assert "is_pinned" not in data
    assert "added_at" not in data


@pytest.mark.asyncio
async def test_list_kols():
    h1, h2 = unique_handle(), unique_handle()
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        await client.post("/api/kols", json={"handle": h1})
        await client.post("/api/kols", json={"handle": h2})
        response = await client.get("/api/kols")

    assert response.status_code == 200
    data = response.json()["data"]
    assert isinstance(data, list)
    handles = [k["handle"] for k in data]
    assert h1 in handles
    assert h2 in handles


@pytest.mark.asyncio
async def test_delete_kol():
    handle = unique_handle()
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        create_response = await client.post("/api/kols", json={"handle": handle})
        kol_id = create_response.json()["data"]["id"]
        delete_response = await client.delete(f"/api/kols/{kol_id}")

    assert delete_response.status_code == 204


@pytest.mark.asyncio
async def test_duplicate_handle_returns_409():
    handle = unique_handle()
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        await client.post("/api/kols", json={"handle": handle})
        response = await client.post("/api/kols", json={"handle": handle})

    assert response.status_code == 409
    data = response.json()
    assert data["error"] is True
    assert data["code"] == "DUPLICATE_HANDLE"


@pytest.mark.asyncio
async def test_delete_nonexistent_returns_404():
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        response = await client.delete("/api/kols/99999")

    assert response.status_code == 404
    data = response.json()
    assert data["error"] is True
    assert data["code"] == "KOL_NOT_FOUND"
