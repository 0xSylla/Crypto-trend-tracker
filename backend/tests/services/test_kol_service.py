import pytest

from src.db.models import Kol
from src.services.kol_service import (
    DuplicateHandleError,
    KolNotFoundError,
    create_kol,
    delete_kol,
    list_kols,
)


@pytest.mark.asyncio
async def test_create_kol_returns_kol(db_session):
    kol = await create_kol(db_session, handle="@ServiceTest", name="Service Test")
    assert kol.handle == "@ServiceTest"
    assert kol.name == "Service Test"
    assert kol.is_pinned is True
    assert kol.id is not None


@pytest.mark.asyncio
async def test_create_kol_duplicate_raises(db_session):
    await create_kol(db_session, handle="@DupeSvc")
    with pytest.raises(DuplicateHandleError):
        await create_kol(db_session, handle="@DupeSvc")


@pytest.mark.asyncio
async def test_list_kols_returns_all(db_session):
    await create_kol(db_session, handle="@List1")
    await create_kol(db_session, handle="@List2")
    kols = await list_kols(db_session)
    handles = [k.handle for k in kols]
    assert "@List1" in handles
    assert "@List2" in handles


@pytest.mark.asyncio
async def test_list_kols_ordered_desc(db_session):
    await create_kol(db_session, handle="@First")
    await create_kol(db_session, handle="@Second")
    kols = await list_kols(db_session)
    assert kols[0].handle == "@Second"


@pytest.mark.asyncio
async def test_delete_kol_removes(db_session):
    kol = await create_kol(db_session, handle="@ToDelete")
    await delete_kol(db_session, kol.id)
    kols = await list_kols(db_session)
    assert all(k.handle != "@ToDelete" for k in kols)


@pytest.mark.asyncio
async def test_delete_nonexistent_raises(db_session):
    with pytest.raises(KolNotFoundError):
        await delete_kol(db_session, 99999)
