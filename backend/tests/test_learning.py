from fastapi.testclient import TestClient

from app.database import SessionLocal
from app.models import GrammarQuestion
from tests.helpers import auth_header, register


def test_seed_counts_and_repeat_is_safe(seeded: TestClient) -> None:
    from app.models import GrammarLesson, ReadingPassage, VocabularyWord
    from app.seeding import seed_database

    assert SessionLocal is not None
    db = SessionLocal()
    try:
        assert db.query(VocabularyWord).count() >= 100
        assert db.query(GrammarLesson).count() >= 10
        assert db.query(GrammarQuestion).count() >= 30
        assert db.query(ReadingPassage).count() >= 5
        second = seed_database(db)
    finally:
        db.close()
    assert second == {"words": 0, "lessons": 0, "questions": 0, "passages": 0}
    assert seeded.get("/api/health").json()["status"] == "ok"


def test_grammar_quiz_saves_history(seeded: TestClient) -> None:
    token = register(seeded, "quiz@example.com")["access_token"]
    headers = auth_header(token)
    lessons = seeded.get("/api/grammar/lessons", headers=headers)
    assert lessons.status_code == 200
    assert len(lessons.json()) >= 10
    categories = {lesson["category"] for lesson in lessons.json()}
    for required in ("tenses", "articles", "prepositions", "conditionals", "modal verbs", "passive voice", "reported speech"):
        assert required in categories

    questions = seeded.get("/api/grammar/questions", headers=headers, params={"category": "articles", "limit": 3})
    assert questions.status_code == 200
    rows = questions.json()
    assert rows
    assert "correct" not in rows[0]

    assert SessionLocal is not None
    db = SessionLocal()
    try:
        stored = {row.id: row for row in db.query(GrammarQuestion).filter(GrammarQuestion.category == "articles").all()}
    finally:
        db.close()

    answers = []
    for row in rows:
        selected = stored[row["id"]].correct_index
        check = seeded.post(
            "/api/grammar/check",
            headers=headers,
            json={"question_id": row["id"], "selected_index": selected},
        )
        assert check.status_code == 200
        assert check.json()["correct"] is True
        answers.append({"question_id": row["id"], "selected_index": selected})

    attempt = seeded.post("/api/grammar/attempts", headers=headers, json={"answers": answers})
    assert attempt.status_code == 201
    result = attempt.json()
    assert result["score"] == result["total"]

    history = seeded.get("/api/grammar/attempts", headers=headers)
    assert history.status_code == 200
    assert history.json()[0]["id"] == result["id"]


def test_daily_reading_and_writing(seeded: TestClient) -> None:
    token = register(seeded, "daily@example.com")["access_token"]
    headers = auth_header(token)

    challenge = seeded.get("/api/daily-challenge/today", headers=headers)
    assert challenge.status_code == 200
    payload = challenge.json()
    assert payload["completed"] is False
    assert payload["total"] == 10
    assert payload["questions"][0]["correct_index"] is None

    submit = seeded.post(
        "/api/daily-challenge/submit",
        headers=headers,
        json={"answers": [{"id": item["id"], "selected_index": 0} for item in payload["questions"]]},
    )
    assert submit.status_code == 200
    finished = submit.json()
    assert finished["completed"] is True
    assert finished["score"] is not None
    assert finished["questions"][0]["explanation"]
    again = seeded.post(
        "/api/daily-challenge/submit",
        headers=headers,
        json={"answers": [{"id": item["id"], "selected_index": 0} for item in payload["questions"]]},
    )
    assert again.status_code == 409

    passages = seeded.get("/api/reading", headers=headers)
    assert len(passages.json()) >= 5
    passage_id = passages.json()[0]["id"]
    detail = seeded.get(f"/api/reading/{passage_id}", headers=headers).json()
    assert "correct_index" not in detail["questions"][0]
    reading = seeded.post(
        f"/api/reading/{passage_id}/submit",
        headers=headers,
        json={"answers": [{"id": item["id"], "selected_index": 0} for item in detail["questions"]]},
    )
    assert reading.status_code == 201
    assert reading.json()["total"] == len(detail["questions"])

    text = (
        "Yesterday I visited the market with my neighbor. We bought bread, apples, and milk. "
        "The weather was cold, but the conversation was warm. I want to go again next Saturday "
        "because the books there are cheap and the people are kind."
    )
    writing = seeded.post("/api/writing", headers=headers, json={"title": "Market morning", "content": text})
    assert writing.status_code == 201
    saved = writing.json()
    assert saved["word_count"] >= 40
    assert "not an AI" in saved["feedback"]
    history = seeded.get("/api/writing", headers=headers)
    assert history.json()[0]["id"] == saved["id"]
