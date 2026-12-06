from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.deps import get_current_user
from app.models import DailyChallenge, User
from app.schemas import DailyChallengeOut, DailySubmitIn
from app.services.activity import log_activity
from app.services.daily import build_daily_questions, reveal_daily_questions
from app.utils import utcnow

router = APIRouter()


def _percent(score: int, total: int) -> int | None:
    if total <= 0:
        return None
    return round(100 * score / total)


def _to_out(row: DailyChallenge) -> dict:
    return {
        "date": row.challenge_date.isoformat(),
        "completed": row.completed,
        "score": row.score,
        "total": row.total,
        "percent": _percent(row.score, row.total) if row.completed and row.score is not None else None,
        "questions": reveal_daily_questions(list(row.questions), list(row.answers or []), row.completed),
    }


@router.get("/today", response_model=DailyChallengeOut)
def today(user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> dict:
    challenge_date = utcnow().date()
    row = (
        db.query(DailyChallenge)
        .filter(DailyChallenge.user_id == user.id, DailyChallenge.challenge_date == challenge_date)
        .one_or_none()
    )
    if row is None:
        try:
            questions = build_daily_questions(db, challenge_date)
        except ValueError as exc:
            raise HTTPException(status_code=503, detail="Learning content is not initialized. Run python seed.py.") from exc
        row = DailyChallenge(
            user_id=user.id,
            challenge_date=challenge_date,
            questions=questions,
            answers=None,
            score=None,
            total=len(questions),
            completed=False,
        )
        db.add(row)
        db.commit()
        db.refresh(row)
    return _to_out(row)


@router.post("/submit", response_model=DailyChallengeOut)
def submit(payload: DailySubmitIn, user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> dict:
    challenge_date = utcnow().date()
    row = (
        db.query(DailyChallenge)
        .filter(DailyChallenge.user_id == user.id, DailyChallenge.challenge_date == challenge_date)
        .one_or_none()
    )
    if row is None:
        raise HTTPException(status_code=404, detail="Open today's challenge before submitting answers")
    if row.completed:
        raise HTTPException(status_code=409, detail="Today's challenge is already complete")

    questions = list(row.questions)
    expected = {question["id"] for question in questions}
    provided = [answer.id for answer in payload.answers]
    if len(provided) != len(set(provided)) or set(provided) != expected:
        raise HTTPException(status_code=422, detail="Submit one answer for every question in today's challenge")

    by_id = {question["id"]: question for question in questions}
    stored_answers = []
    score = 0
    for answer in payload.answers:
        question = by_id[answer.id]
        if answer.selected_index >= len(question["options"]):
            raise HTTPException(status_code=422, detail="Selected answer is out of range")
        if answer.selected_index == question["correct_index"]:
            score += 1
        stored_answers.append({"id": answer.id, "selected_index": answer.selected_index})

    row.answers = stored_answers
    row.score = score
    row.completed = True
    row.completed_at = utcnow()
    log_activity(db, user.id, "daily_challenge", f"Daily challenge: {score}/{row.total}")
    db.commit()
    db.refresh(row)
    return _to_out(row)
