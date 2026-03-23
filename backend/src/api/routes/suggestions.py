from datetime import datetime

from fastapi import APIRouter, Depends
from fastapi.responses import JSONResponse
from sqlalchemy.ext.asyncio import AsyncSession

from src.api.schemas import CamelModel
from src.db.database import get_db
from src.db.models import ReviewAction
from src.services.review_service import (
    AlreadyReviewedError,
    SuggestionNotFoundError,
    review_suggestion,
    undo_review,
)

router = APIRouter(prefix="/api/suggestions", tags=["suggestions"])


class ReviewRequest(CamelModel):
    action: str
    edited_content: str | None = None


class ReviewResponse(CamelModel):
    id: int
    suggestion_id: int
    action: str
    edited_content: str | None
    reviewed_at: datetime


@router.post("/{suggestion_id}/review")
async def submit_review(suggestion_id: int, body: ReviewRequest, db: AsyncSession = Depends(get_db)):
    try:
        action = ReviewAction(body.action)
    except ValueError:
        return JSONResponse(
            status_code=400,
            content={
                "error": True,
                "code": "INVALID_ACTION",
                "message": f"Invalid review action: {body.action}. Must be: approved, edited, skipped",
                "detail": "",
            },
        )

    try:
        review = await review_suggestion(db, suggestion_id, action, body.edited_content)
    except SuggestionNotFoundError:
        return JSONResponse(
            status_code=404,
            content={"error": True, "code": "SUGGESTION_NOT_FOUND", "message": f"Suggestion {suggestion_id} not found", "detail": ""},
        )
    except AlreadyReviewedError:
        return JSONResponse(
            status_code=409,
            content={"error": True, "code": "ALREADY_REVIEWED", "message": f"Suggestion {suggestion_id} already reviewed", "detail": ""},
        )

    return {"data": ReviewResponse.model_validate(review).model_dump(by_alias=True)}


@router.post("/{suggestion_id}/undo")
async def undo_suggestion_review(suggestion_id: int, db: AsyncSession = Depends(get_db)):
    try:
        await undo_review(db, suggestion_id)
    except SuggestionNotFoundError:
        return JSONResponse(
            status_code=404,
            content={"error": True, "code": "REVIEW_NOT_FOUND", "message": f"No review found for suggestion {suggestion_id}", "detail": ""},
        )
    return {"data": {"undone": True}}
