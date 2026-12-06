import os

os.environ["DATABASE_URL"] = "sqlite://"
os.environ["SECRET_KEY"] = "test-secret-englishboost-key"
os.environ["SEED_ON_STARTUP"] = "false"
os.environ["ACCESS_TOKEN_EXPIRE_MINUTES"] = "60"

from app.config import get_settings

get_settings.cache_clear()

from app.database import reset_engine

reset_engine()

import pytest
from fastapi.testclient import TestClient

from app.database import SessionLocal
from app.main import app
from app.seeding import seed_database

__all__ = ["client", "seeded"]


@pytest.fixture()
def client():
    with TestClient(app) as test_client:
        yield test_client


@pytest.fixture()
def seeded(client: TestClient) -> TestClient:
    assert SessionLocal is not None
    db = SessionLocal()
    try:
        seed_database(db)
    finally:
        db.close()
    return client
