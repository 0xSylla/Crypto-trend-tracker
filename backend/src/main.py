from contextlib import asynccontextmanager

from fastapi import FastAPI

from src.api.middleware import setup_middleware
from src.scheduler.jobs import setup_scheduler, shutdown_scheduler
from src.api.routes.approved import router as approved_router
from src.api.routes.batches import router as batches_router
from src.api.routes.kols import router as kols_router
from src.api.routes.scrape import router as scrape_router
from src.api.routes.status import router as status_router
from src.api.routes.suggestions import router as suggestions_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    setup_scheduler()
    yield
    shutdown_scheduler()


app = FastAPI(
    title="Twitter Bot API",
    description="CT Engagement Engine API",
    version="0.1.0",
    lifespan=lifespan,
)

setup_middleware(app)
app.include_router(status_router)
app.include_router(batches_router)
app.include_router(kols_router)
app.include_router(scrape_router)
app.include_router(suggestions_router)
app.include_router(approved_router)
