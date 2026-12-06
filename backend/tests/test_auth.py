from fastapi.testclient import TestClient

from tests.helpers import auth_header, register


def test_register_login_and_profile(client: TestClient) -> None:
    created = register(client, "ada@example.com")
    assert created["token_type"] == "bearer"
    assert created["user"]["email"] == "ada@example.com"
    assert created["user"]["daily_goal"] == 8

    me = client.get("/api/auth/me", headers=auth_header(created["access_token"]))
    assert me.status_code == 200
    assert me.json()["display_name"] == "Ada Lerner"

    login = client.post("/api/auth/login", json={"email": "Ada@Example.com", "password": "Learn2026"})
    assert login.status_code == 200
    token = login.json()["access_token"]

    updated = client.patch(
        "/api/auth/me",
        headers=auth_header(token),
        json={"display_name": "Ada L.", "english_level": "B1", "daily_goal": 12},
    )
    assert updated.status_code == 200
    assert updated.json()["english_level"] == "B1"
    assert updated.json()["daily_goal"] == 12

    changed = client.post(
        "/api/auth/change-password",
        headers=auth_header(token),
        json={"current_password": "Learn2026", "new_password": "Practice2026"},
    )
    assert changed.status_code == 200

    old_login = client.post("/api/auth/login", json={"email": "ada@example.com", "password": "Learn2026"})
    assert old_login.status_code == 401
    new_login = client.post("/api/auth/login", json={"email": "ada@example.com", "password": "Practice2026"})
    assert new_login.status_code == 200

    logout = client.post("/api/auth/logout", headers=auth_header(token))
    assert logout.status_code == 200


def test_register_rejects_duplicates_and_weak_passwords(client: TestClient) -> None:
    register(client, "ada@example.com")
    duplicate = client.post(
        "/api/auth/register",
        json={
            "email": "ada@example.com",
            "password": "Learn2026",
            "display_name": "Ada Lerner",
            "english_level": "A1",
            "daily_goal": 5,
        },
    )
    assert duplicate.status_code == 409

    weak = client.post(
        "/api/auth/register",
        json={
            "email": "weak@example.com",
            "password": "password",
            "display_name": "Weak User",
            "english_level": "A1",
            "daily_goal": 5,
        },
    )
    assert weak.status_code == 422


def test_protected_routes_require_a_token(client: TestClient) -> None:
    assert client.get("/api/auth/me").status_code == 401
    assert client.get("/api/vocabulary").status_code == 401
    assert client.get("/api/dashboard").status_code == 401
    bad = client.get("/api/auth/me", headers=auth_header("not-a-token"))
    assert bad.status_code == 401
