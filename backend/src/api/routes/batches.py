from datetime import datetime

from fastapi import APIRouter, Depends
from fastapi.responses import JSONResponse
from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from src.api.schemas import CamelModel
from src.db.database import get_db
from src.db.models import Batch, ContentType, Suggestion

router = APIRouter(prefix="/api/batches", tags=["batches"])


class BatchResponse(CamelModel):
    id: int
    period: str
    status: str
    created_at: datetime
    suggestion_count: int


class SuggestionResponse(CamelModel):
    id: int
    batch_id: int
    type: str
    content: str
    context_summary: str | None
    scraped_post_id: int | None
    tone: str | None
    created_at: datetime


@router.get("/current")
async def get_current_batch(db: AsyncSession = Depends(get_db)):
    result = await db.execute(
        select(Batch).order_by(Batch.created_at.desc()).limit(1)
    )
    batch = result.scalar_one_or_none()

    if batch is None:
        return JSONResponse(
            status_code=404,
            content={
                "error": True,
                "code": "NO_BATCH",
                "message": "No batch available",
                "detail": "",
            },
        )

    # Count by type
    type_counts = {}
    for ct in ContentType:
        count_result = await db.execute(
            select(func.count()).where(
                Suggestion.batch_id == batch.id,
                Suggestion.type == ct,
            )
        )
        type_counts[ct.value] = count_result.scalar()

    return {
        "data": {
            **BatchResponse.model_validate(batch).model_dump(by_alias=True),
            "counts": type_counts,
        }
    }


@router.get("/{batch_id}/suggestions")
async def get_batch_suggestions(batch_id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(
        select(Suggestion)
        .where(Suggestion.batch_id == batch_id)
        .order_by(Suggestion.created_at)
    )
    suggestions = list(result.scalars().all())

    return {
        "data": [
            SuggestionResponse.model_validate(s).model_dump(by_alias=True)
            for s in suggestions
        ]
    }
