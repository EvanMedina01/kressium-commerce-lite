"""Async SQLAlchemy engine and session factory for SQLite."""
from __future__ import annotations

import os
from sqlalchemy.ext.asyncio import AsyncEngine, create_async_engine, async_sessionmaker
from sqlalchemy.orm import declarative_base

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite+aiosqlite:///./kressium.sqlite3")

# Async engine
engine: AsyncEngine = create_async_engine(
    DATABASE_URL,
    echo=False,
    future=True,
)

# Session factory
async_session = async_sessionmaker(bind=engine, expire_on_commit=False)

# Declarative base for models
Base = declarative_base()

__all__ = ["engine", "async_session", "Base", "DATABASE_URL"]
