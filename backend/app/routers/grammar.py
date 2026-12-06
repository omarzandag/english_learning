from __future__ import annotations

import random

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.deps import get_current_user
from app.models import GrammarLesson, GrammarQuestion, QuizAttempt, User
from app.schemas import AnswerIn, AttemptHistoryOut, AttemptIn, AttemptResultOut, CheckOut, GrammarQuestionOut, LessonOut, Level
from app.services.activity import log_activity

router = APIRouter()


def _percent(score: int, total: int) -> int:
    if total <= 0:
        return 0
    return round(100 * score / total)


def _load_question(db: Session, question_id: int) -> GrammarQuestion:
    question = db.get(GrammarQuestion, question_id)
    if question is None:
        raise HTTPException(status_code=404, detail=f"Question {question_id} was not found")
    return question


@router.get("/lessons", response_model=list[LessonOut])
def list_lessons(
    category: str | None = None,
    level: Level | None = None,
    _user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> list[GrammarLesson]:
    query = db.query(GrammarLesson)
    if category:
        query = query.filter(GrammarLesson.category == category)
    if level:
        query = query.filter(GrammarLesson.level == level)
    return query.order_by(GrammarLesson.sort_order.asc(), GrammarLesson.id.asc()).all()


@router.get("/lessons/{lesson_id}", response_model=LessonOut)
def get_lesson(lesson_id: int, _user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> GrammarLesson:
    lesson = db.get(GrammarLesson, lesson_id)
    if lesson is None:
        raise HTTPException(status_code=404, detail="Lesson not found")
    return lesson


@router.get("/questions", response_model=list[GrammarQuestionOut])
def list_questions(
    category: str | None = None,
    level: Level | None = None,
    limit: int = Query(default=10, ge=1, le=30),
    _user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> list[dict]:
    query = db.query(GrammarQuestion)
    if category:
        query = query.filter(GrammarQuestion.category == category)
    if level:
        query = query.filter(GrammarQuestion.level == level)
    rows = query.order_by(GrammarQuestion.id.asc()).all()
    if len(rows) > limit:
        rows = random.sample(rows, limit)
    return [
        {"id": row.id, "category": row.category, "level": row.level, "prompt": row.prompt, "options": list(row.options)}
        for row in rows
    ]


@router.post("/check", response_model=CheckOut)
def check_answer(payload: AnswerIn, _user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> dict:
    question = _load_question(db, payload.question_id)
    options = list(question.options)
    if payload.selected_index >= len(options):
        raise HTTPException(status_code=422, detail="Selected answer is out of range")
    return {
        "question_id": question.id,
        "correct": payload.selected_index == question.correct_index,
        "correct_index": question.correct_index,
        "explanation": question.explanation,
    }


@router.post("/attempts", response_model=AttemptResultOut, status_code=201)
def create_attempt(payload: AttemptIn, user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> dict:
    seen: set[int] = set()
    results: list[dict] = []
    categories: set[str] = set()
    score = 0
    for answer in payload.answers:
        if answer.question_id in seen:
            raise HTTPException(status_code=422, detail="Each question can be answered only once")
        seen.add(answer.question_id)
        question = _load_question(db, answer.question_id)
        options = list(question.options)
        if answer.selected_index >= len(options):
            raise HTTPException(status_code=422, detail="Selected answer is out of range")
        correct = answer.selected_index == question.correct_index
        if correct:
            score += 1
        categories.add(question.category)
        results.append(
            {
                "question_id": question.id,
                "prompt": question.prompt,
                "selected_index": answer.selected_index,
                "correct_index": question.correct_index,
                "correct": correct,
                "explanation": question.explanation,
            }
        )
    total = len(results)
    category = next(iter(categories)) if len(categories) == 1 else "mixed"
    attempt = QuizAttempt(
        user_id=user.id,
        quiz_type="grammar",
        category=category,
        score=score,
        total=total,
        answers=results,
    )
    db.add(attempt)
    log_activity(db, user.id, "grammar_quiz", f"Grammar quiz: {score}/{total} ({category})")
    db.commit()
    db.refresh(attempt)
    return {
        "id": attempt.id,
        "score": score,
        "total": total,
        "percent": _percent(score, total),
        "category": category,
        "results": results,
    }


@router.get("/attempts", response_model=list[AttemptHistoryOut])
def list_attempts(user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> list[dict]:
    rows = (
        db.query(QuizAttempt)
        .filter(QuizAttempt.user_id == user.id, QuizAttempt.quiz_type == "grammar")
        .order_by(QuizAttempt.created_at.desc(), QuizAttempt.id.desc())
        .limit(30)
        .all()
    )
    return [
        {
            "id": row.id,
            "quiz_type": row.quiz_type,
            "category": row.category,
            "score": row.score,
            "total": row.total,
            "percent": _percent(row.score, row.total),
            "created_at": row.created_at,
        }
        for row in rows
    ]
