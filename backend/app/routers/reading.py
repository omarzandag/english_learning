from __future__ import annotations

import re

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.deps import get_current_user
from app.models import ReadingAttempt, ReadingPassage, User
from app.schemas import PassageSummary, ReadingDetail, ReadingResultOut, ReadingSubmitIn
from app.services.activity import log_activity

router = APIRouter()

WORD_PATTERN = re.compile(r"[A-Za-z]+(?:'[A-Za-z]+)?")


def _word_count(text: str) -> int:
    return len(WORD_PATTERN.findall(text))


def _best(db: Session, user_id: int, passage_id: int) -> tuple[int | None, int | None, int]:
    attempts = (
        db.query(ReadingAttempt)
        .filter(ReadingAttempt.user_id == user_id, ReadingAttempt.passage_id == passage_id)
        .all()
    )
    if not attempts:
        return None, None, 0
    best = max(attempts, key=lambda attempt: (attempt.score / attempt.total if attempt.total else 0, attempt.score))
    return best.score, best.total, len(attempts)


def _public_questions(questions: list[dict]) -> list[dict]:
    return [{"id": item["id"], "question": item["question"], "options": list(item["options"])} for item in questions]


@router.get("", response_model=list[PassageSummary])
def list_passages(user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> list[dict]:
    passages = db.query(ReadingPassage).order_by(ReadingPassage.level.asc(), ReadingPassage.id.asc()).all()
    payload = []
    for passage in passages:
        best_score, best_total, attempts = _best(db, user.id, passage.id)
        text = passage.content.strip().replace("\n", " ")
        excerpt = text[:180] + ("…" if len(text) > 180 else "")
        payload.append(
            {
                "id": passage.id,
                "title": passage.title,
                "level": passage.level,
                "excerpt": excerpt,
                "word_count": _word_count(passage.content),
                "question_count": len(passage.questions),
                "best_score": best_score,
                "best_total": best_total,
                "attempts": attempts,
            }
        )
    return payload


@router.get("/{passage_id}", response_model=ReadingDetail)
def get_passage(passage_id: int, user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> dict:
    passage = db.get(ReadingPassage, passage_id)
    if passage is None:
        raise HTTPException(status_code=404, detail="Passage not found")
    best_score, best_total, attempts = _best(db, user.id, passage.id)
    return {
        "id": passage.id,
        "title": passage.title,
        "level": passage.level,
        "content": passage.content,
        "questions": _public_questions(list(passage.questions)),
        "best_score": best_score,
        "best_total": best_total,
        "attempts": attempts,
    }


@router.post("/{passage_id}/submit", response_model=ReadingResultOut, status_code=201)
def submit_passage(
    passage_id: int,
    payload: ReadingSubmitIn,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> dict:
    passage = db.get(ReadingPassage, passage_id)
    if passage is None:
        raise HTTPException(status_code=404, detail="Passage not found")
    questions = list(passage.questions)
    expected = {item["id"] for item in questions}
    provided = [answer.id for answer in payload.answers]
    if len(provided) != len(set(provided)) or set(provided) != expected:
        raise HTTPException(status_code=422, detail="Answer every comprehension question once")
    by_id = {item["id"]: item for item in questions}
    score = 0
    results = []
    stored = []
    for answer in payload.answers:
        question = by_id[answer.id]
        if answer.selected_index >= len(question["options"]):
            raise HTTPException(status_code=422, detail="Selected answer is out of range")
        correct = answer.selected_index == question["correct_index"]
        if correct:
            score += 1
        stored.append({"id": answer.id, "selected_index": answer.selected_index})
        results.append(
            {
                "id": question["id"],
                "question": question["question"],
                "options": question["options"],
                "selected_index": answer.selected_index,
                "correct_index": question["correct_index"],
                "correct": correct,
                "explanation": question["explanation"],
            }
        )
    total = len(questions)
    attempt = ReadingAttempt(user_id=user.id, passage_id=passage.id, score=score, total=total, answers=stored)
    db.add(attempt)
    log_activity(db, user.id, "reading", f"Reading '{passage.title}': {score}/{total}")
    db.commit()
    return {"score": score, "total": total, "percent": round(100 * score / total) if total else 0, "results": results}
