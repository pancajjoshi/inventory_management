"""Shared database layer — single Base for the entire monolith."""
import os

from sqlalchemy import create_engine
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker

DB_URL = os.getenv("DATABASE_URL", "sqlite+aiosqlite:///./app.db")
SYNC_DB_URL = DB_URL.replace("+aiosqlite", "").replace("postgresql+asyncpg", "postgresql")

engine = create_async_engine(DB_URL, echo=False, future=True)
AsyncSessionLocal = async_sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)

sync_engine = create_engine(SYNC_DB_URL, echo=False, future=True)
SyncSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=sync_engine)


class Base(DeclarativeBase):
    """Shared declarative base — import this in every model file."""


async def init_db() -> None:
    """Create all tables on startup (idempotent)."""
    import app.models.auth          # noqa: F401
    import app.models.bi_analytics  # noqa: F401
    import app.models.forecasting   # noqa: F401
    import app.models.inventory     # noqa: F401
    import app.models.replenishment # noqa: F401
    import app.models.reporting     # noqa: F401
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


async def get_async_db() -> AsyncSession:
    async with AsyncSessionLocal() as session:
        yield session


def get_db() -> Session:
    db = SyncSessionLocal()
    try:
        yield db
    finally:
        db.close()
