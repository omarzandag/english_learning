from __future__ import annotations

import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import get_settings
from app import database
from app.database import get_engine, init_engine
from app.models import Base
from app.routers import auth, daily, flashcards, grammar, progress, reading, vocabulary, writing

logger = logging.getLogger("englishboost")


@asynccontextmanager
async def lifespan(_app: FastAPI):
    settings = get_settings()
    if settings.secret_key.startswith("dev-"):
        logger.warning("Using the development SECRET_KEY. Set a private key in backend/.env before real use.")
    init_engine(settings.resolved_database_url)
    Base.metadata.create_all(bind=get_engine())
    if settings.seed_on_startup:
        from app.seeding import seed_database

    assert database.SessionLocal is not None
    db = database.SessionLocal()
    try:
        stats = seed_database(db)
        if any(stats.values()):
            logger.info("Seeded learning content: %s", stats)
    finally:
        db.close()
    yield


def create_app() -> FastAPI:
    settings = get_settings()
    app = FastAPI(title="EnglishBoost", version="1.0.0", lifespan=lifespan)
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origin_list,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    app.include_router(auth.router, prefix="/api/auth", tags=["auth"])
    app.include_router(vocabulary.router, prefix="/api/vocabulary", tags=["vocabulary"])
    app.include_router(flashcards.router, prefix="/api/flashcards", tags=["flashcards"])
    app.include_router(grammar.router, prefix="/api/grammar", tags=["grammar"])
    app.include_router(daily.router, prefix="/api/daily-challenge", tags=["daily-challenge"])
    app.include_router(reading.router, prefix="/api/reading", tags=["reading"])
    app.include_router(writing.router, prefix="/api/writing", tags=["writing"])
    app.include_router(progress.router, prefix="/api", tags=["progress"])

    @app.get("/api/health")
    def health() -> dict[str, str]:
        return {"status": "ok", "service": "EnglishBoost"}

    return app


app = create_app()
