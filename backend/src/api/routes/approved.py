from datetime import datetime

from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession

from src.api.schemas import CamelModel
from src.db.database import get_db
from src.services.review_service import get_approved_suggestions

router = APIRouter(prefix="/api", tags=["approved"])


class ApprovedItemResponse(CamelModel):
    suggestion_id: int
    type: str
    content: str
    edited_content: str | None
    context_summary: str | None
    tone: str | None
    reviewed_at: datetime


@router.get("/approved")
async def get_approved(batch_id: int = Query(...), db: AsyncSession = Depends(get_db)):
    items = await get_approved_suggestions(db, batch_id)
    return {
        "data": [
            ApprovedItemResponse(
                suggestion_id=item["suggestion"].id,
                type=item["suggestion"].type.value,
                content=item["review"].edited_content or item["suggestion"].content,
                edited_content=item["review"].edited_content,
                context_summary=item["suggestion"].context_summary,
                tone=item["suggestion"].tone,
                reviewed_at=item["review"].reviewed_at,
            ).model_dump(by_alias=True)
            for item in items
        ]
    }
