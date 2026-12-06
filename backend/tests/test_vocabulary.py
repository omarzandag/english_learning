from fastapi.testclient import TestClient

from tests.helpers import auth_header, register


def test_catalog_search_pagination_and_word_actions(seeded: TestClient) -> None:
    token = register(seeded, "vocab@example.com")["access_token"]
    headers = auth_header(token)

    page = seeded.get("/api/vocabulary", headers=headers, params={"page": 1, "page_size": 10})
    assert page.status_code == 200
    body = page.json()
    assert body["total"] >= 100
    assert len(body["items"]) == 10
    assert body["pages"] >= 10

    search = seeded.get("/api/vocabulary", headers=headers, params={"search": "apple", "level": "A1"})
    assert search.status_code == 200
    matches = search.json()["items"]
    assert any(item["word"] == "apple" for item in matches)
    word_id = next(item["id"] for item in matches if item["word"] == "apple")

    favorite = seeded.post(f"/api/vocabulary/{word_id}/favorite", headers=headers)
    assert favorite.status_code == 200
    assert favorite.json()["is_favorite"] is True

    learned = seeded.post(f"/api/vocabulary/{word_id}/learned", headers=headers, json={"learned": True})
    assert learned.status_code == 200
    assert learned.json()["is_learned"] is True

    favorites = seeded.get("/api/vocabulary", headers=headers, params={"favorite": True})
    assert favorites.json()["total"] == 1
    learned_only = seeded.get("/api/vocabulary", headers=headers, params={"learned": True})
    assert learned_only.json()["total"] == 1

    daily = seeded.get("/api/vocabulary/daily", headers=headers)
    assert daily.status_code == 200
    assert len(daily.json()["words"]) == 5

    missing = seeded.get("/api/vocabulary/999999", headers=headers)
    assert missing.status_code == 404


def test_flashcard_review_is_saved(seeded: TestClient) -> None:
    token = register(seeded, "cards@example.com")["access_token"]
    headers = auth_header(token)
    cards = seeded.get("/api/flashcards", headers=headers, params={"limit": 5, "level": "A1"})
    assert cards.status_code == 200
    first = cards.json()[0]
    review = seeded.post("/api/flashcards/review", headers=headers, json={"word_id": first["id"], "known": True})
    assert review.status_code == 200
    assert review.json()["known_count"] == 1
    again = seeded.post("/api/flashcards/review", headers=headers, json={"word_id": first["id"], "known": False})
    assert again.json()["unknown_count"] == 1
