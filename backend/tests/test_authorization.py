from fastapi.testclient import TestClient

from tests.helpers import auth_header, register


def test_progress_belongs_to_the_signed_in_user(seeded: TestClient) -> None:
    ada = register(seeded, "ada.progress@example.com", "Ada")
    ben = register(seeded, "ben.progress@example.com", "Ben")
    ada_headers = auth_header(ada["access_token"])
    ben_headers = auth_header(ben["access_token"])

    words = seeded.get("/api/vocabulary", headers=ada_headers, params={"search": "apple"}).json()["items"]
    word_id = next(item["id"] for item in words if item["word"] == "apple")
    assert seeded.post(f"/api/vocabulary/{word_id}/learned", headers=ada_headers, json={"learned": True}).status_code == 200
    assert seeded.post(f"/api/vocabulary/{word_id}/favorite", headers=ada_headers).status_code == 200

    ben_word = seeded.get(f"/api/vocabulary/{word_id}", headers=ben_headers).json()
    assert ben_word["is_learned"] is False
    assert ben_word["is_favorite"] is False

    questions = seeded.get("/api/grammar/questions", headers=ada_headers, params={"limit": 2}).json()
    attempt = seeded.post(
        "/api/grammar/attempts",
        headers=ada_headers,
        json={"answers": [{"question_id": item["id"], "selected_index": 0} for item in questions]},
    )
    assert attempt.status_code == 201
    assert seeded.get("/api/grammar/attempts", headers=ben_headers).json() == []

    passage = seeded.get("/api/reading", headers=ada_headers).json()[0]
    detail = seeded.get(f"/api/reading/{passage['id']}", headers=ada_headers).json()
    seeded.post(
        f"/api/reading/{passage['id']}/submit",
        headers=ada_headers,
        json={"answers": [{"id": item["id"], "selected_index": 0} for item in detail["questions"]]},
    )
    ben_passage = next(item for item in seeded.get("/api/reading", headers=ben_headers).json() if item["id"] == passage["id"])
    assert ben_passage["attempts"] == 0

    writing = seeded.post(
        "/api/writing",
        headers=ada_headers,
        json={"title": "Private note", "content": "This note belongs to Ada and should stay private."},
    ).json()
    hidden = seeded.get(f"/api/writing/{writing['id']}", headers=ben_headers)
    assert hidden.status_code == 404
    assert seeded.get("/api/writing", headers=ben_headers).json() == []

    ada_dashboard = seeded.get("/api/dashboard", headers=ada_headers).json()
    ben_dashboard = seeded.get("/api/dashboard", headers=ben_headers).json()
    assert ada_dashboard["learned_words"] == 1
    assert ada_dashboard["display_name"] == "Ada"
    assert ben_dashboard["learned_words"] == 0
    assert ben_dashboard["quiz_average"] is None

    ada_progress = seeded.get("/api/progress", headers=ada_headers).json()
    ben_progress = seeded.get("/api/progress", headers=ben_headers).json()
    assert ada_progress["favorite_words"] == 1
    assert ada_progress["readings_completed"] == 1
    assert ada_progress["writings_submitted"] == 1
    assert ben_progress["favorite_words"] == 0
    assert ben_progress["history"] == []
