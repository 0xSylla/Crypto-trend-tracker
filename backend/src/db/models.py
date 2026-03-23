import enum
from datetime import datetime, timezone

from sqlalchemy import (
    Boolean,
    DateTime,
    Enum,
    ForeignKey,
    Integer,
    JSON,
    String,
    Text,
)
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship


class Base(DeclarativeBase):
    pass


class ContentType(str, enum.Enum):
    comment = "comment"
    qt = "qt"
    original = "original"


class BatchPeriod(str, enum.Enum):
    morning = "morning"
    afternoon = "afternoon"


class ReviewAction(str, enum.Enum):
    approved = "approved"
    edited = "edited"
    skipped = "skipped"


def utcnow():
    return datetime.now(timezone.utc)


class Kol(Base):
    __tablename__ = "kols"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    handle: Mapped[str] = mapped_column(String(255), unique=True, nullable=False)
    name: Mapped[str | None] = mapped_column(String(255), nullable=True)
    is_pinned: Mapped[bool] = mapped_column(Boolean, default=True)
    category: Mapped[str | None] = mapped_column(String(100), nullable=True)
    added_at: Mapped[datetime] = mapped_column(DateTime, default=utcnow)


class ScrapedPost(Base):
    __tablename__ = "scraped_posts"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    author_handle: Mapped[str] = mapped_column(String(255), nullable=False)
    content: Mapped[str] = mapped_column(Text, nullable=False)
    engagement_metrics: Mapped[dict | None] = mapped_column(JSON, nullable=True)
    trend_topic: Mapped[str | None] = mapped_column(String(255), nullable=True)
    scraped_at: Mapped[datetime] = mapped_column(DateTime, default=utcnow)
    source_method: Mapped[str | None] = mapped_column(String(50), nullable=True)

    suggestions: Mapped[list["Suggestion"]] = relationship(back_populates="scraped_post")


class Batch(Base):
    __tablename__ = "batches"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    period: Mapped[BatchPeriod] = mapped_column(Enum(BatchPeriod), nullable=False)
    status: Mapped[str] = mapped_column(String(50), default="pending")
    created_at: Mapped[datetime] = mapped_column(DateTime, default=utcnow)
    suggestion_count: Mapped[int] = mapped_column(Integer, default=0)

    suggestions: Mapped[list["Suggestion"]] = relationship(back_populates="batch")


class Suggestion(Base):
    __tablename__ = "suggestions"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    batch_id: Mapped[int] = mapped_column(ForeignKey("batches.id"), nullable=False)
    type: Mapped[ContentType] = mapped_column(Enum(ContentType), nullable=False)
    content: Mapped[str] = mapped_column(Text, nullable=False)
    context_summary: Mapped[str | None] = mapped_column(Text, nullable=True)
    scraped_post_id: Mapped[int | None] = mapped_column(ForeignKey("scraped_posts.id"), nullable=True)
    tone: Mapped[str | None] = mapped_column(String(50), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=utcnow)

    batch: Mapped["Batch"] = relationship(back_populates="suggestions")
    scraped_post: Mapped["ScrapedPost | None"] = relationship(back_populates="suggestions")
    review: Mapped["Review | None"] = relationship(back_populates="suggestion", uselist=False)


class Review(Base):
    __tablename__ = "reviews"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    suggestion_id: Mapped[int] = mapped_column(ForeignKey("suggestions.id"), unique=True, nullable=False)
    action: Mapped[ReviewAction] = mapped_column(Enum(ReviewAction), nullable=False)
    edited_content: Mapped[str | None] = mapped_column(Text, nullable=True)
    reviewed_at: Mapped[datetime] = mapped_column(DateTime, default=utcnow)

    suggestion: Mapped["Suggestion"] = relationship(back_populates="review")


class ScrapeLog(Base):
    __tablename__ = "scrape_logs"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    timestamp: Mapped[datetime] = mapped_column(DateTime, default=utcnow)
    status: Mapped[str] = mapped_column(String(50), nullable=False)
    method_used: Mapped[str | None] = mapped_column(String(50), nullable=True)
    error_message: Mapped[str | None] = mapped_column(Text, nullable=True)
    posts_scraped: Mapped[int] = mapped_column(Integer, default=0)
