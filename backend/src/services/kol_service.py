from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

from src.db.models import Kol


class DuplicateHandleError(Exception):
    def __init__(self, handle: str):
        self.handle = handle
        super().__init__(f"KOL with handle '{handle}' already exists")


class KolNotFoundError(Exception):
    def __init__(self, kol_id: int):
        self.kol_id = kol_id
        super().__init__(f"KOL with id {kol_id} not found")


async def create_kol(
    db: AsyncSession,
    handle: str,
    name: str | None = None,
    category: str | None = None,
) -> Kol:
    kol = Kol(handle=handle, name=name, is_pinned=True, category=category)
    db.add(kol)
    try:
        await db.commit()
        await db.refresh(kol)
    except IntegrityError:
        await db.rollback()
        raise DuplicateHandleError(handle)
    return kol


async def list_kols(db: AsyncSession) -> list[Kol]:
    result = await db.execute(select(Kol).order_by(Kol.added_at.desc()))
    return list(result.scalars().all())


async def delete_kol(db: AsyncSession, kol_id: int) -> None:
    result = await db.execute(select(Kol).where(Kol.id == kol_id))
    kol = result.scalar_one_or_none()
    if kol is None:
        raise KolNotFoundError(kol_id)
    await db.delete(kol)
    await db.commit()
