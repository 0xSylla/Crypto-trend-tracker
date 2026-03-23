from datetime import datetime

from fastapi import APIRouter, Depends, Response
from fastapi.responses import JSONResponse
from sqlalchemy.ext.asyncio import AsyncSession

from src.api.schemas import CamelModel
from src.db.database import get_db
from src.services.kol_service import (
    DuplicateHandleError,
    KolNotFoundError,
    create_kol,
    delete_kol,
    list_kols,
)


class KolCreate(CamelModel):
    handle: str
    name: str | None = None
    category: str | None = None


class KolResponse(CamelModel):
    id: int
    handle: str
    name: str | None
    is_pinned: bool
    category: str | None
    added_at: datetime


router = APIRouter(prefix="/api/kols", tags=["kols"])


@router.post("", status_code=201)
async def add_kol(body: KolCreate, db: AsyncSession = Depends(get_db)):
    try:
        kol = await create_kol(db, handle=body.handle, name=body.name, category=body.category)
    except DuplicateHandleError:
        return JSONResponse(
            status_code=409,
            content={
                "error": True,
                "code": "DUPLICATE_HANDLE",
                "message": f"KOL with handle '{body.handle}' already exists",
                "detail": "",
            },
        )
    return {"data": KolResponse.model_validate(kol).model_dump(by_alias=True)}


@router.get("")
async def get_kols(db: AsyncSession = Depends(get_db)):
    kols = await list_kols(db)
    return {
        "data": [KolResponse.model_validate(k).model_dump(by_alias=True) for k in kols],
    }


@router.delete("/{kol_id}", status_code=204)
async def remove_kol(kol_id: int, db: AsyncSession = Depends(get_db)):
    try:
        await delete_kol(db, kol_id)
    except KolNotFoundError:
        return JSONResponse(
            status_code=404,
            content={
                "error": True,
                "code": "KOL_NOT_FOUND",
                "message": f"KOL with id {kol_id} not found",
                "detail": "",
            },
        )
    return Response(status_code=204)
