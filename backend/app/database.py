
from __future__ import annotations

from collections.abc import Generator

from sqlalchemy import create_engine, event
from sqlalchemy.engine import Engine
from sqlalchemy.orm import Session, sessionmaker
from sqlalchemy.pool import StaticPool

from app.config import get_settings

engine: Engine | None = None
SessionLocal: sessionmaker[Session] | None = None


def reset_engine() -> None:
    global engine, SessionLocal
    if engine is not None:
        engine.dispose()
    engine = None
    SessionLocal = None


def init_engine(url: str | None = None) -> Engine:
    global engine, SessionLocal

    if engine is not None:
        engine.dispose()

    database_url = url or get_settings().resolved_database_url

    connect_args = (
        {"check_same_thread": False}
        if database_url.startswith("sqlite")
        else {}
    )

    engine_kwargs: dict = {
        "connect_args": connect_args,
        "future": True,
    }

    if database_url in {"sqlite://", "sqlite:///:memory:"}:
        engine_kwargs["poolclass"] = StaticPool

    engine = create_engine(database_url, **engine_kwargs)

    if database_url.startswith("sqlite"):

        @event.listens_for(engine, "connect")
        def _enable_foreign_keys(dbapi_connection, _connection_record):
            cursor = dbapi_connection.cursor()
            cursor.execute("PRAGMA foreign_keys=ON")
            cursor.close()

    SessionLocal = sessionmaker(
        bind=engine,
        autoflush=False,
        autocommit=False,
        expire_on_commit=False,
        future=True,
    )

    return engine


def get_engine() -> Engine:
    if engine is None:
        return init_engine()
    return engine


def get_db() -> Generator[Session, None, None]:
    if SessionLocal is None:
        init_engine()

    assert SessionLocal is not None

    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()
