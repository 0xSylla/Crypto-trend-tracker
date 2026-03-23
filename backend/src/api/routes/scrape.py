from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from src.db.database import get_db
from src.services.batch_service import run_scrape

router = APIRouter(prefix="/api", tags=["scrape"])


@router.post("/scrape/trigger")
async def trigger_scrape(db: AsyncSession = Depends(get_db)):
    result = await run_scrape(db)
    return {"data": result}
