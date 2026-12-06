from fastapi.testclient import TestClient


def register(client: TestClient, email: str, name: str = "Ada Lerner") -> dict:
    response = client.post(
        "/api/auth/register",
        json={
            "email": email,
            "password": "Learn2026",
            "display_name": name,
            "english_level": "A2",
            "daily_goal": 8,
        },
    )
    assert response.status_code == 201, response.text
    return response.json()


def auth_header(token: str) -> dict[str, str]:
    return {"Authorization": f"Bearer {token}"}
